# IT Helpdesk – skoleprosjekt

Et enkelt supportsystem laget med Python, Flask og MariaDB. Brukere kan registrere IT-problemer, og supportsaker kan vises og få oppdatert status.

## Funksjoner
- Registrere en supportsak med navn, e-post, kategori, beskrivelse og prioritet.
- Vise alle supportsaker.
- Endre status mellom Ny, Under arbeid og Ferdig.
- Lagring i MariaDB.

## 1. Installer på Raspberry Pi

Oppdater systemet og installer Python, MariaDB og Git:

```bash
sudo apt update
sudo apt install python3 python3-venv python3-pip mariadb-server git -y
```

## 2. Opprett database

Kopier prosjektmappen til Raspberry Pi. Gå til mappen og kjør:

```bash
sudo mariadb < database.sql
```

Dette oppretter databasen `helpdesk_db`, brukeren `helpdesk` og tabellen `tickets`.

For et ekte system bør du bytte standardpassordet i `database.sql` og bruke et sterkt, privat passord. Passordet i `app.py` må da også endres, eller settes med miljøvariabelen `DB_PASSWORD`.

## 3. Installer Python-pakkene

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## 4. Start nettsiden

```bash
python app.py
```

Finn Raspberry Pi sin IP-adresse:

```bash
hostname -I
```

Åpne nettleseren på en annen enhet på samme nettverk og skriv:

`http://RASPBERRY-PI-IP:5000`

Bytt ut teksten med IP-adressen til Raspberry Pi.

## 5. Viktig om sikkerhet

Dette er en skoleprototype, ikke et ferdig produksjonssystem. Den har foreløpig ikke innlogging, rollebasert tilgang, CSRF-beskyttelse eller kryptert HTTPS. Ikke legg inn ekte personopplysninger eller åpne port 5000 mot internett. Før bruk i en ekte virksomhet må sikkerheten forbedres.

## Forslag til testing
1. Registrer en sak med alle feltene.
2. Kontroller at saken vises på oversiktssiden.
3. Endre status til «Under arbeid».
4. Oppdater siden og kontroller at statusen er lagret.
5. Prøv å sende inn skjemaet uten å fylle ut alle feltene.
6. Stopp MariaDB midlertidig og undersøk hvordan feilmeldingen vises.

## Hva du kan forklare til læreren
- `@app.route` kobler en nettadresse til en Python-funksjon.
- `GET` viser en side, mens `POST` sender skjemadata til serveren.
- `request.form.get()` henter verdier fra skjemaet.
- `if` brukes til å kontrollere at feltene er fylt ut.
- `get_all_tickets()` er en funksjon som henter data fra databasen.
- SQL-spørringene bruker `%s`-plassholdere og verdier som sendes separat.
- HTML lager innholdet, og CSS bestemmer utseendet.
- Raspberry Pi kjører Flask-serveren som andre enheter på lokalnettverket kan åpne.

## Videre utvikling
- Lag innlogging for administrator.
- Legg til søk og filtrering.
- Lag sikkerhetskopi av databasen.
- Lag logging av hvem som endrer status.
- Skriv brukerveiledning og administratorveiledning.
