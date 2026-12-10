# Opgave beskrivelse

Du er ansat som Data Engineer hos en webshop, der sælger elektronik. De har hyret et dataanalyse- og marketingbureau til at håndtere deres data og finde købs mønstre, der kan bruges til at optimere prissætning, produktudvalg og marketing. I den forbindelse, skal du bygge en ETL pipeline, der samler og behandler den nødvendige data, så den er klar til brug af dataanalytikerene.

Webshoppen har en intern REST API, hvor deres data om produkter, kunder og ordre er udstillet. Dette er den primære kilde i dette projekt. Webshoppen har dog ikke gemt specifikationer for deres produkter i deres interne systemer. I stedet bruger de en extern REST API til at hente den data.

Data til opgaven genereret semi-syntetisk. API'erne er ligeledes simuleret og skal kører lokalt på din egen computer gennem Docker Compose. Data generations systemet og API'erne kan findes her sammen med dokumentation for hvordan det sættes op og bruges: https://github.com/JulieSonnichsen/ETL_opgave_webshop

Opgaven er delt op i flere dele. Nogen er obligatoriske, og andre er ekstra opgaver, hvis man har tid, lyst og overskud.

```mermaid
flowchart TD

	d1[Del 1: Basis]:::core
	d2[Del 2: Ekstra kilde]:::skip
	d3[Del 3: Data validering og error handling]:::core
	d4[Del 4: Staging Area]:::ekstra
	d5[Del 5: Logging]:::ekstra
	d6[Del 6: Anonymisering]:::ekstra
	d7[Del 7: REST API]:::core
	d8[Del 8: Deployment]:::ekstra
	d9[Del 9: Data visualisering]:::ekstra
	
	
	d1 --> d2
	d1 --> d3
	d2 .-> d3
	d1 --> d4
	d3 --> d5
	d1 --> d6
	d3 --> d7
	d7 --> d8
	d7 --> d9
	d8 .-> d9
	
	
	classDef core fill:#E7EFC8, stroke:#B9D05D
	classDef ekstra fill:#C8E7EF, stroke:#5DB9D0
	classDef skip fill:#EFC8E7, stroke:#D05DB9
	
```
*Grøn: Obligatorisk, Pink: Kan fravælges, men det anbefales kraftigt at lave den, Blå: frivilligt*
*Hel linje mellem delopgaver: Delopgave A er obligatorisk for at gå videre til delopgave B*
*Stiblede linje mellem delopgaver: Delopgave A anbefales at lave for at gå viedere til delopgave B*


De generelle krav/vurderingskriterier for hele opgaven:
- Koden er velorganiseret
- Koden er veldokumenteret, hvilket inkluderer:
	- En README fil, der beskriver projektet og hvordan man køre det
	- Relevante UML diagrammer (op til kursistens eget skøn)
- Der bruges Test Driven Development (TDD) med Code Coverage ~95%
- Der bruges Continuous Integration (CI), hvilket betyder at:
	- Koden skubbes til ens remote repository ofte
	- Koden kan køres i Docker, gerne med Docker Compose, hvis der er flere containers
	- Der er sat en CI pipeline op, hvor tests bliver kørt automatisk ved push og merge bliver afvist ved fejlede tests


> [!INFO] ETL Pipelines
> **ETL pipelines** henter, behandler og gemmer data i tre stadier:
> - **Extract**: Data hentes fra kilden
> - **Transform**: Data transformeres, herunder formtransformation og validering
> - **Load**: Data gemmes i sin destination
>
>Målene for ETL pipelines er, at data kan behandles med så lidt manuel intervention som muligt, og at de skal være nemme at bygge videre på. Det betyder, at det er vigtigt at ens ETL pipeline er robust og kan håndtere forskellige fejltyper, så der ikke sker nedbrud, der skal rettes manuelt, eller at den indsamlede data bliver forurenet. 

>[!INFO] Test Driven Development (TDD)
>**TDD** er er måde at udvikle software på, hvor man skriver tests til ens kode, før man skriver koden.
>
>De hyppigst brugte testyper i **TDD** er automatiseret tests. En test vil som regel være en **Unit Test**, hvilket er en funktion, der validerer om den funktionalitet, den tester, opfører sig som forventet. **Integration Tests** er også hyppige, hvis systemet består af flere dele, der interagerer.
>
>**TDD** hjælper udviklere med, at tænke over og definere den ønskede funktionalitet tidligt i udviklingsprocessen, samt mulige edge cases, der skal tages højde for.
>
>Når kode opdateres med ny funktionalitet, kan eksisterende tests også bruges til hurtigt at validere, at den nye funktionalitet ikke har ødelagt eksisterende funktionalitet. Hvis den har, kan de problemer fanges tidligt, hvor de er nemmere at løse.
>
>**Code Coverage** er et begreb indenfor testing, der beskriver hvor stor en del af ens kode, der bliver kørt at de automatiske tests. Det kan både regnes for en kodebase som helhed, individuelle filer, eller endda individuelle pull requests. En **lav Code Coverage**, gør det mere sandsynligt, at fejl og mangler ikke bliver opdaget af testene. Der stræbes derfor ofte efter et niveau af **Code Coverage**, der er ***højere end 95%***. **Høj Code Coverage** er dog ikke en sikkerhed i sig selv. God testing testes flere scenarier. Hvilke og hvor mange afhænger af konteksten.


>[!INFO] Continuous Integration / Continuous Deployment (CI/CD)
>**CI/CD** (**C**ontinuous **I**ntegration / **C**ontinuous **D**eployment) er en gruppe af best practices i software udvikling, der hjælper en med at automatisere building, testing og deployment.
>**Continuous Integration** betyder, at kodeændringer løbende integreres i en fælles kodebase og automatisk verificeres, typisk gennem tests, linting og/eller builds.
>- Små gradvise ændringer gør det nemmere, at arbejde sammen og undgå merge konflikter og fejl
>- Fejl bliver fundet tidligt og er nemmere at spore, hvilket gør dem nemmere og hurtigere at fikse.
>
>
>**Continuous Deployment** betyder, at koden automatisk deployes til en server istedet for at gøre det manuelt, hvilket ofte tager lang tid og medfører fejl. Det gør bl.a. at downtime kan minimeres, og der kan foretages automatiske rollbacks, hvis der mod forventning opstår fejl efter deployment.
>
>*Note: **D** i CD betyder nogengange **Delivery** istedet for **Deployment**. Det betyder at kode gøres klar til deployment og deployment processen er automatiseret, men at et menneske skal manuelt godkende, når koden skal deployes.*
>
>**CI/CD Pipelines** er CI/CD i praksis. Det er en automatiseret række af steps, der f.eks. installerer dependencies, bygger applikationen, kører tests og deploye applikationen.
>
>**Github Actions** er et værktøj, man bruger til at lave CI/CD pipelines i ens Github repository. Workflows defineres i en config fil i ens repository. Regler, branch protections og env variabler defineres på github.com.
>
>---
>
>```mermaid
>flowchart TD
>
>	classDef default fill:#eee, stroke:#999
>	classDef succes fill:#dfd, stroke:#9c9
>	classDef fail fill:#fdd, stroke:#c99
>	
>	f1[pull request]
>	f2[install dependencies]
>	f3[build]
>	f4[run tests]
>	f5-1[merge approved]:::succes
>	f5-2[merge is cancelled]:::fail
>	f6[code is deployed on server]:::succes
>	
>	f1 -->|pipeline start triggered| f2
>	
>	f2 --> f3
>	
>	f3 --> f4
>	
>	f4 -->|tests pass| f5-1
>	
>	f4 -->|tests fail| f5-2
>	
>	f5-1 --> f6
>	
>	
>	
>```


---
## Del 1 - Basis
*Obligatorisk*


Hent data om produkter, kunder og ordre fra webshoppens interne REST API og gem dem i din egen database.
- Dataen skal gennem i en relationel database, som også kører i Docker
- Databasen skal sættes op og opdateres med database migrations
- Dataen skal kunne hentes kontinuerligt

>[!INFO] Database Migrations
>**Database Migrations** er ændringer i en databases struktur, der bliver hånteret gennem versionsstyret filer (ofte SQL scripts). Hver gang databasens schema opdateres, oprettes en ny fil. Eksisterende filer må ikke ændres. Skal et felt f.eks. omdøbes eller slettes, gøres dette i en ny fil.
>
>Ved at lade versionerne bygge ovenpå hinanden sikres en skånsom overgang til nye versioner, da eksisterende databaser blot kan opdateres og ikke skal genbygges. Dette er især vigtigt, når man arbejder i teams.
>
>Der er forskellige tools, der kan bruges til **Database Migrations**. Hvilket tool, der er bedst afhænger af, hvilke andre sprog, frameworks og tools, der bliver brugt i projektet. Det er også muligt at bygge sin egen migration runner. 

---
## Del 2 - Ekstra kilde
*Kan springes over, men det anbefales kraftigt at lave den*

Som nævnt i introduktionen, har webshoppen ikke produkt specifikationer i deres eget data, men det skal hentes fra en ekstern REST API.

I denne opgave skal du hente produkt specifikationer fra den eksterne API koble med produkter fra webshoppens egen data.

---
## Del 3 - Data validering og error handling
*Obligatorisk*

Implementer error handling og datavalidering i din ETL pipeline. Din pipeline skal kunne håndtere typiske fejl, f.eks. API nedbrud og netværksproblemer. Din pipeline skal også kunne håndtere forurenet data og vurdere hvornår data skal gemmes, rettes eller kasseres.

Både den interne og eksterne API har Fault Engines, der kan simulere forskellige fejl. Dette kan hjælpe med teste og vurdere fejlhånteringen af dit system.

---
## Del 4 - Staging Area
*Frivillig*

Implementer et Staging Area i din ETL pipeline. Data skal gemmes i Staging Area efter Extract stadiet og hentes fra Staging Area før Transform Stadiet. Ved et nedbrud mellem Extract- og enden på Load-stadiet, skal data fra Staging Area kunne bruges istedet for at genhente dataen.

>[!INFO] Staging Area
>Et **Staging Area** er en datastore, hvor indhentet data bliver gemt persistent mellem **Extract** og **Transform** stadierne i en **ETL pipeline**.
>
>Et **Staging Area** gemmer data, der er så tæt på dets original form som muligt. I systemer, hvor det ikke er muligt eller er ressourcekrævende at genhente data, er det ofte en nødvendig backup i tilfælde af fejl eller nedbrud. At have data gemt i original stadiet kan også hjælpe med at opspore og rette fejl i databehandlingen.
>
>Et **Staging Area** kan være en seperat database fra distinations databasen, men det behøver det ikke at være. Det vigtigste er, at der er en klar adskillelse af data i forskelige stadier af data behandling.

---
## Del 5 - Logging
*Frivillig*

Logging kan hjælpe med at opspore årsager til fejl, nedbrud eller fejlbehandlet data.

Byg et Logging System til din ETL pipeline. Overvej hvad, der er vigtigt at logge og hvilket log-level, der er passende.

Valg af værktøj, frameworks, samt scope af systemet er frit.

---
## Del 6 - Data anonymisering
*Frivillig*

For at webshoppen kan dele bruger data, skal den første anonymiseres, så den ikke kan spores tilbage til specifikke individer. For at data skal bruges til data analyse og marketing, skal brugeren også give sammentykke til dette jvf. GDPR.

Anonymiser bruger data i Transform stadiet af din ETL pipeline. Overvej, hvilke felter der skal slettes, gemmes eller ændres.

Overvej også hvordan sammentykke til datanalyse og marketing skal indhentes. (Dette er en teoretisk øvelse, intet skal implementeres teknisk)


---
## Del 7 - REST API
*Obligatorisk*

Byg en REST API, som kan bruges til at dele din data med med de eksterne partnere. Overvej, om det giver mening, at kunne filtrere, sortere og paginere requests til API'en.

Krav/vurderingskriterier til API'en:
- API'en gør brug af de korrekte HTTP metoder
- API'en gør brug af de korrekte HTTP koder
- API'ens endpoints følger REST konventioner
- API'en er veldokumenteret og en person uden adgang til dig eller din kodebase kan bruge den
- Der er god fejlhåndtering


---
## Del 8 - Deployment
*Frivillig*

Deploy din ETL Pipeline og API til en Cloud Server (se Specialisternes guide til Cloud Deployment).

Overvej, om der skal implementeres mere sikkerhed i dit system, før det skal deployes, f.eks:
- API rate limiting
- Authentication

Udvid din CI pipeline til også at kunne håndtere automatisk deployment eller delivery,
 
>[!MISSING] TODO: Praktisk guide til deployment
>Hvis deployment skal tilbydes som opgave, skal er findes en Cloud løsning til hvordan de kan deploye deres systemer samt en guide til hvordan de skal gøre det. Hvis dette ikke er gjort ved opgavens opstart, **skal deployment opgaven slettes.**

>[!MISSING] TODO API'er skal deployes af Specialisterne
>Hvis kursisterne skal deploye deres egne systemer, skal de API'er de kalder også være deployet. Hvis dette ikke er gjort ved opgavens opstart, **skal deployment opgaven slettes.**



---
## Del 9 - Data visualisering
*Frivillig*

I denne opgave aggere du istedet som datanalytiker hos det marketingsbureau, som webshoppen har hyret.

Lav et dashboard, med datanalyse, visualiseringer og insights.

Valg af værktøj/platform er frit.


>[!MISSING] TODO lav købsmønstre
>Da ordre dataen er syntetisk genereret, vil der ikke være købsmønstre i dem. Dette er nødtvendigt for at kunne få noget ud af data visualiseringen. Hvis dette ikke er implementeret ved opgavens opstart, **skal data visualisering opgaven slettes.**

