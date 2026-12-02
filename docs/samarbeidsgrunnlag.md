# Samarbeidsgrunnlag

Dette dokumentet godkjennes før teamet opprettes og før noen inviteres. Det beskriver hvordan bedriftene jobber sammen. Spesifikasjonen av en AI-løsning skrives i den løsningens repo, i `docs/omfang.md`, før kode.

## Fellesskapet

Én person, én konto, på dette teamet. På Teams-planen kan en konto tilhøre ett team om gangen. Den som allerede sitter i bedriftens eget team, bruker en egen konto til forumarbeidet.

Invitasjon skjer med e-post fra admin. Invitasjonslenken deles ikke fritt. Hver bedrifts interne kode blir værende i bedriftens egen git-organisasjon. Cursor-appen installeres bare på forumets organisasjon, og bare på de repoene agentene skal kunne nå.

| Lag | Hva det avgrenser | Hvem som slipper inn |
|---|---|---|
| Team | Hvem som kan inviteres til et prosjekt | Bare inviterte kontoer |
| Repo | Hvilken kode en agent kan lese og endre | Bare de med skriverett i git |
| Prosjekt | Oppgaveliste og delt kontekst | Bare inviterte som også har repo-tilgang |

Ett repo og ett prosjekt per løsning. Hemmeligheter ligger i Secrets og merkes som runtime secrets. Prosjektinnhold skrives ikke i teamregler, brukerregler eller det personlige lageret.

## Forbruk

Teamet er den felles kontoen. Hvert betalt sete har sin egen ukentlige pott, som ikke kan flyttes til en annen person. Merbruk og tredjepartsmodeller trekkes fra én felles forhåndsbetalt saldo.

Admin setter ett månedstak for teamet, ett standardtak per person, og egne tak der noen skal ha mer eller mindre. Hver person ser sitt eget forbruk. En chat trekkes fra den som sendte meldingen. Det finnes ikke et kreditt-tak per prosjekt.

## Hva som blir produkt

Hovedgrenen er produktet. Agentene åpner pull requests og merger ikke selv.

| Status | Hvem som setter den | Hva som skjer |
|---|---|---|
| Forslag | Hvem som helst, via sin koordinator | Ideen registreres. Ingen kode skrives. |
| Vedtatt | Beslutningsgruppen | Oppgaven kan bygges, innenfor omfanget. |
| Pågår | Den som utfører oppgaven | Koordinatoren setter agenter i gang. |
| Til gjennomgang | Koordinatoren, når PR er åpen | Bugbot, tester og påkrevd gjennomgang. |
| Ferdig | Den som har merge-rett | Endringen ligger på hovedgrenen. |

Hovedgrenen låses i git. Bare beslutningsgruppen merger. Endringer krever gjennomgang fra CODEOWNERS, grønne tester og Bugbot-sjekken med feil ved uløste funn.

## Dokumentasjon

| Sted | Jobb | Oppdateres når |
|---|---|---|
| Dette dokumentet | Hvordan forumet fungerer | Måten å jobbe på endres |
| [laering.md](laering.md) | Rutinen som gjør hver runde om til kunnskap | Selve læringsrutinen endres |
| `docs/omfang.md` i løsningen | Hva løsningen er | Beslutningsgruppen endrer omfanget |
| `docs/veikart.md` | Prioritert rekkefølge, uten oppgavestatus | Prioriteten endres |
| Oppgavelisten | Hver oppgave og statusen nå | En oppgave opprettes eller flyttes |
| `AGENTS.md` | Kort kontrakt i hver kjøring | Noe skal gjelde for alt videre arbeid |
| Context | Det som er lært | En læringspost sier at neste agent må vite det |
| `docs/bruksanvisning.md` | Hvordan et menneske bruker funksjonene | Samme endring som endrer funksjonen |

## Vedtatte felt

Vedtatt 3. desember 2026. Teamet og git-organisasjonen opprettes med disse verdiene. Den første løsningen står åpen.

| Felt | Verdi | Styrer |
|---|---|---|
| Navn på forumet | NorwayExpress | Teamnavn og navn på git-organisasjonen. Hvor folk blir invitert |
| Admin | Kevin, kevin@stillwater.no | Medlemmer, kreditt, påfyll og teamtak |
| Beslutningsgruppe | Kevin, kevin@stillwater.no | Hva som blir Vedtatt, og endringer i omfang |
| Månedstak for teamet | 500 USD | Når felles merbruk stopper |
| Standardtak per person | 50 USD | Hvor mye én person kan trekke av felles kreditt |
| Første løsning | Står åpen | Omfangsdokumentet i det første repoet |
