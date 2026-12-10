
Dette system simulerer en webshops API samt en ekstern API til Specialisternes ETL opgave. Systemet producerer semi-syntetisk data og udstiller det gennem 2 REST API'er.

---
## Installer WSL og Docker Desktop

Systemet kører gennem Docker og Docker Compose.

For at installere Docker og Docker Compose skal du installere Windows Subsystem for Linux (WSL) og Docker Desktop.


### Windows Subsystem for Linux (WSL)

Docker skal bruge WSL for at kunne køre. For at installere det:
1. Åben PowerShell som Administrator.
2. Brug kommandoen ``wsl --install``
3. Genstart din computer
4. Åben igen PowerShell
5. Verificer installationen med kommandoen ``wsl --version``

### Docker Desktop

1. Download Docker Desktop til windows fra https://www.docker.com/products/docker-desktop/
2. Installer Docker Desktop
3. Åben docker desktop
4. Åben PowerShell og brug kommandoen ``docker --version`` for at verificere at installationen er korrekt
5. Brug kommandoen ``docker run hello-world``. Du har nu startet din første Docker container.

---
## System Overview

Systemet består af 3 hoved services:
etl_app_service: Genererer data i real-time
``internal_api_app_service``: Severer data fra webshoppens interne systemer, inkl: kunde, produkt og ordre data
``external_api_app_service``: Serverer data fra webshoppens eksterne partners systemer, inkl: mere detaljeret ordre data


Der er også andre services, der håndtere databaser, men de bliver automatisk startet, når det er nødvendigt.

### System diagram
```mermaid
flowchart TB
	cli["api client"]
	int["internal_api_app_service"]
    etl["etl_app_service"]
    ex["external_api_app_service"]
    intdb["internal_db_service"] 
    prodb["product_db_service"]
    
    
    
    
    cli -->|kalder| int & ex
	int -->|henter data fra| intdb
	etl -->|genererer data til| intdb
	etl -->|genererer data til| prodb
	ex -->|henter data fra| prodb
  

    intdb@{ shape: db}
    prodb@{ shape: db}
    cli@{ shape: rounded}
    style etl fill:#FFF9C4,stroke:#FFD600
    style intdb fill:#BBDEFB,stroke:#2962FF
    style prodb fill:#BBDEFB,stroke:#2962FF
    style int fill:#C8E6C9,stroke:#00C853
    style ex fill:#C8E6C9,stroke:#00C853
    style cli fill:#E1BEE7,stroke:#AA00FF
```
---
### Start systemet med Docker Compose

For at starte ``etl_app_service``:
1. Gå til terminalen i root af repository
2. Brug kommandoen ``docker compose up --build etl_app``

For at starte ``internal_api_app_service``:
1. Gå til terminalen i root af repository
2. Brug kommandoen ``docker compose up --build internal_api_app``
3. API'en kan tilgås på ``localhost:8001
``
For at starte ``external_api_app_service``:
4. Gå til terminalen i root af repository
5. Brug kommandoen ``docker compose up --build external_api_app``
6. API'en kan tilgås på ``localhost:8000``

For at stoppe service:
1. Gå til terminalen i projektets root
	- Brug kommandoen ``docker compose down`` for at stoppe alle services og gemme dataen i databasen
	- Brug kommandoen ``docker compose down -v`` for at stoppe alle service og slette alt dataen

>[!WARNING] Advarsel: Kørsels af API'er uden ``etl_app_service``
>Det er muligt, at køre begge API'er uden at køre eller have kørt ``etl_app_service``. Hvis ``etl_app_service`` aldrig har kørt vil der ikke være genereret data, så man vil ikke kunne trække noget ud af API'erne. Hvis ``etl_app_service`` har været kørt men ikke kører pt. vil ny data ikke blive genereret

---
## API dokumentation

Begge API'er har dokumentation i Swagger UI, der kan tilgås, når API'en kører. Her findes der oplyser om endpoints, metoder, og query parameters. API'erne kræver ikke authentication.
- For ``internal_api_app_service``: http://www.localhost:8001/docs
- For ``external_api_app_service``: http://www.localhost:8000/docs

### Fault Engine

Begge API'er har en Fault Engine, der kan simulere diverse forskellige API fejl. De fungere på samme måde og kan simulere de samme fejl.

For at starte en API service i et fault mode bruges følgende Docker Compose kommando pattern

**``external_api_app_service``**:
	``docker compose run --service-ports external_api_app python -m app.cli --fault-mode FAULT_MODE --FLAGS``
**``internal_api_app_service``**:
	``docker compose run --service-ports internal_api_app python -m app.cli --fault-mode FAULT_MODE --FLAGS``

Eksempel på ``external_api_app_service``, der bliver startet i delay mode, med et minimum delay på 3 sekunder og et max på 5 sekunder:
	``docker compose run --service-ports external_api_app python -m app.cli --fault-mode delay --delay-min-seconds 3 --delay-max-seconds 5``


Nedenfor ses en guide over alle fault modes, og flags der kan bruges sammen med dem.

| Mode                 | Beskrivelse                                                 | Flags                                            |
| -------------------- | ----------------------------------------------------------- | ------------------------------------------------ |
| `normal`             | Normal drift                                                | Ingen                                            |
| `random`             | Anvender tilfældigt en fault i stedet for normal behandling | `--random-fault-probability`                     |
| `missing_values`     | Fjerner værdier fra svaret                                  | `--missing-values-probability`                   |
| `missing_fields`     | Fjerner felter fra svaret                                   | `--missing-fields-probability`                   |
| `wrong_data`         | Ændrer datatyper for værdier i svaret                       | `--wrong-data-probability`                       |
| `drop_records`       | Fjerner records fra svaret                                  | `--drop-records-probability`                     |
| `duplicate_records`  | Duplikerer records i svaret                                 | `--duplicate-records-probability`                |
| `empty_response`     | Returnerer et tomt svar                                     | Ingen                                            |
| `malformed_json`     | Returnerer ugyldig JSON                                     | Ingen                                            |
| `delay`              | Forsinker svaret                                            | `--delay-min-seconds`  <br>`--delay-max-seconds` |
| `service_uavailable` | Returnerer HTTP 503                                         | `--failure-probability`                          |
| `rate_limit`         | Returnerer HTTP 429                                         | `--failure-probability`                          |
| `gateway_error`      | Returnerer HTTP 502, 503 eller 504                          | `--failure-probability`                          |
| `truncated_response` | Afkorter svaret                                             | Ingen                                            |
*Sandsynlighedsflag tager værdier mellem 0 og 1. Kør `docker compose run --rm external_api_app python -m app.cli --help` for at se alle CLI-flag og deres standardværdier.*
