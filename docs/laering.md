# Læring og optimalisering

Originalen for læringsrutinen. Prosjektene bærer kontrakten i sin `AGENTS.md` og sine egne signaler i sin `docs/laering.md`. De bærer ikke hver sin omskrivning av løkken.

Context er minnet. Dette dokumentet er måten minnet blir til, og måten løkken selv blir kortere og sikrere.

## Loop engineering

Hvert trinn stiller ett spørsmål, har en eier, og har en konsekvens når svaret er nei. Agenten kan gjenta bygg og test. Et menneske avgjør retning, gjennomgang og hva som skal gjelde videre. En sjekk uten konsekvens er en logg. En svak test gjør agenten flink til å bestå en svak test.

## To lag

| Lag | Løkken forbedrer | Fast instruks | Minne | Menneskeport |
|---|---|---|---|---|
| Utviklingsmiljøet | Måten alle prosjekter bygges på | Samarbeidsgrunnlaget og denne katalogens `AGENTS.md` | Miljøprosjektets Context | Beslutningsgruppen |
| Hvert produktprosjekt | Den løsningen | Prosjektets `AGENTS.md` | Prosjektets Context | Prosjektets beslutningsgruppe |

Miljøet er det første prosjektet. Produktet det bygger, er måten det utvikles på.

## Tre løkker

| Løkke | Spørsmål | Hvem som gjentar | Den stopper når |
|---|---|---|---|
| Arbeid | Ble denne ene endringen riktig? | Agenten, mot en sjekk skrevet før koden | Sjekken består, eller samme feil er forsøkt tre ganger |
| Læring | Hva må neste runde vite? | Den som gjennomgår, etter merge | Kunnskapen har fått ett hjem |
| Metode | Er løkken for svak eller for langsom? | Beslutningsgruppen når samme signal har kommet tre ganger | Rutinen eller miljøet er endret, og neste runde kan måle det |

Arbeidsløkken retter koden. Læringsløkken flytter kunnskapen til ett hjem. Metodeløkken endrer selve måten det jobbes på.

## Signalene i en runde

| Trinn | Spørsmål | Eier | Konsekvens når svaret er nei |
|---|---|---|---|
| Forstå | Er oppgaven Vedtatt og innenfor omfanget? | Beslutningsgruppen | Den blir stående som Forslag. Ingen kode skrives. |
| Plan | Er endringen liten, og er filene navngitt? | Personen som eier oppgaven | Planen smales inn før kode finnes. |
| Bygg og test | Består sjekken som ble skrevet fra akseptkriteriene? | CI | Tilbake til bygg. Tre forsøk, deretter stopp. |
| Gjennomgang | Gjør endringen det som ble avtalt, og er bruksanvisningen med? | Reviewer | Tilbake til plan. Merge venter. |
| Etterpå | Viste feil, bruk eller gjentakelse noe neste runde må vite? | Den som merger | Én læringspost, og metodeløkke hvis signalet er kjent fra før. |

Akseptkriteriene skrives før koden. Testene kommer fra de kriteriene. En endring av testene krever et menneske. Planen navngir filene som kan endres. Noe utenfor den listen er en ny oppgave. Når agenten treffer grensen, rører tilgang eller hemmeligheter, eller vil endre en test, stopper den og rapporterer hva som er forsøkt.

## Hvor kunnskapen legges

| Kunnskapen er | Hjem |
|---|---|
| En feil som ikke skal komme tilbake | En test som feiler før rettelsen og består etter |
| Noe neste agent i dette prosjektet må vite | Én post i prosjektets Context |
| Noe en bruker av løsningen må vite | Bruksanvisningen, i samme pull request |
| Noe som skal gjelde i hver kjøring i prosjektet | Prosjektets `AGENTS.md`, i få setninger |
| Noe som skal gjelde i alle prosjekter, eller i måten miljøet er bygget | Denne rutinen, samarbeidsgrunnlaget eller miljøets `AGENTS.md` |

## Læringsposten

Etter merge skrives én post når neste runde ellers ville gjentatt en feil, mistet et brukerrettet faktum, eller brukt en svak sjekk på nytt. En runde som ikke lærte noe slikt, etterlater ingen post.

| Felt | Innhold |
|---|---|
| Signal | Det som ble observert |
| Spørsmål | Hvilket spørsmål signalet svarte på |
| Konsekvens | Rettingen som allerede er tatt |
| Hjem | Testen, Context, bruksanvisningen, `AGENTS.md` eller miljøet |
| Metode | Om løkken selv skal endres. Tomt betyr nei |

## Optimalisering

Metodeløkken starter når samme signal har kommet tre ganger, eller når en runde ikke hadde noe signal å handle på.

- Hvilket trinn manglet et signal?
- Hvilket signal kom for sent til å kunne brukes?
- Hvilken sjekk kunne bestås selv om oppførselen var feil?

Endringen er en sterkere sjekk eller en kortere vei til signalet. Rundene etterpå er målingen. Kommer det samme signalet igjen, virket ikke endringen.

## I alle prosjekter

En endring av denne rutinen er en Vedtatt oppgave i miljøet. Deretter oppdateres kontrakten i [mal/prosjekt/AGENTS.md](../mal/prosjekt/AGENTS.md) og i hvert eksisterende prosjekt, gjennom det prosjektets egen gjennomgang.

## Signalene miljøet selv følger

| Signal i miljøet | Hjem for kunnskapen |
|---|---|
| En agent begynte å bygge en oppgave som bare var Forslag | Kontrakten i `AGENTS.md`, og merge-regelen som krever status Vedtatt |
| Noe fra ett prosjekt ble synlig i et annet | Tilgangsreglene i samarbeidsgrunnlaget |
| Felles kreditt ble brukt opp av én person eller én modell | Månedstaket og setevalget |
| Bruksanvisningen var utdatert etter merge | Gjennomgangssjekken: dokumentasjon i samme pull request |
| Samme agentfeil i flere prosjekter | Miljøets `AGENTS.md` og malen, slik at nye prosjekter arver rettelsen |
