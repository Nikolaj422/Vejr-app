# Vejr-app

hvad koden gør når man runner den

view starter appen og viser live data 

live data opretter derefter sin viewmodel fra, som læser det seneste valg og favoritterne 

derefter slår den byens koordinater op og kalder på fetch air quality

som henter dataen hos open meteo(vores hjemmeside hvor vi henter vores data), dataen lægges i state

derefter tegnes grafen ud fra state 

vælger brugeren så at skifte by skriver bindingen byen i state og trin 3-5 kører igen. et nyt parameter tegner derimod kun siden igen, da alle parametre er hentet

går der så noget galt fanges fejlen og lægger en besked i stat hvorefter beskeden vises i stedet for grafen

historie virker på samme måde her går den bare ind og henter past days 

refleksion 

view ved ikke hvor data kommer fra og modellen ved ikke at der findes en skærm

single source of truth 

den valgte by og de valgte parametre samt den hentede data og fejl beskeden står et sted i vores vm.state som er en dataclass i hver viewmodel det er her underteksten, grafens titel og tabellen alle læses
byer og paramtre står kun i deres egen fil og det samme gør API adressen og de gemte valg

fejl håndtering 

her bruger modellen timeout og raise for status her rejser den selv en fejl med en besked hvis svaret ikke indenholder data her fanger viewmodel fejlen og skriver den tekniske fejl i terminalen og lægger en besked i state.error message hvorefter view så viser beskeden men brugerne kan stadigvæk vælge en anden by og opdatere uden at skulle starte appen igen 

valg af ui

her vælger vi byen i ui.select, da vi ellers ville skulle havde en knap for hver by
parametrene vælges med ui.toggle fordi vi kan se de fem muligheder på en gang og vi kan skifte med et enkelt klik. dataen viser vi som en linjegraf da det er en tidsserie og en tabel til de præcise tal 
ui.notify bruges kun til korte bekræftelser mens fejl står som tekst på siden 

refleksion hvad kunne jeg havde gjort anderledes

jeg gentager meget af det samme kode men jeg kunne måske godt havde samlet det til en fælles funktioner hvor det kunne lade sig gøre 


