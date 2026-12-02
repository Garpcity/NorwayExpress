# Bruksanvisning for utviklingsmiljøet

Slik bruker en deltaker miljøet. Når en funksjon i miljøet endres, oppdateres denne filen i samme endring.

## Finne frem

Start i [README.md](../README.md). Reglene for samarbeid ligger i [samarbeidsgrunnlag.md](samarbeidsgrunnlag.md). Løkken som gjør arbeid om til kunnskap, ligger i [laering.md](laering.md). Hva miljøet skal være, ligger i [omfang.md](omfang.md). Rekkefølgen på det som gjenstår, ligger i [veikart.md](veikart.md).

## Delta

1. Be admin invitere e-postadressen din til teamet. Bruk en konto som ikke allerede sitter i et annet Cursor-team.
2. Koble din egen git-konto. Tilgang til et repo følger skriveretten din der, ikke teammedlemskapet.
3. Åpne bare de prosjektene du er invitert til, og som du har repo-tilgang til.

Hemmeligheter legges i Secrets og merkes som runtime secrets. De skrives ikke i chat, i Context eller i disse dokumentene.

## Føre en idé til produkt

1. Be koordinatoren registrere ideen som Forslag. Ingen kode skrives.
2. Beslutningsgruppen tar stilling. Ved ja flyttes oppgaven til Vedtatt.
3. Den som skal utføre den, ber sin koordinator ta oppgaven. Akseptkriteriene skrives før kode, og planen navngir filene.
4. Agenten åpner en pull request. Tre forsøk på samme feil, deretter stopper den og rapporterer.
5. Reviewer sjekker at endringen gjør det som ble avtalt, og at denne bruksanvisningen er oppdatert hvis oppførselen endret seg.
6. Merge til hovedgrenen er beslutningen om at det er med. Oppgaven går til Ferdig.
7. Etter merge skrives en læringspost bare når neste runde må vite det. Formatet står i [laering.md](laering.md).

## Starte en ny løsning

Kopier [mal/prosjekt](../mal/prosjekt) til det nye repoet. Fyll inn omfang, veikart og prosjektets egne signaler. La bruksanvisningen være tom til den første funksjonen finnes. Den korte kontrakten i malens `AGENTS.md` skal beholdes. Løkken i [laering.md](laering.md) skrives ikke om.

## Det som ennå ikke er opprettet

Team, git-organisasjon og navngitt beslutningsgruppe finnes ikke før de åpne feltene i samarbeidsgrunnlaget er fylt inn. Inntil da er disse filene grunnlaget gruppen tar stilling til. De er ikke et vedtak fra et forum som ennå ikke er invitert.
