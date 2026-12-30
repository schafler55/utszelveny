# Változásnapló

Az ÚtSzelvény változásai, a legújabb elöl. A dátumok UTC szerint értendők.
A nagyobb funkciók saját ágon (branch) készülnek teszt oldallal és teszt APK-val, és pull requestként (#) kerülnek a `main` ágba;
a kisebb javítások közvetlenül a `main`-re kerülnek.

**Verziószámok:** a V1.3.0 óta minden módosítás saját, négytagú verziószámot kap (V1.3.0.1, V1.3.0.2 …), így minden
letöltött alkalmazásról megállapítható, pontosan melyik változat. A harmadik szám csak külön döntésre változik
(pl. V1.3.1.0). A stabil kiadás a második számot növeli, és a neve háromtagú (pl. V1.4.0).
A még ki nem adott kis verziók ebben a naplóban külön szakaszokban állnak („kiadatlan”); a stabil kiadáskor egyetlen
szakaszba olvadnak össze, amely a kiadás összes változását felsorolja. A ténylegesen kiadott változatokat
„Stabil kiadás” jelöli. A V1.3.0 előtti bejegyzések utólag ugyanígy lettek összevonva: a közbenső kis verziók
(pl. 0.16.1–0.16.10) változásai a következő nagyobb verzió (pl. 0.17) szakaszában szerepelnek; a szakasz első sora
jelzi, mely változatokat tartalmazza.

## [1.6.6.9] – 2026-12-31 · kiadatlan
Kiadatlan.

- **Számítógépen, egérmutató melletti buborék a térképen:** nagyobb az útszámtábla és a szelvény; a 4–5 számjegyű utak száma majdnem kétszer akkora, mint eddig. A jobb kattintásra nyíló menü útszámtáblája is nagyobb lett. Telefonon ugyanez a buborék látszik egy pont áthelyezésekor.

## [1.6.6.8] – 2026-12-30 · kiadatlan
Kiadatlan.

- **Javítás:** a Távolságmérés kártya kinyitása után azonnal elindított mérésnél a kártya alja (a „Pont rögzítése” és a „Leállítás” gomb) negyed másodpercig nem látszott.

## [1.6.6.7] – 2026-12-30 · kiadatlan
Kiadatlan.

- **Távolságmérés kártya:** a két mérési mód egymás mellett, két csempén látszik: „Menet közben” (azonnal indul, és méri a megtett utat) és „Térképen” (pontokat teszel le, és méri a távolságukat). Keskeny kijelzőn vagy nagy betűméretnél, ha nem férnek el, egymás alá kerülnek.
- **Új mérés ikonok:** a megtett út és a két pont a térképen; ugyanez az ikon jelöli a mentett méréseket is a listában, a térkép buborékában és a biztonsági mentés fájljában.
- **Összecsukható kártyák:** a Keresés és a Távolságmérés kártya a címére koppintva összecsukható, így több mentett elem látszik; az alkalmazás megjegyzi. Alapból mindkettő nyitva van. Futó mérés közben a mérés kártyája nem csukható össze.

## [1.6.6.6] – 2026-12-30 · kiadatlan
Kiadatlan.

- **Számítógépen, nagyítás érintőpadon:** a térkép már nem ugrik több szintet egy rövid görgetéstől; a nagyítás a mozdulat hosszához igazodik, két ujjat összehúzva vagy széthúzva pedig az ujjakat követi. Az egérgörgő egy kattanása ugyanannyit nagyít, mint eddig. Az oldalirányú görgetés nem kicsinyít.
- **Számítógépen, szűrés:** a „Mind” nézetben egyetlen szűrőmező keres a mentett keresésekben és a mentett mérésekben (eddig csak a keresésekben). A „Nincs találat” csak akkor jelenik meg, ha egyikben sincs.
- **Számítógépen, mentett elem mutatása:** a listában egy mentett keresésre vagy mérésre kattintva a térkép rögtön odaugrik, nem kell hozzá a „Térkép” gomb is. Ha az elem a térképen ki van kapcsolva, vagy éppen mérsz a térképen, a kattintás csak a kártyát nyitja ki.

## [1.6.6.5] – 2026-12-29 · kiadatlan
Kiadatlan.

- **NAP adatfrissítés:** a NAP mind a 13 adatcsomagja 2026. december 29-én újra letöltve, az utolsó frissítés (december 11.) óta mindegyik változott. Új út az 50580 (M5–M44 csomópont, gyűjtő-elosztó pálya), megszűnt a 74181 (Orfalu bekötő út); módosult többek között sebességkorlátozás, forgalmi sáv, burkolat, híd, tehergépjármű-korlátozás és autóbusz-megálló is.
- **Mérnökségek:** az új adatban már minden szakasznak egyetlen mérnöksége van (eddig 9 szakaszon két név látszott).

## [1.6.6.4] – 2026-12-29 · kiadatlan
Kiadatlan.

- **Visszaállítás biztonsági mentésből (javítás):** keskeny kijelzőn vagy nagy betűmérettel a „Törlődnek (csere)” gomb már nem lóg ki az ablakból, a hosszú gombfeliratok két sorba törnek.
- **Mérés a térképen (javítás):** keskeny telefonon, nagy betűmérettel a harmadik hossz (Szelvény szerint) széle le volt vágva; a három érték most együtt kisebb lesz, amíg elfér.
- **Tájékoztató az első indításkor:** rövidebb, általánosabb mondat arról, hol tárolódnak az adatok. A részletek a Névjegyben és az adatvédelmi tájékoztatóban vannak.

## [1.6.6.3] – 2026-12-25 · kiadatlan
Kiadatlan.

- **Mentett keresés áthelyezése (javítás):** bekapcsolt GNSS mellett az áthelyezés után az alsó buborék magától bezárult, így a „Visszavonás” gomb is eltűnt. A buborék most nyitva marad.
- **Pont húzása (javítás):** ha a húzott pontot egy helyben tartottad, a következő GNSS pozíciónál a buborék visszaváltott a régi értékekre (keresésnél és mérésnél is). Most végig az új helyet mutatja.

## [1.6.6.2] – 2026-12-25 · kiadatlan
Kiadatlan.

- **Pontok áthelyezése mérés közben:** a „Mérés a térképen” közben lerakott pontok is áthelyezhetők hosszan nyomva és húzva (számítógépen egérrel), nem kell törölni és újra lerakni őket. A „Vissza” gomb az utolsó lépést vonja vissza: az áthelyezést vagy a lerakott pontot.
- **Pont keresés áthelyezése:** a térképen kiválasztott útszámos pont keresés jelölője ugyanígy húzható, bármelyik országos útra; az út, a szelvény és az automatikus név követi, a saját név, a megjegyzés és a dátum megmarad.
- **Szakasz keresés áthelyezése:** a kiválasztott szakasz kezdete (K) és vége (V) a saját útján csúsztatható, a hossz húzás közben is frissül. Ha az egyik vég túlkerül a másikon, a kettő helyet cserél.
- **Osztott pályás utak:** kicsinyített térképen a húzott pont a saját oldalán (jobb / bal pálya) marad, amíg a másik pálya nincs egyértelműen közelebb.
- A nem mentett keresés is áthelyezhető. A buborékban a „Visszavonás” itt is visszateszi a pontot. A koordinátából készült keresések, a több utas szakaszok és a GNSS mérések pontjai nem mozgathatók.

## [1.6.6.1] – 2026-12-25 · kiadatlan
Kiadatlan.

- **iPhone, pontatlan helyadat (szövegjavítás):** a figyelmeztetés az iPhone beállításának pontos nevét írja: „Pontos helyzet” (eddig „Pontos hely”).

## [1.6.6.0] – 2026-12-25 · kiadatlan
Kiadatlan.

- **Térképi mérés pontjainak áthelyezése:** a térképen kiválasztott mentett térképi mérés kezdő-, közbenső és végpontja hosszan nyomva felemelhető, és máshova húzható (számítógépen egérrel egyszerűen húzható). A pont az útra illeszkedik, felette látszik az út és a szelvény, az útvonal és a hossz húzás közben is frissül; a térkép szélénél a térkép továbbgördül. Elengedéskor a mérés mentődik, a „Visszavonás” gombbal visszaállítható. A név, a megjegyzés és a dátum megmarad. A GNSS mérések pontjai nem mozgathatók.
- **Mérés mutatása a térképen (javítás):** a teljes mérés a buborék fölötti szabad részbe kerül; eddig a vége a buborék alá csúszott.

## [1.6.5.7] – 2026-12-25 · kiadatlan
Kiadatlan.

- **Biztonsági mentés:** a mentésfájlban a Google Térkép gomb csak a pontkereséseknél (út vagy koordináta szerint) szerepel; a méréseknél nincs, mert ott csak a kezdőpontot nyitotta meg. A gomb ikonja is hibásan jelent meg a fájlban, most térképjelölő.

## [1.6.5.6] – 2026-12-25 · kiadatlan
Kiadatlan.

- **Térkép forgatása két ujjal:** a térkép két ujjal bármilyen irányba elforgatható. Csak egyértelmű elfordítás után indul (kb. 12°-tól, közel tartott ujjaknál és nagyítás közben később), így nagyításkor vagy mozgatáskor nem fordul el magától; észak közelében elengedve északra áll vissza. Az iránytű gombra koppintva újra észak van felül. Követés közben a térkép a saját pozíció körül fordul; menetirány szerinti nézetben a forgatás kikapcsolja a követést, a követés gomb visszaállítja. Az asztali nézet továbbra is északra néz.
- **Térkép:** ha nagyítás után a két ujj nem egyszerre emelkedik fel, a követés nem kapcsol ki.
- **Fotó (javítás):** ha az exponáló gombot a kamera megnyitása után azonnal, az első kép előtt nyomtad meg, a fotó nem készült el („A fotó nem sikerült”). Most megvárja az első képet; a hely és az idő a gombnyomásé.
- **Mérés (javítás):** keskeny kijelzőn vagy nagyobb kezelőfelületnél a Kezdete / Vége mezőben a szelvény vége nem látszott.

## [1.6.5.5] – 2026-12-24 · kiadatlan
Kiadatlan.

- **Pozíció:** az út megnevezésének sora akkor is jól törik két sorba, ha a pozíció nem frissül (kézi pozíció), vagy a kijelző mérete változik.

## [1.6.5.4] – 2026-12-24 · kiadatlan
Kiadatlan.

- **Az út megnevezése a hivatalos szóhasználat szerint:** a főutak (1–3 számjegy) neve „55. számú másodrendű főút”, a mellékutaké (4–5 számjegy) „5301. jelű összekötő út”, a gyorsforgalmi utaké „M3 autópálya”. Eddig minden út „sz.” volt. A Pozíció oldalon, a méréseknél, a hidak kártyáján és a fotók EXIF-leírásában változott.
- **Pozíció:** keskeny kijelzőn vagy nagyobb betűméretnél az út megnevezésének sora nem csúszik a megosztás gomb alá.

## [1.6.5.3] – 2026-12-24 · kiadatlan
Kiadatlan.

- **Mentett keresések és mérések:** a lista fejlécében lévő három gomb bekapcsolt színe ugyanaz a halvány zöld, mint a választóké (pl. Pont / Szakasz), és a gombok nem érnek össze.

## [1.6.5.2] – 2026-12-24 · kiadatlan
Kiadatlan.

- **Szűrés a mentett keresések és mérések között:** a lista fejlécében új nagyító gomb. Az útszámban, a szelvényben, a névben, a típusban és a megjegyzésben is keres; az ékezet és a kis- vagy nagybetű nem számít, több szónál mindnek szerepelnie kell. Elöl az az út áll, amelynek pontosan ez a száma; ha a szó csak a megjegyzésben van, a megjegyzés sora is megjelenik. Szűrés közben a fölötte lévő űrlap eltűnik, hogy a találatok a billentyűzet fölött maradjanak.
- **Tömör nézet:** a mellette lévő gombbal a mentett elemek kétsoros sorokra válthatók, így kb. kétszer annyi fér a képernyőre. Koppintásra az elem a megszokott kártyaként nyílik ki; a térképi megjelenítést a szem ikon kapcsolja. A választás a két listára együtt érvényes, és megmarad.
- **Javítás:** a kijelölő sáv „Megoszt” gombja kb. 400–430 képpont széles telefonokon kilógott a sávból.

## [1.6.5.1] – 2026-12-24 · kiadatlan
Kiadatlan.

- **Android, Google biztonsági mentés:** a mentett keresések, mérések és a beállítások bekerülnek a telefon Google biztonsági mentésébe, ha az be van kapcsolva a telefonon, így újratelepítés után vagy új telefonon visszaállhatnak. A fotók, a videók és a gyorsítótár nem kerülnek bele. Az indítási tájékoztató, a Névjegy és az adatvédelmi tájékoztató szövege ehhez igazodik.
- **iPhone, figyelmeztetés adatvesztésre:** a böngészőben megjelenő tipp és az iPhone útmutató külön kiemeli, hogy böngészőlapon az iPhone kb. egy hét kihagyás után törölheti a mentett kereséseket és méréseket, a főképernyőre kitett appban viszont megmaradnak.

## [1.6.5.0] – 2026-12-23 · kiadatlan
Kiadatlan.

- **Fotó oldal, Fotó / Videó kapcsoló:** a kamera képe videóként is felvehető, az útszám, a szelvény, a dátum, az idő és a megjegyzés végig a képen van, és felvétel közben is frissül.
  - 1080p, hang nélkül, percenként kb. 75 MB. A piros gomb indítja és leállítja, az Android alkalmazásban a hangerőgombok is.
  - Az Android alkalmazás felvétel közben folyamatosan ment a fotók mappájába, így egy megszakadt felvétel eleje is megmarad (Android 10-től). Böngészőben a videó a leállításkor töltődik le, és legfeljebb kb. 8 perces lehet.
  - A felvétel leáll és mentődik, ha elhagyod az oldalt, kikapcsol a képernyő vagy másik alkalmazás kerül előtérbe.
  - Lejátszás és megosztás a bélyegképre koppintva; az Android alkalmazásban a telefon saját lejátszója nyílik meg.
- **Fotó oldal, fekvő elrendezés:** elfordított telefonon a kép kitölti a magasságot, a gombok jobbra, a menü balra kerül.
- **Képminőség (Legjobb / Gyors):** a Fotó oldalról a Beállítások → Fotó lapra került, a helyén a Fotó / Videó kapcsoló van.

## [1.6.4.1] – 2026-12-22 · kiadatlan
Kiadatlan.

- **Biztonsági mentés, javítások** (a 2026. december 22-i biztonsági átvizsgálás után):
  - A „Mentés fájlba” akkor is működik, ha van több úton át vezető (koordinátás) mentett szakasz; eddig ilyenkor az egész mentés hibával leállt.
  - A visszaállítás csak rendben lévő kereséseket és méréseket enged be: egy sérült vagy szándékosan átírt fájl nem tud programkódot futtatni az alkalmazásban, és nem akaszthatja meg az indulását.
  - Újabb verzióval készült mentésnél az alkalmazás szól, hogy előbb frissíteni kell.
  - A mentés leírása jelzi, hogy a fájlban minden mentett hely olvasható.
- **Adatvédelmi tájékoztató:** frissítve (a frissítések keresése nem kapcsolható ki; biztonsági mentés, megosztott linkek, Útvonal gomb).
- **Webes változat:** az első megnyitáskor az internet nélküli példány biztosan az alkalmazás oldala, nem a kezdőlapé.

## [1.6.4.0] – 2026-12-22 · kiadatlan
Kiadatlan.

- **Biztonsági mentés:** Beállítások → Általános → új „Biztonsági mentés” csoport.
  - **Mentés fájlba:** a beállítások, a mentett keresések és a mentett mérések (a GNSS nyomvonalakkal, nevekkel, megjegyzésekkel) egyetlen fájlba: „ÚtSzelvény biztonsági mentés ÉÉÉÉ-HH-NN.html” (Android: Letöltések mappa; böngészőben letöltés). A fájl bármelyik böngészőben, internet nélkül is olvasható: minden mentett keresés és mérés egy kártya kis térképpel (az alkalmazás saját térképéből, mentéskor készül), útszámtáblával, szelvénnyel, hosszal, dátummal, megjegyzéssel, a mérések pontjaival, „Megnyitás az ÚtSzelvényben” és „Google Térkép” gombbal; alatta a beállítások a Beállítások füleinek csoportjaiban, a csúszkák értékeivel együtt; fent szűrőmező. Világos vagy sötét a rendszer szerint.
  - **Visszaállítás fájlból:** egy ilyen fájl kiválasztása után ablak mutatja, mi van benne; a keresések, a mérések és a beállítások külön jelölhetők (a beállítások alapból nincsenek bejelölve), és választható, hogy a meglévő mentettek megmaradjanak (a már meglévők kimaradnak) vagy törlődjenek. Visszaállítás után az alkalmazás újraindul.
  - Az Android alkalmazás most fájlt is tud választani a weboldal számára (a visszaállításhoz).

## [1.6.3.7] – 2026-12-22 · kiadatlan
Kiadatlan.

- **Megosztás a térkép buborékjából:** a térképen kiválasztott mentett mérés (térképi és GNSS) alsó buborékjában jobb felül ott a kerek „Megoszt” gomb, mint a keresések buborékjában; ugyanazt a szöveget és linket osztja meg, mint a mérés kártyája.

## [1.6.3.6] – 2026-12-22 · kiadatlan
Kiadatlan.

- **GNSS mérések megosztása:** a GNSS mérés kártyáján is van „Megoszt” gomb, és a „Mentett mérések” kijelölésével is megosztható. A teljes nyomvonal nem fér el egy linkben, ezért térképi mérésként osztódik meg, a lehető legkevesebb ponttal: kezdet, vég, a rögzített pontok (P) és minden útváltás; további pont csak ott kerül bele, ahol az úthálózaton számolt útvonal nem követné a megtett utat (pl. oda-vissza mérésnél a fordulópont). A link a GNSS szerinti hosszt, a kezdés idejét, az időtartamot és a legrosszabb pontosságot is viszi (`&g=`). A megosztott szövegben: „(1,111 km, GNSS mérés)”.
- **A fogadó telefonon** térképi mérésként kerül a mentettek közé, a mérés eredeti időpontjával. A kinyitott kártya tetején „GNSS mérésből átalakítva” doboz; a részleteknél „Mérve”, „Eredetileg” (GNSS mérés · hossz · időtartam) és „Legrosszabb pontosság” sor. Az Android alkalmazás ezeket a linkeket is továbbadja.

## [1.6.3.5] – 2026-12-19 · kiadatlan
Kiadatlan.

- **Kijelölő sáv helye:** a mentett keresések és mérések kijelölő sávja görgetéskor közvetlenül az alsó menü fölött áll, a lista végén pedig az utolsó kártya alatt (eddig túl magasan lebegett, és eltakarta az utolsó kártyát).

## [1.6.3.4] – 2026-12-19 · kiadatlan
Kiadatlan.

- **Térképi mérések megosztása:** a kinyitott mentett térképi mérés kártyáján új „Megoszt” gomb. A szöveg: a mérés neve, kezdete és vége (út · szelvény) és a hossza, majd egy link, amely a mérés pontjait (`?mm=E,N,út,pálya;…`), a nevét és a megjegyzését viszi (legfeljebb 100 pont).
- **Kijelölés a mentett méréseknél:** a „Mentett mérések” fejlécében is van kijelölés gomb; a sávban Töröl (több mérés törlése egyszerre) és Megoszt (legfeljebb 20, egy linkben). A GNSS mérések kimaradnak a megosztásból, mert a megtett út nem fér el egy linkben.
- **Ilyen link megnyitása:** a mérést a megnyitó készülék újra kiszámolja a pontokból (minden pontot ugyanarra az útra és pályára illeszt, mint a küldőnél), így a hossz és a szelvények ugyanazok. A közös ablak kereséseket és méréseket is felsorol, a mentés mindkét listába ment; a már elmentett mérések (azonos pontok és név) nem kerülnek be újra. A név nélkül megosztott mérés a mentéskor kap automatikus nevet. Az Android alkalmazás is továbbadja ezeket a linkeket.

## [1.6.3.3] – 2026-12-19 · kiadatlan
Kiadatlan.

- **Kijelölés a mentett kereséseknél – törlés is:** a sáv új gombja, a „Töröl” a kijelölt kereséseket törli (második koppintásra, „Törlöd?”). A sáv: × (kilépés), a kijelöltek száma (keskeny kijelzőn csak a szám), Töröl, Megoszt. Bármelyik mentett keresés kijelölhető (a gomb két mentett keresésnél jelenik meg); a 20-as korlát csak a megosztásra vonatkozik, az útvonal-keresések (több úton át) kimaradnak a megosztásból.

## [1.6.3.2] – 2026-12-19 · kiadatlan
Kiadatlan.

- **Több mentett keresés megosztása egyszerre:** a „Mentett keresések” fejlécében új gomb kapcsolja be a kijelölést (legalább két megosztható pont vagy szakasz keresésnél látszik). Ilyenkor a kártyákra koppintva jelölhetők ki (legfeljebb 20), a lista alján „n kijelölve · Mégse · Megosztás” sáv. A megosztott szöveg: egy címsor, keresésenként egy sor (név – hely), majd egyetlen link, amely a helyeket, a neveket és a megjegyzéseket tartalmazza (`?p=…&n=…&m=…&s=…`); ha a megjegyzésekkel túl hosszú lenne (8000 karakter fölött), azok kimaradnak a linkből. Egyetlen kijelölt keresés a megszokott módon osztódik meg.
- **Ilyen link megnyitása:** ablak sorolja fel a kereséseket (mind kijelölve, „Mind” kapcsoló); a „Mentés (n)” a kijelölteket a nevükkel és megjegyzésükkel együtt menti, a térkép mindet mutatja. A már elmentett (azonos hely és név) keresések nem kerülnek be újra. Az Android alkalmazás is továbbadja ezeket a linkeket.

## [1.6.3.1] – 2026-12-19 · kiadatlan
Kiadatlan.

- **Mentett keresések és mérések:** a megjegyzés csak a kinyitott kártyán látszik (a bezárt kártyán nem).
- **Megosztás:** a megosztott szövegben csak a mentett keresés neve szerepel, a megjegyzés csak a linkben (`&megj=`).
- **Rövidebb gombfeliratok** a háromgombos sorokban, hogy jobban elférjenek: Térképen → Térkép, Szerkesztés → Szerkeszt, Törlés → Töröl, Elrejtés → Elrejt, valamint a fotónézegetőben Megosztás → Megoszt, Eltávolítás → Eltávolít, Elvetés → Elvet, a HUD-ban Kilépés → Kilép.

## [1.6.3.0] – 2026-12-19 · kiadatlan
Kiadatlan.

- **Fotó – megjegyzés:** az exponáló gomb jobb oldalán új gomb: megjegyzés a fotókra (legfeljebb 200 karakter). A bélyegző alatt egy sötét dobozban, bal oldalán zöld csíkkal kerül a fotóra (legfeljebb 3 sorban), az élőképen is látszik, és a fájl adataiba (EXIF UserComment, ékezetekkel) is bekerül. Minden következő fotóra rákerül, amíg ki nem törlöd; az alkalmazás bezárása után is megmarad. Amíg van megjegyzés, a gomb zöld, sarkában ponttal.
- **Mentett keresések és mérések – megjegyzés:** az „Átnevezés” helyett „Szerkesztés”: a név és a megjegyzés (legfeljebb 500 karakter) együtt szerkeszthető, Mégse / Mentés. A bezárt kártyán a megjegyzés első két sora, a kinyitotton az egész látszik; megjegyzés nélkül semmi. A térképi buborék továbbra is csak a nevet mutatja.
- **Megosztás:** egy mentett pont vagy szakasz keresés megosztásakor a szöveg és a link a saját nevét (`&nev=`) és a megjegyzését (`&megj=`) is tartalmazza; a linket megnyitva a keresés eredménye a megjegyzést is mutatja, és Mentéskor a névvel és a megjegyzéssel együtt kerül a mentett keresések közé (az Android alkalmazásban is).
- **CSV:** a mentett keresések és mérések CSV-jében új, második oszlop: Megjegyzés; a keresések eddigi „Megjegyzés” oszlopának új neve „Tudnivalók”.

## [1.6.2.2] – 2026-12-19 · kiadatlan
Kiadatlan.

- **Fotó:** a kameraváltó gomb és a kódja törölve (a telefonok többsége csak egy hátsó kamerát mutat a böngészőnek / alkalmazásnak, így nem lehetett vele objektívet váltani). A csípéses nagyítás marad.

## [1.6.2.1] – 2026-12-19 · kiadatlan
Kiadatlan.

- **Fotó – kameraváltás:** a gomb csak a hátsó kamerák között vált, az előlapi (szelfi) kamera kimaradt. A gomb csak akkor látszik, ha a készülék egynél több hátsó kamerát mutat a böngészőnek / alkalmazásnak; a gombon a használt kamera sorszáma látszik. (Sok telefon, pl. a Pixel és a OnePlus, csak egy hátsó kamerát mutat: ott a gomb nem jelenik meg.)

## [1.6.2.0] – 2026-12-19 · kiadatlan
Kiadatlan.

- **Fotó – nagyítás:** a kamera képe két ujjal nagyítható (csípéssel). Ahol a kamera maga tud nagyítani (pl. Chrome Androidon), a fotó is nagyítva készül; ahol nem, a kép kivágott, középső része készül el teljes méretben (digitális nagyítás, legfeljebb 4×). A kép alján a nagyítás mértéke látszik (pl. „2,5×”), rákoppintva visszaáll 1×-re.
- **Fotó – kameraváltás:** az exponáló gomb jobb oldalán megjelent a kameraváltó gomb (ha a készülék egynél több kamerát mutat a böngészőnek / alkalmazásnak). Koppintásonként a következő kamerára vált: előbb a hátsó kamerák, aztán az előlapi; rövid felirat mutatja, melyik van használatban (pl. „Hátsó kamera 2”), kettőnél több kameránál a gombon a sorszáma is. Az alkalmazás mindig a fő hátsó kamerával indul. Előlapi kamerával a bélyegző iránya a telefon hátával ellentétes irány.

## [1.6.1.8] – 2026-12-19 · kiadatlan
Kiadatlan.

- **Pozíció – JOBB / BAL:** a jelölés közelebb került a szelvényszámhoz, alatta kis térközzel.
- **Térkép – alsó buborék:** osztott pályás úton (pl. autópályán) a saját pozíció szelvénye mellett is megjelenik a JOBB / BAL jelölés, mint a térképi koppintásnál.

## [1.6.1.7] – 2026-12-18 · kiadatlan
Kiadatlan.

- **Pozíció – JOBB / BAL:** a fő kártyán a pálya jelölése mindig a szelvényszám alatt, külön sorban áll (az 1.6.1.6-os egy sorba tétel visszavonva). A másik pályának nincs külön „⇄ M3 · BAL” gombja: ha a másik pálya közel van, a JOBB / BAL jelölésre koppintva arra vált a kártya (újabb koppintásra vissza), és megjelenik a „Kézi útválasztás kikapcsolása” gomb. A jelölésen ez nem látszik, rejtett funkció.

## [1.6.1.6] – 2026-12-18 · kiadatlan
Kiadatlan.

- **Pozíció – JOBB / BAL:** osztott pályás úton a fő kártyán a pálya jelölése a szelvényszám után, azzal egy sorban áll (eddig a gombok sorában, alatta). Ha nem fér ki mellé (pl. háromjegyű km nagy betűmérettel), a szelvényszám alá kerül.

## [1.6.1.5] – 2026-12-18 · kiadatlan
Kiadatlan.

- **Pozíció – kézi útválasztás:** javítva: ha a ⇄ gombok között 25 m-nél távolabbi (25–30 m-es) út is megjelent, és azt választottad, a fő kártya „Úthálózaton kívül” lett. A kézzel választott út most addig marad, amíg a ⇄ gombok elérésén belül van.
- **Pozíció – a másik pálya:** osztott pályás úton a fő kártyán a saját út másik pályája is választható, ha közel van, ugyanúgy, mint a többi közeli út (pl. „⇄ M3 · BAL · 18 m”). Kiválasztva a kártya azt a pályát mutatja; a „Kézi útválasztás kikapcsolása” visszaállít az automatikusra.

## [1.6.1.4] – 2026-12-17 · kiadatlan
Kiadatlan.

- **Kezdőlap (utszelveny.hu):** új képernyőképek a V1.6.0-ból, valódi térképcsempékkel: navigációs nézet az M7-en, Pozíció Bárándon, folyamatban lévő mérés két mentett méréssel, műholdkép Szentendrén; a megosztási előnézet (og.jpg) is ezekből készült. A README képei is frissültek (V1.6.0, valódi térképcsempékkel). Az alkalmazás nem változott.

## [1.6.1.3] – 2026-12-17 · kiadatlan
Kiadatlan.

- **Szelvény adatai:** a „Kezelő” rész újra a korábbi, egyszerű sorokban látszik (a Pozíció oldal Kezelő kártyáján marad a fa szerkezet).

## [1.6.1.2] – 2026-12-16 · kiadatlan
Kiadatlan.

- **Névjegy → Haladó: teszt / kézi pozíció:** az üres mezőre koppintva beilleszti a vágólapra másolt koordinátát (WGS84 vagy EOV; ha a vágólapon nem koordináta van, a mező üres marad, a beírt szöveget nem írja felül). Az Android alkalmazás saját úton olvassa a vágólapot, böngészőben az első alkalommal engedélyt kérhet. A „Lekérdezés” után a mező kiürül.

## [1.6.1.1] – 2026-12-16 · kiadatlan
Kiadatlan.

- Az alsó menü felirata visszakapta a korábbi, 15 képpontos méretét, így nagy betűméretnél is ugyanúgy elfér, mint eddig.

## [1.6.1.0] – 2026-12-16 · kiadatlan
Kiadatlan.

- **Material 3 finomítás:** a betűméretek a Material 3 betűskálájához igazodnak (35 különböző méret helyett 10), a félkövér (600) helyett közepes (500) vastagság. A sarkok lekerekítése nem változik.
- **Csúszkák:** új Material 3 forma – vastagabb sáv, vékony álló fogantyú két oldalán réssel, a sáv végén kis pont; az értékbuborék egyszerű lekerekített címke.
- **Kapcsolók:** bekapcsolva pipa a gombon; nyomva tartáskor a gomb kissé megnő.
- **Gombok:** egységes visszajelzés nyomáskor (és egérrel rámutatáskor), billentyűzettel (Tab) zöld fókuszkeret; a letiltott gombok szürkék.
- **Párbeszédablakok:** a cím nagyobb, normál vastagságú (Material 3).
- **Keresés:** a mezők feliratai kisbetűsek (Útszám, Szelvény, Kezdő / Záró szelvény, Koordináta, Kezdőpont, Végpont).
- **GNSS kártya (Pozíció):** nincs többé WGS84 / EOV választó – a WGS84 és az EOV koordináta egyszerre látszik, mindkettő hosszú nyomással másolható. A pontosság került felülre, mellette zárójelben, kisebb betűvel a frissítés ideje; a jelerősség-ikon kisebb, beljebb került. A műholdak egyetlen sorba csukódnak („19 műhold használatban · 31 látható · 4 rendszer”), koppintásra nyílnak ki a rendszerek (az állapotot megjegyzi). A Beállítások → Pozíció „GNSS kártya / Koordináták” beállítása megszűnt; a koordinátás keresés „Saját” gombja WGS84-ben tölti ki a mezőt.
- **Kezelő kártya (Pozíció, Szelvény adatai):** kis fa szerkezet – vállalat → megyei igazgatóság → mérnökség.
- **Sebességkorlát kártya:** a „Külterület” buborék semleges szürke (eddig zöld).
- **Számítógépen:** a térképgombok között megjelent a Mérés a térképen gomb (mint a telefonon); az ikonos térképgombok fölé víve az egeret felirat mutatja a nevüket.

## [1.6.0] – 2026-12-16
Stabil kiadás; az 1.5.0 óta a `main` ágra került változások együtt (a `main` ágon V1.5.0.1–V1.5.4.7 néven; saját ágon készült: [#29](https://github.com/schafler55/utszelveny/pull/29) asztali nézet és úthálózat szűrése).

**Számítógépen (asztali nézet)**
- **Asztali nézet (számítógépes böngésző egérrel, legalább 900 képpont széles ablak):** az egész ablak a térkép. Nincs alsó menü, Pozíció, Fotó, HUD, követés gomb és iránytű; a térkép mindig északra néz. Keskenyebb ablakban, érintőképernyős eszközön és az Android alkalmazásban minden a régi; az ablak átméretezésekor a két elrendezés között magától vált.
- **Bal oldali „Keresés és mérés” buborék:** a fejléc (név, verzió, © sor, beállítások), alatta a keresőűrlap (az Útszám / Koordináta és a Pont / Szakasz választó egy sorban), a „Mérés a térképen” gomb és egyetlen „Mentett” rész Mind / Keresések / Mérések szűrővel. A Keresés és a mérés a címre (vagy a nyílra) kattintva összecsukható, az egész buborék a „‹” gombbal kis buborékká csukható össze (keresés, mérés, kinyitás gombokkal); mindkettő állapotát megjegyzi. A megtalált pont vagy szakasz a térkép szabad részébe (a buborék mellé) igazodik.
- **Szelvény adatai:** a térképi kattintás után a megszokott alsó buborék jelenik meg; az Adatok gomb a térkép alján széles lapon nyitja meg a szelvény adatait, a kártyák több oszlopban. A lap legfeljebb kb. 1000 képpont széles és csak olyan magas, amilyen a tartalma. A térkép feljebb csúszik, hogy a pont a lap fölött látsszon; nyitott lapnál egy újabb kattintás az új pont adatait mutatja.
- **Térképrétegek gomb:** új, külön gomb az alapréteg-váltó mellett. Buborékban kapcsolhatók az Átkelési szakaszok, Hidak, Buszmegállók, Egyirányú szakaszok, Kilométerszelvények, Nullás szelvények (saját ikonnal: a Kilométerszelvények ikonja egy 0-val) és Kerékpárutak – ugyanazok a kapcsolók, mint a Beállítások → Térkép lapon. A nagyítási határok továbbra is a Beállításokban állíthatók („További térkép beállítások”).
- **Egérrel a térképen:** az egérmutató mellett kis címke mutatja az alatta lévő út számát és szelvényét (pálya szerint JOBB / BAL címkével), a koppintással azonos módon (a pont illesztése is ugyanúgy). A térképet egérrel a bal gomb mozgatja és kattintja.
- **Jobb gombos menü a térképen:** a pont útja és szelvénye, alatta Szelvény adatai, Mentés keresésként, Mérés innen (futó mérésnél: Pont hozzáadása a méréshez), Utcakép, Útvonal a Google Térképen, Megosztás (számítógépen a linket a vágólapra másolja), valamint a WGS84 és EOV koordináta másolása. Úthálózaton kívül csak a mérés és a koordináták. A jobb kattintás a pontot is kijelöli, mint a bal (jelölő és alsó buborék); térképi mérés közben nem tesz le pontot. Esc vagy kattintás máshova bezárja. A menü és a címke minden számítógépes böngészőben működik, keskeny ablakban is.
- **Számítógépes böngészőben a Térkép oldallal indul,** kicsinyítve úgy, hogy az egész ország látszódjon (legfeljebb 8-as nagyítás). A térkép ilyenkor nem követi a saját pozíciót, amíg a követés gombot meg nem nyomod. Megosztott link (`?pont=`, `?szakasz=`) továbbra is a linkben lévő helyet nyitja meg.
- **Beállítások számítógépen:** nincs Pozíció, Fotó és HUD lap, sem a GNSS csoport (csak a „Kerékpárutak kihagyása” kapcsoló marad meg, az Útkiválasztás csoportban: kattintáskor az út melletti kerékpárút nem veszi át a pontot), az alsó menü elrejtése, a térkép iránya / mozgás követéskor / menet közbeni tábla, az aktuális út kiemelése és a kézi pozíció – ezek számítógépen nem használhatók. A Kezelőfelület mérete alapból 90% (amíg a csúszkát nem állítod át). A Térkép lapon „Kattintás” áll a „Koppintás” helyett, és az egérmutatóról szól a leírás; a térképi mérés tippje is „Kattints…”.
- **Méretarány:** a vonala legfeljebb 120 képpont hosszú (eddig a térkép szélességének negyede, ami széles ablakban nagyon hosszú volt). Telefonon nem változik.

**Úthálózat szűrése (új)**
- **Beállítások → Térkép → Úthálózat szűrése:** a térképen csak a kiválasztott kezelő vállalat, megyei igazgatóság vagy mérnökség útjai látszanak teljes színnel, útszám-táblákkal, kilométerszelvényekkel, hidakkal és átkelési szakaszokkal – például csak az MKIF, az A-WAY vagy a Solti mérnökség útjai. A többi út vékony, halvány vonal marad, és továbbra is rá lehet koppintani. A választó fa szerkezetű (kezelő › megyei igazgatóság › mérnökség), mindegyik mellett a hosszával, és név szerint kereshető; több egység is kiválasztható. A „Mutasd a térképen” gomb a kiválasztott hálózatra közelít. Egy 4000 km-nél rövidebb kiválasztott hálózat 4–5 jegyű útjai kicsinyítve is látszanak. Telefonon és számítógépen ugyanígy működik, és újraindítás után is megmarad.
- **Címke a térképen:** amíg szűrés van, a térkép tetején középen kis címke mutatja a nevét, hosszát, útjainak számát és a felette álló egységet, Ráközelítés és kikapcsoló gombbal; a címkére koppintva a választó nyílik meg. A térképgombok a címke alatt maradnak.
- **Hidak:** a kiválasztott hálózatot keresztező hidak is látszanak (pl. A-WAY szűrésnél a 4608-as utat az M5 fölött átvezető híd), és az a híd is, amely a nem kiválasztott út fölött a kiválasztott utat viszi át. A nem kiválasztott út darabja a hídon halvány marad.
- A „Halványan / Elrejtve” választó (a többi út teljes elrejtése) elkészült, de egyelőre ki van kapcsolva a kódban (`FLT_HIDE`): a többi út mindig halványan látszik.

**Térképi alapréteg betöltése**
- **Mindig a térkép közepétől:** az alkalmazás saját várósorból tölti a csempéket, mindig a térkép jelenlegi közepéhez legközelebbit kéri először; a sor minden mozdításkor újrarendeződik. Eddig balról jobbra, soronként töltődtek (a térkép közepe és alja jött utoljára), és nagyítás után elmozdítva a térképet még a nagyítás helyétől töltődtek tovább.
- **Egyszerre kevesebb letöltés:** az OpenStreetMap-ből egyszerre legfeljebb 6, a műholdképből (Esri) 12 csempe töltődik. Eddig nagy, széles képernyőn (pl. ultraszéles monitoron) egyszerre kérte az összeset, ettől az OpenStreetMap lelassult, és a térkép csíkosan töltődött be.
- **Sikertelen csempék újratöltése:** ha egy csempe nem töltődik be (pl. az OpenStreetMap épp nem szolgálja ki, vagy megszakad a mobilnet), az alkalmazás 2, majd 6 másodperc múlva újra kéri, és újra, amikor a telefon ismét online; a 15 másodperc alatt be nem töltődött csempét is újra kéri. Eddig az ilyen csempe üres maradt, amíg ki-be nem nagyítottál.
- **Elavult letöltések leállítása:** a képernyőről már lekerült csempék letöltése leáll (vagy el sem indul), így gyors görgetés vagy több nagyítási szinten át tartó nagyítás után a látható csempéknek nem kell a feleslegesekre várniuk.
- **Nagyításkor nem villan üresre a térkép:** az előző nagyítási szint betöltött csempéi (nagyítva vagy kicsinyítve) a helyükön maradnak, amíg az új szint csempéi be nem töltődnek (legfeljebb 3 szint különbségig). A csempék töltődés közben is látszanak, a még várakozók helyén pedig nincs szürke rács.

**Térkép**
- **Nem rángatózik a menetirányba forduló térkép:** a GNSS által adott irány helymeghatározásonként néhány fokot ingadozik, és a térkép eddig minden új helyadatnál (kb. másodpercenként) gyorsan ráfordult, így egyenes úton is rángott. Mostantól a 8°-nál kisebb irányváltozásokat lassan, kb. 1,2 másodperc alatt követi, a valódi kanyarodást továbbra is gyorsan (a „Mozgás követéskor: Sima” beállítással).
- **Kis kijelzőn sem takarja az alsó buborék a saját pozíciót:** menetirányba forduló, követő térképen a saját pozíció a térkép magasságának 64%-ánál áll, de mostantól legalább 40 képponttal az alsó buborék fölött marad. Alacsony kijelzőn és nagy rendszer-betűmérettel (pl. OnePlus 5) eddig a buborék eltakarta.
- **Nullás szelvények:** a kapcsoló neve „Nullás szelvények megjelenítése” (a korábbi „nullás szelvények elrejtése” fordítva), alapból kikapcsolva – a 0 km jelölések továbbra is alapból rejtve vannak, a mentett beállítás nem változik.
- **Osztott pályák nyilai:** a kapcsoló neve „Osztott pályák nyilainak megjelenítése” (a korábbi „… elrejtése” fordítva), alapból kikapcsolva – az autópályák és más osztott pályás utak nyilai továbbra is alapból rejtve vannak, a mentett beállítás nem változik.
- **Új koppintási jelölő:** a koppintott pontot vastagabb, kétszínű gyűrű jelöli halvány kitöltéssel és narancssárga középponttal (sötét és műholdas térképen fehér gyűrű sötét szegéllyel, világos szürke térképen sötét gyűrű fehér szegéllyel), így minden alaprétegen és kicsinyítve is jól látszik. A narancssárgát a térképen más (út, keresés, mérés) nem használja.
- **Útszámtáblák egységesítése:** mindenhol ugyanaz a tábla látszik: a képernyőkön, a térképen, a fotóbélyegzőn és a HUD-on. A pajzs alakú tábla felső sarkai és alsó csúcsa hegyesek, az alsó oldalsó sarkai lekerekítettek, az alja laposabb. A térképen a táblák nem nyúlnak meg a szám hosszával; a 4–5 jegyű utak fehér táblája a térképen, a fotóbélyegzőn és a HUD-on is a képernyőn látható, szélesebb formát kapta, teljes méretű számmal.
- **Árnyék a táblákon:** minden tábla lágy vetett árnyékot kapott (útszámtáblák, sebességkorlátozás, tehergépjármű-korlátozások, településnév-tábla), a képernyőkön és a térképen is; a sebesség- és tehergépjármű-táblák vékony szürke körvonala helyett is ez jelzi a tábla szélét világos háttéren. Kivétel a Pozíció oldal fő kártyájának útszámtáblája: az lapos, árnyék nélkül. A térképre a táblák előre megrajzolt képként kerülnek, így a sok tábla telefonon sem lassítja a rajzolást.
- **Útszámtáblák a térképen:** kicsit kisebbek (kb. 10 %-kal), és egy úton kicsit sűrűbben követik egymást (ugyanaz az útszám 150 helyett 120 képpont távolságra is megjelenhet); a 4–5 jegyű utak táblája már a Z11,5 nagyítástól látszik (eddig a Z12-től). Görgetéskor a táblák a térképpel együtt csúsznak be és ki a képernyő szélén, és a térképgombok, az alsó buborék, a méretarány és a forrásmegjelölés alá is becsúsznak, ahelyett hogy hirtelen eltűnnének és felbukkannának.
- **Térkép teteje:** a méretarány (Z · km) és a térképforrás (© OpenStreetMap…) buborék kisebb és alacsonyabb (kb. 29 helyett 22 képpont), azonos magasságú, egy vonalban áll, egyforma betűvel és lekerekítéssel; a térképforrás egy sorban marad (ha nem fér ki, „…”-tal rövidül).
- **Térképgombok két oszlopban (alacsony térkép, kis kijelző):** a két oszlop egyforma magas. Az összekapcsolt nagyítás (+ / −) gomb pontosan olyan magas, mint mellette az iránytű és a mérés gomb együtt, a követés gomb pedig egy vonalban van az alapréteg gombbal.
- **Sebességkorlát- és helységnévtábla a térképen (vezetés közben):** ismét közvetlenül az alsó buborék fölött áll, a buborékkal együtt mozog. Ahol a gombok két oszlopban állnak, a tábla keskenyebb, hogy ne érjen alájuk.

**Keresés**
- **Pont mód csak útszámmal:** ha a szelvény üres, a teljes utat keresi meg és emeli ki a térképen, mint a Szakasz keresés üres kezdő- és végszelvénnyel (eddig hibaüzenet jött). A szelvény mező mellett: „– üresen: az egész út”.
- **Címke a térképen (Keresés):** alapból „Név”. Akinél már el van mentve a beállítás, annál marad a mentett érték.
- **Mentett keresés elrejtése / megjelenítése:** a térkép azonnal frissül, nem kell hozzá elmozdítani.

**Pozíció**
- **A kártyák sorrendje:** a főcsempe alatti kártyák (Sebességkorlát, Hidak, Tehergépjármű, GNSS, Kezelő) sorrendje a Beállítások → Pozíció → „Kártyák a Pozíció oldalon” csoportban (eddig „Megjelenített részek”) a sorok bal szélén lévő fogantyúval (⋮⋮) húzva módosítható (billentyűzettel a fogantyún a fel / le nyíllal). A fő kártya mindig felül marad, a kapcsolók ugyanúgy működnek; módosított sorrendnél „Alapértelmezett sorrend” gomb állítja vissza az eredetit.
- **Helységnévtábla a sebességkorlát-kártyán** (és a térkép menet közbeni tábláján): a hosszú településnév mindig kisebb betűvel belefér. Az Android alkalmazásban nagy rendszer-betűmérettel eddig a tábla kilóghatott a kártyából (pl. „Szurdokpüspöki”).
- **Sebességkorlát-kártya címe:** nagy betűmérettel sem csúszik a GNSS-sebesség buborék alá, mellette tördelődik.

**iPhone**
- **Letiltott helyadat:** ha az iPhone nem adja meg a helyet a böngészőnek, a Pozíció fő kártyáján „Helyadat letiltva” áll, egy „Útmutató iPhone-hoz” gombbal (az új utszelveny.hu/iphone oldalt nyitja meg) és egy „Újrapróbálás” gombbal. Androidon és az Android alkalmazásban nincs változás.
- **Főképernyő:** böngészőlapon (Safari, Chrome vagy más böngésző) megnyitva a Pozíció oldal tetején egy zöld tipp kéri, hogy az ÚtSzelvényt tedd ki a főképernyőre appként, „Hogyan?” gombbal az útmutatóhoz. A „Megértettem” végleg bezárja; a főképernyőről indítva nem jelenik meg.
- **Pontatlan helyadat:** ha 10 másodperc után is csak 2 km-nél pontatlanabb hely jön (kikapcsolt Pontos hely), a Pozíció oldal tetején figyelmeztetés mutatja, hol kapcsolható be, és az útmutatóra visz. Pontos hely érkezésekor magától eltűnik.
- **Új oldal, utszelveny.hu/iphone:** lépésről lépésre: 1. a helyadat és a pontos hely engedélyezése, 2. főképernyőre tétel appként Safariból, Chrome-ból vagy más böngészőből, 3. első indítás az ikonról, és mit tegyél, ha így sem működik. A kezdőlapon az indítógomb alatt „iPhone-od van? Így állítsd be” gomb vezet ide.

**Adatok, kezdőlap, egyéb**
- **NAP adatfrissítés:** a NAP mind a 13 adatcsomagja 2026. december 11-én újra letöltve. A „Közút neve, kategóriája és kezelője” csomag kibővített változata (vállalat, megyei igazgatóság, mérnökség) már nyilvános, és pontosan megegyezik azzal, amelyből a V1.3.2.0 óta az alkalmazás adatai készültek; a többi csomag sem változott. Az útadatok tartalma így változatlan, csak a Névjegyben látható adatállapot lett 2026. december 11.
- **Szerzői jogi sor:** mindig „© 2026 Szászi Dániel” (indítókép, Névjegy, az asztali nézet bal oldali buboréka és a kezdőlap lábléce); az új évben sem vált évtartományra (pl. 2026–2027). Az 1.3.2.4-ben bevezetett automatikus évtartomány kikapcsolva.
- **Kezdőlap (utszelveny.hu):** az „ÚtSzelvény indítása” gomb alatt „Böngészőben fut, telepítés nélkül” áll (az ajánlott böngészők sora lekerült); a Térkép kártya az úthálózat szűrését is említi.
- **Android APK fordítása:** ha a Maven Central (ahonnan a fordítás az Android fordítóeszközeit tölti le) letöltés közben elutasítja a GitHub szervereit („429 Too Many Requests”), a fordítás 2, majd 5 perc múlva magától újrapróbálkozik. Az alkalmazásba ebből semmi nem kerül.

## [1.5.0] – 2026-12-02
Stabil kiadás; az 1.4.0 óta a `main` ágra került változások együtt (a `main` ágon V1.4.0.1–V1.4.4.9 néven; saját ágon készült: [#27](https://github.com/schafler55/utszelveny/pull/27) kezelőfelület mérete, [#28](https://github.com/schafler55/utszelveny/pull/28) egyirányú nyilak, forgalmi irány szerinti mérés, megosztható link).
- **Térképi koppintás buboréka keskeny kijelzőn:** ahol a JOBB / BAL címke nem fér el a szelvény mellett a kerek gombok előtt (keskeny telefon, nagy betűméret vagy kezelőfelület-méret), a címke a szelvény alá kerül; eddig a gombok alá csúszott. Széles kijelzőn minden egy sorban marad.
- **A megosztott link az Android alkalmazást nyitja meg:** ha a telefonon telepítve van az ÚtSzelvény, a `utszelveny.hu/app/?pont=…` és `?szakasz=…` linkek az alkalmazásban nyílnak meg a böngésző helyett (Android App Links); az ÚtSzelvény DEV a `utszelveny.hu/dev/` linkeket nyitja meg. Ha az alkalmazás már fut, a link a futó alkalmazásban jelenik meg (a nyitott beállítások, adatlap, fotó vagy HUD bezárul); az első indítás nyilatkozata alatt érkező link az Elfogadom után nyílik meg.
- **Weboldal:** új `/.well-known/assetlinks.json` fájl a két alkalmazás aláíró tanúsítványának ujjlenyomatával; ebből ellenőrzi az Android telepítéskor, hogy az alkalmazás megnyithatja-e a linkeket. A Checks munkafolyamat összeveti az ujjlenyomatokat az APK aláírásakor ellenőrzöttekkel.
- **A térkép gombjai egy helyen maradnak:** a jobb oldali gombok egy szokásos buborék (útra koppintás, mentett pont) fölött állnak, így nem ugrálnak, ha a buborék változik; csak a magasabb buborék (hosszú mérés, nagy betűméret) tolja feljebb őket, rövid csúszással. A hely a kijelző szélességéhez, a kezelőfelület méretéhez és a betűmérethez igazodik.
- **Kis kijelzőn két oszlopban:** ha a hat gomb nem fér el egy oszlopban, két oszlopba rendeződnek (balra iránytű, mérés, alaptérkép; jobbra nagyítás, kicsinyítés, követés), és nem csúsznak a térkép teteje fölé (eddig kis kijelzőn, nagy buborékkal az iránytű kicsúszhatott a képernyőről).
- **Szelvény adatai:** a térképi koppintás adatlapjának új neve (eddig Szakasz adatai).
- **Részletek ikon:** a mentett keresések és mérések térképi buborékában a Részletek gomb ikonja könyvjelző (a mentett elem), így nem keverhető az Adatok „i” ikonjával.
- **Szövegek:** rövidebb kézi pozíció és kerékpárút megjegyzések, a támogatási szövegek egységesek, „Osztott pályák nyilainak elrejtése” nagybetűvel.
- **Új útvonal ikon:** az útvonal gomb ikonja teli, kivágott nyilas útirány-tábla, kicsit nagyobb (a kerek gombokban 22 px, a Szakasz adatai oldalon 24 px), hogy a vonalas ikonok mellett ugyanakkorának hasson.
- **Útvonal a Google Térképen:** kerek útvonal gomb a térkép alsó buborékában (útra koppintva: az útvonal és a megosztás gomb; pont keresésnél: „i”, útvonal, megosztás) és a Szakasz adatai oldal cím sorában. A Google Térképet nyitja meg az autós útvonallal a jelenlegi helyedről a pontig (először az útvonal látszik, a navigációt ott lehet indítani); az Android alkalmazásból a Google Térkép alkalmazás nyílik meg.
- **Megosztás a Pozíció főcsempéről:** kerek megosztás gomb a főcsempe jobb alsó sarkában, ha úton vagy; a jelenlegi helyet (útszám, szelvény, pálya) és a linkjét küldi.
- **Átkelési szakaszok alapból bekapcsolva:** a térképen a halvány piros sáv alapból látszik. Akinél a beállítás még a régi alapértéken (kikapcsolva) volt, annál egyszer bekapcsol; ha utána kikapcsolja, úgy marad.
- **Kevesebb letöltés a webalkalmazásnál:** az offline tároló (service worker) eddig az oldalt kétszer is letöltötte (`./` és `./index.html` címen külön), első látogatáskor a betöltéssel együtt háromszor. Most egyszer tölti le, és mindkét címen eltárolja; első látogatáskor a böngésző által éppen betöltött példányt használja. Első látogatás kb. 10 MB helyett kb. 3,4 MB, egy frissítés kb. 6,6 MB helyett kb. 3,3 MB (privát böngészésben az első látogatás kb. 6,7 MB, mert ott a böngésző nem tartja meg ilyen nagy fájl másolatát). Frissítéskor továbbra is mindig a szerverről jön az új változat.
- **Követés kikapcsolása koppintásra:** ha a térkép a saját pozíciót követi, és a térképre koppintva jelölőt teszel le, a követés kikapcsol, így a térkép a jelölőnél marad (a követés gombbal visszakapcsolható).
- **Link paraméterek magyarul:** a megosztott pont linkje `?pont=` (pl. `https://utszelveny.hu/app/?pont=M5;1;18;109`), a korábbi `?pos=` helyett; a régi `?pos=` teszt linkek is megnyílnak.
- **Szakasz link:** `?szakasz=útszám;pálya;km;m;km;m` (pl. `https://utszelveny.hu/app/?szakasz=M7;1;20;0;24;500`). Megnyitva a térképen a szakasz látszik nem mentett keresésként (Törlés / Mentés); a kezdet és a vég sorrendje mindegy.
- **Szakasz megosztása:** a szakasz keresés eredménykártyáján „Megosztás” gomb, a mentett szakasz kártyáján és a térkép buborékában kerek megosztás gomb. A szöveg: „M7 · 20+000 – 24+500 J (4,498 km)” és a link. A címsor kiválasztott szakasznál is követi a kijelölést.
- **A koppintás jelölője:** ha a térképen egy mentett elem chipjére koppintasz (vagy keresés után megjelenik egy pont), a korábbi koppintás jelölője eltűnik, mert az alsó buborék már a kiválasztott elemet mutatja.
- **Adatok (i) gomb a pont kereséseknél:** kerek „i” gomb a megosztás gomb bal oldalán a mentett pont keresések kártyáján és a térkép alsó buborékában (mentett és nem mentett pontnál); a pont Szakasz adatai oldalát nyitja meg.
- **Megosztás szövege:** csak a hely (útszám, szelvény, pálya, pl. „M5 · 18+109 J”) és az ÚtSzelvény-link; a Google Térkép-link lekerült.
- **Térkép alsó buborék:** körben egyforma (14 px) a távolság a széltől; a megosztás gomb a jobb felső sarokban ugyanilyen messze van a széltől, mint az alsó gombok.
- **Mentett keresések és mérések kártyái:** kinyitott kártyán a Térképen / Átnevezés / Törlés gombok az elválasztó vonal alatt, a részletek fölött vannak. Átnevezéskor a szövegmező és a Mentés gomb az első sorban van, a kapcsoló alatta.
- **Megosztás a mentett pont keresésnél:** kis kerek megosztás gomb a térkép-kapcsoló mellett (csak pont keresésnél); a kinyitott kártya részletei közül lekerült a széles Megosztás gomb. A Keresés oldal eredménykártyáján marad a széles gomb.
- **Megosztás a térképen:** kerek megosztás gomb az alsó buborék jobb felső sarkában, ha egy útra koppintasz, vagy egy pont keresés (mentett vagy nem mentett) van kiválasztva.
- **Megosztás ikon (Szakasz adatai):** kerek gombháttér, ugyanolyan színnel, mint a többi gomb.
- **Megosztás:** a Pozíció főcsempéjéről lekerült a Megosztás gomb. A Szakasz adatai oldalon a széles gomb helyett egy kis megosztás ikon van a cím sorának (útszám, szelvény) jobb szélén. A pont keresés eredményénél a „Megosztás” gomb marad.
- **A címsor követi a kiválasztott helyet (böngésző):** ha a térképen egy útra koppintasz, vagy kiválasztasz egy pont keresést (a chipjére vagy a buborékára koppintva, keresés után, mentés után), a böngésző címsorában megjelenik a hely `?pos=` linkje (pl. `…/app/?pos=M5;1;18;109`), így a cím közvetlenül kimásolható vagy újratölthető. Ha nincs kiválasztott pont (bezárt buborék, szakasz keresés, mérés), a `?pos=` eltűnik. Nem kerül új bejegyzés a böngésző előzményeibe. Az Android alkalmazásban nincs címsor, ott nem változik semmi.
- **Megosztás gomb:** a „Link másolása” helyett „Megosztás”. Telefonon a megosztás menü nyílik meg ugyanazzal a szöveggel (hely, ÚtSzelvény-link, Google Térkép-link), így közvetlenül küldhető Messengeren, SMS-ben, e-mailben stb.: az Android alkalmazásban a rendszer megosztás menüje, böngészőben a Web Share funkció (Chrome, Samsung Internet, iPhone Safari). Számítógépen és ahol nincs megosztás menü (pl. egyes alkalmazásokba épített böngészők), a szöveg a vágólapra kerül, mint eddig. A menü bezárása nem csinál semmit.
- **Egyirányú szakaszok a térképen:** új kapcsoló a Beállítások → Térkép → Rétegek csoportban („Egyirányú szakaszok megjelenítése”, alapból ki). Bekapcsolva kis nyilak mutatják az út vonalán a forgalom irányát a NAP egyirányú útpályáin, a csúszkán állítható nagyítástól (alapból Z16). Az osztott pályás utak (autópályák stb.) nyilai alapból rejtve vannak, mert ott minden pálya egyirányú; ezt a kapcsoló alatti „osztott pályák nyilainak elrejtése” kapcsolóval lehet megváltoztatni.
- **Térképi mérés a forgalmi irány szerint:** új kapcsoló a Beállítások → Mérés → Mérés a térképen csoportban („Forgalmi irány figyelembevétele”, alapból ki). Bekapcsolva az úton mért útvonal az egyirányú szakaszokon és az osztott pályákon csak a forgalom irányában halad (pl. autópályán a pálya menetiránya szerint, a csomópontokon át fordulva). Ha adathiány miatt így nincs útvonal, a kétirányú útvonal látszik, és a mérés ezt jelzi. A légvonal és a szelvény szerinti hossz nem változik; a Keresés koordinátás szakaszai változatlanul működnek.
- **Megosztható link:** a „Link másolása” (1.4.3.2-től „Megosztás”) gomb (pont keresés eredménye és mentett pontja, Szakasz adatai, Pozíció főcsempe) a vágólapra másolja a helyet: az útszámot és szelvényt, egy ÚtSzelvény-linket (`https://utszelveny.hu/app/?pos=M5;1;18;109`: útszám;pálya;km;m) és egy Google Térkép-linket. A linket megnyitva az ÚtSzelvény a térképen mutatja a helyet nem mentett pontként (Törlés / Mentés); első indításkor a nyilatkozat elfogadása után. Hibás link vagy ismeretlen útszám esetén üzenet jelenik meg. A link a stabil webalkalmazásra mutat, ezért ott a következő stabil kiadástól működik; az Android alkalmazás egyelőre nem nyitja meg (a böngésző nyitja meg).
- **Kezdőlap, Facebook-kártya:** új szöveg („Új verziók, újdonságok, tippek, érdekességek.”), és kisebb a távolság a Facebook-kártya és az alatta lévő „Ingyenes és nyílt forráskódú” kártya között.
- **Kezdőlap (utszelveny.hu), Facebook-oldal:** a fejlécben a „GitHub” felirat helyett két kerek ikon, GitHub és Facebook. A „Három lépés” és a „Ingyenes és nyílt forráskódú” kártya közé új kártya került: „Kövesd az ÚtSzelvényt a Facebookon”, „Facebook-oldal megnyitása” gombbal (https://www.facebook.com/utszelveny/).
- **Kezelőfelület mérete: 80%:** a csúszkán új, negyedik lépés (80% / 90% / 100% / 110%). Az automatikus alapérték nem változott (90% vagy 100%).
- **Alsó menü és háromgombos sorok a méret szerint:** a „mindig férjen ki” ellenőrzés (szűkebb térköz, csak ikonok) a beállított mérettel számol. 110%-nál a menü gombjai már nem lóghatnak ki a menü széléből, 80–90%-nál pedig kis kijelzőn is visszajönnek a feliratok és az ikonok.
- **Kezelőfelület mérete, automatikus alapérték:** amíg a csúszkát nem állítod, kis kijelzőn (álló helyzetben 380 px-nél keskenyebb képernyő, pl. nagy Android „Megjelenítési méret” mellett) vagy nagy rendszer-betűméretnél (legalább 125%) 90%, egyébként 100%. A csúszka elmozdítása után a választott méret marad. A V1.4.2.5–V1.4.2.6 alatt beállított méret egyszer visszaáll az automatikusra.
- **Nincs véletlen nagyítás:** az oldal két ujjal már nem nagyítható (a térkép csípéses nagyítása ugyanúgy működik); a nagyobb kezelőfelülethez a Kezelőfelület mérete csúszka való.
- **Frissítés és Támogatás ablak:** a piros „Később” és „Most nem” gomb a bal alsó sarokba került, távolabb a zöld gombtól.
- **Kezelőfelület mérete:** új csúszka a Beállítások → Általános → Megjelenés csoportban: 90% / 100% / 110%. A gombok, szövegek, kártyák, menük és ablakok mérete változik vele; a térkép rajza és a HUD nem. Az új méret a csúszka elengedésekor lép életbe, és megmarad. Alapérték: 100% (a meglévő felhasználóknál semmi nem változik).
- **Kezdőlap (utszelveny.hu), képek:** új képernyőképek a V1.4.2.3-ból. Felül a térkép navigációs nézete (11-es főút, Szentendre, 21+487, menetirány szerint forgatva), a Pozíció oldal (42-es főút, Báránd, 13+002, 55 km/h-nál narancs sebességkártya) és a futó GNSS mérés két mentett méréssel (egy térképi és egy GNSS mérés); lent a műholdas térkép az M0 és az M5 csomópontjánál (M0 30+763). A link-előnézet képe (og.jpg) és a képek leírása is frissült. Az alkalmazás nem változott.
- **README képei:** új képernyőképek a V1.4.2.3-ból, kerekített szelvényértékek (pl. 0+500) nélkül; új navigációs nézet a Térkép képen.
- **Keresések: Mérnökség a Megye helyett:** a mentett és az aktuális keresés részleteiben a „Megye” sor helyett a „Kezelő” alatt a mérnökség áll (szakasznál az összes érintett mérnökség, „Mérnökségek”). A CSV-exportban a megye oszlop megmarad.
- **CSV-export a Beállításokban:** a Másolás (CSV) és Letöltés (CSV) gomb a Keresés és a Mérés oldalról átkerült a Beállítások → Keresés, illetve → Mérés fülre („Exportálás CSV-be”, a mentett elemek csoportjában; csak akkor látszik, ha van mentett elem). A „CSV-gombok a mentett kereséseknél / méréseknél” kapcsoló megszűnt.
- **Frissítések keresése mindig bekapcsolva:** a Beállítások → Általános → Frissítések kapcsoló megszűnt; az alkalmazás minden indításkor megnézi, van-e új verzió (kézzel továbbra is: Névjegy → Frissítések → Ellenőrzés). Az adatvédelmi szöveg és a README ennek megfelelően frissült.
- **Koordináták a Keresés és a Mérés oldalon:** mindig mindkét rendszer látszik (WGS84 és EOV), kisebb betűvel, egy sorban egymás mellett (pl. „47.13285 19.41772 · EOV 678089 198812”); a listákban a sor a címke alatt, a kártya teljes szélességében áll, így keskeny telefonon is elfér. Hosszú nyomással továbbra is mindkettő külön másolható.
- **Beállítások → Mérés:** a „Koordináták a mérésekben” választó megszűnt (nincs rá szükség, mindig mindkettő látszik).
- **Beállítások → Térkép, rövidebb feliratok:** „Hidak megjelenítése”, „Kilométerszelvények megjelenítése”, „Buszmegállók megjelenítése”, „Átkelési szakaszok megjelenítése”, „Kerékpárutak megjelenítése”, „nullás szelvények elrejtése”.
- **Névjegy, Támogatás gomb:** a felirat „Támogatás (Revoluttal)” lett; a zárójeles rész kisebb, nem félkövér betűvel áll.
- **Szövegek áttekintő oldala (szovegek.html) javítva:** a V1.3.1.5 óta egy elírt idézőjel miatt az oldalon csak a „Loading index.html…” felirat látszott, a szövegek nem töltődtek be. Az automatikus ellenőrzés mostantól ezt az oldalt is megnyitja, így egy ilyen hiba azonnal kiderül.
- **Belső rendrakás, a működés változatlan:** az alkalmazás fájlja (`web/index.html`) áttekinthetőbb lett. A fájl elején „térkép” mutatja, mi hol található benne (szövegek, megjelenés, oldal, útadatok, program), a részek számozott címkét kaptak (pl. `[CSS 3]`, `[JS 11]`), amelyre rá lehet keresni, és a program függvényei fölött megjegyzés áll arról, mire valók.
- **A beállítások alapértékei egy táblázatban:** minden beállítás külön sorban áll az alapértékével és a Beállításokban látható nevével.
- **Ismétlődő kódrészek összevonva:** a választógombok, a térképi rétegek kapcsolói, a csúszkák, a mentett adatok beolvasása és a távolságok kiírása egy-egy közös segédfüggvényt használ.
- **Használaton kívüli részek törölve:** mintegy 35 sornyi megszűnt stílusszabály, hét nem használt színváltozó és a régi térképbeállítási panel két üres kerete.
- **Ellenőrzés:** a régi és az új változat 101 képernyőállapotban (sötét és világos téma, keskeny telefon, széles kijelző) és 3000 véletlenszerű útponton ugyanazt az eredményt adja.
- **Fotó bélyegzője, új elrendezés:** minden elem kb. 10%-kal kisebb, így a csík a fotónak kisebb részét takarja, és álló képen is több fér ki az útnévből.
- **Részletek sora:** kimaradt az út kategóriája (az útnév már tartalmazza, pl. „elsőrendű főút”, „autópálya”) és az „osztatlan pálya”. Lakott területen a település neve félkövér („**Velence** belterület”), lakott területen kívül „külterület” áll.
- **Jobb és bal pálya:** a szelvény mellett az alkalmazásból ismert JOBB / BAL címke áll, függőlegesen a km+m számok közepéhez igazítva (a részletek sorából kikerült a „jobb pálya” / „bal pálya”).
- **Tájolás:** az égtáj mellett fokban is (pl. „NYDNY 252°”), előtte egy kis zöld nyíl a nézés irányába fordítva.
- **Dátum és idő:** a dátum kisebb lett, továbbra is félkövér, alatta az időpont.
- **Az „ÚtSzelvény” felirat** zöld és félkövér, mellette kisebb betűvel a verziószám.
- **Fotó bélyegzője, jobb felső sarok:** felül félkövéren a dátum, alatta normál betűvel az időpont (eddig fordítva).
- **Fotó bélyegzője:** az „ÚtSzelvény” felirat után kisebb betűvel az alkalmazás verziószáma is rákerül a fotóra (pl. „ÚtSzelvény V1.4.1.4”), így a képről is látszik, melyik változat készítette.
- **Ikon minden feliratos gombon:** az eddig csak szöveges gombok is ikont kaptak a felirat elé (pl. Térképen, Átnevezés, Törlés, Elrejtés, Részletek, Másolás és Letöltés (CSV), GNSS indítása, Kamera indítása, Megosztás, Tükrözés, Ellenőrzés, Támogatás, Lekérdezés, Elfogadom, Frissítés), ugyanabban a vonalstílusban, mint az alsó menü ikonjai. Egy jelentés, egy ikon: minden törlés gombján kuka, a keresésként vagy mérésként mentés gombján könyvjelző, a „Mentve” gombon pipa.
- **Írásjelek helyett rajzolt ikonok:** a „▶ Mérés indítása”, „＋ Pont rögzítése”, „■ Leállítás”, „↶ Vissza” és „Mentve ✓” jelei és a fotónézegető ‹ › nyilai helyett rajzolt ikonok állnak, amelyek minden telefonon egyformán néznek ki. A szövegek blokkjából kikerültek a jelek.
- **Később és Most nem:** a frissítési és a támogatási ablak halasztó gombja pirosas színű, és ikont kapott (óra, illetve X).
- **Háromgombos sorok keskeny kijelzőn:** a háromgombos sorok (térképi koppintás, térképi buborék, mérés a térképen, mentett elem, fotónézegető, HUD) keskeny kijelzőn (pl. 360 px) vagy nagy Android-betűméretnél mind egyszerre elhagyják az ikonjukat, csak a felirat marad.
- **Fotónézegető:** a mentett fotó „Eltávolítás” gombján X (a fotó csak a listából kerül ki, a telefonon megmarad), a még nem mentett fotó „Elvetés” gombján kuka.
- **Térkép, 4–5 jegyű utak:** az összekötő utak, bekötőutak és állomáshoz vezető utak már a Z10 nagyítástól látszanak (eddig kb. Z11-től), az útszámtáblájuk a Z12-től (eddig kb. Z12,6-tól). A nagyítás a méretarányon látható szám szerint értendő. A csomóponti ágak, kerékpárutak és pihenőhelyi utak a korábbi nagyítástól látszanak, mint eddig. A térképi koppintás és mérési pont is a Z10-től illeszkedik a 4–5 jegyű utakra, mert csak a látható utakat veszi figyelembe.
- **Android alkalmazás külső könyvtár nélkül, kisebb APK:** az alkalmazás eddig egyetlen könyvtárat használt (`androidx.webkit`), abból is csak egy osztályt, amely az alkalmazás saját oldalát adja át a megjelenítőnek. Ezt mostantól néhány sornyi saját kód végzi (`MainActivity.assetResponse`), a könyvtár kikerült. Az APK-ban így nincs külső kód, nincs mit frissíteni, és a fájl kisebb, mint az 1.4.0-ban volt (az 1.4.1.0 könyvtárfrissítése kb. 0,6 MB-tal megnövelte volna). A működés változatlan.
- **Biztonsági felülvizsgálat (2026-11-28):** a teljes projekt újbóli átvizsgálása (a V1.3.0 és a V1.4.0 kiadás, az Android alkalmazás, a webalkalmazás, a build és a weboldal) nem talált sebezhetőséget, és a korábbi javítások mind érvényben vannak. Az alábbi kisebb megerősítések ebből születtek; az alkalmazás működése nem változott.
- **Android könyvtár frissítése:** az `androidx.webkit` 1.11.0 helyett 1.18.0. A Dependabot mostantól az Android build függőségeit (Android Gradle plugin, `androidx.webkit`) is figyeli, havonta egy közös frissítési javaslattal (`.github/dependabot.yml`).
- **Build, közzététel:** az APK-t a kiadás oldalára a GitHub saját `gh` eszköze teszi ki, külső GitHub Action helyett; így abban a lépésben, amely írhat a tárolóba, nem fut külső kód. A kiadások címe és szövege változatlan.
- **Kulcsfájlok:** a `.gitignore` név szerint kizárja a kulcsfájlokat (`*.p12`, `*.pfx`, `*.jks`, `*.keystore`), hogy véletlenül se kerülhessenek a tárolóba.
- **Az APK ellenőrizhetősége:** a `SECURITY.md` tartalmazza a stabil kiadások aláíró tanúsítványának SHA-256 ujjlenyomatát és az ellenőrzés módját.
- **Fejléc, a név alatti sor:** a „Státusz” felirat és a megye helyett ugyanaz áll benne, mint a Pozíció oldal fő kártyáján, így bármelyik oldalon látszik: úton az út és a szelvény egyszerű szövegként, tábla nélkül (pl. „M3 · 32+245 J”, osztatlan úton „7 · 98+120”), egyébként „GNSS kikapcsolva”, „Műholdak keresése…”, „Jelvesztés”, „Budapest” (fővárosi helyi úton) vagy „Úthálózaton kívül”. Kézi pozíciónál „Kézi pozíció”.
- **Szakasz adatai → Helyzet:** a koordináták alatt új „Megye” sor (a megye eddig a fejlécben állt).
- **Szakasz adatai széles kijelzőn:** a kártyák a beállításokhoz és az oldalakhoz hasonlóan egy középső oszlopban állnak, nem nyúlnak ki a teljes ablakszélességre.
- **Névjegy → Haladó: teszt / kézi pozíció:** a „Lekérdezés” kikapcsolja a GNSS követést (mint a saját kapcsolója, így a következő indításkor is kikapcsolva marad), hogy az új GNSS jel ne írja felül a kézi pozíciót. Újraindítás: Általános → GNSS követés.
- **Beállítások széles kijelzőn (pl. számítógépes böngésző):** a fülválasztó és a beállításkártyák nem nyúlnak ki a teljes ablakszélességre, hanem a Pozíció, Keresés és Mérés oldal kártyáival egy oszlopban, középen állnak. A fejléc sora és a háttér továbbra is a teljes szélességet kitölti. Telefonon nincs változás.
- **Kezdőlap (utszelveny.hu):** az „Android alkalmazás letöltése” gomb a sorával együtt az „ÚtSzelvény indítása” gomb fölé került. A nyílt forráskódú kártya alján lévő APK letöltési link megszűnt, az Android alkalmazás a felső gombbal tölthető le. Az alkalmazás nem változott.
- **Kezdőlap (utszelveny.hu), Android alkalmazás gomb:** az „ÚtSzelvény indítása” gomb alatt új „Android alkalmazás letöltése” gomb (APK), alatta „Android alkalmazás: Android 8.0-tól”. A böngészőkről szóló sor az „ÚtSzelvény indítása” gomb alá került, „Támogatott böngészők” helyett „Ajánlott böngészők”. Az új gomb, mint a nyílt forráskódú kártya APK linkje, közvetlenül a legutóbbi stabil kiadás APK fájlját tölti le. Az alkalmazás nem változott.

## [1.4.0] – 2026-11-28
Stabil kiadás; az 1.3.0 óta a `main` ágra került változások együtt (a `main` ágon V1.3.0.1–V1.3.3.0 néven).
- **Android fejlesztői regisztráció:** az Android alkalmazásba (APK) bekerül a Google Android Developer Console fiókjához tartozó azonosító (`assets/adi-registration.properties`, forrása `android/adi-registration.properties`). A Google ezzel és az APK aláírásával ellenőrzi, hogy a `hu.szaszi.kozutszelveny` (stabil kulcs) és a `hu.szaszi.kozutszelveny.dev` (DEV kulcs) csomag a fejlesztőé, így az APK a Google 2027-es ellenőrzése után is ugyanúgy telepíthető marad. Az alkalmazás működése nem változik.
- **Android 16 (API 36) cél:** az Android alkalmazás a legújabb Android API-t célozza (Android Gradle plugin 8.13.2, Gradle 8.13). A legalacsonyabb támogatott változat továbbra is az Android 8.0.
- **Vissza gomb:** Android 13-tól az új rendszer-visszahívással működik, mert az Android 16 a 36-os API-t célzó alkalmazásoknak már nem küldi a régi vissza-eseményt. A viselkedés ugyanaz: előbb a legfelső réteg zárul be (fotónéző, beállítások, térképpanel, másik oldal), a Pozíció oldalon pedig az alkalmazás a háttérbe kerül.
- **Teljes képernyős megjelenítés (edge to edge), Android 11-től:** az oldal az állapotsor és a navigációs sáv mögé is kiér. A sávok magasságát az alkalmazás átadja az oldalnak (`--sat` / `--sab` CSS-változók), így a fejléc, az alsó menü és a gombok nem csúsznak a sávok alá; a billentyűzet megnyitásakor az oldal a billentyűzet fölött ér véget. A sávok ikonjai a témát követik. HUD módban a sávok rejtve vannak. Android 8–10-en minden a régi.
- **Adatvédelmi tájékoztató:** új oldal magyarul és angolul: https://utszelveny.hu/adatvedelem.html. Link a Névjegy → Adatvédelem részben, a kezdőlap láblécében és a README-ben.
- **Ha egyszer Google Playről települ az alkalmazás** (előkészítve, jelenleg nem használt): nincs GitHub-frissítéskeresés, a Névjegy → Frissítések sorában „Google Play” áll, és az „Ellenőrzés” gomb a Google Play oldalt nyitja meg. A Támogatás gomb és a támogatási felhívás minden változatban megmarad.
- **Fejlesztés:** minden build az APK mellett aláírt Android App Bundle-t (`.aab`) is készít, ugyanazzal a kulccsal és tanúsítvány-ellenőrzéssel (`.github/scripts/sign-aab.sh`); a GitHub Actions futás „Artifacts” részéből tölthető le, a kiadási oldalra nem kerül. A Google Play adatlap előkészített szövegei a `fastlane/metadata/android/` mappában vannak.
- **Szerzői jogi sor:** évtartomány az első megjelenés évétől (2026) az aktuális évig: idén „© 2026 Szászi Dániel”, 2027. január 1-jétől „© 2026–2027 Szászi Dániel” (a nyitóképernyőn, a Névjegyben és a kezdőlap láblécében). A szövegblokkban a `{years}` helyőrző adja a tartományt, a `{year}` az aktuális évet.
- **Szerzői jogi sor:** a „© 2026 Szászi Dániel” évszáma mostantól az aktuális év (a telefon órája szerint), így 2027. január 1-jétől „© 2027 Szászi Dániel” látszik: a nyitóképernyőn, a Névjegyben és a kezdőlap (utszelveny.hu) láblécében. A szövegblokkban a `{year}` helyőrző bármelyik szövegben az aktuális évet adja.
- **Névjegy → Frissítések:** a rövid állapot a „Frissítések” cím mellett áll: „Naprakész”, „Ellenőrzés…”, piros „Sikertelen” (eddig: „Nem sikerült ellenőrizni. Van internetkapcsolat?”), tesztváltozatban „Tesztváltozat” (eddig: „Tesztváltozat: itt nincs frissítéskeresés.”). Alatta, külön sorokban: „Ellenőrizve:” és a dátum; új verziónál „Új verzió érhető el:” és a verziószám az Android buildszámmal, pl. „V1.3.2.3 (1030203)”. Az „Ellenőrzés” gomb függőlegesen középen marad.
- **Szakasz adatai, „Kezelő” kártya:** a kezelő adatai külön kártyára kerültek az „Út” kártya alá: Vállalat (pl. Magyar Közút Nonprofit Zrt.), Igazgatóság, Mérnökség. Az „Út” kártyán a kategória, a pálya, a forgalmi irány és a szelvények maradtak.
- **A „Megye” sor megszűnt** a Szakasz adatai oldalon és a Pozíció oldal kezelő-kártyáján: a megyei igazgatóság áll helyette. A Pozíció oldali kártya címe „Kezelő” (eddig „Kezelő és illetékesség”), a sorai ugyanazok, mint a Szakasz adatai kártyáján (Vállalat, Igazgatóság, Mérnökség); a kapcsolója a beállításokban: „Kezelő: vállalat, igazgatóság, mérnökség”. A koncessziós társaságoknál továbbra sincs Igazgatóság sor.
- **CSV:** a mentett keresések CSV-jében a „Kezelő” oszlop helyén három oszlop áll: Vállalat, Megyei igazgatóság, Mérnökség; a „Megye” oszlop megmaradt. Szakasznál és több úton átmenő keresésnél az érintett összes vállalat, igazgatóság és mérnökség szerepel, vesszővel elválasztva. A mérések CSV-je a végén ugyanezt a három oszlopot kapta, a mérés útszakaszai alapján (úton kívüli mérésnél üresek).
- **Megyei igazgatóság és mérnökség (új NAP adat):** a Magyar Közút kibővítette a NAP „Közút neve, kategóriája és kezelője” adatcsomagját, így az alkalmazás a kezelő mellett mostantól minden útszakaszon megmutatja a **megyei igazgatóságot** (pl. Pest Megyei Igazgatóság) és a **mérnökséget** (pl. Kiskőrösi mérnökség) is. Két helyen látszik: a Szakasz adatai oldal „Út” részében (térképi koppintás → Adatok) és a Pozíció oldal „Kezelő és illetékesség” kártyáján, ebben a sorrendben: Kezelő, Igazgatóság, Mérnökség, Megye. A Mérnökség sor eddig is megvolt, de adat híján „nincs adat” állt benne.
- A koncessziós társaságok (MKIF, AKA / A-WAY, M6 Duna, M6 Tolna, Mecsek) szakaszain nincs megyei igazgatóság, ott az Igazgatóság sor nem jelenik meg, csak a mérnökség (autópálya-mérnökség). A „Megye” továbbra is az a megye, ahol az út fekszik; az igazgatóság ettől eltérhet (pl. az M0 budapesti szakaszain a Pest Megyei Igazgatóság).
- 9 szakaszon két mérnökség osztozik, és az adat nem tartalmazza, hol a határ közöttük: ott mindkettő neve megjelenik, egymás alatt.
- **Adatok:** adatállapot 2026. november 27. Csak a „Közút neve, kategóriája és kezelője” csomag változott; az úthálózat, a szelvények, a korlátozások, a hidak és a többi adat ugyanaz, mint eddig. Az alkalmazás mérete kb. 0,07 MB-tal nőtt.
- **Beállítások → Pozíció → Megjelenített részek:** a kártya kapcsolójának neve „Kezelő, igazgatóság, mérnökség, megye”.
- **Fejlesztés (`tools/adat/`):** az adatcsomag új mezői (`pkod`, `kszelv`, `vszelv`, `zkod`, `uzemm`, `mernokseg`) kötelezők. Az építés megáll, ha ismeretlen igazgatóságkód (`zkod`) érkezik, ha egy szakasz útja, pályája vagy szelvénye eltér az úthálózatétól, vagy ha egy szakaszhoz két kezelő vagy két igazgatóság tartozik. A változásjelentés (`compare.py`) és az alkalmazásszintű teszt (`apptest.py`) az igazgatóságot és a mérnökséget is összeveti; az `apptest.py` újra fut az oldal tartalombiztonsági szabálya (CSP) mellett. A kódból kikerült a kézzel tölthető, üres `MERNOKSEG` szabálylista.
- A támogatási felhívás „Most nem” után csak akkor jelenik meg újra, ha eltelt legalább egy hónap **és** az alkalmazást legalább 10-szer megnyitották azóta (eddig: három hónap). A „Támogatás” után továbbra is egy évig nem kérdez.
- A támogatási felhívás szövege: „…hogy továbbra is működjön és fejlődjön.”
- **Támogatási felhívás:** 2026. december 15-től az alkalmazás időnként, indítás után egy ablakban megkéri a rendszeres felhasználókat, hogy támogassák a fejlesztést („Tartsd életben az ÚtSzelvényt!”). Csak annak jelenik meg, aki legalább 5 különböző napon használta az alkalmazást, legfeljebb háromhavonta egyszer, és soha nem menet közben (5 km/h felett), HUD módban, más ablak fölött, vagy ha ugyanabban az indításban már megjelent a frissítési ablak. A „Támogatás” megnyitja a Revolut oldalt (ugyanaz, mint a Névjegyben), és egy évig nem kérdez újra; a „Most nem” három hónapig. Semmi nem lesz zárolva, és a támogatás továbbra is önkéntes. A fejlesztői (DEV) és teszt változatokban a dátum és a napok száma nem számít, hogy ki lehessen próbálni.
- **Frissítési ablak:** megszűnt a „Kihagyom ezt a verziót” gomb, így minden új verziót felajánl, amíg nincs telepítve; a „Később” után nagyjából egy nap múlva kérdez újra.
- **Térkép, átkelési szakaszok:** Z8-as és annál kisebb nagyításnál (ahogy a méretarány-sáv mutatja) a piros sáv nem jelenik meg, akkor sem, ha a kapcsoló be van kapcsolva; Z9-től látszik.
- **Névjegy → Frissítések:** az „Ellenőrizve:” és a dátum külön sorba került a „Naprakész” alá.
- **Frissítéskeresés a fejlesztői változatban:** a https://utszelveny.hu/dev/ oldal és az „ÚtSzelvény DEV” APK mostantól ugyanúgy szól, ha új verzió érhető el, mint a stabil kiadás, csak a `main` ág új verzióit figyeli: a dev oldal a „Frissítés” gombra azonnal betölti az új változatot, a DEV alkalmazás megnyitja az új DEV APK letöltését (`apk-latest`), amely a meglévő DEV alkalmazásra települ. Az „Újdonságok” a `main` változásnaplóját nyitja meg. A DEV alkalmazás legfeljebb óránként kérdezi a GitHubot (a stabil naponta egyszer), a dev oldal minden indításkor a saját szerverét. Kapcsoló és kézi ellenőrzés ugyanott: Beállítások → Általános → Frissítések, Névjegy → Frissítések. A teszt ágak oldalain és teszt APK-iban továbbra sincs frissítéskeresés.
- A DEV alkalmazás csak ettől a változattól kezdve keres frissítést: a V1.3.1.1 DEV APK-t egyszer még kézzel kell telepíteni.
- **Térkép, átkelési szakaszok:** új kapcsoló a Beállítások → Térkép → Utak csoportban, az „Utak vonalvastagsága” után: „Átkelési szakaszok a térképen”. Bekapcsolva a térkép halvány piros sávval jelöli az utak vonala alatt azokat a szakaszokat, ahol az út lakott területen halad át (NAP adat, ugyanaz, amelyből a sebességkorlát-kártya az átkelési szakaszt és a településtáblát mutatja). Kisebb nagyításnál a sáv fele olyan széles, hogy ne legyen túl feltűnő. A kerékpárutakon nincs jelölés. Alapból kikapcsolva; új adatot nem igényel, az alkalmazás mérete nem nő.
- **Frissítés, „Újdonságok”:** az új verzióról szóló ablakban az „Újdonságok” hivatkozás mostantól a változásnaplót nyitja meg (az adott kiadás szerinti állapotában, így az új verzió változásai állnak legfelül), nem a GitHub kiadási oldalát. Azoknál lép életbe, akik már ezt a változatot használják: a V1.3.0 a következő stabil kiadásnál még a kiadási oldalt nyitja meg.
- **Verziószámok:** minden módosítás saját, négytagú verziószámot kap (részletek a napló elején). Az Android belső verziókódja (versionCode) mostantól verziótagonként két számjegy (V1.3.0.1 → 1030001; eddig tagonként egy, V1.3.0 → 1300), így egy tag 99-ig mehet. Az új kódok mind nagyobbak a korábbiaknál, a frissítés ugyanúgy települ. A `tools/verzio.py` a README verziósorát is ellenőrzi és átírja.

## [1.3.0] – 2026-11-26
Stabil kiadás; az 1.2.0 óta a `main` ágra került változások együtt (a `main` ágon eddig V1.2.1 és V1.2.2 néven).
- **Android build, az aláíró kulcs ellenőrzése:** aláírás után a build ellenőrzi, hogy az APK-t a várt tanúsítvány írta-e alá (stabil kiadásnál az eddigi stabil kiadásoké, DEV buildnél a DEV kulcsé). Eltérő kulcsnál a futás hibával leáll, és semmi nem kerül közzétételre, így nem jelenhet meg olyan stabil APK, amely nem telepíthető a már telepített alkalmazásra.
- **Alsó menü keskeny kijelzőn / nagy betűmérettel:** a menü eddig rögzített méretű volt (kb. 390 képpont széles kijelző kellett hozzá), ezért keskenyebb telefonon, illetve nagyra állított Android „Megjelenítési méret” vagy betűméret mellett az utolsó gomb (Fotó) részben vagy teljesen kilógott, és a Fotó oldalt nem lehetett megnyitni. Mostantól a menü mindig elfér: ha szűk a hely, először a gombok közti távolság csökken, ha így sem fér ki, a kiválasztott oldal neve nem jelenik meg, csak az ikonok. Széles kijelzőn (pl. Pixel 7 Pro) nincs változás.
- **Fotó, sebesség:** a kép JPEG-kódolása külön háttérszálon (worker) fut. Eddig a böngészőmotor az oldal „üresjáratára” várt vele, ami az Android alkalmazásban kiszámíthatatlanul jön: a fotó hol azonnal, hol csak másodpercek múlva készült el („Gyors” és „Legjobb” minőségnél is). A mentés külön sorban megy, így egy lassabb mentés nem tartja fel a következő fotó feldolgozását.
- **Keresés, alapértelmezett név:** osztott pályás úton a mentett keresés neve a pálya betűjelével végződik, zárójel nélkül: „M1 · 12+000 J” vagy „… B” (eddig „(jobb)” / „(bal)”). A korábban mentett, át nem nevezett keresések neve is átáll.
- **Térkép, koppintott pont mentése:** a koppintott útpont buborékjában a „Mentés” már nem vált át a Keresés oldalra: a pont a térképen marad, kiválasztva, a saját buborékjával (Elrejtés / Törlés / Részletek). A Keresés oldali kártyája a „Részletek” gombbal nyílik meg.
- **Koppintás gyors húzás után (képnézegető, térkép):** egy gyors lapozás vagy térképhúzás után az első koppintás (pl. a nézegető alsó gombjain vagy a térkép gombjain) akár egy másodpercig sem reagált: a böngésző a lendületes húzás „megállításának” vette, és elnyelte. Most azonnal reagál.
- **Fotó, képnézegető:** a nézegető és a bélyegkép a nagy fotók képernyő méretű másolatát mutatja (a mentett kép továbbra is a teljes felbontású), így lapozáskor nem a teljes, 12 megapixeles kép töltődik be.
- **Mérés, gombok:** mérés közben a „Pont rögzítése” és a „Leállítás” gomb nem nyel el koppintást. Eddig a kártya másodpercenként újrarajzolódott, és ha ez épp a koppintás közben történt, a koppintás elveszett (hosszabb nyomásnál mindig).
- **Pozíció, ⇄ útválasztó:** a közeli utak gombjai menet közben is biztosan reagálnak (a szelvény változásakor eddig újrarajzolódtak, és a koppintás elveszhetett).
- **Fotó:** 40 fotó felett sem vész el mentetlen kép: a listából csak a már mentett, legrégebbi fotók kerülnek ki. Ha a mentetlen fotók száma 40 fölé nő, az üzenet szól, hogy mentsd őket.
- **Mentés, megtelt tárhely:** ha a méréseket, kereséseket vagy beállításokat nem sikerül menteni (megtelt az alkalmazás tárhelye), piros üzenet jelez; eddig a hiba csendben elveszett, és újraindítás után hiányzott az adat.
- **Térkép, régebbi telefonok:** iOS 15-ön és régi Android WebView-ban a térkép nem áll le a korlátozott hidaknál és a buszmegállóknál (egy újabb rajzolófüggvény hiányzott ezekből a böngészőkből).
- **GNSS indításkor:** ha kikapcsolod a GNSS-t, a következő indításkor is kikapcsolva marad (eddig bekapcsolt, ha a helyadat engedélyezve volt). A letiltott helyadat már nem jegyződik meg kikapcsolásként: engedélyezése után a következő indításkor a GNSS magától elindul.
- **HUD, sebességtúllépés:** ugyanaz a jelzés, mint a Pozíció kártyán: 5 km/h túllépéstől narancssárga, 10 km/h-tól piros a sebesség, és a „Túllépés jelzése színnel” kapcsoló a HUD-ra is vonatkozik (eddig 3 km/h-tól, kapcsoló nélkül).
- **Firefox figyelmeztetés:** a „Megértettem” gombbal bezárható, és utána ebben a böngészőben nem jelenik meg újra.
- **Android, hozzávetőleges helyadat:** ha az alkalmazás csak hozzávetőleges helyet kap (Android 12-től választható), a Pozíció oldal tetején figyelmeztetés jelenik meg „Pontos hely engedélyezése” és „Megértettem” gombbal.
- **Szövegek:** az Android alkalmazás üzenetei (mentési hibák, mappaválasztó, megosztás) és néhány eddig a kódba írt szöveg (pl. „mp / perc / óra”, „offline”) is a szövegek blokkjába került, a szovegek.html-ben szerkeszthető.
- **Fejlesztés:** `tools/verzio.py` – a verziószám minden helyen egyezik-e (és egy paranccsal mindenhol átírható); a stabil kiadás címkéjét is ellenőrzi. Új „Checks” munkafolyamat minden feltöltéskor: szövegek, verziószámok és böngészős füstteszt (`tools/smoke_test.py`). Az APK-építés egy újabb feltöltésnél leállítja a még futó régit, és csak dokumentációt érintő feltöltésnél nem épül APK és weboldal. Takarítás: a régi térképbeállító panel és néhány nem használt függvény törölve, az SVG ikonok dupla attribútumai javítva, a buszmegálló-jelek gyorsabb rajzolása (ugyanúgy néznek ki).
- **Fotó, mentés helye (Android):** az alapértelmezett mappa mostantól a DCIM / ÚtSzelvény (a kamera mappája mellett), és ez áll a lista elején; a Képek / ÚtSzelvény a második, az egyéni mappa választása megmaradt. Aki már módosított valamit a beállításokban, annál a korábbi választás (Képek / ÚtSzelvény) marad, egy koppintással átállítható.
- **Térkép → Részletek → Vissza:** ha a térképi buborék „Részletek” gombja nyitja meg a Mérés vagy a Keresés oldalt, a Vissza (Android vissza gomb, böngésző vissza, Esc) a térképre visz vissza, nyitva hagyott buborékkal, nem a Pozíció oldalra.
- **Térkép, keresések:** kiválasztás nélkül a keresések csak a vonalukat (szakasz) vagy a tűjüket (pont) és a címkéjüket mutatják; a kezdő- és végpont (K, V), a másik pálya pontja, valamint a koordinátás keresés célkeresztje és szaggatott vonala az útig csak a kiválasztott keresésnél (a címkére koppintva, nyitott buborékkal) látszik.
- **Térkép, mentett mérések:** a pontok (K, P1, P2…, V) csak a kiválasztott (megnyitott buborékú) mérésnél és a folyamatban lévő mérésnél látszanak; a többi mentett mérésnél csak a színes vonal és a címke.
- **Adatfrissítés egy lépésben (`tools/adat/`):** az úthálózati adatokat (út- és szakaszadatok, szelvényezés, sebességkorlátozás, lakott területi szakaszok és településnevek, hidak, tehergépjármű-korlátozások, sávok, burkolat, forgalom, azonosítópontok, egyirányú útpályák, buszmegállók) mostantól egyetlen program állítja elő a NAP-ból letöltött 13 fájlból, ellenőrzésekkel (hiányos letöltés, ismeretlen kód vagy útszám, hirtelen adatvesztés esetén leáll) és összehasonlító jelentéssel; a korábbi három importáló program beleolvadt. Az első futás a jelenlegi adatokat állította elő újra (a NAP adatai november 16. óta nem változtak); 20 000 véletlen helyen próbálva 2 helyen tér el a szelvény (9 m és 3 m), 1 helyen a településnév; egy szelvényjel nélküli kerékpárúton (95001) a km-szelvény legfeljebb 43 m-rel máshová esik. **Névjegy:** az adatállapot napra pontosan, az adatokból („2026. november 24.”).
- **Térkép, saját sebesség:** menet közben a bal alsó sebességkorlát-tábla fölött egy kis körben a GNSS szerinti sebesség (csak a szám), a táblával egy függőleges vonalban, kissé a tábla mögé csúsztatva; 5 km/h túllépéstől narancssárga, 10 km/h-tól piros, mint a Pozíció oldal sebességkorlát kártyáján (Beállítások → Pozíció → Sebességkorlát kapcsoló). A Térkép → Nézet kapcsoló neve „Sebességkorlát, helységnévtábla, sebesség”.
- **Térkép, pont illesztése az útra:** koppintáskor és a térképi mérés pontjainál a pont az ujjad melletti legközelebbi útra kerül (kb. 40 képpontos körzetben, nagyítástól függetlenül), így nem kell pontosan az út vonalát eltalálni. Csak a térképen az adott nagyításon látható utak közül választ: kicsinyített térképen, ahol csak a főutak látszanak, a pont nem kerül egy közelebbi, de nem látható 4–5 számjegyű útra (ez kikapcsolt illesztésnél is így van). A jelölő, a koordináták, az Utcakép és a Szakasz adatai is az út pontját használják. Eddig közepes nagyításon csak néhány képpontra az úttól lehetett koppintani. Kapcsoló: Beállítások → Térkép → Koppintás → „Pont illesztése a legközelebbi útra” (alapból be; kikapcsolva a korábbi működés).
- **ÚtSzelvény DEV ikon:** a `main` ág és a teszt ágak APK-ja (ÚtSzelvény DEV) saját ikont kapott: piros keret, a KM tábla helyén „DEV” felirat, így a telefonon könnyű megkülönböztetni a rendes alkalmazástól (`android/app/src/dev/res/`). A stabil kiadás ikonja nem változik.
- **CSV export, ékezetek:** a Google Táblázatok (Sheets) Androidon eddig nyugat-európai kódolásúnak nézte a mentett CSV fájlt, ezért az ékezetes betűk elromlottak („NÃ©v”). A fájl elején mostantól egy láthatatlan jel is van, amiből a Táblázatok is felismeri az UTF-8 kódolást; az Excel ugyanúgy jól olvassa. A vágólapra másolt szövegben ezek a jelek nincsenek benne.
- **Biztonság (biztonsági audit, L3–L5, L7, I1–I3, I5):** a webalkalmazás tartalombiztonsági szabályt (Content Security Policy) kapott: az oldal csak a saját címéről, a két térképszerverről (OpenStreetMap, Esri) és a GitHub frissítéskereséséről tölthet be vagy kérdezhet le bármit, így egy esetleges jövőbeli hiba sem küldhetne el adatot máshová. A frissítéskeresés csak az ÚtSzelvény GitHub oldalára mutató linket fogad el. Az Android alkalmazás a helyadatot csak a saját oldalának adja (mint a kamerát), és egy megnyithatatlan link sem zárja be. A CSV exportban az =, +, -, @ jellel kezdődő neveket aposztróf előzi meg, hogy az Excel ne képletként futtassa (a számok, pl. „-12”, számok maradnak). A szövegszerkesztő (szovegek.html) a letöltött szövegblokkban nem hagy lezáró script címkét, ami elronthatná az alkalmazást. A teszt oldalak csak betűt, számot és . _ - jelet tartalmazó nevű ágakból készülnek. Új SECURITY.md (magyarul és angolul): hol lehet zártan jelezni biztonsági hibát.
- **Android, adatvédelem (biztonsági audit, L2):** az alkalmazás adatai (mentett mérések, keresések, beállítások) nem kerülnek bele a telefon Google biztonsági mentésébe, és telefoncserénél sem költöznek át az új készülékre (`android:allowBackup="false"`, `res/xml/data_extraction_rules.xml`), így az Adatvédelem szöveg („csak a készüléken tárolódnak”) az Android alkalmazásra is pontos. Telefoncsere vagy újratelepítés előtt a mérések CSV exporttal menthetők ki.
- **Android build, biztonság (biztonsági audit, M1):** a kiadási aláírókulcs csak a stabil kiadásokhoz (`V*` címke) kerül elő, egy külön, védett GitHub környezetből (`release`, a tulajdonos jóváhagyásával); a Gradle build és a külső GitHub Actions már nem látják a kulcsot (aláíratlan APK, külön aláíró lépés: `.github/scripts/sign-apk.sh`). A `main` ág (`apk-latest`) és a teszt ágak APK-ja mostantól külön alkalmazás, „ÚtSzelvény DEV” (`hu.szaszi.kozutszelveny.dev`): a rendes mellé települ, saját mentett adatokkal, frissítéskeresés nélkül, „DEV” / „TESZT” címkével, saját fejlesztői kulccsal aláírva. A GitHub Actions lépések a legújabb főverzióra frissítve és teljes commit SHA-ra rögzítve; a Dependabot havonta egy pull requestben javasolja a kisebb (nem főverziós) frissítésüket. A Gradle gyorsítótár a nyílt forráskódú („basic”) változat.
- **Keresés / Mérés beállítások:** a térképes felirat választójában „Útszám, szelvény” (eddig „Útszám, km+m”), a magyarázó szövegek is.
- **Átnevezés:** ha a mentett keresés vagy mérés új nevét üresen hagyod, visszakapja az alapértelmezett nevet: útszám és szelvény (pl. „6 · 162+030”, mérésnél „42 · 13+002 – 15+200”); az úthálózaton kívüli mérés megtartja a nevét.
- **Névjegy:** „Kapcsolat” nagy kezdőbetűvel. **Térkép beállítások:** a buszmegállók kapcsolója és csúszkája a Rétegek csoport végére került.
- **Kezdőlap, APK letöltés:** az „Android alkalmazás (APK) letöltése” link közvetlenül a legutóbbi stabil kiadás APK fájlját tölti le (eddig a kiadások oldalára vitt); minden új stabil kiadásnál magától frissül.
- **Térkép, nagyítási szint:** a bal felső méretarány buborékban a lépték előtt a nagyítási szint is látszik (pl. „Z16 | 50 m”); ugyanez a szám, amihez a hidak, a kilométerszelvények és a buszmegállók csúszkája viszonyít.
- **Buszmegállók a térképen az út mellett:** 15-ös nagyítástól a jel az út azon oldalán áll, ahol a megálló van (jobb / bal oldal a szelvényezés irányában), mint az OpenStreetMapen; az útközépi megállók az úton maradnak. 15 alatt az azonos nevű megálló két oldala egy jel az úton, 14 alatt pedig csak egy kis kék pont fehér alapon.
- **„ITT” felirat:** a hidak, a tehergépjármű-korlátozások, a buszmegállók és az azonosítópont távolságánál az „itt” helyett nagybetűs, félkövér „ITT”.
- **Új NAP adatok: egyirányú útpályák és autóbusz-megállóhelyek** (`tools/nap_egyiranyu_megallok.py`). A Szakasz adatai oldalon az Út részben új sor: „Forgalmi irány” (egyirányú a szelvényezés irányában / azzal szemben, vagy kétirányú); új „Autóbusz-megállóhelyek” rész az út 100 m-en belüli megállóival (név, oldal, szelvény, kiépítés; az azonos nevű megállók egy sorban, a távolság vagy „ITT” a név mellett). A térképen kis buszmegálló jelek; kapcsoló és nagyítási csúszka: Beállítások → Térkép → Rétegek (alapból ki, 16-os nagyítástól).
- **Térkép, széles képernyő:** böngészőben (760 px szélesség felett) a Térkép oldal kitölti az ablak teljes szélességét; a többi oldal továbbra is középen, telefonszélességben marad. Az alsó buborék és a térkép panelje középen, telefonszélességben marad.
- **Visszajelzés:** a Névjegy → Támogatás csoportban „kapcsolat” link a visszajelzes@utszelveny.hu címre (a levelezőalkalmazást nyitja meg); a kezdőlapon „Hibajelentés” gomb ugyanide.
- **Térkép:** menet közben (kb. 7 km/h felett, GNSS szerint) a térkép bal alsó sarkában kis sebességkorlát-tábla, átkelési szakaszon mellette a helységnévtábla; megálláskor 8 másodperc után eltűnik. Kapcsoló: Beállítások → Térkép → Nézet → „Sebességkorlát és helységnévtábla” (alapból be).
- **Térkép, címkék:** a kijelölt keresés vagy mérés címkéje feltűnőbb (nagyobb, a saját színével kitöltve, fehér kerettel), a szakasz vagy a nyomvonal vastagabb; a térkép más pontjára koppintva a kijelölés megszűnik (eddig megmaradt).
- **Címke a térképen:** új beállítás a Keresés és a Mérés fülön: a mentett keresések és mérések címkéje a térképen a nevük, vagy az útszám és a km+m (alapból: keresésnél útszám, mérésnél név, mint eddig).
- **GNSS mérés:** a mentett mérés részleteiben a „Legrosszabb pontosság” a mérésben felhasznált GNSS-pontok közül (az 50 m-nél pontatlanabb jeleket a mérés eddig is kihagyta).
- **Képernyő ébren tartása:** minden oldalon működik, amíg az alkalmazás nyitva van, a GNSS állapotától függetlenül; az Android alkalmazásban a kapcsoló ki is kapcsolja (eddig mindig ébren tartotta a kijelzőt).
- **Pozíció:** a sebességkorlát kártyán a sebesség buborék ugyanott áll, mint a fő kártyán a pontosság jelzése.
- **Fotó:** a „NINCS MENTVE” felirat a kép feldolgozása alatt is látszik, és halvány piros kitöltésű, piros keretes, lekerekített címke lett; a galéria ikon (és a kameraváltó gomb) középre került az exponáló gomb és a képernyő széle között.
- **Névjegy:** a Támogatás csoport az Alkalmazás alá került, a gomb felirata „Támogatás”; a frissítéseknél az ellenőrzés ideje évszámmal; az Adatok sorban a hidak száma is, a nagy számok ponttal tagolva (22.341 útszakasz); új adatvédelmi szöveg (Utcakép gomb).
- **Teszt oldalak és teszt APK-k:** angol útvonal, `utszelveny.hu/test/<ág>/` (eddig `teszt/<ág>/`), a teszt APK-k kiadása `apk-test-<ág>`, a fájlnév `UtSzelveny-test-…apk`.
- **Saját domain:** a weboldal új címe https://utszelveny.hu (a régi https://schafler55.github.io/utszelveny/ cím ide irányít át).
- **Kezdőlap:** új bemutató oldal a weboldal címén, nagy „ÚtSzelvény indítása” gombbal; a webalkalmazás az `app/` alá költözik.
  Az oldal háttere egy kitalált úthálózat (hidak, kereszteződések, kilométerszelvények, mint a térképen), görgetéskor lassabban mozog, mint az oldal.
  A régi címen telepített (kezdőképernyőre tett) webalkalmazás egyenesen az `app/` oldalt nyitja meg.

## [1.2.0] – 2026-11-22
Stabil kiadás; az 1.1.1–1.2.0 változásai együtt (közbenső stabil kiadások: 1.1.1 és 1.1.4).
- **Névjegy:** az ÚtSzelvény logó a név, a © és a forráskód sora mellett, balra.
- **Firefox:** nem támogatott. Androidon a Firefox csak ritkán frissíti a helyadatot, ezért a szelvény nem követi folyamatosan a haladást; Firefoxban a Pozíció oldal tetején megjegyzés jelzi ezt, és a Chrome-ot vagy az Android alkalmazást javasolja (Androidon egy gombbal Chrome-ban nyitható meg).
- **Pozíció, műholdkeresés:** új műhold ikon, a jel a műhold testéből indul (eddig a napelemtábla végéről); a keresést jelző kör egyenletesen forog (eddig másodpercenként újraindult és ugrált), a forgó ív lekerekített végű, és forgás közben nő, majd rövidül.
- **Indítókép:** éles logó (eddig a kis fejléc-logó felnagyítva, ezért homályos volt); a töltést jelző csík feljebb, a név alá került, alatta „Betöltés…” felirattal.
- README: ajánlott böngészők.
- **Sebességkorlát kártya:** a GNSS szerinti sebesség a kártya jobb felső sarkába került, buborékban, mint a fő kártyán a jelerősség (a szám félkövér, a „km/h” nem). Túllépésnél a kártya címével együtt narancssárga, illetve piros lesz. A GNSS kártya alsó sorában csak a frissítés ideje maradt.
- **Térkép:** új kapcsoló a 0 km-es szelvényekhez (Beállítások → Térkép → Rétegek → „0 km-es szelvények elrejtése”, a kilométerszelvények nagyítás-csúszkája alatt); alapból rejtve vannak.
- **GNSS mérés:** a mérés ideje a bal felső sarokból a megtett út fölé került, középre.
- **Indítási tájékoztató:** új „Kilépés” gomb bal oldalt (a zöld „Elfogadom” jobb oldalt marad), ha valaki nem fogadja el a használat feltételeit; világos témában halvány piros háttérrel és piros kerettel. Az Android alkalmazás bezárul; a weboldal bezárja a lapot, ha a böngésző engedi, különben jelzi, hogy a lap bezárható. Semmi nem mentődik, a GNSS nem indul el, és a tájékoztató a következő indításkor újra megjelenik.
- Névjegy → Támogatás: kis szövegmódosítás („a munkámat és a további fejlesztést”, az ÚtSzelvény név félkövér).
- README: új Pozíció kép – 42 Báránd, M0 kézi útválasztással több út közül, 2514 Emőd híd- és tehergépjármű-korlátozással.
- **Névjegy:** új „Támogatás” csoport rövid szöveggel és egy „Támogatás Revoluttal” gombbal (revolut.me/schafler55). A támogatás önkéntes, nem jár érte extra funkció. Az Adatvédelem szöveg megemlíti, hogy a gomb a Revolut oldalát nyitja meg.
- README: „Támogatás” szakasz; a GitHub oldalon „Sponsor” gomb (`.github/FUNDING.yml`).

## [1.1.0] – 2026-11-22 · [#20](https://github.com/schafler55/utszelveny/pull/20)
Stabil kiadás; az 1.0.1–1.1.0 változásai együtt (közbenső stabil kiadás: 1.0.1).
- **Frissítések:** indításkor az alkalmazás megnézi, megjelent-e új stabil verzió, és ha igen, egyszer megkérdezi: Frissítés / Később (Android: Kihagyom ezt a verziót is). A webalkalmazás a „Frissítés” gombra azonnal betölti az új verziót, a „Később” után a következő indításkor. Az Android alkalmazás megnyitja az új APK letöltését, amely a meglévőre telepíthető. A mentett adatok és a beállítások megmaradnak. Kapcsoló: Beállítások → Általános → Frissítések; kézi ellenőrzés és állapot a Névjegyben. Frissítés után egy rövid üzenet jelzi az új verziót.
- **Weboldal:** a https://schafler55.github.io/utszelveny/ cím mostantól a legutóbbi stabil kiadást mutatja (az APK-val azonos verzió), és egy új kiadás közzétételekor frissül. A `main` ág fejlesztői állapota a https://schafler55.github.io/utszelveny/dev/ címen érhető el, saját mentett adatokkal; a szövegek áttekintője is ide került (`dev/szovegek.html`).
- **Adatvédelem:** a Névjegy és a README megemlíti, hogy a frissítések keresésekor a GitHub látja az IP-címet.
- **Beállítások:** új elrendezés – minden fül csoportokba rendezve, zöld csoportcímekkel és kártyákkal; a „Kerékpárutak a térképen” a Térkép → Rétegek csoportba került; a fejlécben a logó, a név és a verzió a Névjegyet nyitja meg; egyforma csúszka-értékek; az „Indítási tájékoztató” gomb megszűnt (az első indításkor továbbra is megjelenik).
- **Új alapértékek:** téma Rendszer, aktuális út kiemelése Nincs, vonalvastagság ×1,5, kilométerszelvények a 15-ös nagyítástól, fotó koordináták Mindkettő, fotó minőség Gyors.
- **Fotó néző és törlés:** a fotók lapozhatók, mint egy galériában; a fájlnév és a gombok között színes buborék mutatja az állapotot: zöld „Mentve telefonra” vagy piros „Nincs még mentve” (felül csak a sorszám marad). A Fotó oldalon a galéria ikon közelebb került az exponáló gombhoz, és amíg van mentetlen fotó, piros „NINCS MENTVE” felirat látszik alatta. Törlés mindenhol egyformán: az első érintés pirosra váltja a gombot, a második 3 másodpercen belül töröl.
- **Sebességkorlát kártya:** ha a GNSS szerinti sebesség legalább 5 km/h-val a korlát fölött van, a kártya narancssárga, legalább 10 km/h-val fölötte piros lesz (ismeretlen haladási iránynál a két korlát közül a nagyobbhoz mérve)). Kapcsoló: Beállítások → Pozíció → Sebességkorlát → Túllépés jelzése színnel (alapból be).
- **Fotó néző:** lapozás után a gombok azonnal reagálnak: a már látott kép nem töltődik be újra, a következő kép a háttérben készül elő.
- **Indítási tájékoztató és Névjegy:** új licencmondat („Az alkalmazás GPL-3.0 licenc alapján, csak saját felelősségre használható!”, a második fele félkövér), egységes adatvédelmi szöveg (a tájékoztató a frissítések keresését is említi; az Android biztonsági mentésről szóló mondat kikerült), a vezetési figyelmeztetés a Névjegyben is félkövér. Mivel a tájékoztató szövege változott, frissítés után mindenkinek egyszer újra megjelenik.
- Szövegek: „Hidak / Kilométerszelvények megjelenítése a térképen”; a műholdkép rövidebb forrásmegjelölése a térképen (a Névjegyben marad a „Powered by Esri”).
- Android: a CSV-exportok közvetlenül a Letöltések mappába kerülnek (nem a Letöltések / ÚtSzelvény almappába).
- Fotó beállítások: a „DCIM / Camera” mappa megszűnt; aki ezt választotta, annak a fotói ismét a Képek / ÚtSzelvény mappába kerülnek.
- Szövegek: 38 felirat és magyarázat átfogalmazva, rövidítve (gondolatjelek helyett mondatok, felesleges részletek nélkül).
- Pozíció, GNSS kártya: a rendszer neve és a műholdszám között szóköz van („GPS 2/6”, „Galileo 8/9”).
- Térkép: a kilométerszelvények és a km-számok ugyanattól a nagyítástól jelennek meg és tűnnek el. A Beállítások → Térkép oldalon a „Km-számok ettől a nagyítástól” csúszka megszűnt, a „Kilométerszelvények ettől a nagyítástól” csúszka állítja mindkettőt.

## [1.0] – 2026-11-21 · [#18](https://github.com/schafler55/utszelveny/pull/18)
Első stabil kiadás; a 0.25.1 változásaival együtt.
- **Indítási tájékoztató:** az első indításkor egy ablak jelenik meg (az adatok tájékoztató jellegűek, nem hitelesek; vezetés közben ne kezeld; helyadat-használat; GPL-3.0, garancia nélkül). A GNSS csak az „Elfogadom” után indul, így a helyengedély kérése a magyarázat után jön. A Névjegyben az „Indítási tájékoztató” gombbal újra megnézhető.
- **Adatvédelem:** új szakasz a Névjegyben és a README-ben: mi marad a készüléken, és mit látnak a térképszolgáltatók.
- **Térkép:** a műholdkép forrásmegjelölése „Powered by Esri · © Esri, Maxar, Earthstar Geographics, GIS User Community” (az Esri előírása szerint). Az Android alkalmazás a térképcsempék kérésekor azonosítja magát (`UtSzelveny/1.0` a projekt címével), ahogy az OpenStreetMap csempeszabályzata előírja.
- **Android:** az APK a V1.0-tól saját, titkos kulccsal aláírt kiadási (release) változat; a nyilvános debug kulcs kikerült a tárolóból. **A béta APK-t a V1.0 telepítése előtt el kell távolítani**, ezzel a mentett mérések és keresések is törlődnek, ezért előtte érdemes CSV-be menteni őket.
- **Kiadás:** egy `v*` címke (pl. `v1.0`) stabil GitHub kiadást készít az APK-val; a README letöltési linkje (`releases/latest`) erre mutat. Az `apk-latest` továbbra is a `main` ág legfrissebb állapota.
- Verzió mindenhol V1.0 (a „Beta” jelzés megszűnt), versionCode 100.
- Térkép alapréteg választó (Beállítások → Térkép és a térkép panel): a négy előnézeti kép valódi térképrészlet ugyanarról a helyről (Báránd, 42-es főút és 4801-es út): Világos és Sötét az OpenStreetMap csempéiből, ugyanazzal a színszűrővel, mint a térkép; Műhold az Esri műholdképből; Ki csak az utakkal. Az utak a térkép színeivel (Műholdon sötét szegéllyel). A képek az alkalmazásba vannak építve (WebP, összesen ~48 KB, nagyjából annyi, mint a korábbi rajzok), offline is látszanak.
- README: új képernyőképek a V0.25-ből, a Pixel 7 Pro kijelzőjével megegyező méretben, valódi térkép-alapréteggel, és valódi, az alkalmazással készült fotók.

## [0.25] – 2026-11-21
- Fejlesztés: az alkalmazás összes szövege (címek, magyarázatok, gombfeliratok, üzenetek, hibaüzenetek, a fotó felirata, CSV-oszlopnevek, képernyőolvasó-címkék; 613 szöveg) egy helyre került: az `index.html` elején lévő szövegblokkba (`id="texts"`), képernyők szerint csoportosítva. A felület nem változott.
- Új oldal: **szovegek.html** – az összes szöveg képernyőnként, kereséssel; a szövegek ott átírhatók, a változások kimásolhatók vagy a módosított `index.html` letölthető.
- Tehergépjármű- és súlykorlátozó táblák a KRESZ táblák pontos másolataként (C-007, C-008, C-009, C-010, C-011, C-012, C-023, C-024; zóna: E-030): valósághű tehergépkocsi, pótkocsis szerelvény, tengely és narancs tábla; a szám egész része nagy, a tizedes és a „t” kisebb. A kerek táblák kerete a sebességkorlátozó tábláéval azonos.
- Csúszkák (Beállítások → Térkép és a térkép panel): csak a pöttyel állíthatók. A csúszka vonalára koppintás vagy onnan indított görgetés már nem változtatja meg az értéket, csak görget; a pötty érintési területe nagyobb lett.
- Ha a szövegblokk hibás (pl. hiányzó vessző), az alkalmazás akkor is elindul: a szövegek helyén a kulcsok látszanak, felül piros sor jelzi a hibát. A build (`tools/szovegek.py`) ellenőrzi a blokkot.

## [0.24] – 2026-11-21
A 0.23.1–0.23.6 közbenső változatok változásaival együtt.
- Keresés: új választó a Pont / Szakasz fölött: **Útszám / Koordináta**. Koordináta módban WGS84 („47.13285 19.41772”, vesszővel, É/K-val, fokkal, fok-perc(-mp) alakban is) vagy EOV („EOV 678089 198812”, „Y 678 089 X 198 812”) koordináta adható meg; a mező alatt látszik, mit ismert fel (a másik rendszerben is) és a legközelebbi út szelvénye a távolsággal. A „Saját” gomb a GNSS-pozíciót írja be. Szakasznál két koordináta: ha a két pont ugyanarra az útra esik, az út szakasza (mint az útszámos keresésnél); ha más-más útra, a térképi méréshez hasonlóan a legrövidebb útvonal az országos közúthálózaton, utanként a kezdő – záró szelvénnyel és hosszal („Több úton: 5, 52108”).
- A koordinátás keresések **limezöld** színűek a térképen (szakasz vonal, gombostű, a megadott pont célkereszttel és szaggatott vonallal az út pontjához), a mentett kártyán („Koordináta” / „Koord. szakasz”) és a buborékban; a részletekben a megadott koordináta és a távolság az úttól. CSV-ben a Megjegyzés oszlopban.
- Minden koordináta (GNSS kártya, térképi buborék, Adatok → Helyzet, utolsó ismert pozíció, mérések és keresések részletei) **hosszú nyomással vágólapra másolható**; értesítés: „WGS84 koordináta másolva” / „EOV koordináta másolva”. Csak a számok kerülnek a vágólapra (pl. „47.13285 19.41772”, „678089 198812”). Android: natív vágólap (`copyText`).
- Térkép: a kilométerszelvény nemcsak pont az úton, hanem egy rövid vonalka is az út mellé, a végén a km-számmal. Osztott pályán mindkét pálya kifelé mutat (egymástól el), osztatlan úton jobbra, kivéve ha 30 m-en belül egy másik út fut azon az oldalon.
- Új ikon a saját pozícióhoz: navigációs nyíl a térkép Követés gombján és a Keresés „Saját” gombján (zöld); a célkereszt csak a koordinátát jelöli (limezöld).
- Térkép: ahol egy országos út hídon halad át egy másik felett (pl. M1 az M7 felett), a híd felett haladó út a híd jelölése fölé rajzolódik; a keresett szakasz és a mérés vonala a hídon haladó úton a híd felett is látszik.
- Mérések színe: a GNSS mérés rózsaszín, a térképi mérés lila (a térképen, a kártyákon, a buborékban és a térképi mérés pontjain); a futó GNSS mérés továbbra is narancs.
- Fejlesztés: a kód megjegyzései angolul, az index.html elején angol szójegyzék a magyar szakkifejezésekhez (szelvény, pálya, átkelési szakasz…); a felület magyar marad.
- Beállítások → Térkép: „Kilométerszelvények a térképen” kapcsoló, „Kilométerszelvények ettől a nagyítástól” csúszka (11–18, alapból 14, mint eddig) és külön „Km-számok ettől a nagyítástól” csúszka (alapból 15); a km-szám csak ott látszik, ahol a szelvényjel is.
- Tehergépjármű- és súlykorlátozások kártya (Pozíció oldal és Adatok) a hídkártyával azonos elrendezésben: balra a táblák (új, fehér szegélyes, keskeny számú kivitel, mint a sebességkártyán) és alattuk a távolság („120 m”, „itt”), jobbra korlátozásonként félkövér piros felirat az értékkel piros chipben (pl. „Össztömeg-korlátozás [7,5 t]”), alatta a kivétel, majd a szelvénytartomány („még 400 m”, ha benne vagy).
- A tehergépkocsi össztömeg-korlátozása röviden „Össztömeg-korlátozás” (a tábla mutatja, hogy tehergépkocsira vonatkozik).
- Térkép alapréteg választó: valósághű előnézeti képek (kisváros utcákkal, házakkal, folyóval, erdővel és szántóval; a Világos és a Sötét kép ugyanazzal a színszűrővel készül, mint a valódi térképréteg, a Műhold légifotó-szerű). A „Szürke” réteg neve „Világos”.
- Térképi buborék: a WGS84 és az EOV koordináta egy sorban; a kezelő (pl. MKIF) nem jelenik meg benne; a „Részletek” gomb neve „Adatok”.
- A hidak alapból már a 14-es nagyítástól látszanak a térképen (eddig 15; a csúszkán beállított érték megmarad).
- Javítás: böngészőben az Utcakép gomb az ÚtSzelvény lapját is átvitte a Google Térképre; most csak új lapon nyílik meg, az ÚtSzelvény a helyén marad.
- Térképi buborék: rövidebb gombok, az ikon a felirat mellett; „Pont mentése” helyett „Mentés”.
- Térkép: a koppintott pont buborékában új középső gomb, **Utcakép**: megnyitja a Google Utcaképet a pontnál, az út menetirányába nézve (bal pályán az ellenkező irányba). Az Android alkalmazásban a Google Térkép alkalmazásban, böngészőben új lapon nyílik meg. A három gomb ikonja a felirat fölé került, hogy kiférjenek.
- Sebességkártya: kisebb helységnévtábla; a sebességkorlátozó táblának vékony fehér szegélye van (halvány körvonallal, hogy világos témán is látsszon), a számok keskenyebbek, mint az útszámtáblákon. A „KRESZ alapérték” / „Egyedi korlátozás” félkövér.
- Térkép, sötét alapréteg: a kerékpárutak a műholdképhez hasonló világos sárga színnel látszanak (eddig barna).
- Beállítások → Általános: új kapcsoló „Kerékpárutak a térképen”. Kikapcsolva a kerékpárutak és a rajtuk lévő hidak nem látszanak a térképen, és koppintással sem választhatók.
- Szakasz adatai → Forgalom: sorrend Egységjármű, Összes jármű, Nehéz motoros, Számlálóállomás.

## [0.23] – 2026-11-20
A 0.22.1–0.22.4 közbenső változatok változásaival együtt.
- Új NAP adat: Közúti azonosítópontok (17 114 pont – csomópontok, útvégek és más hálózati pontok hivatalos kóddal, pl. „C020001”). Beépítése: `tools/nap_azonositopontok.py`.
- Szakasz adatai: ha a koppintás egy azonosítópont közelében van, új „Azonosítópont” szakasz mutatja a kódot, a távolságot, és az ott találkozó összes utat útszám-táblával, mindegyiket a saját szelvényével (JOBB / BAL chippel osztott pályán) és nevével.
- Hidak kártya (Pozíció oldal) és a Részletek „Híd” szakasza egyforma soros elrendezést kapott: balra mindig a híd ikonja, alatta (a Pozíció oldalon) a távolság, pl. „150 m” vagy „itt”.
- Új, kéttónusú híd ikonok az alkalmazás színeivel: ugyanaz a híd, a zöld nyíl felfelé mutat a híd felett („Áthaladsz rajta”), lefelé a híd alatt („Alatta haladsz el”), mellette felfelé, ha a híd az út mellett van.
- A korlátozások félkövér piros szöveggel, soronként egy, az érték piros chipben (mint a JOBB / BAL), pl. „Össztömeg [40 t]”; a nagy táblaképek ebből a listából kikerültek.
- Ha egy út osztott pályás út (pl. autópálya) felett halad át, mindkét pálya megkapja a „Alatta haladsz el” hidat (eddig csak a hídhoz közelebbi pálya); a térképen a hídpálya mindkét pálya fölé ér.
- Térkép: a hidak hosszabbak, és méterben méreteződnek, így nagyításkor is megtartják hosszukat és arányukat.
- Beállítások → Térkép: csúszka, hogy melyik nagyítási szinttől látszanak a hidak (12–18, alapból 15).
- Térkép: a híd, amely alatt az út áthalad (pl. földúti híd az M44 felett), kitöltött hídpályaként jelenik meg az úton keresztben, a két pálya rekordja egy hídként; két országos út keresztezésénél a felső út alatt is hídpálya van, így látszik, mi halad felül.

## [0.22] – 2026-11-20
- Hidak a térképen nagyobb nagyításnál (térképi hídjel; kikapcsolható: Beállítások → Térkép). A korlátozott hidak sárgák a súly- vagy magasságkorláttal.
- Két országos út keresztezésénél az alkalmazás megkeresi, melyik út halad a hídon és melyik alatta (764 ilyen híd). A híd magasságkorlátja az alatta haladó úté: ott jelenik meg a térképen (↧), a Pozíció oldal hídkártyáján és a Részleteknél („Alatta haladsz el · M1 hídja”); a hídon haladók csak tájékoztatást kapnak („Alatta: 81106 …”).

## [0.21] – 2026-11-20
- Térkép: egy útra koppintva a buborékban két gomb: **Pont mentése** (a pont mentett keresés lesz, és megnyílik a Keresés oldalon) és **Részletek**.
- Új Szakasz adatai oldal: út (kategória, kezelő, megye, Mérnökség, pálya, szelvények), forgalmi sávok és burkolat, éves forgalom, sebességkorlát, belterület / külterület és település, a ponton lévő híd és az ott érvényes tehergépjármű-korlátozás, koordináták.

## [0.20] – 2026-11-20
A 0.19.1–0.19.5 közbenső változatok változásaival együtt.
- Új beépített NAP szakaszadatok az úthálózathoz: forgalmi sávok száma, burkolat típusa és szélessége, éves keresztmetszeti forgalom (2025). A felület még nem mutatja őket; egy későbbi verzióban a térképen koppintott szakasz részleteinél jelennek meg.
- Új eszköz: `tools/nap_szakaszadatok.py` – a NAP-ból letöltött fájlokból újra előállítja ezeket az adatokat.
- A GitHub-tároló új neve `schafler55/utszelveny`; a webalkalmazás címe https://schafler55.github.io/utszelveny/. A linkek (README, Névjegy, változásnapló) az új címre mutatnak. Az Android alkalmazás azonosítója nem változott, a frissítések ugyanúgy települnek.
- JOBB / BAL címkék függőlegesen a számok közepén (a keresési részletek nagy szelvénye mellett is).
- Mérések: a kezdet → vég nyíl vastagabb, nagyobb és a számok közepére igazítva (kártya, buborék, szakaszok).
- A Keresés oldal ugyanazzal az animációval nyílik meg, mint a Pozíció és a Mérés.
- Folyamatban lévő mérés: jobb felső sarokban a GNSS-pontosság jelzése (mint a Pozíció fő kártyáján), az eltelt idő a „Mérés folyamatban” alatt.
- Fotó: az elő- / hátlapi kamera váltó gomb kikapcsolva (a kód megmaradt).
- A félszélességű mezőkben „KEZDETE” a „KEZDET” helyett.
- Mentett térképi mérés: KEZDETE / VÉGE mezők; a pontok listájában zöld K, P1, P2 … és piros V jel, mint a térképen (a szakaszok is K→P1, P1→V).
- A kis JOBB / BAL címkék keskenyített felirattal: ugyanaz a félkövér betű 80%-os szélességre szűkítve, mint az útszámtáblákon (külön betűtípus nélkül). A Pozíció fő kártya címkéje nem változott.
- A kis JOBB / BAL címkék kisebbek, kitöltés nélkül, vékonyabb (1 px) zöld kerettel. A Pozíció fő kártya címkéje és a Keresés pályaválasztó gombja nem változott.
- JOBB / BAL címke: az alkalmazás zöld kiemelőszíne (halvány kitöltés, zöld keret), ugyanaz a betűtípus, mint mindenhol, a felirat függőlegesen középen. A beágyazott keskeny betűtípus és a hozzá tartozó forrásmegjelölés megszűnt.
- Egy betűcsalád az egész alkalmazásban (Roboto, ennek hiányában a rendszer betűtípusa): szövegek, szelvényszámok, térképi feliratok és táblák, fotóbélyegző – web és APK ugyanúgy.
- Mentett keresés részleteiből kikerült a „Pálya” sor (a JOBB / BAL a cím szelvénye mellett látszik).
- Mérés a térképen: mentés után a mérőeszköz alaphelyzetbe áll, alul a mentett mérés buborékja jelenik meg. A lerakott pontok és vonalak a mérések lila-rózsaszín színét kapják.
- Mérésnél JOBB / BAL címke, ha a mérés végig egy úton és ugyanazon a pályán van.

## [0.19] – 2026-11-20
A 0.18.1–0.18.2 közbenső változatok változásaival együtt.
- Jobb / bal pálya mindenhol egyformán: kis „JOBB” / „BAL” címke (halvány türkiz kitöltés, türkiz keret, keskeny félkövér betű) a km+m mellett – Pozíció fő kártya, térképi buborékok, mentett keresések, keresési részletek; a mérések Kezdet / Vége mezőiben a km alatti sorban. A Keresés pályaválasztó gombja ugyanilyen színű, „JOBB” / „BAL” felirattal.
- A címke betűtípusa beágyazott Roboto (legkeskenyebb szélesség, csak a szükséges betűk, ~5 KB), így minden telefonon ugyanúgy néz ki.
- Térkép: a rétegek gomb nem nyitja meg az alsó beállításpanelt, csak végiglépteti az alapréteget (Szürke → Sötét → Műhold → Ki), a választott réteg neve rövid ideig megjelenik. A többi térképbeállítás a Beállítások → Térkép fülön van.
- Az OpenStreetMap és az Esri forrásmegjelölése sima szöveg, nem link (a térképen és a Névjegyben).

## [0.18] – 2026-11-20
- Térkép: a mentett keresés és mérés „Térképen” gombja ugyanúgy működik – ráközelít, és alul egy közös buborékot mutat: név a keresés / mérés színében, útszámtábla + szelvény (szakasznál kezdet – vég, mérésnél kezdet → vég), az út neve vagy „Több úton: …”, hossz és dátum.
- A buborék gombjai: Elrejtés (ugyanaz a kapcsoló, mint a mentett listában), Törlés (megerősítéssel), Részletek (megnyitja a mentett kártyát kinyitva, kiemelve). Nem mentett keresés: Törlés és Mentés.
- A térkép tetején lévő címkék megszűntek; a térképi címkére koppintva is ez a buborék nyílik meg.

## [0.17] – 2026-11-20
A 0.16.1–0.16.10 közbenső változatok változásaival együtt.
- Világos téma: „Fehér kártyák” – fehér kártyák halványszürke háttéren, lágy árnyékkal; a mentett keresések és mérések mind külön fehér kártyák; sötétebb szövegek (címkék, dátumok, koordináták) a jobb olvashatóságért. Az Android állapot- és navigációs sáv színe is ehhez igazodik. A sötét téma nem változott.
- Térkép: az útszámtáblák helye nagyítás és húzás közben nem ugrál – a táblák az út mentén rögzített pontokon állnak, a már látható tábla a helyén marad (mérve kb. 8–12-szer kevesebb ugrás, eltűnés, felbukkanás).
- 4–5 jegyű útszámnál mindenhol szélesebb tábla (fő kártya, térképi buborékok, keresés, javaslatok), a szám ugyanakkora, mint a rövid útszámoknál.
- Térképi koppintás buborék: útszámtábla és szelvény egy sorban, alatta balra igazítva az út neve, a kezelő (pl. Magyar Közút Nonprofit Zrt.) és a két koordináta.
- Térkép: a koppintás utáni információs buborék útszámtáblával és szelvénnyel jelenik meg, mint a keresés eredménye; a WGS84 és az EOV koordináta külön sorban.
- GNSS kikapcsolásakor (Beállítások → Általános) a Pozíció fő kártyája „GNSS kikapcsolva” lesz (az utolsó ismert pozícióval), nem marad rajta az utolsó szelvény; a GNSS-kártyán „GNSS kikapcsolva a beállításokban” jelzés.
- Budapest kártya: „nem része az országos közúthálózatnak” kisbetűvel.
- A térkép felső címkéin az alkalmazás saját ikonjai (vonalzó, nagyító, bezárás) az emojik helyett; a mérés címkéje a térképi címkével azonos hosszt mutat.
- Térképi címkék: a koppintás után a telefon kattintása már nem az új oldalra esik (ez néha visszacsukta a megnyitott kártyát vagy levette a kiemelést, vagy egy mezőre esett).
- Keresés: sikeres keresés után az útszám- és szelvénymezők kiürülnek; mentés után a keresési eredmény kártyája eltűnik a Keresés oldalról (a keresés a mentett listában marad).
- Mentett mérések és keresések: nagyobb, jobban olvasható útszámtáblák.
- Térkép: a megjelenített mentett méréseknek is van címkéje (név · hossz) a kezdőpontnál, mint a kereséseknek; a szakaszkereséseknél mindig látszik a címke.
- A térképi címkére koppintva megnyílik a mentett keresés / mérés kártyája kinyitva, kiemelve; a felső címkéknél a név nyit, a ✕ zár.
- A mentett mérés / keresés kártyája lefelé nyílik ki, és záráskor felfelé húzódik vissza a kis kártyába.

## [0.16] – 2026-11-19 · [#14](https://github.com/schafler55/utszelveny/pull/14)
A 0.15.1 változat változásaival együtt.
- Gyorsabb térkép mentett keresések, mérések és fényudvar mellett is: az álló réteg (utak, kiemelés, keresett szakaszok, mérési nyomvonalak, km-kövek) egy háttérvászonra rajzolódik, és követés / húzás közben csak eltolódik.
- Az utak úttípusonként egy útvonallal rajzolódnak, csak a képernyőn lévő részük; a fényudvar egyetlen áttetsző vonal.
- Útszámtáblák, pozíciónyíl, koppintásjelölő: elmosott árnyék helyett olcsó, eltolt árnyék.
- Budapest kártya: „Fővárosi vagy kerületi helyi út, / Nem része az országos közúthálózatnak”.
- Mentett mérés: „GNSS mérés” (kötőjel nélkül).
- 4–5 jegyű útszámnál szélesebb, jobban olvasható tábla a mentett listákban.
- Mentett keresésnél is útszámtábla látszik; a mentett kártyák bárhol koppintva nyílnak.
- Névjegy: a copyright és a figyelmeztetés sorai külön sorban.

## [0.15] – 2026-11-19 · [#13](https://github.com/schafler55/utszelveny/pull/13)
- Budapest belterületén a fő kártya jelzi, hogy a fővárosi és kerületi utak nem részei az országos közúthálózatnak (a V0.14 csak a fejlesztési ágon létezett).
- Átkelési szakaszon a település neve (OpenStreetMap közigazgatási határok alapján), helységnévtábla a sebességkorlát mellett.
- Fotó: „‹település› belterület” a bélyegzőn átkelési szakaszon.
- Material 3 stílusú pozíciónyíl és koppintásjelölő a térképen.

## [0.13] – 2026-11-19 · [#12](https://github.com/schafler55/utszelveny/pull/12)
A 0.12.1–0.12.3 közbenső változatok változásaival együtt.
- Sima térképmozgás követéskor: a térkép és a nyíl a GNSS-frissítések között is folyamatosan halad.
- Lassú haladásnál és egyetlen kiugró irányértéknél nem fordul el a térkép.
- Térkép: a Követés gomb ugyanakkora, mint a többi térképgomb.
- CSV-export a mentett keresésekhez is; a CSV-gombok elrejthetők (Beállítások → Mérés / Keresés).
- Mentett mérés: egy elválasztó vonal a részletek felett, mint a keresésnél.

## [0.12] – 2026-11-19
A 0.11.1–0.11.3 közbenső változatok változásaival együtt.
- A mentett mérések és a mentett keresések közös kártyát és viselkedést kaptak.
- A WGS84 és az EOV koordináta külön sorban, sortörés nélkül.
- Mérés: a mentett mérések listája nem ugrál, átnevezésnél nem záródik be a billentyűzet.
- Általános: az alsó menü elrejtése görgetéskor kikapcsolható.

## [0.11] – 2026-11-19
A 0.10.1–0.10.3 közbenső változatok változásaival együtt.
- Gyorsabb fotózás: a képek sorban dolgozódnak fel, az exponáló gomb nem zár le.
- Választható mentési mappa az Android alkalmazásban (Képek, DCIM / ÚtSzelvény, DCIM / Camera vagy egyéni mappa).
- Névjegy: az Android versionCode zárójelben a verziószám mögött.
- Exponálás a hangerőgombokkal (és Bluetooth-os távkioldóval) az Android alkalmazásban.
- A HUD beállítási lap mindig látható, az Általános HUD-kapcsoló megszűnt.

## [0.10] – 2026-11-19 · [#11](https://github.com/schafler55/utszelveny/pull/11)
- HUD mód: tükrözött, nagy kontrasztú kép, hogy a műszerfalra fektetett telefon a szélvédőn tükröződjön.
- Új HUD és Keresés beállítási lap; a beállítások fülei 4 × 2 rácsban.

## [0.9] – 2026-11-19 · [#9](https://github.com/schafler55/utszelveny/pull/9), [#10](https://github.com/schafler55/utszelveny/pull/10)
A 0.8.1–0.8.5 közbenső változatok változásaival együtt.
- Új Keresés fül: pont vagy szakasz keresése útszám és km+m alapján, jobb / bal pálya váltóval.
- Mentett keresések és mentett mérések egyenként kapcsolóval a térképen; gyorsabb rajzolásuk.
- A „Vaku ki” ikon villáma egybefüggő vonal.
- A híd-, állapot- és vakuikonok is lekerekített, Material 3 stílusúak.
- Lekerekített Material 3 ikonok; a fejléc ikonja megnyitja a Névjegyet.
- Kevésbé lekerekített kamerakeret; enyhébb, magasabb színátmenet a navigáció alatt.
- Lebegő navigációs eszköztár animált feliratokkal és színátmenettel alatta.

## [0.8] – 2026-11-18 · [#7](https://github.com/schafler55/utszelveny/pull/7), [#8](https://github.com/schafler55/utszelveny/pull/8)
A 0.7.1–0.7.3 közbenső változatok változásaival együtt.
- Új Material 3 felület, választható világos téma, animált nyitóképernyő és animációk.
- Fotó: vaku gomb (Vaku ki / Vaku / Lámpa); a Vissza gomb lépésenként zár.
- Térkép: az aktuális út kiemelése saját színben (Vastagabb / Fényudvar / Nincs).
- „Térkép alapréteg” a „Háttértérkép” helyett.
- Mérés: a km+m a kezdő / jelenlegi dobozban marad.

## [0.7] – 2026-11-18 · [#6](https://github.com/schafler55/utszelveny/pull/6)
A 0.6.1–0.6.3 közbenső változatok változásaival együtt.
- „GNSS” a „GPS” helyett minden feliratban; WGS84 az alapértelmezett, új koordináta-formátum.
- A használt és látható műholdak rendszerenként a GNSS-kártyán (Android).
- Csípő-nagyításnál az ujjak közötti pont a helyén marad.
- Alkalmazásikon és verziószám a fejlécben.
- „Kézi útválasztás kikapcsolása” felirat; a NAP-megjegyzés rendesen elrejtve.

## [0.6] – 2026-11-18 · [#4](https://github.com/schafler55/utszelveny/pull/4), [#5](https://github.com/schafler55/utszelveny/pull/5)
A 0.5.1 változat változásaival együtt.
- Új Fotó oldal: útszám, km+m, dátum és idő a kép tetején kétsoros sávban, égtáj és EXIF-pozíció.
- A térképi mérés útvonala autópálya-csomópontokon át is működik.

## [0.5] – 2026-11-18 · [#3](https://github.com/schafler55/utszelveny/pull/3)
- Beállítások fülekkel, térkép-beállítások panel a térképen, mérés-beállítások.

## [0.4] – 2026-11-18 · [#2](https://github.com/schafler55/utszelveny/pull/2)
- Új Mérés oldal: GNSS-mérés szelvénnyel, több úton át szakaszokra bontva, mérés a térképen az úthálózat mentén.

## [0.3] – 2026-11-18 · [#1](https://github.com/schafler55/utszelveny/pull/1)
- Térkép-átdolgozás: műholdkép, menetirány szerinti forgatás, útszám-táblák a térképen.
- Minden fejlesztési ághoz teszt weboldal és teszt APK.

## [0.2] – 2026-11-18
- A verziószámozás újrakezdődött V0.2 Beta-tól (korábban V1.5.9), mert az alkalmazás még nem érte el az 1.0-t.

## Korábbi számozás (V1.x) – 2026-11-17 / 18
Az első két nap változatai az alkalmazásban még V1.4 – V1.5.9 Beta számot viseltek (a V1.5.7-ig KözútSzelvény néven);
a számozás a V0.2 Beta-val újrakezdődött. Hogy illeszkedjenek a mai számozás sorába, és ne lehessen összekeverni őket
a későbbi 1.x stabil kiadásokkal, ebben a naplóban egy 0-val az elejükön szerepelnek (V1.4 → 0.1.4, V1.5 → 0.1.5);
az eredeti verziószám a szakaszok első sorában áll.

## [0.1.5] – 2026-11-18
Eredeti verziószám: V1.5 – V1.5.9 Beta; e változatok változásai együtt (2026. november 17–18.).
- **Új név:** az alkalmazás neve ÚtSzelvény (korábban KözútSzelvény): a fejlécben, a böngésző címsorában, a webalkalmazás és az Android alkalmazás nevében, a README-ben és az APK fájlnevében (`UtSzelveny.apk`). Az Android csomagazonosító nem változott, így a frissítés a meglévő alkalmazásra települ, és a mentett beállítások megmaradnak.
- **Új alkalmazásikon:** kerek ikon sötét háttéren, zöld gyűrűvel: zöld „KM” útszámtábla, alatta jobbra kanyarodó út, az út szélén régi stílusú, felfelé keskenyedő, csúcsos tetejű kilométerkő „24” felirattal, halvány térképrács. Több lépésben készült el (először útszámtábla egy út fölött, majd a kanyar és a kilométerkő, végül a kő régi formája). Androidon adaptív és kerek ikon, a webalkalmazásnál 192 és 512 képpontos, valamint „maskable” ikon és favicon.
- **Fő kártya, útnév:** a szelvény alatt nincs „km” felirat. Az autópályák és autóutak nevében a „honnan – hová” rész külön, kisebb sorban, zárójelben áll (pl. „M30 autópálya” és alatta „(M3 - Tornyosnémeti)”); a csomóponti ágak nevében a „/x/” párok helyett „(x)” szerepel.
- **Útszámtábla:** az útszám a magyar útszámjelző tábla alakjában jelenik meg: egyenes oldalak, lapos V alakú alj, enyhén lekerekített sarkok, keskenyebb számok; az alsóbbrendű utak táblája ugyanilyen magas.
- **Hidak, osztott pályás utak:** a NAP hídadataiban az osztott pályás út feletti hidak csak az egyik pályán szerepelnek (513 a jobb, 5 a bal pályán). Mostantól a másik pályán is megjelennek, annál a szelvénynél, ahol az a híd alatt áthalad (a híd helyéből vetítve, 11–24 m-re), így mindkét irányban látszanak.
- **Hidak, ikonok:** három egyszerű, körvonalas ikon (áthaladsz rajta / áthaladsz alatta / az út mellett) a korábbi hat részletes piktogram helyett. A kerékpárutakon nyilvántartott gyaloghidak a kerékpárút saját hídjai, ezért az ott haladónak „Áthaladsz rajta” jelzéssel látszanak.
- **Hidak, rajta vagy alatta:** a hídlista megkülönbözteti azokat a hidakat, amelyeken áthaladsz, és azokat, amelyek alatt áthaladsz; korlátozás nélküli hídnál a híd típusát ikon jelzi (közúti híd, felüljáró, gyaloghíd, vadátjáró, közös vasúti híd). A „híd alatti” magasság- és szélességkorlátozás már nem jelenik meg a hídon haladónak; ahol a híd neve alapján országos közút halad alatta (5 eset), ott annál az útnál látszik.
- **Közeli utak:** a „közelben” címkék koppinthatók: a fő kijelzés átvált arra az útra, és egy címkével lehet visszatérni az automatikus útválasztáshoz.
- **Tehergépjármű- és súlykorlátozások:** új, kikapcsolható rész a NAP „Tehergépjárművekre vonatkozó korlátozások” adatcsomagjából (2808 rekord, 1881 összefüggő szakaszba vonva): az éppen érvényes korlátozások a hátralévő hosszal, a haladási irányban 3 km-en belül következők, KRESZ-szerű táblákkal és a kivételek szövegével.
- README: képernyőképek az alkalmazásból (valódi térképpel), az alkalmazásikon a cím fölött.

## [0.1.4] – 2026-11-17
Eredeti verziószám: V1.4 és V1.4.1 Beta. Az első feltöltés a GitHubra, KözútSzelvény néven.
- **Pozíció:** a telefon GPS-pozíciójából az aktuális út száma, neve és a szelvény (km+m), a NAP országos közúthálózati adataiból, internet nélkül. Címkék a pályáról, a közös szakaszról (ahol több út fut együtt) és a közeli utakról (útszám, szelvény, távolság). GPS nélkül „GPS kikapcsolva” kártya indítógombbal és az utolsó ismert pozícióval.
- **Sebességkorlát:** az érvényes sebességkorlát táblával, belterület / külterület jelzéssel (lakott területi átkelési szakasz vagy külsőségi szakasz); ahol nincs egyedi korlátozás, a KRESZ szerinti alapérték.
- **Hidak:** a közeli hidak és út feletti akadályok, súly- és magasságkorlátozással.
- **GPS és koordináták:** WGS84 és EOV koordináta (váltható), GPS-pontosság.
- **Kezelő:** az út kezelője és a megye.
- **Térkép:** az országos közúthálózat térképe internet nélkül, a saját pozícióval és követéssel; OpenStreetMap háttértérkép internetkapcsolattal (szürke, sötét vagy kikapcsolva); a térképre koppintva az adott pont útja és szelvénye.
- **Beállítások:** GPS indítása, képernyő ébren tartása, kerékpárutak kihagyása, háttértérkép, az utak vonalvastagsága, útnév mutatása; a sebességkorlát, a hidak, a GPS és koordináták, valamint a kezelő része külön ki- és bekapcsolható; kézi pozíció megadása WGS84 vagy EOV koordinátával (teszteléshez).
- **Telepíthető webalkalmazás** (PWA), amely az első betöltés után internet nélkül is működik; **Android alkalmazás** ugyanazzal az `index.html`-lel, az APK-t a GitHub minden `main` ágra kerülő feltöltéskor megépíti.
- Névjegy: hivatkozás a GitHub-forráskódra; licenc: GPL-3.0.
