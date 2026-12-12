---
name: zive-roblox-animacije
description: Koristi pre i tokom pravljenja svake Roblox-stil Short animacije (lista kadrova, kamera, gluma likova, titlovi), u Blenderu ili Roblox Studiju, i kao proveru pre rendera.
---

# Žive Roblox animacije

Pravila su izvučena 12.12.2026 iz 3 najgledanija Goopie Shorta (8,9 M, 2,4 M, 432 K), analiziranih kadar po kadar. Reference: `istrazivanje/goopie-analiza.md`, kontakt-listovi u `istrazivanje/goopie-kadrovi/` (1 fps), `gusto/` (10 fps) i `puni/` (puna rezolucija), svi kadrovi u `roblox_ref\goopie\svi_kadrovi\`.

Skill važi za bilo koji alat (Blender ili Roblox Studio). On određuje KAKO se režira i animira. Za izgled modela, boja i svetla koristi skill `blender-roblox-izgled`, za tekst skill `skripta-in-this-town`. autorova stalna pravila ostaju iznad ovoga: prvo pregled 5–15 s, 1080×1920, nula propadanja kroz pod, bez health barova.

## 1. Lista kadrova pre bilo kakve animacije

Pre rada napiši listu kadrova uz voiceover. Za svaki kadar: vreme od–do, rečenica, lokacija, veličina plana, ugao kamere, pokret kamere, šta lik radi, izraz lica, rekvizit, šta je u prednjem planu.

- Prosečan kadar traje oko 2 s (izmereno: 57 rezova na 121 s, 81 na 159 s, 62 na 121 s). Nijedan kadar duži od 4 s, osim namernog dugog leta kamere.
- Tempo rezova prati tempo glasa. Spora komedija (oko 3 reči/s, Goopie) ima rez na oko 2 s. Brza drama (oko 4,3 reči/s) ima rez na 1,0–1,5 s: skill roblox-shorts-skill-suite je na dva viralna klipa izmerio 75 kadrova na 100 s i 72 na 114 s.
- Jedna izgovorena rečenica dobija 2–3 podkadra (širok, blizak, detalj ili reakcija), a rez pada tačno na izgovorenu reč.
- Na 120 s to je 55–65 kadrova za komediju i 80–110 za dramu. Ako ih je manje od 45, lista nije gotova.
- Dva uzastopna kadra nikad nemaju isti ugao i istu veličinu plana.
- Nova lokacija ili nova strana iste lokacije na svakih 5–10 s.
- Ritam planova: širok plan koji pokaže mesto, pa blizak plan lika, pa detalj rekvizita. Svaka nova lokacija počinje širokim planom od najviše 1,5 s.
- Posle svakog događaja ide kadar reakcije: lice lika 0,5–1 s (iznenađenje, osmeh, umor).

## 2. Hook (prve 4 s)

Nikad statičan prvi kadar. Izaberi jedno:

- **Let kamere:** jedan neprekinut prolaz kroz svet (širok plan grada, kroz prozor, niz stepenice, do predmeta priče) sa linijama brzine. Lik se ne pojavljuje pre 5. sekunde.
- **Prekid:** počni kao običan klip, pa u 2.–3. sekundi nešto preseče kadar (klapa, ruka, predmet) i rez na potpuno drugi prostor.
- **Širok plan pa zum:** ceo neobičan svet u jednom kadru, pa brz zum na lika za manje od 1 s.

## 3. Kamera

- Kamera se uvek kreće. I u mirnom kadru ide spor zalet unapred ili blago kruženje oko lika. Potpuno zamrznuta kamera je greška.
- Širok ugao blizu lika. Ruke i rekviziti koji idu ka kameri treba da izgledaju veliko.
- Menjaj uglove: žablja perspektiva ispod lika, ptičja odozgo, preko ramena, blagi nagib horizonta. Kadar u visini očiju bez nagiba najviše jednom u 5 kadrova.
- Kontrast veličina u istom kadru: ogromno lice iznad sićušne kuće, lik mali ispred ogromne zgrade ili predmeta. Bar 3 takva kadra po klipu.
- U prednjem planu uvek nešto delimično ulazi u kadar (ograda, žbun, kutija, ivica stola). To daje dubinu.
- Trčanje i hodanje: kamera prati sa strane istom brzinom, pa rez na pogled otpozadi ili spreda dok pokret još traje.
- Za "svi rade isto": ekran podeljen na 3 vodoravne trake.
- Zum naglasak: na udarnu reč skok kamere bliže za 2–3 sličice.

## 4. Gluma lika

- Jedna nova poza po frazi, otprilike svakih 0,5–1 s dok lik govori. Lik koji stoji sa rukama uz telo duže od 1 s je greška.
- Poze su velike i čitljive kao silueta: ruke široko raširene na uvodnu rečenicu, obe ruke naglo dole i ramena gore na "no", pokazivanje prstom, mahanje, ruka sa rekvizitom ispružena ka kameri.
- Prelaz između poza traje 2–4 sličice (0,07–0,13 s), pa se poza drži. Ne spore, ravnomerne tranzicije.
- Lice se menja uz svaku pozu: obrve, kapci (poluzatvoreni za umor), usta (otvorena dok govori, zatvorena u pauzi), zatvorene oči sa osmehom za radost.
- Glava se blago naginje i okreće ka onome o čemu priča.
- Trčanje je preterano: telo nagnuto napred, ruke zamahuju do visine glave, oba stopala se odvajaju od zemlje.
- Okret za 180° traje 2–3 sličice sa naginjanjem tela, pa odmah hod.
- Kad rez dođe na lika, on "iskoči": kratko skupljanje i istezanje u prvih 0,2 s.
- Pad, skok, let i bačen predmet su jedan neprekinut pokret kroz sve rezove. Putanja se piše za ceo događaj, ne poza po kadru. Niko ne visi u vazduhu na istom mestu.
- Dok neko pada ili leti, kamera stoji mirno i široko da lik pređe preko kadra. Doskok ima spljošten trenutak, jedan ili dva odskoka i lice reakcije.
- Lik uvek nešto drži ili dira kad priča o tome (šolja, papir, lupa, kolačić ka kameri).
- Sporedni likovi se prepoznaju po kostimu na prvi pogled (policajac, kuvar, mantil i šešir, majica sa natpisom). Jedan kostim, jedna uloga.
- Statisti u pozadini se kreću (hodaju, mašu, nose stvari). Nikad prazna pozadina.

## 5. Rekviziti, efekti i raspoloženje

- Svaka šala ili tvrdnja dobija svoj kadar sa rekvizitom. Ako se u tekstu pominje stvar, ona se vidi u tom trenutku.
- Tekst na rekvizitu (tabla, majica, papir, natpis iznad lika) je kratak, čitljiv na telefonu i deo je vica.
- Udarni trenuci imaju efekat: oblak prašine, bljesak, iskrice, linije brzine, i velika reč zvuka u titlu (BOOM, ding).
- Raspoloženje menja boju cele scene. Tužan ili strašan deo: plavo-siva magla, tamnije nebo, manje zasićenja. Povratak na veselo vraća jake boje.

## 6. Titlovi

- Jedna reč na ekranu, mala slova, belo sa crnom ivicom i blagim žutim sjajem, na oko dve trećine visine kadra.
- Svaka reč iskoči: kreće sitna i naraste za 2–3 sličice. Naglašene reči su veće.
- Ključne reči su žute: stvar iz pravila svaki put kad se izgovori, imena, brojevi, udarna reč rečenice.
- Broj koji se odbrojava ide veliko u gornji deo kadra dok se izgovara.
- Titl nikad ne pokriva lice lika. Lica i glavna stvar ostaju van trake 60–72 % visine.

## 7. Zvuk

- Glas i jedna muzika od prve sličice, muzika znatno tiša od glasa.
- Jedan zvuk po stvari koja se pojavi, tačno na njenoj sličici: novo mesto dobija "whoosh", velika reč ili broj udarac, lik koji iskoči tih klik, događaj u priči (vrata, pad, sirena) svoj zvuk.
- Običan rez unutar istog mesta je bez zvuka. Dva zvuka bliža od 0,18 s: ostaje samo važniji.
- Nikad zvuk na svaki rez i ništa glasnije od glasa.

## 8. Provera pre rendera

Pre rendera napravi list mirnih slika: 3 slike po rečenici (početak, sredina, kraj) i 3–4 unutar svake akcije. Posle probnog rendera napravi kontakt-list (ffmpeg, 10 fps, prvih 5–15 s). Proveri redom. Ako neka stavka padne, popravi pa tek onda šalji autoru.

1. Broj rezova: `ffmpeg -i klip.mp4 -vf "select='gt(scene,0.3)',showinfo" -f null -` daje bar jedan rez na 2,5 s.
2. Nema dva susedna kadra sa istim uglom i istom veličinom plana.
3. U svakom nizu od 10 uzastopnih sličica (1 s) nešto se vidno promenilo: poza, lice ili položaj kamere.
4. Prve 4 s nemaju statičan kadar.
5. Svaki pomenuti predmet se vidi.
6. Lice lika se menja bar jednom u svakom kadru dužem od 1 s.
7. Svaki kadar ima prednji plan, lika i punu pozadinu.
8. Posle svakog događaja postoji kadar reakcije.
9. Nema propadanja kroz pod ni prolaska kroz zidove (autorovo pravilo).
10. Titl je čitljiv i ne pokriva lice.
11. Niko nije zaglavljen: na slikama razmaknutim 1 s lik koji pada, leti ili hoda je na drugom mestu. Niko ne hoda unazad ni u mestu.
12. Ništa ne stoji između kamere i lika, niko ne stoji u ogradi, zidu ili drugom liku.

Ne renderuj ceo klip dok ijedna stavka pada.
