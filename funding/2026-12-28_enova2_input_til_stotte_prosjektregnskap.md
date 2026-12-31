---
internal_title: "ENOVA2 – input til prosjektregnskapet i stotte"
status: "Internt arbeidsdokument, forslag"
skrevet: 2026-12-28
---

# ENOVA2 (25/30755): input til prosjektregnskapet i `../stotte`

Dette samler det som er avklart og anslått i `sure-d61` om kostnadene i ENOVA2, slik at prosjektregnskapet i `../stotte` kan bygges på det. Fordelingen på aktiviteter under er et forslag utledet av bilagstekstene og av prosjektsammenstillingen. Den er ikke bekreftet av Eirik og erstatter ikke timelister eller bilag.

Frist for sluttrapport og siste kostnader er 31.12.2026.

## 1. Avklart av Eirik 28.12.2026

- Kostnadene fra 2025 i `../stotte/docs/enova2_2800k_items.csv` er grunnlaget for budsjettet, også de fra før avtalt start 03.11.2025. Anmodningen til Enova om å godkjenne dem (`funding/deliverables/2026-11-27_enova2_anmodning_kostnader_for_oppstart.md`) er ubesvart, og rapporten leveres likevel.
- Kostnadene skal fordeles på prosjektets aktiviteter. Fordelingen er en bærende del av sluttrapporten.
- Utredningen presenteres som fullført.
- Prosjektregnskapet lages i `../stotte` før sluttrapporten skrives videre.

## 2. Aktivitetene som er fordelingsnøkkel

Fra `funding/2026-11-25_enova2_prosjektsammenstilling.md` pkt. 5, som bygger på intensjonsavtalen pkt. 3. Søknaden av 14.10.2025 ligger bare i Enovas portal og bør sjekkes mot listen.

| # | Aktivitet |
|---|---|
| A | Teknisk design og layout, tilpasning av CONNECT (generasjon 2) |
| B | Forankring |
| C | Drift og vedlikehold, med driftserfaring fra Skiftestjørna |
| D | Kostnadsestimater |
| E | Lokasjon og grunneier |
| F | Regulering, plan og tillatelser |
| G | Miljø- og samfunnsanalyser |
| H | Nettilknytning, fleksibilitet og systempåvirkning |
| I | Økonomi og finansieringsmodell |
| J | Beslutningsgrunnlag og investeringssøknad |
| K | Prosjektledelse og rapportering |
| L | Resultatspredning |

## 3. Forslag til fordeling av 2025-listen

Listen har 827 poster, 2 803 727 kr. Den har ingen kolonne for aktivitet. Forslaget er å legge til kolonnen `Activity` og en kolonne for grunnlaget.

### Timer (3 860 timer, 2 674 674 kr)

Timene har ingen kommentarer i Werkz. Sammenstillingen knytter dem til aktivitetene gjennom det teamet arbeidet med i 2025: prototype 3 og 4 av generasjon 2 (aktivitet A) og arbeid på Skiftestjørna (aktivitet C).

| Person | Timer | Kostnad | Forslag | Sikkerhet |
|---|---:|---:|---|---|
| Taeo | 1 239 | 842 718 | A, med fradrag for måneder med arbeid på Skiftestjørna (C) | Middels |
| Ron | 1 009 | 730 355 | A, samme fradrag | Middels |
| Andreas | 1 041 | 631 137 | A | Middels |
| Per | 357 | 428 400 | Ikke fordelt | Må oppgis av Eirik |
| Jakob | 214 | 42 064 | Ikke fordelt | Må oppgis av Eirik |

Eirik må oppgi per person og måned hva som var arbeid på Skiftestjørna (C) og hva som var datainnsamling og estimatorer for nett og batteri (H). Uten det havner 2,2 mill. kr på aktivitet A alene.

### Bilag (37 bilag, 129 053 kr)

| Gruppe | Bilag | Kostnad | Forslag | Føres? |
|---|---|---:|---|---|
| Deler til prototype, driftsmateriale, rekvisita til fabrikk | 45-, 48-, 49-, 50-, 89-, 90-, 91-, 119-, 120-, 121-, 123-, 125-, 146-, 148-, 175-, 176-, 201-, 202-, 247-2025 | 31 880,28 | A | Bare hvis «Andre kostnader» i søknaden dekker materialer |
| Frakt | 106-, 130-, 132-, 133-, 141-, 196-, 254-, 268-2025 | 34 149,11 | A | Som materialer |
| AA Elektro, solcelle-testanlegg | 82-2025 | 16 077,60 | C | Ja, kjøpt tjeneste |
| KodeWorks, faktura 779 | 65-2025 | 2 818,74 | Ikke fordelt | Ja, kjøpt tjeneste; aktiviteten må oppgis |
| Gmc Marine, båtleie for vedlikehold | 78-2025 | 7 290,00 | C | Nei, leie av driftsmidler |
| Øvrig leie (truck, parkering) | 87-, 270-, 309-2025 | 5 911,30 | – | Nei, leie |
| Reiser | 88-, 149-, 156-, 269-2025 | 30 926,07 | – | Nei, dekket av timesatsen |

## 4. Mot budsjettpostene

| Budsjettpost | Budsjett | I 2025-listen |
|---|---:|---:|
| Egne personalkostnader | 1 400 000 | 2 674 674 |
| Innkjøp av tjenester | 1 000 000 | 18 896 |
| Andre kostnader | 400 000 | 66 029 |

- Timene overstiger personalposten med ca. 1,27 mill. kr. Timer som ingen annen ordning bruker (Jakob, Pers generelle FoU-timer), gir 50 %. Timer som også er i SkatteFUNN, gir 35,6 %.
- Tjenesteposten fylles ikke av 2025-listen. Den må fylles av kostnader i prosjektperioden, se pkt. 5.

## 5. Kostnader som mangler i grunnlaget

- KodeWorks-fakturaene for Eirik Larsens arbeid i 2026. Werkz har 442,5 timer på «ENOVA Storavatnet» fra mars til 04.06.2026, som er siste eksport. En ny eksport trengs for resten av 2026.
- De ansattes timer fra januar til desember 2026.
- Fakturaer fra Prosolar og andre tjenesteytere i 2026.
- KodeWorks-fakturaene 578-, 527-, 176-, 528- og 553-2024, som er vurdert som relevante i T511 (oversikt over frie timer og bilag), men ligger utenfor 2025-listen.

Arbeidet i 2026 gjaldt Gunneklevfjorden og hører til aktivitetene B, E, F og H, og til K for rapporteringen.

## 6. Kontroller regnskapet må ha

- Samme kostnad føres ikke både i SuRE og i ENOVA2. Det gjelder særlig Prosolar og arbeid med nett og marine forhold ved Gunneklevfjorden, som SuRE-utvidelsen også omfatter.
- Samlet offentlig støtte per kostnad holder seg innenfor 60 % der SkatteFUNN er med.
- Kostnader før 03.11.2025 merkes, slik at de kan vises som egen gruppe.
- Programkriteriene pkt. 8.2 utelukker for utredninger kostnader fra før Enovas vedtak 18.12.2025, mens tilskuddsbrevet setter start til 03.11.2025. Regnskapet bør kunne vise summen for begge datoene.

## 7. Det sluttrapporten trenger tilbake

En tabell per aktivitet med personer, periode, timer, kostnad, kostnadsart, andel før og etter 03.11.2025, og hvilken annen ordning kostnaden også er ført i. Tabellen brukes i regnskapsdelen og i kapittelet om gjennomføring, se `funding/deliverables/2026-12-28_enova2_sluttrapport_disposisjon.md`.
