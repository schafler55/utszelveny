<p align="center"><img src="web/icon-512.png" alt="ÚtSzelvény ikon" width="140"></p>

<h1 align="center">ÚtSzelvény</h1>

<p align="center"><b>Kilométerkő minden méteren – a zsebedben.</b></p>

Az <b>ÚtSzelvény</b> megmutatja, melyik országos közúton és melyik kilométerszelvényben állsz, internet nélkül is.
A telefon GNSS pozícióját a közúthálózat adataihoz illeszti. Egy pillantással látod az útszámot
és a szelvényt, valamint mindazt, ami az adott szakaszra vonatkozik.

Terepi munkára is alkalmas. Útszám és szelvény alapján megkeres egy pontot vagy egy útszakaszt a térképen. Mérhetsz vele szelvénytől szelvényig, akár több úton át, vagy pontokat lerakva a térképen.
Fotóidra ráírja a helyet és az időt, a méréseidet pedig elnevezheted és akár CSV-be mentheted.

Böngészőben és Android-alkalmazásként is fut. Az úthálózati adatok a készüléken vannak, így a szelvényezés internet
nélkül is működik. Csak a térkép alapréteghez kell internetkapcsolat.

**Verzió:** V1.6.6.8 · [Változásnapló](CHANGELOG.md) · © 2026 Szászi Dániel · Licenc: GPL-3.0

## Funkciók

### Pozíció
Útszám az útjelző tábla formájában, kilométerszelvény (km+m), szelvényirány, az út neve és kategóriája.
Alatta az érvényes sebességkorlát (belterület / külterület), átkelési szakaszon a település nevével, a következő 3 km hídjai és út feletti akadályai,
a tehergépjármű- és súlykorlátozások, a GNSS adatok, valamint a kezelő, a megyei igazgatóság és a mérnökség. Párhuzamos utaknál a közeli út egy koppintással választható.
A főcsempe alatti kártyák a Beállítások → Pozíció fülön egyenként kikapcsolhatók, és a fogantyújukkal (⋮⋮) húzva tetszőleges sorrendbe rendezhetők.
A GNSS kártyán a WGS84 és az EOV koordináta egyszerre látszik; az Android alkalmazás a használt és látható műholdak számát is mutatja, koppintásra rendszerenként (GPS, Galileo, GLONASS, BeiDou…).
Budapest belterületén jelzi, hogy a fővárosi és kerületi utak nem részei az országos közúthálózatnak.

![Pozíció oldal](screenshots/pozicio.png)

### Térkép
Országos közúthálózat útszám-táblákkal (autópálya, autóút kék, főút zöld), alaprétegként OpenStreetMap (világos vagy sötét)
vagy műholdkép. Északkal felfelé vagy menetirány szerint forgatva, két ujjal bármilyen irányba elforgatható. Koppintásra megmutatja a pont útját és szelvényét; onnan a pont elmenthető keresésként, az Utcakép gomb megnyitja a Google Utcaképet (Google Térkép alkalmazásban vagy új böngészőlapon) a menetirány felé nézve, az Adatok pedig a szakasz minden adatát mutatja (kezelő vállalat, megyei igazgatóság, mérnökség, sávok, burkolat, forgalom, sebességkorlát, terület, híd, tehergépjármű-korlátozás). A kilométerszelvények pontként és az út mellé mutató vonalkával látszanak (osztott pályán kifelé), a hidak nagyobb nagyításnál (mindkettő kikapcsolható, a nagyítási szint állítható); az átkelési szakaszokat (ahol az út lakott területen halad át) halvány piros sáv jelöli (kikapcsolható); az egyirányú szakaszokon bekapcsolható kis nyilak mutatják a forgalom irányát (az osztott pályás utak nyilai alapból rejtve); ahol egy országos út egy másik felett halad át, a magasságkorlát az alatta haladó úton jelenik meg. Számítógépes böngészőben az alkalmazás a Térkép oldallal, az egész országot mutatva indul; egérrel a mutató melletti kis címke mutatja az alatta lévő utat és szelvényt, jobb gombbal pedig menü nyílik a pontra (Szelvény adatai, mentés, mérés, útvonal, megosztás, Utcakép, koordináták másolása).

![Térkép oldal](screenshots/terkep.png)

**Számítógépen** (egérrel, legalább 900 képpont széles böngészőablakban) az egész ablak térkép: a keresés, a mérés a térképen és a mentett elemek a bal oldali, összecsukható buborékban vannak, a Szelvény adatai a térkép alján széles lapon nyílik, a Mérés a térképen a térképgombok közül is indítható, a Térképrétegek gombbal pedig az átkelési szakaszok, hidak, buszmegállók, egyirányú szakaszok, kilométerszelvények, nullás szelvények és kerékpárutak kapcsolhatók. Egy mentett elemre kattintva a térkép odaugrik, a szűrés pedig a mentett keresésekben és mérésekben együtt keres. Az egérmutató mellett kis címke mutatja az utat és a szelvényt, jobb kattintásra menü nyílik.

![Számítógépen: műholdkép, bal oldalt a Keresés és mérés buborék a mentett elemekkel, jobb kattintásra megnyíló menü az M7-en](screenshots/szamitogep.png)

**Úthálózat szűrése** (Beállítások → Térkép): csak a kiválasztott kezelő vállalat, megyei igazgatóság vagy mérnökség útjai látszanak teljes színnel, útszám-táblákkal és kilométerszelvényekkel – például csak az MKIF, az A-WAY vagy a Solti mérnökség útjai –, a többi út halványan marad, de továbbra is rá lehet koppintani. Több egység is kiválasztható, név szerint is kereshető; amíg szűrés van, a térkép tetején címke mutatja, onnan rá lehet közelíteni vagy ki lehet kapcsolni.

![Úthálózat szűrése: csak az MKIF útjai teljes színnel, sötét alaptérképen](screenshots/szures.png)

### Keresés
Útszám és kilométerszelvény (km+m) megadásával megkeresi a pontot a térképen, kezdő és záró szelvénnyel pedig
a teljes útszakaszt (úton mért és szelvény szerinti hosszal, megyével, kezelővel). Csak útszámot megadva az egész utat mutatja. Nem létező szelvénynél a legközelebbit mutatja.
Koordináta módban WGS84 vagy EOV koordinátát (beírva vagy beillesztve, a saját GNSS-pozíció egy gombbal) a legközelebbi országos út szelvényéhez köt – pontként vagy két ponttal szakaszként; ezek a keresések limezöld színűek.
A keresések elmenthetők és elnevezhetők, egyenként kapcsolóval jeleníthetők meg a térképen. A térképen kiválasztott útszámos keresés hosszan nyomva (számítógépen egérrel) áthelyezhető: a pont bármelyik útra húzható, a szakasz kezdete és vége a saját útján csúsztatható. A mentett keresések és mérések útszám, szelvény, név és megjegyzés szerint szűrhetők, és tömör nézetben kb. kétszer annyi látszik belőlük egyszerre. A Keresés és a Távolságmérés kártya a címére koppintva összecsukható. Az alkalmazás minden koordinátája hosszú nyomással vágólapra másolható.

**Megosztható link:** a keresés eredményénél a „Megosztás” gomb, a Szelvény adatai oldalon a cím sorában, a mentett pont és szakasz kereséseknél a térkép-kapcsoló mellett, a Pozíció főcsempe jobb alsó sarkában, a térképen pedig az alsó buborék jobb felső sarkában (útra koppintva vagy keresést kiválasztva) lévő kerek megosztás gomb egy ilyen linket ad: pont `https://utszelveny.hu/app/?pont=M5;1;18;109` (útszám; pálya: 0 osztatlan, 1 jobb, 2 bal; km; m), szakasz `https://utszelveny.hu/app/?szakasz=M7;1;20;0;24;500` (útszám; pálya; kezdet km; m; vég km; m). A szakasz megosztott szövegében a hossza is benne van. Megnyitva az ÚtSzelvény a térképen mutatja a helyet vagy a szakaszt, ahonnan keresésként elmenthető. A mentett pont kereséseknél és a térkép buborékában a megosztás gomb mellett egy kerek „i” gomb a pont Szelvény adatai oldalát nyitja meg. Az útra koppintás buborékában, a pont keresés buborékában és a Szelvény adatai oldalon egy kerek útvonal gomb a Google Térképet nyitja meg az odavezető autós útvonallal (a megnyitó helyéről). Böngészőben a címsor is követi a térképen kiválasztott helyet (koppintás egy útra, egy pont vagy szakasz keresés kiválasztása), így a cím is kimásolható. Telefonon (Android alkalmazás, Chrome, Samsung Internet, iPhone Safari) a megosztás menü nyílik meg, számítógépen és ahol nincs megosztás menü, a szöveg a vágólapra kerül. Ha a telefonon telepítve van az Android alkalmazás, a megosztott link azt nyitja meg (Android App Links; az ÚtSzelvény a `utszelveny.hu/app/`, az ÚtSzelvény DEV a `utszelveny.hu/dev/` linkeket), egyébként a böngészőben a webalkalmazás indul. Mentett keresés megosztásakor a link a saját nevét (`&nev=`) és a megjegyzését (`&megj=`) is viszi, így a megnyitója ezekkel együtt mentheti el. Több mentett keresés egy linkben is megosztható: a „Mentett keresések” fejlécében lévő kijelölés gombbal kiválasztva (legfeljebb 20; ugyanott több keresés egyszerre törölhető is); a link megnyitásakor egy ablakból menthetők el. A mentett térképi mérések is megoszthatók (a kártya „Megoszt” gombjával, vagy a „Mentett mérések” kijelölésével többet egyszerre): a link a pontokat viszi (`?mm=`), a megnyitó készülék ezekből újra kiszámolja a mérést; a GNSS mérés térképi mérésként osztódik meg (kezdet, vég, rögzített pontok és útváltások; a link a GNSS szerinti hosszt, időpontot, időtartamot és pontosságot is viszi).

![Keresés](screenshots/kereses.png)

### Mérés
- **GNSS mérés:** indítás és leállítás között méri a megtett utat és a szelvény szerinti hosszt; több úton át szakaszokra bont, közbenső pontokat rögzít.
- **Mérés a térképen:** lerakott pontok között légvonal, úton mért (legrövidebb útvonal az országos hálózaton) és szelvény szerinti távolság. A pontok mérés közben és a mentett térképi mérésnél is áthelyezhetők: hosszan nyomva (számítógépen egérrel) húzhatók. A Beállításokban bekapcsolható, hogy az útvonal az egyirányú szakaszokon és az osztott pályákon csak a forgalom irányában haladjon.
- **Biztonsági mentés:** a beállítások, a mentett keresések és mérések egyetlen .html fájlba menthetők (Beállítások → Általános). A fájl böngészőben is olvasható (kártyák kis térképpel, a beállítások értékeivel), és ebből visszaállítható, akár másik telefonon is. Az Android alkalmazásnál ugyanezek az adatok a telefon Google biztonsági mentésébe is bekerülnek, ha az be van kapcsolva.
- **Mentett mérések:** elnevezhetők, megjegyzés írható hozzájuk, térképen megjeleníthetők, CSV-be exportálhatók a Beállításokból (a kezelő vállalattal, megyei igazgatósággal és mérnökséggel együtt).

![Mérés oldal](screenshots/meres.png)

### Fotó
Fénykép a helyszínről útszámmal, szelvénnyel, dátummal és idővel a kép tetején (koordináta és tájolás égtájjal és fokban is kérhető),
a pozíció a kép adatai közé (EXIF) is bekerül. Az Android alkalmazás alapból a DCIM / ÚtSzelvény mappába ment (a kamera mappája mellett);
a beállításokban a Képek / ÚtSzelvény vagy bármely választott mappa is megadható.
A kamera képe két ujjal nagyítható. Az exponáló gomb melletti gombbal megjegyzés írható a fotókra: a bélyegző alá kerül (és a fájl adataiba), minden következő fotóra, amíg ki nem törlöd – az alkalmazás bezárása után is megmarad.
Az Android alkalmazásban a hangerőgombokkal (vagy Bluetooth-os távkioldóval) is lehet exponálni.

A Fotó / Videó kapcsolóval videó is felvehető ugyanezzel a bélyegzővel, amely felvétel közben végig frissül (1080p, hang nélkül, percenként kb. 75 MB).
Az Android alkalmazás a felvételt folyamatosan menti a fotók mappájába, böngészőben a videó a leállításkor töltődik le. A felvétel csak addig fut, amíg a Fotó oldal látszik.

![Fotó és videó – valódi fotók a mostani bélyegzővel](screenshots/foto.jpg)

<sub>Valódi, az alkalmazással készült fotók (Pixel 7 Pro, 2026. 11. 19.), a bélyegzővel együtt, ahogy az alkalmazás elmentette; kettő a Fotó oldal képernyőképébe illesztve, ahogy exponálás előtt látszik.</sub>

### HUD mód
A műszerfalra fektetett telefon képe a szélvédőn tükröződik: fekete háttér, nagy, fényes útszám és szelvény,
igény szerint haladási irány, sebesség és sebességkorlát. Tükrözés, fekvő / álló tájolás és szín állítható;
az Android alkalmazás teljes képernyőre vált és maximális fényerőre állítja a kijelzőt. A beállítások HUD lapján indítható, ott vannak a további beállításai is.

![HUD mód](screenshots/hud.png)

### Beállítások
Fülekre bontva (Általános, Pozíció, Térkép, Keresés, Mérés, Fotó, HUD, Névjegy); mindig az aktuális oldal fülén nyílik meg.

![Beállítások](screenshots/beallitasok.png)

## Használat

- **Kezdőlap:** https://utszelveny.hu/ – rövid bemutató, az „ÚtSzelvény indítása” gombbal.
- **Webalkalmazás (telepítés nélkül):** https://utszelveny.hu/app/ – a legutóbbi stabil kiadás.
  Böngészőben megnyitva az első betöltés után internet nélkül is működik, könyvjelzőként menthető az asztalra.
  Ajánlott böngésző: Chrome (Androidon) vagy Safari (iPhone-on). A Firefox Androidon nem támogatott, mert csak ritkán frissíti a helyadatot.
  A `main` ág legfrissebb, még nem kiadott állapota (fejlesztői oldal, saját mentett adatokkal): https://utszelveny.hu/dev/
- **Android APK (telepítve):** https://github.com/schafler55/utszelveny/releases/latest – a legutóbbi stabil kiadás (pl. `UtSzelveny-V1.0.apk`).
  Letöltés után engedélyezni kell az ismeretlen forrásból történő telepítést.
  Az APK aláírása ellenőrizhető: a tanúsítvány ujjlenyomata a [SECURITY.md](SECURITY.md) fájlban áll.
  A `main` ág legfrissebb, még nem kiadott állapota: [apk-latest](https://github.com/schafler55/utszelveny/releases/tag/apk-latest) –
  külön „ÚtSzelvény DEV” alkalmazásként települ a rendes mellé, saját mentett adatokkal és saját ikonnal (piros keret, „DEV” felirat).
- **Frissítés a béta változatokról (V0.x) a V1.0-ra:** a V1.0-tól az APK új aláírókulccsal készül, ezért a béta APK-t előbb el kell távolítani.
  Ezzel a mentett mérések és keresések is törlődnek, ezért előtte érdemes CSV-be menteni őket.
- **Frissítések:** indításkor az alkalmazás megnézi, megjelent-e új stabil verzió (kézzel is: Névjegy → Frissítések → Ellenőrzés).
  A webalkalmazás a „Frissítés” gombra azonnal, a „Később” után a következő indításkor tölti be az új verziót.
  Az Android alkalmazás a „Frissítés” gombra megnyitja az új APK letöltését; a letöltött fájlt megnyitva az Android a meglévő alkalmazásra telepíti.
  A mentett mérések, keresések és beállítások frissítéskor megmaradnak.
  A fejlesztői változat (https://utszelveny.hu/dev/ és az „ÚtSzelvény DEV” APK) ugyanígy a `main` ág új verzióira figyel; a tesztváltozatokban nincs frissítéskeresés.

A térkép alapréteg (OpenStreetMap vagy Esri műholdkép) internetkapcsolatot igényel; minden más adat az alkalmazásba van építve.
A térkép északkal felfelé vagy menetirány szerint elforgatva is használható.

## Felépítés

| Fájl / mappa | Tartalom |
|---|---|
| `site/` | A kezdőlap (`index.html`, a háttér `hatter.svg`, képek a `kepek/` mappában); a `main` ágé a https://utszelveny.hu/ címre kerül. A `.well-known/assetlinks.json` engedi, hogy a két Android alkalmazás (stabil és DEV) megnyissa a utszelveny.hu linkeket (a tanúsítványok ujjlenyomatát a Checks munkafolyamat összeveti az `android.yml`-ben rögzítettekkel) |
| `web/` | A webalkalmazás; a legutóbbi stabil kiadásé a https://utszelveny.hu/app/, a `main` ágé a https://utszelveny.hu/dev/ címre kerül |
| `web/index.html` | A teljes alkalmazás (kód + beépített úthálózati adatok), egyetlen fájl; a fejlécben lévő Content Security Policy sorolja fel, mely szerverekhez fordulhat (új térképréteg vagy szolgáltatás esetén bővíteni kell) |
| `web/sw.js`, `web/manifest.webmanifest`, `web/icon-*.png` | Telepíthető webalkalmazás (PWA) offline gyorsítótárral |
| `android/` | Android keret (WebView), amely a `web/index.html`-t futtatja, külső könyvtár nélkül; a telefon Google biztonsági mentésébe csak a mentett keresések, mérések és beállítások kerülnek (`allowBackup="true"`, `res/xml/data_extraction_rules.xml`, `backup_rules.xml`) |
| `.github/workflows/android.yml` | Megépíti az APK-t aláírás nélkül, majd külön lépésben aláírja: a stabil kiadást (`V*` címke) a kiadási kulccsal a védett `release` környezetből, a `main` ágat (`apk-latest`) és a teszt ágakat a fejlesztői kulccsal „ÚtSzelvény DEV” néven; a kész APK-t a GitHub saját `gh` eszköze teszi ki a kiadás oldalára |
| `.github/scripts/sign-apk.sh` | Az APK aláírása (zipalign + apksigner); a kulcsfájl csak az aláírás idejére jön létre |
| `.github/dependabot.yml` | A GitHub Actions lépések commit SHA-ra rögzítettek; a Dependabot havonta javasolja a frissítésüket, és az Android buildét (Android Gradle plugin) is |
| `.github/workflows/pages.yml` | Kiteszi a weboldalt a GitHub Pagesre: a kezdőlapot (`site/`), a legutóbbi stabil kiadás `web/` mappáját az `app/` alá, a `main` ágat a `dev/` alá, és minden másik ágból egy teszt oldalt (`test/<ág>/`); a törölt ág teszt oldala eltűnik. Új stabil kiadás közzétételekor magától frissül |
| `CHANGELOG.md` | Változásnapló: mi változott az egyes verziókban |
| `SECURITY.md` | Biztonsági hiba zárt bejelentése (GitHub „Report a vulnerability” vagy e-mail) és a kiadott APK aláíró tanúsítványának ujjlenyomata, magyarul és angolul |
| `web/szovegek.html` | Az alkalmazás összes szövege képernyőnként (kereshető, szerkeszthető), a `main` ág szerint: https://utszelveny.hu/dev/szovegek.html |
| `tools/szovegek.py` | Ellenőrzi a `web/index.html` szövegblokkját (érvényes JSON, minden kulcs megvan); a build is futtatja |
| `tools/verzio.py` | A verziószám: ellenőrzi, hogy minden helyen ugyanaz (oldal, Névjegy, `sw.js`, `build.gradle`, README), és egy paranccsal mindenhol átírja (`python3 tools/verzio.py 1.3.0.1`); a build és a stabil kiadás címkéje is ezzel ellenőrződik |
| `tools/smoke_test.py`, `.github/workflows/checks.yml` | Minden feltöltéskor: szövegek, verziószámok és böngészős füstteszt (az alkalmazás végigkattintása fej nélküli Chrome-ban, ál-GNSS-szel és ál-kamerával; JavaScript-hibánál piros) |
| `tools/adat/` | Az úthálózati adatok előállítása: a NAP-ból letöltött 13 WFS GeoJSON fájlból egy lépésben újraépíti a `web/index.html` beépített adatait, ellenőrzésekkel és összehasonlító jelentéssel (leírás: [tools/adat/README.md](tools/adat/README.md)) |
| `tools/kezdolap_hatter.py` | Megrajzolja a kezdőlap úthálózat-hátterét (`site/hatter.svg`) |
| `tools/kezdolap_og.py` | Elkészíti a link-előnézet képét (`site/kepek/og.jpg`): logó, név, szlogen, három képernyő |
| `screenshots/` | A README képei |
| `logo/` | Az alkalmazás logója vektorosan (SVG): `utszelveny-logo.svg` kerek, átlátszó háttérrel (= `web/icon-512.png`), `utszelveny-logo-square.svg` négyzetes, sötét háttérrel (= `web/icon-maskable-512.png`) |

A webalkalmazás és az APK is ugyanabból a `web/index.html`-ből épül, ezért új verzióhoz elég azt cserélni.

## Szövegek

Az alkalmazás minden felirata, magyarázata és gombszövege egy helyen van: a `web/index.html` elején, a `<script type="application/json" id="texts">` blokkban, képernyők szerint csoportosítva (pl. `position`, `search`, `settings`). A kód csak a kulcsokra hivatkozik (`TX("search.title")`, `data-tx="search.title"`).

Áttekintés és szerkesztés: **[szovegek.html](https://utszelveny.hu/dev/szovegek.html)** – kereshető lista; a módosítások a böngészőben maradnak, a „Copy changes” rövid listát másol, a „Download index.html” a módosított teljes fájlt adja, ami GitHubon feltölthető. A `{kapcsos}` helyőrzőket (útszám, távolság…) és a HTML-jelöléseket (`<b>`, `<br>`) meg kell hagyni.

## Adatforrás és felelősség

- Útadatok: Magyar Közút Nonprofit Zrt. – Nemzeti Adathozzáférési Pont (NAP), statikus adatcsomagok
  (az adatállapot dátuma az alkalmazás Névjegy oldalán látszik): Országos közúthálózat, Közút neve/kategóriája/kezelője, Szelvényjelek,
  Sebességkorlátozás, Lakott területi szakaszok, Hídhasználati feltételek, Tehergépjárművekre vonatkozó
  korlátozások, Összes gépjármű forgalmi sávok száma, Burkolat típusa és szélessége, Éves keresztmetszeti
  forgalmi adatok (2025), Közúti azonosítópontok, Egyirányú útpályák, Autóbusz megállóhelyek.<br>**Az adatokra a NAP felhasználási
  feltételei vonatkoznak, nem a GPL-3.0 licenc.**
- Térkép alapréteg: © OpenStreetMap közreműködők (ODbL).<br>
  Műholdkép: © Esri, Maxar, Earthstar Geographics, GIS User Community (Esri World Imagery).
- Az adatok tájékoztató jellegűek, nem hitelesek. A helyszíni jelzések és a KRESZ az irányadók.
  Vezetés közben ne kezeld az alkalmazást.

Az alkalmazás Claude Opus 5.5 segítségével készült.

## Adatvédelem

<b>Az alkalmazás nem gyűjt és nem továbbít személyes adatokat:</b> nincs fiók, reklám vagy analitika. A helyadataid, méréseid, kereséseid és beállításaid a készülékeden tárolódnak, a fotók és a videók pedig közvetlenül oda mentődnek. Az Android alkalmazásnál a mérések, a keresések, a beállítások és az utolsó ismert hely a telefon Google biztonsági mentésébe is bekerülnek, ha az be van kapcsolva.
Az alaptérkép az OpenStreetMap és az Esri szervereiről töltődik le, így ezek a szolgáltatók – mint bármely weboldal esetében – látják az IP-címedet és a betöltött térképrészletet. Az Utcakép és az Útvonal gomb a Google Térképet, a Névjegy Támogatás gombja a Revolut fizetési oldalát nyitja meg.
A frissítések keresése a GitHub szerveréről kérdezi le a legújabb verzió számát, így a GitHub látja az IP-címedet.
A teljes tájékoztató: [Adatvédelmi tájékoztató](https://utszelveny.hu/adatvedelem.html).

## Támogatás

Az ÚtSzelvény ingyenes: nincs benne reklám, előfizetés vagy fizetős funkció. A fejlesztést a szabadidőmben végzem.
Ha hasznosnak találod, egy kávé árával támogathatod a munkámat és a további fejlesztést: **[IDE KATTINTVA](https://revolut.me/schafler55)**.
A támogatás önkéntes, és nem jár érte extra funkció.<br><b>A visszajelzés és az ötletek is sokat segítenek!</b>

2026. december 15-től az alkalmazás időnként, indítás után egy rövid ablakban is megkéri a rendszeres felhasználókat a támogatásra („Most nem” / „Támogatás”): a „Most nem” után legalább egy hónap és 10 megnyitás múlva kérdez újra, a „Támogatás” után egy évig nem.

## Ismert korlátok és hibák

Az alábbiak többsége az adatforrásból vagy a telefonból adódik, nem az alkalmazás hibája.
Ha olyan hibát találsz, ami itt nem szerepel, jelezd [issue-ként](https://github.com/schafler55/utszelveny/issues) vagy e-mailben: [visszajelzes@utszelveny.hu](mailto:visszajelzes@utszelveny.hu).

### Ismert korlátok

**Útadatok (NAP)**
- **Hidak:** a NAP egy hidat egyetlen szelvénypontként tárol, hossz nélkül. Ezért a térképi hídjel nem a híd valódi hosszát mutatja, a „rajta / alatta” jelzés pedig ehhez a ponthoz igazodik. Azt is ritkán adja meg, mi halad a híd alatt.
- **Hiányok, hibák:** a NAP adataiban is lehetnek hiányok (pl. az M0–M7 törökbálinti csomópontjából hiányzik egy híd). Az alkalmazás azt mutatja, ami a NAP-ban szerepel.
- **Csak az országos közutak:** a helyi (önkormányzati), a fővárosi és kerületi, valamint a magán-, erdei és mezőgazdasági utak nincsenek benne, ezeken „Úthálózaton kívül” jelenik meg. Budapesten csak az országos utak (pl. az M0) szelvényezése látszik.
- **Statikus adatok:** útlezárás, útépítés, ideiglenes vagy változtatható jelzésképű táblák nincsenek benne. Az adatok a kiadáskori NAP-állapotot mutatják, új adat az alkalmazás frissítésével érkezik.
- **Sebességkorlát:** a NAP-ban rögzített korlátozás, ennek hiányában a KRESZ személygépkocsira vonatkozó alapértéke (50 / 90 / 110 / 130 km/h). A tehergépkocsikra, autóbuszokra és utánfutós járművekre vonatkozó alacsonyabb általános korlátokat az alkalmazás nem számolja.
- **Mérnökség, megyei igazgatóság:** a NAP útszakaszonként adja meg őket. A koncessziós társaságoknál nincs megyei igazgatóság. A nevek a NAP írásmódját követik (pl. „Apm.” = autópálya-mérnökség).
- **Egyirányú utak:** osztatlan úton, ha a NAP nem jelöl egyirányú szakaszt, az alkalmazás kétirányúnak veszi (a térkép nyilai és az irányt figyelő mérés is).
- **Autóbusz-megállók:** a NAP-ban a megállóhelyek több mint felének nincs neve („Név nélküli megállóhely”).
- **Forgalmi adatok:** a legutóbbi számlálás éves átlagai (2025), nem élő forgalom.

**Településnevek (OpenStreetMap)**
- **Csak közigazgatási települések:** az átkelési szakaszon a település (önkormányzat) neve jelenik meg, a saját helységnévtáblával rendelkező településrészeké nem. Például a 67-es úton Antalszállás helyett Boldogasszonyfa látszik.
- **A névváltás helye:** a településhatárok pontatlanok, és a NAP szakaszhatárai is eltérhetnek a tábláktól, ezért a név akár néhány tíz méterrel a valódi helységnévtábla előtt vagy után vált.

**Pontosság**
- **GNSS:** a szelvény pontossága a telefon helymeghatározásán múlik: általában néhány méter, fák alatt, bevágásban, magas épületek mellett rosszabb, alagútban nincs jel. A kiírt km+m néhány méterrel eltérhet a helyszíni kilométerkövektől.
- **Hiányzó kilométerjelek:** ahol a NAP-ban nincs kilométerjel (pl. egyes kerékpárutakon), az alkalmazás becsüli a szelvényt, ott akár több tíz méteres eltérés is lehet.
- **Közeli utak:** párhuzamos utaknál, csomóponti ágaknál és elágazásokban az alkalmazás rövid ideig a szomszédos utat is választhatja. A közeli út egy koppintással kiválasztható.
- **Mérés csak előtérben:** a GNSS-mérés csak akkor rögzít, ha az alkalmazás előtérben van és a képernyő be van kapcsolva (a „Képernyő ébren tartása” alapból be van kapcsolva). Ha közben másik alkalmazásra váltasz, a kimaradt szakaszt a mérés egyenes vonalként számolja.
- **Álló helyzetben** az alkalmazás nem ismeri a haladási irányt, ezért az irányfüggő adatok (szelvényirány, irányonként eltérő sebességkorlát) csak elindulás után biztosak.
- **EOV koordináták:** az átszámítás kb. 1 méter pontos: tájékozódásra jó, geodéziai felmérésre nem.

**Böngészők és eszközök**
- **Firefox Androidon nem támogatott:** egy-két helyadat után nem frissíti a pozíciót. Chrome ajánlott. (A figyelmeztetés a „Megértettem” gombbal bezárható.)
- **Hozzávetőleges helyadat (Android 12-től):** ha az Android alkalmazás csak a hozzávetőleges helyet kapja meg, nem tudja megállapítani az utat; ilyenkor a Pozíció oldal tetején figyelmeztetés jelenik meg „Pontos hely engedélyezése” gombbal.
- **Alkalmazásokba épített böngészők** (Facebook, Messenger stb.): gyakran nem adják át a helyadatot, ezért érdemes az oldalt Chrome-ban megnyitni.
- **Linkek az Android alkalmazásban:** néhány alkalmazás (pl. Facebook, Messenger) a saját böngészőjében nyitja meg a megosztott linket, ilyenkor a webalkalmazás indul. Az Android a telepítéskor ellenőrzi, hogy az alkalmazás megnyithatja-e a utszelveny.hu linkeket; ha ez egy telefonon nem sikerült, az alkalmazás Android beállításaiban (alapértelmezett megnyitás, támogatott linkek) kézzel is bekapcsolható.
- **iPhone:** kevésbé tesztelt. Böngészőlapon az iPhone törölheti a mentett kereséseket és méréseket, ha kb. egy hétig nem nyitod meg az ÚtSzelvényt; a főképernyőre tett webalkalmazásban megmaradnak ([útmutató](https://utszelveny.hu/iphone)). A Safari alsó sávja eltakarja a térkép alját; a főképernyőre tett webalkalmazásban nincs böngészősáv.
- **Videó:** a képernyő kikapcsolásakor vagy másik alkalmazás megnyitásakor a felvétel leáll. Böngészőben legfeljebb kb. 8 perces lehet, az Android alkalmazásban Android 10 kell hozzá.
- **Csak az Android alkalmazásban:** a műholdak listája, az exponálás a hangerőgombokkal, a maximális fényerő HUD módban és a fotók mappájának választása.
- **Internet:** csak a térkép alapréteghez kell, az utak és minden adat internet nélkül is működik.
- **Android Auto:** nem támogatott, mert az ÚtSzelvény nincs a Google Play Áruházban.

### Ismert hibák
Jelenleg nincs ismert hiba.

## Tervek és ötletek

Új ötletet issue-ként vagy e-mailben ([visszajelzes@utszelveny.hu](mailto:visszajelzes@utszelveny.hu)) lehet beküldeni (lásd [Közreműködés](#közreműködés)). Ami elkészül, a [változásnaplóba](CHANGELOG.md) kerül, és lekerül erről a listáról.

### Tervben
Időpont nélkül:
- **Automatikus adatfrissítés:** a NAP adatainak havi ellenőrzése; ha változtak, az új adat a következő kiadással érkezik.
- **Mérnökségek és tengelysúlymérő állomások a térképen:** a Magyar Közút és a koncessziós cégek mérnökségeinek telephelyei, valamint a tengelysúlymérő (mérő)állomások ikonnal a térképen (külön kapcsolóval, mint a buszmegállók), koppintásra a nevükkel. Ehhez helyadat kell: a legjobb, ha a Magyar Közút ezeket is közzéteszi a NAP-on.

### Jelenleg nem tervezett
- **iPhone alkalmazás:** a webalkalmazás iPhone-on is működik, a főképernyőre téve böngészősáv nélkül, teljes képernyőn fut. Egy App Store-os alkalmazáshoz éves díjas Apple fejlesztői tagság és App Store-jóváhagyás kellene, és külön kellene karbantartani.
- **Önkormányzati és egyéb helyi utak:** nincs hozzájuk nyílt, szelvényezett adatforrás, a NAP csak az országos közutakat tartalmazza.
- **Android Auto:** Google Play kiadás nélkül nem megoldható.
- **Google Play kiadás:** talán egy későbbi főverzióban.
- **Településrészek nevei a helységnévtáblák szerint** (pl. Antalszállás).

## Közreműködés

**Hibajelentést és ötletet issue-ként vagy e-mailben ([visszajelzes@utszelveny.hu](mailto:visszajelzes@utszelveny.hu)) szívesen fogadok,** de a projekt nem fogad el kódhozzájárulást, a pull requesteket a rendszer automatikusan lezárja. Részletek: [CONTRIBUTING.md](CONTRIBUTING.md).
