---
name: blender-roblox-izgled
description: Koristi kad u Blenderu praviš likove, svet, boje i svetlo za Roblox-stil Short, da izgled bude čist, šaren i pun kao kod Goopie klipova, i za proveru slike pre animacije.
---

# Izgled sveta i likova u Blenderu (Roblox stil)

Izvedeno 12.12.2026 iz kadrova 3 Goopie klipa u punoj rezoluciji (`istrazivanje/goopie-kadrovi/puni/A.jpg`, `B.jpg`). Goopie prema svom sajtu (blockstorydojo.com) radi u Blenderu, a lik prvo dizajnira kao sliku pa ga pretvara u 3D. Podešavanja u odeljku 5a su proverena na našem demou. Katalog delova u 5c je preuzet iz skilla roblox-shorts-skill-suite (MIT). Svaka scena se i dalje proverava slikom pre animacije (odeljak 7).

Za režiju i pokret koristi skill `zive-roblox-animacije`.

## 1. Zašto njegovo izgleda dobro (pet stvari koje se vide na svakom kadru)

1. Sve ivice su blago zaobljene, pa hvataju svetlo. Nema oštrih kocki.
2. Boje su čiste i jake, bez sive i bez prljavih tekstura.
3. Senke su meke i plavkaste, nikad crne.
4. Scena je puna do horizonta, nigde praznog poda ni praznog neba.
5. Svaka površina ima krupnu, čitljivu šaru (cigla, crep, kaldrma, daska).

## 2. Lik

- Blokovi kao Roblox R6 (glava, trup, dve ruke, dve noge), ali sa bevelom na svim ivicama. Trup i udovi blago šire nadole.
- Materijal je glatka plastika: jedna čista boja, blagi sjaj, mekani odsjaj svetla. Bez tekstura tkanine.
- Odeća je boja plus jedan veliki znak na grudima (zvezda u krugu, slovo). Kaiš i bele patike sa crvenim đonom kao detalj.
- Lice je crtež na glavi: krupne oči sa tamnom ivicom, obrve kao zasebne crte, mala usta. Napravi set izraza koji se menja (neutralno, iznenađeno, umorno, ljuto, osmeh sa zatvorenim očima, otvorena usta).
- Kosa ili kapa je krupan, jednostavan 3D oblik, malo sjajniji od tela.
- Glavni lik ima jednu jaku boju koju niko drugi u kadru ne nosi (plava majica, ili crvena kapa).
- Sporedni likovi: isti model, drugi kostim i boja kože ili kose. Kostim odmah govori ulogu.
- Prvo napravi sliku lika i daj je autoru na odobrenje, pa tek onda 3D.

## 3. Svet

- Gradi od modula: 4–6 tipova kuća, pa ih umnoži sa različitim bojama fasade, krova i kapaka. Tako nastane grad od stotina kuća.
- Svaka kuća ima: fasadu u pastelnoj boji, krov u jakoj boji sa šarom crepa, bele okvire prozora, kapke u kontrastnoj boji, vrata u trećoj boji.
- Sitni rekviziti u svakom kadru: klupa, ulična lampa, cveće, žbun, drvo iz zaobljenih grudvi, auto, bicikl, zastavice, ograda, saksija.
- Pod ima krupnu šaru: kaldrma, cigla, daske, šahovske pločice. Nikad ravna jednobojna ploča.
- Enterijer: grede na plafonu, zid od cigle, viseća lampa, police sa stvarima, tepih sa šarom.
- Voda je ravna tirkizna površina sa belim krugovima talasa, bez realistične simulacije.
- Daleki plan postoji uvek: brda, još kuća, šuma, oblaci. Horizont nije prazna linija.

## 4. Boje

- Osnovna paleta: crvena, plava, žuta, zelena u punoj zasićenosti, plus pastelne varijante (roze, tirkiz, lila, svetlo žuta) i bela za okvire.
- Jedna scena ima 3–4 glavne boje. Ne sve boje odjednom na istom objektu.
- Nema sive osim asfalta. Nema braon osim drveta i cigle.
- Nebo je jako plavo sa prelazom ka svetlijem na horizontu i belim oblacima iz grudvi.
- Raspoloženje: tužno ili strašno znači plavo-siva magla preko cele scene i tamnije nebo. Zalazak znači narandžasto-ljubičasto nebo.

## 5. Svetlo i render (šta se vidi kod Goopija)

- Jedno jako sunce sa strane i odozgo, toplo bele boje, sa mekom senkom.
- Jako plavo ambijentalno svetlo neba koje puni senke. Senka treba da bude tamnija nijansa iste boje, ne crna.
- Slika je svetla: ništa u kadru nije tamnije od srednje sive osim u noćnim scenama.
- Blagi sjaj (bloom) na svetlim i svetlećim delovima, blaga izmaglica u daljini.
- Zamućenje pokreta uključeno za brze letove kamere.
- Brz render bez šuma (EEVEE stil), bez realističnih refleksija.
- Kamera: širok ugao, nisko, blizu lika. Detalji su u skillu za animacije.
- Izlaz 1080×1920, 30 fps.

## 5a. Proverena Blender podešavanja (iz našeg demoa `demo/crack_demo_10s.mp4`, 13.12.2026)

Ovo više nije tumačenje: ovim vrednostima je napravljen demo i slika izgleda kao referenca. Ceo kod scene je u `blender-roblox-izgled/primer_scene.py` i služi kao početni šablon.

- Blender 5.3 kao Python modul (`pip install bpy`), render Cycles na procesoru: 14 uzoraka, OpenImageDenoise, najviše 3 odbijanja. Oko 7 s po kadru na 4 jezgra za 720×1280.
- View Transform **Standard** (ne AgX ni Filmic). Sa AgX boje izblede i to je najčešći razlog što slika "ne ispadne".
- Nebo: prelaz od `#bfe6ff` na horizontu do `#1466ea` gore, jačina 1,15. Ono daje plavkaste senke.
- Sunce: jačina 3,6, ugao 9° (meka senka), toplo bela boja, nagnuto oko 52° od vertikale.
- Svaki blok ima Bevel modifikator (3 segmenta) i Weighted Normal. Širine: telo lika 0,06–0,07, glava 0,14, kuća 0,08, sitni delovi 0,02–0,04.
- Materijal: Principled BSDF, samo boja i Roughness 0,35–0,45 za plastiku, 0,6–0,8 za travu i put. Bez tekstura slika.
- Oblaci: grupe od 5 spljoštenih kugli, bele, sa malo emisije (0,25) da ne posive.
- Kamera: žiža 13–24 mm, visina 0,35–1,3 m, uvek mali nagib (roll 4–7°). Svaki kadar ima pomeranje od početne do krajnje tačke.
- Sve animacije na LINEAR interpolaciji, sa držanjem poze preko duplih ključeva. Rez je skok kamere između dve susedne sličice.

## 5b. Mere i građa lika (naš Blender lik)

- Stud = 0,45 m. Trup 0,9 × 0,46 × 0,9, ruka i noga 0,44 × 0,44 × 0,9, glava 0,66 × 0,62 × 0,62. Ukupno oko 2,4 m.
- Zglobovi su prazni objekti (empty): kuk na 0,9 m nosi trup, ruke i glavu, pa se celo telo može nagnuti i spljoštiti. Rame je na vrhu trupa, noge vise sa kuka.
- Lice je geometrija, ne slika: dva tamna spljoštena oka sa belim sjajem, dve obrve koje se rotiraju i pomeraju, usta kao tamna pločica koja se širi i otvara. Izrazi su samo brojevi: (ugao obrva, visina obrva, širina usta, otvor usta, veličina oka).
- Kosa: 4–6 zaobljenih blokova (kapa, potiljak, zulufi, šiške). Kapuljača i džep kao dodatni blokovi na trupu.
- Brojač novca iznad glave: crna pločica sa belom ivicom i tekstom, sa ograničenjem Copy Rotation ka kameri da uvek gleda u gledaoca.

## 5c. Katalog delova (preuzeto iz roblox-shorts-skill-suite, MIT licenca, © 2026 MyLisaAi and contributors)

Koristi kao meni kad praviš novog lika ili mesto. Imena su njihova, mi ih gradimo u Blenderu.

**Koža:** prirodne `#d3ab88`, `#e6c3a5`, `#b98b68`, `#8a6248`, ili boje igračke: žuta `#f5cd30`, bela `#f4f4f4`, siva `#b9bcc2`, zelena `#7fbf6a`, plava `#6fc7e8`. Mešaj ih u jednoj postavi.

**Gornji deo:** majica, duks sa kapuljačom, jakna (sa zvezdama ili bez), karirana košulja, odelo sa kravatom, duks na rajsferšlus preko majice, teksas jakna, radni prsluk sa trakama, uniforma sa značkom, majica sa slovom u kvadratu, prugasta majica.

**Donji deo:** farmerke, jednobojne, sa prugom, šorc, suknja. Patike dobijaju svoju boju i đon (bele patike `#f2f2f2`, đon `#22242c`).

**Kosa:** zalizana, razbarušena, duga, punđa, bez kose.

**Visina:** 1 za tinejdžera i odraslog, 0,78 za malo dete, 1,08–1,1 za visokog odraslog.

**Na glavi:** kaciga, kačket, cilindar, fedora, kaubojski šešir, kapa, kruna, oreol, kapuljača, mačje uši, zečje uši, rogovi, maska životinje (narandžasta i bela je lisica, siva i bela vuk, crna i bela panda), slušalice, traka, mašna, cvet.
**Na licu:** okrugle naočare, crni okviri, tamne naočare, zaštitne naočare, brkovi, brada.
**Na telu:** ogrlica, šal, leptir-mašna, torba, ranac, plašt, krila, značka, ljubimac na ramenu, narukvica.
**U ruci:** čekić, mač, štapić, telefon, knjiga, balon, lizalica.

Glavni lik dobija odeću sa detaljem i jednu stvar koju nosi. Obična majica i farmerke su za statiste.

**Izrazi lica (napravi bar ovih 12 za svakog glavnog lika):** neutral, smile, grin, shock, worried, angry, determined, scared, sad, smug (cool), laugh (zatvorene oči), talk. Ostali iz njihovog spiska po potrebi: sweat, tear, wink, love, dizzy, cry, sleep, squint, bored, tongue, stare, star.
Građenje izraza: neutral → oh → scared → scream. Ne otvaraj klip najvećim licem.

**Korisne poze:** ruke preko usta, ruke gore, pokazivanje prstom (ruka pravo napred), sleganje ramenima (obe ruke malo napred i u stranu).

**Mesta:** predgrađe (kuće sa travnjacima, prilazi, ograde, drveće), livada (brda, staza, jezerce, jedan orijentir: vetrenjača, ambar, šator, bunar), trg (fontana ili statua, gradska kuća sa satom, tezge), ulica sa radnjama. Sobe: dnevna, učionica, restoran, biblioteka, spavaća. Svaka soba ima 6–10 stvari koje tu pripadaju i jednu koju ima samo ova priča.
**Ulične sitnice:** hidrant, autobuska stanica, koš, ljuljaška, kante, poštansko sanduče, ulične lampe, žardinjere.
**Vozila:** limuzina, mali auto, pikap, kombi, autobus, taksi, policija, sladoledžija, kamion.

**Teme boja (nebo gore / horizont, trava, put, trotoar, lišće, zidovi):**
- sunny: `#1ea4f4` / `#d2ecfb`, trava `#5e9a46`, put `#a3a8b0`, trotoar `#b9b3aa`, lišće `#4a8a3c`, zidovi `#e8b25a #d9695f #6f9fd8 #8fc7a1 #f1e3b8 #c98bb9 #e39a5b #9db3c8`
- pastel: `#5ec2f4` / `#e6f5fd`, trava `#7fd68a`, put `#adb1b8`, trotoar `#d9d3ca`, lišće `#5fcf7a`, zidovi `#ffd9a8 #f6c9d8 #cfe9ff #d6f0c8 #fff3c4 #e3d3f4 #ffe0cc #d0ecec`
- autumn: `#6fb0d8` / `#f4dcc0`, trava `#9a8a48`, put `#9a948e`, lišće `#e0802c`, zidovi `#b5553a #c98a4a #8a6a52 #d9b26a #9c5a48 #c7a27a`
- snow: `#8fbad8` / `#e6edf7`, tlo `#eef3fa`, put `#aab2c0`, zidovi `#b96a5c #6f8fb5 #c9a36a #7fa392 #a98ab0`
- night: `#0a1030` / `#26315e`, trava `#1c3a34`, put `#23252e`, zidovi `#5a4a6a #6a4a4a #3f5a7a #4a6a5a`, prozori svetle
- naša Goopie tema (iz demoa): nebo `#1466ea` / `#bfe6ff`, trava `#3fd03a`, put `#5a5f6b`, trotoar `#f2e3c4`, zidovi `#ffd6e7 #d9f2ff #fff3bf #d8ffe0 #eadcff #ffe2c7`, krovovi `#ff5d8f #2f7bff #ff7a1a #1fb86a #8b4dff #e8452e`

**Raspoloženja po kadru:** night (plavo-ljubičasto, tamno), danger (sve crveno na crnom, za čudovište ili alarm), memory (crno-belo, za sećanje), grey (isprano), warm (zlatni sat), cold (zimsko plavo). Jedno raspoloženje po kadru.

**Sjaj:** stvar koja svetli je materijal sa emisijom 2–3 plus malo tačkasto svetlo pored. Jače svetlo ispere ceo kadar.

**Pravila mesta:** svaki video bira drugu vrstu mesta i drugu temu od prethodnog. Priča od 60 s ima spoljni svet plus 2–3 sobe. Znak ili poster nosi pravilo ili šalu, a tekst mora da stane na njega.

## 6. Redosled rada

1. Slika glavnog lika, autorovo odobrenje.
2. 3D lik sa setom izraza lica. Probna slika iz tri ugla.
3. Moduli sveta (kuće, rekviziti, pod), pa sklapanje lokacija iz liste kadrova.
4. Probna slika svake lokacije iz ugla kamere. Popuni prazno, prorediti pretrpano.
5. Tek onda animacija, pa probni klip 5–15 s, pa ceo render.

## 7. Provera slike pre animacije

Stavi probnu sliku pored `puni/A.jpg` ili `puni/B.jpg` i proveri:

1. Vide li se zaobljene ivice i odsjaj na liku?
2. Da li je senka plavkasta i meka, a ne crna i oštra?
3. Ima li u kadru prednji plan, lik i pozadina puna do horizonta?
4. Ima li svaka velika površina šaru?
5. Da li glavni lik bojom odskače od pozadine?
6. Ima li više od 4 glavne boje ili sive mrlje? Ako ima, smanji.
7. Je li slika svetla kao referenca?
8. Stoje li svi likovi i predmeti na podu, bez propadanja i lebdenja?

Ako dve ili više stavki padnu, popravi scenu pre animacije.
