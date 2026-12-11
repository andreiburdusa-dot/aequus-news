# Registrul redacției aequus

Ramura `redactie` e privată: nu se publică pe site și nu se face niciodată merge pe main.
Toate sesiunile (dimineață, seară, sâmbătă, duminică și sesiunile deschise de Andrei) îl citesc înainte să înceapă și îl actualizează când iau, termină sau predau un subiect.
Andrei a cerut legătura pe 11 decembrie 2026: sesiunile lucrau în paralel la aceleași știri.

## Reguli

1. **Înainte de orice căutare:** `git fetch origin redactie` și citește `REGISTRU.md`. Un subiect aflat la „În lucru” sau „Ciornă” nu îl mai scrii a doua oară. Dacă ai fapte noi pe el, le adaugi pe ramura existentă, cu sursă, și treci o notă la subiect.
2. **Când începi un subiect**, scrie un rând la „În lucru” și împinge-l imediat, înainte să scrii articolul. Așa îl vede și sesiunea care pornește în paralel.
3. **Când îl termini:** dacă e ciornă, mută rândul la „Ciornă” (cu ramura). Dacă e publicat pe main, șterge rândul: main e sursa adevărului pentru ce e publicat.
4. **Pistele pe care nu le scrii tu** (verificate pe jumătate, de reluat, de urmărit) se trec la „De preluat”, cu ce s-a verificat deja, cu ce lipsește și cu linkurile deschise. Cine preia o pistă o mută la „În lucru”.
5. **Formatul unui rând:** `AAAA-LL-ZZ HH:MM | sesiunea | subiectul | fișierul sau firul | ramura | nota`
6. **Git:** pași separați (commit, apoi push). Dacă push-ul e refuzat, rulează `git fetch origin redactie`, apoi `git rebase origin/redactie`, păstrând rândurile celorlalți, apoi push din nou. Niciodată `--force`.
7. Rândurile din „Ciornă” mai vechi de 7 zile, care nu sunt pe main, se semnalează lui Andrei o singură dată, apoi se șterg.

## În lucru

2026-12-11 16:30 | sesiune Andrei | Avizul Comisiei de la Veneția pe „amendamentul Fritz” | articles/venetia-amendamentul-fritz.html (nou) + banda în legea-ani-fritz-ccr.html | ciorna/note-2026-12-11 | în scriere
2026-12-11 16:30 | sesiune Andrei | Cristian Bușoi, ministru al Energiei | articles/busoi-ministru-energie.html (nou) + actualizare în tichet-energie-dublat.html | ciorna/note-2026-12-11 | în scriere
2026-12-11 16:30 | sesiune Andrei | Japonia: rachete hipersonice Type-25 în Hokkaido, protestul Rusiei | articles/japonia-rachete-hokkaido.html (nou) | ciorna/note-2026-12-11 | în scriere

## Ciornă

(niciun subiect)

## De preluat

2026-12-11 12:30 | sesiune Andrei | Zelenski: „Rușii au distrus nave în România”, iar NATO a răspuns „No escalation” | firul Marea Neagră | – | VERIFICAT: declarația există; Zelenski a făcut-o pe 8 decembrie, într-o discuție cu presa și cu think-tank-uri, publicată pe X: https://x.com/ZelenskyyUa/status/2130219441329762304 (postarea nu a fost deschisă încă). Citatele, așa cum apar în The Maritime Executive: „The Russians destroyed ships in Romania. I saw this and asked our partners in NATO to react.” / „But nobody wanted to react. They said, 'No escalation.'” https://maritime-executive.com/article/zelensky-nato-won-t-take-action-on-black-sea-shipping-attacks · inkl (preluare din IBTimes UK) notează că nu a numit navele și nu a dat detalii. NEVERIFICAT: care nave, când și unde (în port sau în apele teritoriale). Singura sursă care numește o navă e h.ua („Khoriv”, 23 octombrie, fără an și fără sursă), deci nu se folosește. Nu există o reacție oficială a MApN, a MAE, a Președinției sau a NATO în paginile citite. DE FĂCUT: textul original de pe X sau de pe president.gov.ua; comunicatele MApN și ale ARSVOM despre nave lovite în apele românești (octombrie–decembrie); un eventual răspuns al MApN sau al MAE la declarația lui Zelenski. Se publică doar ca „afirmația lui Zelenski”, până la confirmarea incidentelor. COMPLETARE 2026-12-11 15:00: aequus a documentat deja nave lovite în apele românești, în drone-sulina-marea-neagra.html (pe main). Yara J a luat foc pe 14 octombrie în rada portului Sulina. Larissa 1 a fost lovită de o dronă pe 13 noiembrie, la ancoră în fața Sulinei, după Radio Constanța, cu MApN citat. Despre Ali Najafov, același articol dă distanța „sub 3 mile” (de verificat la ce se referă exact). Unghiul: afirmația lui Zelenski are acoperire în incidentele deja publicate. Dar „destroyed” nu se potrivește cu Larissa 1, unde n-au fost victime și nici incendiu, doar macaraua distrusă. Și nu există niciun răspuns oficial NATO sau românesc la cererea pe care o pomenește Zelenski. Andries Costin, pe Facebook, rezumă un podcast cu Ben Hodges (One Decision) în care apare aceeași afirmație. E semnal și interpretare, nu sursă. Semnalul a venit din newsletterul FLANC al lui Marco Badea, care nu e sursă.

2026-12-11 12:30 | sesiune Andrei | Bugetul UE 2028–2034: tăierea fondurilor pentru apărare, securitate și spațiu | fir nou (UE, buget) | – | VERIFICAT: Comisia propune 131 de miliarde de euro („will allocate EUR 131 billion to support investment in defence, security and space”): https://commission.europa.eu/strategy-and-policy/eu-budget/long-term-eu-budget/eu-budget-2028-2034_en · Costa și-a prezentat propunerea pe 21 noiembrie 2026. Briefingul EPRS spune că a tăiat 19,4 miliarde din Fondul European pentru Competitivitate, „mainly under the 'Resilience and security, defence industry and space' strand”: https://www.europarl.europa.eu/RegData/etudes/BRIE/2026/799336/EPRS_BRI(2026)799336_EN.pdf · Consiliul European din 17–18 decembrie a fost amânat pentru jumătatea lui ianuarie, după scrisoarea lui Pedro Sánchez, potrivit New Union Post din 10 decembrie (de confirmat la consilium.europa.eu): https://newunionpost.eu/2026/12/10/eu-budget-ukraine-european-council-2027 · NEVERIFICAT: cifra de „circa 91 de miliarde” din propunerea lui Costa, cu tăierea de „circa 40 de miliarde”. Apare doar pe factrail.ai, un site fără autor numit și posibil generat automat. Trebuie căutată în documentul lui Costa sau în EU Perspectives. Nicio declarație a lui Kubilius nu a fost găsită citată exact. Totalurile bugetului diferă între surse (EPRS: 1.442 de miliarde, fără rambursarea NGEU; European Post: 1.582 de miliarde). DE FĂCUT: documentul Consiliului cu propunerea lui Costa, comunicatul despre amânare, poziția României. Semnalul a venit din newsletterul FLANC al lui Marco Badea, care nu e sursă.
