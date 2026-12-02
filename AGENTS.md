# Instruks for agenter i utviklingsmiljøet

Dette repoet er miljøet. Arbeidet her endrer måten prosjektene bygges på. Produktkode for en AI-løsning skal ikke legges i dette repoet.

Les [docs/omfang.md](docs/omfang.md) for hva miljøet er, og [docs/laering.md](docs/laering.md) for løkken. Denne filen er kontrakten hver kjøring starter med.

## Før kode

- Oppgaven står som Vedtatt og ligger innenfor omfanget.
- Akseptkriteriene er skrevet.
- Endring av denne filen, av læringsrutinen eller av samarbeidsgrunnlaget venter på beslutningsgruppen.

## Plan

- Navngi filene som kan endres.
- Noe utenfor den listen er en ny oppgave.

## Test

- Sjekken kommer fra akseptkriteriene.
- Endring av en slik sjekk krever et menneske.

## Forsøk

- Samme feil forsøkes tre ganger.
- Deretter stopper du og rapporterer hva som er forsøkt.
- Stopp også hvis arbeidet rører tilgang, hemmeligheter eller en test.

## Etter merge

- Skriv én læringspost i Context bare når neste runde ellers ville gjentatt en feil, mistet et deltakerrettet faktum, eller brukt en svak sjekk på nytt.
- Posten har ett hjem: test, Context, bruksanvisning, denne filen, eller samarbeidsgrunnlaget.
- Samme signal tre ganger åpner metodeløkken. Den endrer rutinen eller miljøet. Rundene etterpå er målingen.

## Hjem

- Feil som ikke skal tilbake: en test som feiler før rettelsen og består etter.
- Noe neste agent i dette repoet må vite: Context.
- Noe en deltaker må vite: docs/bruksanvisning.md, i samme endring.
- Noe som skal gjelde i hver kjøring her: denne filen, i få setninger.
- Noe som skal gjelde i alle produktprosjekter: docs/laering.md og mal/prosjekt.
