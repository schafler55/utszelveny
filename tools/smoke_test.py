#!/usr/bin/env python3
"""Browser smoke test of the web app (web/index.html); CI runs it on every push (.github/workflows/checks.yml).

    pip install playwright==1.63.0        # only the Python package: the installed Chrome is used, no download
    python3 tools/smoke_test.py [path to Chrome]

Drives the app the way a user does (taps and typing) in headless Chrome, with a fake GNSS position on road 7 and a
fake camera, and fails on any JavaScript error or missing text. It also checks things that broke before: taps on
the running-measurement buttons, the map without CanvasRenderingContext2D.roundRect (older phones), "GNSS off"
surviving a restart, the Firefox note's "Megértettem" button, a tap right after a flick (real touch events), and the
computer browser parts (start on Térkép, the mouse tag and the right-click menu on the map, the desktop layout) and
Úthálózat szűrése (the road network filter), the order of the Pozíció cards (dragged in Beállítások) and the motorway exit
numbers (turned off: nothing of them shows; when turned back on: map layer, Szelvény adatai, Névjegy credit). Requests to
other servers (map tiles, GitHub) are
blocked, so the test never loads OpenStreetMap tiles.
"""
import asyncio
import http.server
import math
import os
import re
import socketserver
import sys
import threading
from functools import partial

from playwright.async_api import async_playwright

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
CHROME = sys.argv[1] if len(sys.argv) > 1 else os.environ.get("CHROME", "/usr/bin/google-chrome")
ARGS = ["--no-sandbox", "--use-fake-device-for-media-stream", "--use-fake-ui-for-media-stream"]
FAILS, ERRORS = [], []


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


def serve():
    srv = socketserver.ThreadingTCPServer(("127.0.0.1", 0), partial(Quiet, directory=ROOT))
    srv.daemon_threads = True
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return f"http://127.0.0.1:{srv.server_address[1]}/web/index.html"


async def new_page(b, url, **ctx_opts):
    # a phone (touch screen) unless the caller says otherwise: a computer browser with a mouse starts on Térkép
    ctx = await b.new_context(**{"viewport": {"width": 412, "height": 915}, "has_touch": True, "is_mobile": True, **ctx_opts})
    host = url.split("/web/")[0]
    await ctx.route("**/*", lambda r: r.continue_() if r.request.url.startswith(host) or r.request.url.startswith("data:")
                    or r.request.url.startswith("blob:") else r.abort())
    pg = await ctx.new_page()
    pg.set_default_timeout(6000)

    def on_console(m):
        t = m.text
        if m.type == "error" and "Failed to load resource" not in t:
            ERRORS.append("console error: " + t[:300])
        elif m.type == "warning" and t.startswith("Missing text"):
            ERRORS.append(t)
    pg.on("console", on_console)
    pg.on("pageerror", lambda e: ERRORS.append("page error: " + str(e)[:400]))
    return ctx, pg


async def step(name, coro):
    try:
        await coro
        print("ok    ", name, flush=True)
    except Exception as e:  # keep going, report at the end
        FAILS.append(f"{name}: {str(e).splitlines()[0][:300]}")
        print("FAIL  ", name, "–", str(e).splitlines()[0][:300], flush=True)


async def expect(cond, msg):
    if not cond:
        raise AssertionError(msg)


async def wait_js(pg, expr, timeout=6000):
    """Polls a JS expression until it is true (Playwright's own wait_for_function compiles code in the page, which
    the app's Content Security Policy does not allow – and should not)."""
    for _ in range(int(timeout / 100)):
        if await pg.evaluate(expr):
            return
        await pg.wait_for_timeout(100)
    raise AssertionError("timed out waiting for: " + expr[:120])


async def boot(pg, url):
    await pg.goto(url)
    await wait_js(pg, "typeof NSEG!=='undefined'&&NSEG>0", 20000)
    await pg.click("#frOk")


async def main_flow(b, url):
    ctx, pg = await new_page(b, url, permissions=["geolocation", "camera"],
                             geolocation={"latitude": 47.2, "longitude": 18.6, "accuracy": 5})
    await step("start, first-start notice", boot(pg, url))
    # put the fake GNSS position on road 7 at 46+275 (worked out with the app's own data)
    ll = await pg.evaluate("(()=>{const h=srchPoint(roadFind('7'),460275,0).hits[0];return [h.lat,h.lon]})()")
    await ctx.set_geolocation({"latitude": ll[0], "longitude": ll[1], "accuracy": 5})

    async def on_road():
        await wait_js(pg, "(()=>{const e=document.querySelector('#hero .ch');return !!e&&/^46\\+2\\d\\d$/.test(e.textContent)})()", 8000)
    await step("Pozíció shows road 7 at 46+2xx", on_road())

    async def road_words():
        # main roads "számú", minor roads "jelű", motorways neither; the small line of the main card uses it
        got = await pg.evaluate("[roadRef('55',KUT[4]),roadNo('7'),roadNo('354',4),roadRef('5301',KUT[5]),roadNo('10605',8),roadRef('M3',KUT[1]),roadNo('M3',1),roadNo('M3'),TX('bridges.type_road',{road:roadNo('M1')})]")
        await expect(got == ["55. számú másodrendű főút", "7. számú út", "354. számú út", "5301. jelű összekötő út", "10605. jelű út",
                             "M3 autópálya", "M3 autópálya", "M3", "M1 hídja"], f"road names in words: {got}")
        line = await pg.evaluate("document.querySelector('#hero .rsub').textContent")
        await expect(re.fullmatch(r"7\. számú (első|másod)rendű főút · tengelytől \d+ m", line), f"the line under the chainage: {line}")
    await step("road names in words: számú / jelű / autópálya", road_words())

    async def pages():
        for n in ["nMap", "nSrch", "nMeas", "nFoto", "nPos"]:
            await pg.click("#" + n)
            await pg.wait_for_timeout(500)
    await step("every page", pages())

    async def settings():
        await pg.click("#gearBtn")
        for t in ["gen", "pos", "map", "srch", "meas", "foto", "hud", "info"]:
            await pg.click(f'#stabs button[data-t="{t}"]')
            await pg.wait_for_timeout(150)
        await pg.click("#closeSheet")
        await pg.wait_for_timeout(400)
    await step("every settings tab", settings())

    async def search():
        await pg.click("#nSrch")
        await pg.fill("#sRoad", "7")
        await pg.fill("#sK1", "46")
        await pg.fill("#sM1", "275")
        await pg.click("#sGo")
        await pg.wait_for_selector("#mapView.on")
        await expect("46+275" in await pg.inner_text("#mapInfo"), "the map bubble does not show 46+275")
        await pg.click('#mapInfo button[data-b="save"]')
        await pg.click("#nSrch")
        await expect(await pg.locator("#srchList .mitem").count() == 1, "the saved search is not in the list")
    await step("search 7 · 46+275, show on the map, save", search())

    # Pont mode with only a road number: the whole road, as a section (user, 2026-12-14)
    async def whole_road():
        await pg.click("#nSrch")
        await pg.fill("#sRoad", "6207")
        await pg.click("#sGo")
        await pg.wait_for_selector("#mapView.on")
        await expect(await pg.evaluate("(()=>{const I=roadInfo(roadFind('6207'));return srchCur&&srchCur.kind==='sec'&&srchCur.a===I.lo&&srchCur.b===I.hi})()"),
                     "a road number without chainage should search the whole road")
        await pg.click("#nSrch")
    await step("search 6207 without chainage: the whole road", whole_road())

    async def coord_search():
        await pg.click('#srchSrc button[data-v="coord"]')
        await pg.fill("#sC1", f"{ll[0]+0.0002:.5f} {ll[1]+0.0002:.5f}")   # ~25 m beside road 7
        await pg.click("#sGo")
        try:
            await pg.wait_for_selector("#mapView.on")
        except Exception:
            raise AssertionError("no map after the search; message: " + await pg.inner_text("#sErr"))
        await pg.click("#nSrch")
        await pg.click('#srchSrc button[data-v="road"]')
    await step("coordinate search", coord_search())

    async def measurement():
        await pg.click("#nMeas")
        # the card folds up with a tap on its title and opens again
        await pg.click("#mCol")
        await pg.wait_for_selector("#mStart", state="hidden")
        await pg.click("#measCtl .mtitle")
        await pg.wait_for_selector("#mStart", state="visible")
        await pg.click("#mStart")
        # a phone sends a fix every second; the fake position only when it changes: move it a little
        await ctx.set_geolocation({"latitude": ll[0] + 0.00001, "longitude": ll[1], "accuracy": 5})
        await wait_js(pg, "!!document.getElementById('mPoint')&&!document.getElementById('mPoint').disabled", 8000)
        box = await pg.locator("#mPoint").bounding_box()
        x, y = box["x"] + box["width"] / 2, box["y"] + box["height"] / 2
        await pg.mouse.move(x, y)
        await pg.mouse.down()
        await pg.wait_for_timeout(1300)   # spans at least one redraw of the card (it used to swallow this tap)
        await pg.mouse.up()
        await pg.wait_for_timeout(300)
        await expect(await pg.locator("#measCtl .mpts .chip").count() == 1, "a long press on Pont added no point")
        for _ in range(3):
            box = await pg.locator("#mPoint").bounding_box()   # the button moves down as the point chips appear
            await pg.mouse.move(box["x"] + box["width"] / 2, box["y"] + box["height"] / 2)
            await pg.mouse.down()
            await pg.wait_for_timeout(100)
            await pg.mouse.up()
            await pg.wait_for_timeout(450)
        await expect(await pg.locator("#measCtl .mpts .chip").count() == 4, "short taps on Pont were lost")
        await pg.click("#mStop")
        await pg.wait_for_selector("#mStart")
        await expect(await pg.locator("#measList .mitem").count() == 1, "the measurement is not in the saved list")
    await step("GNSS measurement: Pont (long press and taps), stop, saved", measurement())

    async def map_tools():
        await pg.click("#nMap")
        await pg.wait_for_timeout(400)
        await pg.click("#follow")
        box = await pg.locator("#map").bounding_box()
        cx, cy = box["x"] + box["width"] / 2, box["y"] + box["height"] / 2   # the map centre = your position, on road 7
        await pg.mouse.click(cx, cy)
        await pg.wait_for_timeout(300)
        n = await pg.evaluate("srchList.length")
        await pg.click('#mapInfo button[data-t="save"]')   # Mentés: saved, selected on the map, the map stays
        await expect(await pg.evaluate("mapOn&&srchList.length") == n + 1 and await pg.locator('#mapInfo button[data-b="det"]').count() == 1,
                     "Mentés on the tapped road did not leave the saved point selected on the map")
        await pg.click("#mmBtn")
        await pg.mouse.click(cx - 50, cy - 40)
        await pg.mouse.click(cx + 50, cy + 40)
        await pg.wait_for_timeout(600)
        await pg.click("#mmBtn")
        for b_ in ["zIn", "zOut", "rotBtn", "rotBtn", "baseBtn"]:
            await pg.click("#" + b_)
        await pg.mouse.move(cx, cy)
        await pg.mouse.wheel(0, -600)
        await pg.wait_for_timeout(400)
    await step("map: tap, measuring on the map, buttons, zoom", map_tools())

    async def hud():
        await pg.click("#gearBtn")
        await pg.click('#stabs button[data-t="hud"]')
        await pg.click("#hudStart")
        await pg.wait_for_selector("#hud.on")
        await pg.wait_for_timeout(500)
        await pg.keyboard.press("Escape")
        await wait_js(pg, "!document.getElementById('hud').classList.contains('on')")
    await step("HUD on and off", hud())

    async def photo():
        await pg.click("#nFoto")
        await wait_js(pg, "!document.getElementById('camShut').disabled", 10000)
        await pg.click("#camShut")
        await wait_js(pg, "camShots.length===1", 10000)   # stamped, encoded and in the session list
        await expect(await pg.evaluate("camShots[0].blob.size>20000&&camShots[0].tm.wk===true"),
                     "the photo was not encoded by the worker (blocked by the Content Security Policy?)")
        await pg.click("#camThumb")
        await pg.wait_for_selector("#camViewer.on")
        await pg.click("#cvClose")
        await pg.click("#nPos")
    await step("photo with the fake camera, viewer", photo())

    async def video():
        # Fotó → Videó: a short recording, stopped by leaving the page; the file must have an index (moov at the end),
        # play in the viewer, and photos must work again afterwards
        await pg.click("#nFoto")
        await wait_js(pg, "!document.getElementById('camShut').disabled", 10000)
        await pg.click("#camModeSeg button[data-v=video]")
        await wait_js(pg, "camVid&&!!camStream&&$('camV').videoWidth>0", 10000)
        n = await pg.evaluate("camShots.length")
        await pg.click("#camShut")
        await wait_js(pg, "!!vid&&vid.size>0", 10000)
        await pg.wait_for_timeout(2200)
        await pg.click("#nPos")
        await wait_js(pg, f"!vid&&camShots.length==={n + 1}", 10000)
        boxes = await pg.evaluate("""(async()=>{const b=new Uint8Array(await camShots[camShots.length-1].blob.arrayBuffer()),L=[];
            const end=mp4Each(b,(name)=>L.push(name));return [L.join(' '),end===b.length]})()""")
        await expect(boxes[1] and boxes[0].startswith("ftyp free") and boxes[0].endswith("mdat moov") and "moof" not in boxes[0],
                     f"the video has no proper index: {boxes}")
        await pg.click("#nFoto")
        await pg.click("#camThumb")
        await pg.click("#cvPlay")
        await wait_js(pg, "$('cvVid').currentTime>.3&&isFinite($('cvVid').duration)", 10000)
        await pg.click("#cvClose")
        await pg.click("#camModeSeg button[data-v=photo]")
        await wait_js(pg, "!camVid&&!!camStream&&$('camV').videoWidth>0", 10000)
        await pg.click("#camShut")
        await wait_js(pg, f"camShots.length==={n + 2}", 10000)
        await pg.click("#nPos")
    await step("video: record, index, play, back to photos", video())

    async def backup():
        # saves a coordinate search over several roads too; the file comes back unchanged, and a doctored file brings in
        # neither HTML nor an item that can't be shown (security audit 2026-12-22, S1–S3)
        r = await pg.evaluate("""(()=>{
          const at=(road,v)=>{const h=srchPoint(roadFind(road),v,0).hits[0];return h.lat.toFixed(6)+' '+h.lon.toFixed(6)};
          srchSrc='coord';srchMode='sec';$('sC2').value=at('54',100123);$('sC3').value=at('53',200345);srchRun();srchSaveCur();
          srchSrc='road';srchMode='pt';srchModeUI();
          const t=bkHTML({}),D=bkParse(t),m=measList[0],P='<img src=x>';
          const file=(L)=>t.replace(/(id="utszelveny-mentes">)[^]*?(<\\/script>)/,(_,a,z)=>a+JSON.stringify({app:'ÚtSzelvény',format:1,measurements:L}).replace(/</g,'\\u003c')+z);
          const X=bkParse(file([{...m,accMax:P},{...m,note:{length:P}},{...m,pts:[null]},{...m,start:{}}])).measurements;
          const G=[...new DOMParser().parseFromString(t,'text/html').querySelectorAll('.it')].map(e=>!!e.querySelector('a[href*="google.com/maps"]'));
          const want=[...srchList.map(it=>it.kind==='pt'),...measList.map(()=>false)];
          return {gm:want.includes(true)&&want.length>srchList.length&&JSON.stringify(G)===JSON.stringify(want),multi:!!srchList[0].multi,same:JSON.stringify([D.searches,D.measurements])===JSON.stringify([srchList,measList]),kept:X.length,html:JSON.stringify(X).includes('<img')}})()""")
        await expect(r["multi"] and r["same"], f"the backup file should hold every saved item unchanged: {r}")
        await expect(r["gm"], "in the backup file only point searches should have a Google Térkép button")
        await expect(r["kept"] == 2 and not r["html"], f"a doctored backup file got through: {r}")
        await pg.click("#nPos")
    await step("backup file: route search saved, read back unchanged, doctored file refused", backup())

    async def saved_filter():
        # the three buttons of a saved list's header (user, 2026-12-24): Szűrés, compact view, selection
        await pg.evaluate("""(()=>{for(const [q,n,m] of [['26;0;31;417','Kidőlt fa','Tűzoltóság értesítve'],['84;0;41;158','Vízelvezetés','Árok a 26-os kútnál']]){
          const r=linkItem(q,false,n,m);r.it.id=r.it.t=Date.now()+srchList.length;srchList.unshift(r.it)}srchSave();srchOpen=null;showView('srch')})()""")
        n = await pg.evaluate("srchList.length")
        names = "[...document.querySelectorAll('#srchList .mitem')].map(e=>e.querySelector('.t,.mname,.crn').textContent.trim()).join('|')"
        await pg.click("#srchViewBtn")
        await expect(await pg.evaluate("S.svCmp===true&&document.querySelectorAll('#srchList .cr').length") == n, "compact view: every closed item should be a row")
        await pg.click("#srchFindBtn")
        await pg.keyboard.type("26")
        r = await pg.evaluate(names)
        await expect(r.startswith("Kidőlt fa|") and "Vízelvezetés" in r, f"„26” should find road 26 first, then the note: {r}")
        await expect(await pg.evaluate("getComputedStyle(document.querySelector('.sctl')).display==='none'&&!!document.querySelector('#srchList .shield.hit')&&!!document.querySelector('#srchList .fnote mark')"),
                     "Szűrés: the form should fold away, the sign and the note's word be marked")
        await pg.fill("#srchQi", "KIDOLT 31+4")
        await expect(await pg.evaluate(names) == "Kidőlt fa", "Szűrés should ignore accents and capitals and need every word")
        await pg.click("#srchList .crt")
        await pg.wait_for_selector("#srchList .mitem.open:not(.cr) .mbtns")
        await pg.fill("#srchQi", "<b>nincs")
        await expect(await pg.is_visible("#srchNone") and not await pg.locator("#srchList .mitem").count(), "Nincs találat did not show")
        await pg.click("#srchNone button")
        await expect(await pg.evaluate("SS.q===null&&$('srchQ').hidden&&document.querySelectorAll('#srchList .mitem').length") == n, "Szűrés törlése should bring every item back")
        await pg.click("#srchViewBtn")
        await expect(not await pg.locator("#srchList .cr").count(), "the button should switch back to the cards")
        await pg.evaluate("showView('pos')")
    await step("saved items: Szűrés (road first, note, accents, none), compact view, opened card", saved_filter())

    async def gnss_off_kept():
        await pg.click("#gearBtn")
        await pg.click('#stabs button[data-t="gen"]')
        off = await pg.evaluate("TX('settings.gnss_state_off')")
        await pg.click("#gpsToggle")
        await expect(await pg.inner_text("#gpsState") == off, "GNSS did not switch off")
        await pg.reload()
        await wait_js(pg, "typeof NSEG!=='undefined'&&NSEG>0", 20000)
        await pg.wait_for_timeout(1500)
        await expect(await pg.inner_text("#gpsState") == off, "GNSS was switched on again after the restart")
    await step("GNSS off is kept after a restart", gnss_off_kept())
    await ctx.close()


async def firefox_note(b, url):
    ua = "Mozilla/5.0 (Android 14; Mobile; rv:133.0) Gecko/133.0 Firefox/133.0"
    ctx, pg = await new_page(b, url, user_agent=ua)

    async def flow():
        await boot(pg, url)
        await pg.wait_for_selector("#protoAlert.on [data-note='ff-ok']")
        await pg.click("#protoAlert [data-note='ff-ok']")
        await expect(not await pg.locator("#protoAlert.on").count(), "the Firefox note did not close")
        await pg.reload()
        await wait_js(pg, "typeof NSEG!=='undefined'&&NSEG>0", 20000)
        await pg.wait_for_timeout(800)
        await expect(not await pg.locator("#protoAlert.on").count(), "the Firefox note came back after Megértettem")
    await step("Firefox note: Megértettem closes it for good", flow())
    await ctx.close()


async def narrow_menu(b, url):
    ctx, pg = await new_page(b, url)
    inside = """(()=>{const n=document.getElementById('navBar'),r=n.getBoundingClientRect();
      return [...n.querySelectorAll('button')].every(b=>{const q=b.getBoundingClientRect();return q.left>=r.left&&q.right<=r.right&&q.width>=36})})()"""

    async def flow():
        await boot(pg, url)
        for w, cls in [(412, ""), (360, "snug"), (320, "snug tight")]:
            await pg.set_viewport_size({"width": w, "height": 800})
            await wait_js(pg, f"document.getElementById('navBar').className.trim()==='{cls}'")
            for v in ["srch", "meas", "pos"]:
                await pg.evaluate(f"showView('{v}')")
                await pg.wait_for_timeout(500)
                await expect(await pg.evaluate(inside), f"{w} px wide screen, page {v}: a menu button is outside the menu")
        await pg.evaluate("document.documentElement.style.fontSize='200%';dispatchEvent(new Event('resize'))")
        await pg.set_viewport_size({"width": 412, "height": 800})
        await wait_js(pg, "document.getElementById('navBar').className.trim()==='snug'")
        await expect(await pg.evaluate(inside), "412 px wide screen with double text size: a menu button is outside the menu")
    await step("bottom menu fits narrow screens and big text", flow())
    await ctx.close()


async def old_browser_map(b, url):
    ctx, pg = await new_page(b, url)
    await ctx.add_init_script("delete CanvasRenderingContext2D.prototype.roundRect")

    async def flow():
        await boot(pg, url)
        await pg.wait_for_timeout(3000)   # bridge crossings are worked out ~2.5 s after the start
        await pg.click("#nMap")
        await pg.evaluate("""(()=>{const o=bridgePositions().find(o=>!o.K.side&&(brLimitK(o.b,'w')||brLimitK(o.b,'h')));
          S.mapBus=true;setFollow(false);mX=o.m.x;mY=o.m.y;mS=zToS(17);drawMap()})()""")
        await expect("Z17" in await pg.inner_text("#scalebar"), "the map did not finish drawing")
    await step("map at a restricted bridge without ctx.roundRect (older phones)", flow())
    await ctx.close()


async def tap_after_flick(b, url):
    """Real touch events: flick the map, tap a button 200 ms later. The browser used to swallow that tap (noFling)."""
    ctx, pg = await new_page(b, url, has_touch=True, is_mobile=True)
    cdp = await ctx.new_cdp_session(pg)

    async def touch(kind, *pt):
        await cdp.send("Input.dispatchTouchEvent", {"type": kind, "touchPoints": [{"x": pt[0], "y": pt[1]}] if pt else []})

    async def flow():
        await boot(pg, url)
        await pg.click("#nMap")
        await pg.wait_for_timeout(400)
        box = await pg.locator("#zOut").bounding_box()
        zoom = await pg.evaluate("mS")
        await touch("touchStart", 90, 400)
        for x in [130, 180, 230, 280, 330]:
            await touch("touchMove", x, 400)
            await pg.wait_for_timeout(12)
        await touch("touchEnd")
        await pg.wait_for_timeout(200)
        await touch("touchStart", box["x"] + box["width"] / 2, box["y"] + box["height"] / 2)
        await pg.wait_for_timeout(40)
        await touch("touchEnd")
        await pg.wait_for_timeout(400)
        await expect(await pg.evaluate("mS") != zoom, "the tap on the zoom button right after a flick was lost")
    await step("touch: a tap right after a flick on the map arrives", flow())
    await ctx.close()


async def texts_editor(b, url):
    # the texts overview page reads index.html next to it: a slip in either file leaves it at "Loading index.html…"
    ctx, pg = await new_page(b, url)

    async def flow():
        await pg.goto(url.replace("index.html", "szovegek.html"))
        await wait_js(pg, "document.querySelectorAll('.it').length>500", 20000)
        await expect(" texts" in await pg.inner_text("#sub"), "the texts editor did not finish loading")
    await step("texts editor (szovegek.html) loads and lists the texts", flow())
    await ctx.close()


async def mouse_map(b, url):
    """Computer browser with a mouse: the tag beside the pointer and the right-click menu on the map; a touch
    phone gets neither."""
    ctx, pg = await new_page(b, url, has_touch=False, is_mobile=False, viewport={"width": 1280, "height": 800})

    async def flow():
        await boot(pg, url)
        # a computer browser opens on Térkép with the whole country (zoom 8 at most), not following the position
        await wait_js(pg, "mapOn&&!follow&&mS<=zToS(8)+1e-9&&mS>=zToS(6.5)")
        # road 7 at 46+275 in the middle of the map
        await pg.evaluate("(()=>{const h=srchPoint(roadFind('7'),460275,0).hits[0],m=toM(h.lat,h.lon);setFollow(false);mX=m.x;mY=m.y;mS=zToS(15);drawMap()})()")
        x, y = await pg.evaluate("(()=>{const r=cv.getBoundingClientRect();return [r.left+r.width/2,r.top+r.height/2]})()")
        await pg.mouse.move(x - 20, y)
        await pg.mouse.move(x, y)
        await wait_js(pg, "!!document.querySelector('.mtag.on')&&/46\\+2/.test(document.querySelector('.mtag').textContent)")
        await pg.mouse.click(x, y, button="right")
        await pg.wait_for_selector(".ctxmenu.on")
        await expect(await pg.evaluate("!!tapSel&&!document.querySelector('.mtag.on')"), "the right click should select the place (user, 2026-12-11), and the tag should hide")
        await expect(await pg.evaluate("[...document.querySelectorAll('.ctxmenu button')].map(b=>b.dataset.a).join()==='info,save,meas,sv,route,share,w,e'"),
                     "the menu on a road: wrong items or order")
        await pg.click('.ctxmenu button[data-a="info"]')
        await pg.wait_for_selector("#infoPage.on")
        await pg.keyboard.press("Escape")
        await wait_js(pg, "!document.getElementById('infoPage').classList.contains('on')")
        # the desktop layout moves the map up while Szelvény adatai is open: back to road 7 in the middle
        await pg.evaluate("(()=>{const h=srchPoint(roadFind('7'),460275,0).hits[0],m=toM(h.lat,h.lon);mX=m.x;mY=m.y;drawMap()})()")
        await pg.mouse.click(x, y, button="right")
        await pg.wait_for_selector(".ctxmenu.on")
        await pg.keyboard.press("Escape")
        await wait_js(pg, "!document.querySelector('.ctxmenu.on')")
        await pg.mouse.click(x, y, button="right")
        await pg.click('.ctxmenu button[data-a="meas"]')
        await wait_js(pg, "mmOn&&mmPts.length===1&&!mmPts[0].res.off")
        await pg.mouse.click(x + 120, y + 40, button="right")
        await expect("Pont hozzáadása" in await pg.inner_text(".ctxmenu"), "while measuring the menu should add a point")
        await pg.click('.ctxmenu button[data-a="meas"]')
        await wait_js(pg, "mmPts.length===2")
    await step("mouse: starts on Térkép with the country, tag beside the pointer, right-click menu, Mérés innen", flow())
    await ctx.close()

    # the desktop layout (computer browser, window at least 900 px wide; user, 2026-12-11): the map is the page, Keresés
    # and Mérés in the left bubble, the Mentett filter, folding, Térképrétegek, Szelvény adatai at the bottom; a narrow
    # window goes back to the phone layout
    ctx, pg = await new_page(b, url, has_touch=False, is_mobile=False, viewport={"width": 1366, "height": 768})

    async def desk():
        await boot(pg, url)
        await wait_js(pg, "DESK&&document.documentElement.classList.contains('desk')")
        await expect(await pg.evaluate("$('dBody').contains($('srchView'))&&$('dBody').contains($('measView'))&&$('dPanel').contains(document.querySelector('header.top'))"),
                     "Keresés, Mérés and the header should be in the left bubble")
        await expect(await pg.evaluate("getComputedStyle($('navBar')).display==='none'&&getComputedStyle($('rotBtn')).display==='none'&&getComputedStyle($('follow')).display==='none'"),
                     "bottom menu, compass and follow button should be hidden")
        await expect(await pg.evaluate("!headingUp()"), "the desktop map is always north up")
        await pg.click('#dFilt button[data-v="meas"]')
        await expect(await pg.evaluate("getComputedStyle(document.querySelector('#srchView>.card:has(#srchList)')).display==='none'"), "Mérések filter: saved searches still shown")
        await pg.click('#dFilt button[data-v="all"]')
        # Térképrétegek: a row switches the real setting
        await pg.click("#layBtn")
        await pg.wait_for_selector("#layPop.on")
        b0 = await pg.evaluate("$('swMapBus').classList.contains('on')")
        await expect(await pg.evaluate("(()=>{const r=document.querySelector('#layPop [data-sw=\"swKm0\"]');return r.querySelector('.lt').textContent==='Nullás szelvények'&&!!r.querySelector('.lic svg')})()"),
                     "Térképrétegek: the 0 km row should be „Nullás szelvények” with its icon")
        await pg.click('#layPop [data-sw="swMapBus"]')
        await expect(await pg.evaluate(f"$('swMapBus').classList.contains('on')==={'false' if b0 else 'true'}"), "the Buszmegállók row did not switch the setting")
        await pg.keyboard.press("Escape")
        await wait_js(pg, "!$('layPop').classList.contains('on')")
        # a click on road 7, Adatok: the sheet in columns
        await pg.evaluate("(()=>{const h=srchPoint(roadFind('7'),460275,0).hits[0],m=toM(h.lat,h.lon);mX=m.x;mY=m.y;mS=zToS(15);drawMap()})()")
        x, y = await pg.evaluate("(()=>{const r=cv.getBoundingClientRect();return [r.left+VW.cx,r.top+VW.cy]})()")
        await pg.mouse.click(x, y)
        await wait_js(pg, "!!tapSel")
        await pg.click('#mapInfo button[data-t="info"]')
        await pg.wait_for_selector("#infoPage.on .ipcols")
        await pg.keyboard.press("Escape")
        await wait_js(pg, "!document.getElementById('infoPage').classList.contains('on')")
        # a right click also selects the place (marker + bottom bubble), like a left click
        await pg.evaluate("tapPt=null;tapSel=null;mapIdle();(()=>{const h=srchPoint(roadFind('7'),460275,0).hits[0],m=toM(h.lat,h.lon);mX=m.x;mY=m.y;drawMap()})()")
        await pg.mouse.click(x, y, button="right")
        await pg.wait_for_selector(".ctxmenu.on")
        await expect(await pg.evaluate("!!tapSel&&!!document.querySelector('#mapInfo .tapi')"), "a right click should select the place too")
        await pg.keyboard.press("Escape")
        await expect(await pg.evaluate("document.querySelector('.sctl>.mtitle').textContent==='Keresés és mérés'"), "the title should be Keresés és mérés")
        # Beállítások: no Pozíció / Fotó / HUD tabs, of the GNSS group only Kerékpárutak kihagyása; Nullás szelvények megjelenítése off = km0Hide on
        await pg.click("#gearBtn")
        await pg.wait_for_selector("#sheet.on")
        await expect(await pg.evaluate("['pos','foto','hud'].every(t=>getComputedStyle(document.querySelector(`#stabs button[data-t=${t}]`)).display==='none')&&getComputedStyle($('gpsToggle').closest('.opt')).display==='none'&&getComputedStyle($('swWake').closest('.opt')).display==='none'&&getComputedStyle($('swBike').closest('.opt')).display!=='none'"),
                     "Pozíció / Fotó / HUD tabs or GNSS settings still shown, or Kerékpárutak kihagyása hidden")
        await expect(await pg.evaluate("S.km0Hide!==false&&!$('swKm0').classList.contains('on')"), "Nullás szelvények megjelenítése should be off by default")
        await expect(await pg.evaluate("document.querySelector('[data-tx=\"settings.grp_tap\"]').textContent==='Kattintás'&&/egérmutató/.test(document.querySelector('[data-tx=\"settings.map_snap_note\"]').textContent)"),
                     "desktop settings should say Kattintás / egérmutató, not Koppintás / ujjad")
        await expect(await pg.evaluate("parseFloat(document.querySelector('#scalebar i').style.width)<=120"), "the scale bar should be at most 120 px on a wide window")
        await pg.keyboard.press("Escape")
        await wait_js(pg, "!$('sheet').classList.contains('on')")
        # 90 % by default; Keresés + Mérés a térképen fold up under the Keresés title, remembered
        await expect(await pg.evaluate("UIZ===0.9"), "the desktop layout should start at 90 %")
        await pg.click(".sctl>.mtitle")
        await wait_js(pg, "document.documentElement.classList.contains('dsc')&&localStorage.getItem('ksz_dsc')==='1'&&getComputedStyle($('measCtl')).display==='none'")
        await pg.click("#dCol")
        await wait_js(pg, "!document.documentElement.classList.contains('dsc')&&getComputedStyle($('sRoad').closest('.sfl')).display!=='none'")
        # a mouse wheel click zooms as before, the many small steps of a trackpad count by their size, a sideways swipe not
        z = await pg.evaluate("[[1,-100],[1,100],[25,-4],[20,0]].map(([n,d])=>{mS=zToS(12);const a=mS;for(let i=0;i<n;i++)cv.dispatchEvent(new WheelEvent('wheel',{deltaY:d,deltaX:9,clientX:900,clientY:400,cancelable:true}));return +Math.log2(mS/a).toFixed(2)})")
        await expect(z == [0.32, -0.32, 0.54, 0], f"wheel zoom: {z}")
        # one Szűrés field for both saved lists; a click on a saved item takes the map there
        await pg.evaluate("window.__l=[srchList,measList];srchList=[];measList=[];for(const [q,s,n] of [['54;0;33;614',false,'Egyik'],['62;0;18;213;20;486',true,'Másik']]){const r=linkItem(q,s,n,'');r.it.id=1700000000300+srchList.length;r.it.show=true;srchList.push(r.it)}"
                          "{const at=(v)=>{const p=srchPoint(roadFind('81'),v,0).hits[0];return mmLinkPt(p.E,p.N,'81',0)},P=[at(610733),at(620091)],Q=[];buildRoadGraph();mmPairsAt(P,Q,1);const r=mmRecord(P,Q,'Harmadik');r.show=true;measList=[r]}renderSrch();renderMeas()")
        shown = "[...document.querySelectorAll('#srchList .mitem,#measList .mitem')].filter(e=>e.offsetParent).map(e=>e.querySelector('.mname').textContent).join()"
        await expect(await pg.evaluate("$('srchFindBtn').offsetParent!==null&&$('measFindBtn').offsetParent===null"), "Mind should have one Szűrés button")
        await pg.click("#srchFindBtn")
        await pg.fill("#srchQi", "harmadik")
        await expect(await pg.evaluate(shown + "+$('srchNone').hidden") == "Harmadiktrue", "the filter of Mind should find a saved measurement")
        await pg.evaluate("mapHungary()")
        await pg.click("#measList .mitem", position={"x": 60, "y": 14})
        await wait_js(pg, "miItem&&miItem.meas===measList[0]&&mS>zToS(12)")
        await pg.keyboard.press("Escape")
        await pg.evaluate("svFind(SEL.s,null);measOpen=null;renderMeas();mapHungary()")
        await expect(await pg.evaluate("SS.q===null&&MS.q===null&&" + shown) == "Egyik,Másik,Harmadik", "closing the filter should show both lists")
        await pg.click("#srchList .mitem", position={"x": 60, "y": 14})
        await wait_js(pg, "miItem&&miItem.srch===srchList[0]&&srchOpen===srchList[0].id&&mS>zToS(14)")
        await pg.evaluate("miClose();[srchList,measList]=__l;srchOpen=null;srchSave();measSaveList();renderSrch();renderMeas()")
        # fold and unfold, remembered
        await pg.click("#dFold")
        await wait_js(pg, "document.documentElement.classList.contains('dfold')&&localStorage.getItem('ksz_dfold')==='1'")
        await pg.click("#dUnfold")
        await wait_js(pg, "!document.documentElement.classList.contains('dfold')")
        # a narrow window: the phone layout, everything back in its place
        await pg.set_viewport_size({"width": 800, "height": 768})
        await wait_js(pg, "!DESK&&$('main').contains($('srchView'))&&$('main').contains($('mapView'))&&document.body.firstElementChild!==null")
        await pg.set_viewport_size({"width": 1366, "height": 768})
        await wait_js(pg, "DESK")
    await step("desktop layout: left bubble, filter, Térképrétegek, Szelvény adatai sheet, fold, narrow window", desk())
    await ctx.close()

    # a phone with heading-up saved (Beállítások → Térkép iránya: Menetirány): the page must start (V1.5.2.2 test build
    # stopped on the splash: headingUp asked DESK before it was declared)
    ctx, pg = await new_page(b, url)
    await ctx.add_init_script("localStorage.setItem('ksz_settings', JSON.stringify({rot: 'heading'}))")

    async def heading():
        await boot(pg, url)
        await wait_js(pg, "!document.getElementById('boot')")
    await step("start with heading-up saved", heading())
    await ctx.close()

    ctx, pg = await new_page(b, url, has_touch=True, is_mobile=True)

    async def touch():
        await boot(pg, url)
        await expect(not await pg.evaluate("deskOn()"), "a touch phone counts as a computer browser")
        await expect(await pg.evaluate("document.getElementById('posView').classList.contains('on')&&!mapOn"), "a phone should start on Pozíció")
    await step("mouse: not on a touch phone (starts on Pozíció)", touch())

    async def two_fingers():
        # two fingers on the map: zooming with a little twist must not turn it, a real turn does; the compass puts north up again
        await pg.click("#nMap")
        await pg.wait_for_timeout(300)
        await pg.evaluate("setFollow(false);setRot('north');mS=zToS(12);drawMap()")
        cdp = await ctx.new_cdp_session(pg)
        box = await pg.locator("#map").bounding_box()
        cx, cy = box["x"] + box["width"] / 2 - 32, box["y"] + box["height"] * .42

        async def fingers(d0, d1, a0, a1):
            def at(t):
                d, a = (d0 + (d1 - d0) * t) / 2, math.radians(a0 + (a1 - a0) * t)
                return [{"x": cx - d * math.cos(a), "y": cy - d * math.sin(a), "id": 0}, {"x": cx + d * math.cos(a), "y": cy + d * math.sin(a), "id": 1}]
            await cdp.send("Input.dispatchTouchEvent", {"type": "touchStart", "touchPoints": at(0)})
            for i in range(1, 17):
                await cdp.send("Input.dispatchTouchEvent", {"type": "touchMove", "touchPoints": at(i / 16)})
            await cdp.send("Input.dispatchTouchEvent", {"type": "touchEnd", "touchPoints": []})
            await pg.wait_for_timeout(500)
            return await pg.evaluate("[rot,mapZoom()]")
        r, z = await fingers(100, 260, 20, 36)
        await expect(r == 0 and z > 13, f"zooming with a 16° twist: the map should zoom and not turn (rot {r}, zoom {z})")
        r, z = await fingers(220, 220, 0, 70)
        await expect(-62 < r < -48, f"a 70° turn should turn the map by a little less (rot {r})")
        await expect(await pg.evaluate("parseFloat(tileDiv.style.width)>Math.hypot(cv.clientWidth,cv.clientHeight)"), "the tile layer does not cover the turned map")
        await pg.click("#rotBtn")
        await wait_js(pg, "rot===0&&S.rot==='north'")
    await step("map: two fingers turn it only after a real turn, the compass puts north up", two_fingers())

    async def move_point():
        # a selected map measurement: a long press picks up its start, dragging moves it, "Visszavonás" brings it back;
        # a quick drag from the same place only moves the map
        await pg.evaluate("""()=>{const P=(n,v)=>{const h=srchPoint(roadFind(n),v,0).hits[0];return `${Math.round(h.E)},${Math.round(h.N)},${n},0`};
          const r=linkMeas([P('54',310287),P('54',330614),P('54',350941)].join(';'),'Pontmozgatás','').rec;r.id=1700000000123;r.show=true;measList.unshift(r);measSaveList();showMeasOnMap(r);mS*=.5;drawMap()}""")
        cdp = await ctx.new_cdp_session(pg)

        async def drag(hold):
            x, y = await pg.evaluate("(()=>{const p=mapMeas.start,m=eovToM(p.E,p.N),r=cv.getBoundingClientRect();return [m2sx(m.x,m.y)+r.left,m2sy(m.x,m.y)+r.top]})()")
            await cdp.send("Input.dispatchTouchEvent", {"type": "touchStart", "touchPoints": [{"x": x, "y": y}]})
            await pg.wait_for_timeout(hold)
            for i in range(1, 13):
                await cdp.send("Input.dispatchTouchEvent", {"type": "touchMove", "touchPoints": [{"x": x + 2 * i, "y": y - 3 * i}]})
                await pg.wait_for_timeout(15)
            await cdp.send("Input.dispatchTouchEvent", {"type": "touchEnd", "touchPoints": []})
            await pg.wait_for_timeout(200)
            return await pg.evaluate("(()=>{const r=mapMeas;return [r.start.ch,r.pts[0].ch,r.end.ch,r.dist,r.name,!!MV,JSON.parse(localStorage.getItem('ksz_meas'))[0].start.ch,measList.includes(r)]})()")
        old = await pg.evaluate("JSON.stringify(mapMeas)")
        await drag(60)
        await expect(await pg.evaluate("JSON.stringify(mapMeas)") == old, "a quick drag must not move a measuring point")
        r = await drag(600)
        km = int(r[0].split("+")[0]) * 1000 + int(r[0].split("+")[1])
        await expect(km < 31100 and r[1:3] == ["33+613", "35+941"] and abs(r[3] - (35945 - km)) < 40 and r[4:] == ["Pontmozgatás", False, r[0], True], f"moving the start of a map measurement: {r}")
        await pg.click("#mapInfo [data-b=undo]")
        await expect(await pg.evaluate("JSON.stringify(mapMeas)") == old, "Visszavonás should bring back the measurement as it was")
        await pg.evaluate("measList.shift();measSaveList();miClose();renderMeas()")
    await step("map measurement: a point moved with a long press, undone", move_point())

    async def move_others():
        # the same for the points while measuring (Vissza takes the move back), a road point search (the pin, its name and
        # the address follow; undo) and a section search (its end stays on its road)
        cdp = await ctx.new_cdp_session(pg)

        async def drag(road, v, dx, dy):
            x, y = await pg.evaluate("([n,v])=>{const h=srchPoint(roadFind(n),v,0).hits[0],m=eovToM(h.E,h.N),r=cv.getBoundingClientRect();return [m2sx(m.x,m.y)+r.left,m2sy(m.x,m.y)+r.top]}", [road, v])
            await cdp.send("Input.dispatchTouchEvent", {"type": "touchStart", "touchPoints": [{"x": x, "y": y}]})
            await pg.wait_for_timeout(600)
            for i in range(1, 13):
                await cdp.send("Input.dispatchTouchEvent", {"type": "touchMove", "touchPoints": [{"x": x + dx * i / 12, "y": y + dy * i / 12}]})
                await pg.wait_for_timeout(15)
            await cdp.send("Input.dispatchTouchEvent", {"type": "touchEnd", "touchPoints": []})
            await pg.wait_for_timeout(200)

        at = "([v,z])=>{const h=srchPoint(roadFind('54'),v,0).hits[0],m=eovToM(h.E,h.N);setFollow(false);mS=zToS(z);mX=m.x;mY=m.y-90/mS;drawMap()}"
        await pg.evaluate("setMM(true)")
        await pg.evaluate(at, [330614, 13])
        for v in (320687, 330614):
            await pg.evaluate("v=>{const h=srchPoint(roadFind('54'),v,0).hits[0];mmAdd(eovToM(h.E,h.N))}", v)
            await pg.wait_for_timeout(120)
        old = await pg.evaluate("JSON.stringify([mmPts,mmPairs.map(q=>q.air)])")
        await drag("54", 330614, -60, 60)
        r = await pg.evaluate("[mmPts.length,mmPts[0].snap.v,mmPts[1].snap.v,Math.round(mmPairs[0].air),Math.round(mmPair(...mmPts).air)]")
        await expect(r[0] == 2 and r[1] in (320686, 320687) and r[2] > 330700 and r[3] == r[4], f"moving a point while measuring: {r}")
        await pg.click("#mmUndo")
        await expect(await pg.evaluate("JSON.stringify([mmPts,mmPairs.map(q=>q.air)])") == old, "Vissza should take back the move, not the point")
        await pg.evaluate("setMM(false);mmPts=[];mmPairs=[];0")

        show = "([q,s,n])=>{const r=linkItem(q,s,n,'');r.it.id=1700000000200+srchList.length;r.it.show=true;srchList.unshift(r.it);srchSave();renderSrch();srchShowOnMap(r.it)}"
        await pg.evaluate(show, ["54;0;33;614", False, ""])
        await pg.evaluate(at, [330614, 14])
        old = await pg.evaluate("JSON.stringify(miItem.srch)")
        await drag("54", 330614, -60, 150)
        r = await pg.evaluate("(()=>{const i=miItem.srch;return [i.road,i.a,i.name===srchAutoName(i),srchList[0]===i,JSON.parse(localStorage.getItem('ksz_srch'))[0].a===i.a,location.search.replace(/%3B/g,';')===`?pont=54;0;${Math.floor(i.a/10000)};${i.a%10000}`]})()")
        await expect(r[0] == "54" and r[1] > 330700 and all(r[2:]), f"moving a point search: {r}")
        await pg.evaluate("render()")   # what a GNSS fix does: the bubble must stay open
        await expect(await pg.evaluate("!miIdle&&!!miItem&&miItem.srch===srchList[0]"), "the bubble closed after a saved search was moved")
        await pg.click("#mapInfo [data-b=undo]")
        await expect(await pg.evaluate("JSON.stringify(miItem.srch)") == old, "Visszavonás should bring back the point search")

        await pg.evaluate(show, ["54;0;32;687;33;614", True, "Saját név"])
        await pg.evaluate(at, [330614, 13])
        await drag("54", 330614, 100, 60)   # beside the road: it stays on 54
        r = await pg.evaluate("(()=>{const i=miItem.srch,e=srchEval(i);return [i.road,i.a,i.b,i.name,!e.err&&e.len>0]})()")
        await expect(r[0] == "54" and r[1] == 320687 and r[2] != 330614 and r[3:] == ["Saját név", True], f"moving the end of a section search: {r}")
        await pg.evaluate("srchList.splice(0,2);srchFocus=null;srchSave();miClose();renderSrch()")
    await step("map: points while measuring, a point search and a section end moved with a long press", move_others())
    await ctx.close()


async def road_filter(b, url):
    # Úthálózat szűrése: Beállítások → Térkép → the picker; tick Solti mérnökség in the tree, Mutasd a térképen: the map
    # shows the chip and the chosen roads; unticking one mérnökség of a chosen igazgatóság keeps the others; ✕ = off
    ctx, pg = await new_page(b, url)

    async def phone():
        await boot(pg, url)
        await pg.click("#gearBtn")
        await pg.click("#stabs button[data-t=map]")
        await expect(await pg.evaluate("$('fltState').textContent.startsWith('Nincs szűrés')"), "no filter at the start")
        await pg.click("#fltOpen")
        await pg.wait_for_selector("#fltPage.on")
        mk = await pg.evaluate("'k:'+KEZ.find(n=>/Magyar Közút/.test(n))")
        await pg.click(f'[data-ex="{mk}"]')
        await pg.click('[data-ex="i:3"]')
        await pg.click('[data-id="m:Solti mérnökség"]')
        await expect(await pg.evaluate(f"document.querySelector('[data-id=\"{mk}\"]').getAttribute('aria-checked')==='mixed'"), "Magyar Közút should be half ticked")
        await pg.fill("#fltQ", "kiskun")
        await wait_js(pg, "!!document.querySelector('#fltList .ft-card.flat [data-id=\"m:Kiskunhalasi mérnökség\"]')")
        await pg.click("#fltQx")
        await pg.click("#fltDone")
        await wait_js(pg, "mapOn&&!$('sheet').classList.contains('on')&&!$('fltPage').classList.contains('on')")
        await wait_js(pg, "getComputedStyle($('fltChip')).display==='flex'&&$('fltChipT').textContent==='Solti mérnökség'&&/ km/.test($('fltChipS').textContent)")
        await expect(await pg.evaluate("mapFM!==null&&fltStats().len>3e5&&fltStats().len<5e5"), "Solti mérnökség should be about 400 km")
        await expect(await pg.evaluate("(()=>{const c=$('fltChip').getBoundingClientRect(),b=document.querySelector('.mapbtns').getBoundingClientRect();return c.bottom<=b.top||c.right<=b.left})()"),
                     "the filter chip should not cover the map buttons")
        await expect(await pg.evaluate("(()=>{const c=$('fltChip').getBoundingClientRect(),m=$('mapView').getBoundingClientRect();return Math.abs((c.left-m.left)-(m.right-c.right))<=1})()"),
                     "the filter chip should be centred")
        await expect(await pg.evaluate("(()=>{const a=$('attrib').getBoundingClientRect(),s=$('scalebar').getBoundingClientRect();return Math.abs(a.top-s.top)<=.5&&Math.abs(a.height-s.height)<=1})()"),
                     "the scale and the attribution should have the same top and height")
        await pg.evaluate("fltApply(['i:3']);fltToggle('m:Solti mérnökség')")
        await expect(await pg.evaluate("S.flt.length===4&&!S.flt.includes('i:3')&&!S.flt.includes('m:Solti mérnökség')"), "unticking a mérnökség of a ticked igazgatóság should keep its other mérnökségek")
        await pg.click("#fltOff")
        await wait_js(pg, "getComputedStyle($('fltChip')).display==='none'&&S.flt.length===0&&mapFM===null")
    await step("road network filter: picker from Beállítások, tree, search, chip, off", phone())
    await ctx.close()

    ctx, pg = await new_page(b, url, viewport={"width": 1366, "height": 768}, has_touch=False, is_mobile=False)

    async def desk():
        await boot(pg, url)
        await wait_js(pg, "DESK&&mapOn")
        await pg.click("#gearBtn")
        await pg.click("#stabs button[data-t=map]")
        await pg.click("#fltOpen")
        await pg.fill("#fltQ", "mkif")
        await pg.click('#fltList .ft-cb[data-id^="k:MKIF"]')
        await pg.click("#fltDone")
        await wait_js(pg, "getComputedStyle($('fltChip')).display==='flex'&&$('fltChip').getBoundingClientRect().top<40&&$('fltChip').getBoundingClientRect().left>$('dPanel').getBoundingClientRect().right")
        # restarted: the filter is remembered
        await pg.reload()
        await wait_js(pg, "typeof NSEG!=='undefined'&&NSEG>0&&getComputedStyle($('fltChip')).display==='flex'&&/^MKIF/.test($('fltChipT').textContent)")
        await pg.keyboard.press("Escape")
        # A-WAY chosen: the bridge carrying road 4608 (pale) over the M5 near Lajosmizse is still drawn, its road on the deck pale
        await pg.evaluate("fltApply(['k:'+KEZ.find(n=>/WAY/.test(n))]);bridgeCrossings()")
        ok = await pg.evaluate("""(()=>{for(const [o,X] of BRX)if(ROADS[segRoad[o.s]].num==='4608'&&X.some(u=>u.num==='M5')){
            mS=zToS(16.6);mX=o.m.x;mY=o.m.y;LC=null;drawMap();return brStrips.some(b=>ROADS[b.road].num==='4608')}return false})()""")
        await expect(ok, "the 4608 bridge over the M5 should stay on the map with A-WAY chosen")
    await step("road network filter on a computer: from Beállítások, chip at the top, remembered, bridges over chosen roads", desk())
    await ctx.close()


async def town_sign(b, url):
    # Pozíció speed card on 2407 7+008 (Szurdokpüspöki, átkelési szakasz) on a narrow phone at 110 %: the town sign stays
    # inside the card, also when the plate itself can't shrink (what a big Android font size did, OnePlus 5), and the card
    # title clears the GNSS speed bubble
    ctx, pg = await new_page(b, url, viewport={"width": 360, "height": 731})

    async def run():
        await boot(pg, url)
        await pg.add_style_tag(content=".spdrow>.tsign{flex-shrink:0!important}")
        await pg.evaluate("""(()=>{S.uiZ=1.1;applyUi();const h=srchPoint(roadFind('2407'),70008,0).hits[0],q=pointAt(h.s,h.along),ll=EOV.inv(q.E,q.N);
          onFix({coords:{latitude:ll.lat,longitude:ll.lon,accuracy:4,speed:1.7,heading:null},timestamp:Date.now()})})()""")
        await wait_js(pg, "!!document.querySelector('#spdBody .tsign')")
        await expect(await pg.evaluate("(()=>{const t=document.querySelector('#spdBody .tsign').getBoundingClientRect(),c=$('spdBody').getBoundingClientRect();return t.right<=c.right+1})()"),
                     "the town sign should fit in the speed card")
        await expect(await pg.evaluate("parseFloat(document.querySelector('#spdCard .sec-t').style.paddingRight)>=$('spdKmh').offsetWidth"),
                     "the speed card title should keep clear of the GNSS speed bubble")
    await step("town sign fits the speed card (narrow phone, 110 %)", run())

    async def road_line():
        # the position arrives while Térkép is open, then Pozíció: the road line in two rows, not under the share button
        await pg.click("#nMap")
        await pg.evaluate("""(()=>{const h=srchPoint(roadFind('5301'),450970,0).hits[0],q=pointAt(h.s,h.along),ll=EOV.inv(q.E,q.N);
          for(let i=0;i<4;i++)onFix({coords:{latitude:ll.lat,longitude:ll.lon,accuracy:4,speed:0,heading:null},timestamp:Date.now()})})()""")
        await pg.click("#nPos")
        got = await pg.evaluate("""(()=>{const e=document.querySelector('#hero .rline'),b=document.querySelector('#hero .hshr').getBoundingClientRect(),c=$('hero').getBoundingClientRect(),
          P=[...e.querySelectorAll('b')].map(x=>x.getBoundingClientRect()),r=Math.max(...P.map(p=>p.right));
          return [e.textContent.startsWith('5301. jelű összekötő út'),e.classList.contains('two'),r<b.left,Math.abs((P[0].left+P[0].right)-(c.left+c.right))<4]})()""")
        await expect(got == [True, True, True, True], f"the road line of the main card (text, two rows, clear of the share button, centred): {got}")
    await step("road line of the main card clear of the share button (narrow phone, 110 %)", road_line())
    await ctx.close()


async def card_order(b, url):
    """Beállítások → Pozíció → Kártyák a Pozíció oldalon: a real touch drag on the ⋮⋮ handle moves a card (without
    scrolling the settings), the order is kept after a restart, ↑ / ↓ on the handle and "Alapértelmezett sorrend" work."""
    ctx, pg = await new_page(b, url)
    cdp = await ctx.new_cdp_session(pg)
    order = "[...$('posView').children].map(e=>e.id).join()"

    async def touch(kind, *pt):
        await cdp.send("Input.dispatchTouchEvent", {"type": kind, "touchPoints": [{"x": pt[0], "y": pt[1]}] if pt else []})

    async def run():
        await boot(pg, url)
        await expect(await pg.evaluate(order) == "protoAlert,hero,spdCard,brCard,trCard,gpsCard,infoCard", "default card order")
        await pg.click("#gearBtn")
        await pg.click('#stabs button[data-t="pos"]')
        await pg.wait_for_timeout(300)
        await pg.evaluate("$('posOrd').scrollIntoView({block:'center'})")
        await expect(await pg.evaluate("getComputedStyle($('posOrdReset')).display==='none'"), "no reset button for the default order")
        g = await pg.locator('#posOrd [data-k="secKez"] .grip').bounding_box()
        br = await pg.locator('#posOrd [data-k="secBr"]').bounding_box()
        top = await pg.evaluate("document.querySelector('.spanes').scrollTop")
        x, y = g["x"] + g["width"] / 2, g["y"] + g["height"] / 2
        await touch("touchStart", x, y)
        steps = 12
        for i in range(1, steps + 1):
            await touch("touchMove", x, y + (br["y"] + 6 - y) * i / steps)
            await pg.wait_for_timeout(16)
        await expect(await pg.evaluate("!!document.querySelector('#posOrd .ordgap')&&$('posOrd').querySelector('.lift').dataset.k==='secKez'"),
                     "while dragging: the row is lifted and the gap shows")
        await touch("touchEnd")
        await pg.wait_for_timeout(300)
        await expect(await pg.evaluate("document.querySelector('.spanes').scrollTop") == top, "the drag must not scroll the settings")
        await expect(await pg.evaluate("S.posOrder.join()") == "secSpd,secKez,secBr,secTr,secGps", "Kezelő dragged above Hidak")
        await expect(await pg.evaluate("[...$('posOrd').children].map(e=>e.dataset.k).join()") == "secSpd,secKez,secBr,secTr,secGps",
                     "the settings rows follow the order")
        await expect(await pg.evaluate("!document.querySelector('#posOrd .ordgap,#posOrd .lift')"), "no gap or lifted row left")
        await expect(await pg.evaluate("getComputedStyle($('posOrdReset')).display!=='none'"), "the reset button shows for a changed order")
        await pg.reload()
        await wait_js(pg, "typeof NSEG!=='undefined'&&NSEG>0", 20000)
        await expect(await pg.evaluate(order) == "protoAlert,hero,spdCard,infoCard,brCard,trCard,gpsCard", "the order is kept after a restart")
        await pg.click("#gearBtn")
        await pg.click('#stabs button[data-t="pos"]')
        await pg.focus('#posOrd [data-k="secGps"] .grip')
        await pg.keyboard.press("ArrowUp")
        await pg.wait_for_timeout(250)
        await expect(await pg.evaluate("S.posOrder.join()") == "secSpd,secKez,secBr,secGps,secTr", "↑ on the GNSS handle moves it up by one")
        await expect(await pg.evaluate("document.activeElement===document.querySelector('#posOrd [data-k=\"secGps\"] .grip')"),
                     "the handle keeps the focus")
        await pg.click("#posOrdReset")
        await pg.wait_for_timeout(250)
        await expect(await pg.evaluate("S.posOrder===null&&" + order + "==='protoAlert,hero,spdCard,brCard,trCard,gpsCard,infoCard'"),
                     "Alapértelmezett sorrend puts the cards back")
    await step("Pozíció card order (drag, restart, keys, reset)", run())
    await ctx.close()


async def exit_numbers(b, url):
    """Csomópontszámok: off by default; switched on, the signs at Szárliget (M1, exit 48) sit on the road line from Z14 and
    there is one per interchange further out; Szelvény adatai lists the interchange within 1.5 km (without a credit line)
    and nothing far from motorways; the OpenStreetMap credit is in Névjegy. Turned off since V1.5.3.7 (JN_ON false):
    then only checks that nothing of it shows (switch, slider, Térképrétegek row, Névjegy line, map, Szelvény adatai)."""
    ctx, pg = await new_page(b, url)

    async def off():
        await boot(pg, url)
        await expect(await pg.evaluate("""jnLoad()===null&&!$('swMapJn')&&!$('jnZBox')&&!document.querySelector('[data-tx="about.attr_jn"]')
          &&!LAYERS.some(l=>l[0]==='jn')&&!JND.a.length"""), "turned-off exit numbers: switch, slider, layers row, Névjegy line or data still there")
        await pg.evaluate("(()=>{S.mapJn=true;follow=false;const m=toM(47.5317,18.5024);mX=m.x;mY=m.y;mS=zToS(14.2);drawMap()})()")
        await expect(await pg.evaluate("jnShown.length") == 0, "no exit number signs on the map while turned off")
        h = await pg.evaluate("""(()=>{const h=srchPoint(roadFind('M1'),470290,1).hits[0],p=pointAt(h.s,h.along),ll=EOV.inv(p.E,p.N);
          return sectionInfoHTML({s:h.s,ch:chainage(h.s,h.along),E:p.E,N:p.N,lat:ll.lat,lon:ll.lon})})()""")
        await expect("<h4>Csomópont</h4>" not in h, "no Csomópont section in Szelvény adatai while turned off")

    async def run():
        await boot(pg, url)
        await expect(await pg.evaluate("jnLoad().length>250&&S.mapJn===false&&!$('swMapJn').classList.contains('on')&&$('jnZBox').style.display==='none'"),
                     "the exit numbers should be loaded and the layer off by default")
        await pg.click("#nMap")
        await pg.click("#gearBtn")
        await pg.click('#stabs button[data-t="map"]')
        await pg.click("#swMapJn")
        await expect(await pg.evaluate("S.mapJn===true&&$('jnZBox').style.display===''&&jnZoom()===14"), "the switch should turn the layer on (from Z14)")
        await pg.click("#closeSheet")
        shown = """((lat,lon,z)=>{follow=false;const m=toM(lat,lon);mX=m.x;mY=m.y;mS=zToS(z);drawMap();
          return jnShown.length})"""
        await expect(await pg.evaluate(f"({shown})(47.5317,18.5024,14.2)") >= 2, "both exit 48 signs should show at Z14")
        await expect(await pg.evaluate(f"({shown})(47.5317,18.5024,12.5)") == 0, "no exit numbers below the slider's zoom")
        await pg.evaluate("S.jnZ=11")
        await expect(await pg.evaluate(f"({shown})(47.5317,18.5024,12.5)") == 1, "one sign per interchange when zoomed out")
        await expect(await pg.evaluate("""(()=>{const g=JN.find(g=>ROADS[g.r].num==='M1'&&g.ref==='48');
          return g&&g.x.length===2&&[g,...g.x].every(p=>candidates(p.E,p.N,3).some(c=>ROADS[segRoad[c.s]].num==='M1'))})()"""),
                     "the exit 48 points should be on the M1 line")
        info = """((r,v,pk)=>{const h=srchPoint(roadFind(r),v,pk).hits[0],p=pointAt(h.s,h.along),ll=EOV.inv(p.E,p.N);
          return sectionInfoHTML({s:h.s,ch:chainage(h.s,h.along),E:p.E,N:p.N,lat:ll.lat,lon:ll.lon})})"""
        h = await pg.evaluate(f"({info})('M1',470290,1)")
        await expect("<h4>Csomópont</h4>" in h and ">48</b>" in h and "Szárliget" in h and "OpenStreetMap" not in h,
                     "Szelvény adatai should list exit 48 Szárliget (no credit line there)")
        await expect("<h4>Csomópont</h4>" not in await pg.evaluate(f"({info})('71',100000,0)"), "no Csomópont section far from motorways")
        await expect(await pg.evaluate("/Csomópontszámok.*OpenStreetMap/.test(document.querySelector('[data-tx=\"about.attr_jn\"]').textContent)"),
                     "Névjegy should credit OpenStreetMap for the exit numbers")
    if "const JN_ON=false;" in open(os.path.join(ROOT, "web", "index.html"), encoding="utf-8").read():
        await step("motorway exit numbers turned off: nothing of them shows", off())
    else:
        await step("motorway exit numbers (layer, Szelvény adatai, Névjegy)", run())
    await ctx.close()


async def main():
    url = serve()
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME, args=ARGS)
        await main_flow(b, url)
        await firefox_note(b, url)
        await narrow_menu(b, url)
        await old_browser_map(b, url)
        await tap_after_flick(b, url)
        await texts_editor(b, url)
        await mouse_map(b, url)
        await road_filter(b, url)
        await town_sign(b, url)
        await card_order(b, url)
        await exit_numbers(b, url)
        await b.close()
    for e in ERRORS:
        print("ERROR ", e)
    if FAILS or ERRORS:
        print(f"::error::smoke test: {len(FAILS)} failed step(s), {len(ERRORS)} JavaScript error(s)")
        sys.exit(1)
    print("smoke test passed")


asyncio.run(main())
