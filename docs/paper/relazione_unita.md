# L'Evoluzione dei Nomi: Diversità Culturale, Influenza dei Media e Individualismo nei Nomi dei Neonati (USA vs. Italia)

**Autori:** Elia Friberg, Matteo Raggi — Alma Mater Studiorum, Università di Bologna

**Abstract** — Questo lavoro analizza come sono cambiate le scelte dei nomi dei neonati negli Stati Uniti (1880–2025) e in Italia (1999–2024), mettendo a confronto due culture diverse per comprendere le mode onomastiche, l'impatto dei mass media e l'evoluzione dei ruoli di genere. Attraverso l'analisi dei dati di milioni di nascite, emergono tre risultati principali. Primo, in entrambi i paesi i genitori cercano sempre più nomi unici e variati, riducendo la concentrazione sui pochi nomi tradizionali del passato, mentre le preferenze americane e italiane si stanno lentamente avvicinando. Secondo, analizzando 152 eventi nel mondo del cinema, della musica e dello sport, dimostriamo che i personaggi dei film e delle serie TV (+232%) e le star della musica pop (+263%) scatenano vere e proprie mode collettive che durano negli anni. Per verificare che i segnali sui conteggi rari non siano artefatti indotti dalla scala massiva dei database nazionali, applichiamo inoltre l'*inference stress test* esatto di Poisson/Garwood proposto da Roccetti (2026) ai 17 casi-studio di picco/crollo e ai 152 eventi dell'Event Study, confermando la solidità strutturale della grande maggioranza delle stime e isolando puntualmente le code a bassa numerosità. Terzo, la diffusione dei nomi gender-neutral (unissex) mostra una profonda differenza culturale: negli USA l'uso di nomi neutri è in costante crescita (dal 7,3% all'8,8%), mentre in Italia rimane un fenomeno quasi del tutto assente (sotto lo 0,2%).

**Parole chiave:** diversità onomastica, individualismo culturale, test di Mann-Kendall, event study, test di Garwood, inference stress test, nomi dei neonati, confronto USA-Italia

---

## 1. Introduzione

Scegliere il nome di un figlio è, all'apparenza, una delle decisioni più intime e private che un genitore possa prendere. Nonostante questo, l'analisi demografica su grande scala rivela come la scelta sia fortemente condizionata da dinamiche sociali collettive: milioni di genitori, senza alcuna coordinazione esplicita, finiscono per convergere simultaneamente sulle medesime preferenze per poi abbandonarle in blocco nel giro di pochi anni. Questo fenomeno solleva un interrogativo sociologico fondamentale: quanto di genuinamente "individuale" permane in una decisione anagrafica e in che misura essa sia invece guidata da forze esterne, quali la cultura di massa, lo shock mediatico, le trasformazioni valoriali o le normative nazionali?

A differenza di altri domini culturali (come la musica, la moda di abbigliamento o i prodotti mediatici) in cui le preferenze individuali sono sollecitate da campagne pubblicitarie o da algoritmi di raccomandazione (tematiche vagliate in fase preliminare di ricerca, quali i bias nei sistemi di raccomandazione o la teoria dell'onnivoro culturale sui dati GSS), l'onomastica rappresenta un cosiddetto **osservatorio di laboratorio "puro"** (Lieberson, 2000). In pratica non esiste un'industria commerciale che promuova attivamente un nome a discapito di un altro, e di conseguenza, le fluttuazioni temporali riflettono quasi esclusivamente l'evoluzione spontanea del gusto sociale e l'impatto degli stimoli ambientali.

Dal punto di vista teorico, il dibattito sociologico sul gusto sociale si articola principalmente attorno a due paradigmi interpretativi complementari. Da un lato, il modello delle mode interne formalizzato da Lieberson (2000) e Lieberson e Bell (1992) interpreta l'evoluzione dei nomi come un processo prevalentemente endogeno, regolato da meccanismi spontanei di saturazione e da latenti dinamiche di distinzione sociale, in cui i genitori abbandonano i nomi divenuti troppo popolari per adottare altre varianti. Dall'altro lato, la prospettiva di Twenge et al. (2010, 2016) collega il costante declino della quota dei nomi tradizionali nei paesi occidentali ad una trasformazione valoriale di lungo periodo verso un crescente individualismo culturale, in cui la decisione anagrafica diventa un veicolo per affermare l'unicità e la singolarità del neonato anziché la sua appartenenza comunitaria.

A questa dinamica valoriale di lungo periodo si sovrappone, nei decenni più recenti, il potente catalizzatore della globalizzazione. La diffusione capillare di infrastrutture di distribuzione culturale su scala mondiale, le piattaforme di streaming cinematografico e televisivo, le reti musicali globali e i social media, ha ridotto drasticamente i tempi e le barriere nella circolazione dei simboli e delle mode. Di conseguenza, shock culturali originati in un preciso contesto (come una serie TV di successo o un'icona della musica pop globale) sono in grado di sollecitare simultaneamente le preferenze dei genitori su entrambe le sponde dell'Atlantico, guidando una convergenza distributiva tra paesi storicamente distinti per tradizioni e vincoli normativi, come gli Stati Uniti e l'Italia. Più di recente, Ogihara (2025) e Fan et al. (2025) hanno validato l'impiego delle quote di concentrazione dei nomi dominanti come *proxy* statisticamente affidabile per misurare la diversità complessiva dell'onomastica, anche in presenza di distribuzioni storiche parzialmente troncate.

Nonostante la ricchezza di questi contributi, la quasi totalità degli studi esistenti si limita ad un'analisi mono-nazionale (focalizzata prevalentemente sul contesto statunitense o anglosassone). Manca nella letteratura uno studio comparativo che metta a confronto la dinamica americana con un contesto continentale europeo caratterizzato da una differente struttura demografica e da vincoli giuridico-regolatori più rigidi, come quello italiano. Il presente lavoro intende colmare questo vuoto attraverso una comparazione tra Stati Uniti (1880–2025) e Italia (1999–2024).

Per strutturare l'indagine empirica in modo rigoroso, il lavoro è organizzato attorno a tre domande di ricerca formali (`RQ1`, `RQ2`, `RQ3`):

1. **RQ1 — Diversificazione di Lungo Periodo e Convergenza USA-Italia**: La diversità dei nomi sta aumentando in modo sistematico in entrambi i contesti nazionali? Le preferenze italiane e americane tendono a convergere a livello distributivo per effetto della globalizzazione mediale, oppure mantengono traiettorie indipendenti?
2. **RQ2 — Risposta Causale agli Shock Mediatici e Persistenza**: Gli eventi culturali di massa (personaggi cinematografici/TV, star della musica pop, imprese sportive) generano un incremento temporale significativo e causale nell'adozione dei nomi esposti rispetto a controlli non esposti appaiati? Tale risposta è temporanea o mostra un'adozione strutturale permanente nel tempo?
3. **RQ3 — Evoluzione delle Norme di Genere ed Emergenza dei Nomi Gender-Neutral**: L'evoluzione dei ruoli di genere si traduce in una maggiore diffusione dei nomi non marcati rispetto al sesso (*unisex* / *gender-neutral*), oppure permangono vincoli normativo-culturali differenziali tra America e Italia?

Il resto del paper è organizzato come segue: la Sezione 2 descrive i dataset, le metriche, la metodologia d'Event Study con controlli appaiati e l'*inference stress test* di Roccetti (2026) basato sull'intervallo esatto di Garwood (1936); la Sezione 3 presenta le evidenze empiriche per ciascuna domanda di ricerca insieme alla validazione strutturale sui conteggi rari; la Sezione 4 discute le implicazioni sociologiche, la robustezza geografica e strutturale; infine, la Sezione 5 sintetizza i contributi principali del lavoro.

---

## 2. Metodologie e Dati

### 2.1 Fonti dei dati

Per rispondere alle domande di ricerca è stato necessario basarsi su due record storici di nomi dati alla nascita, uno per gli Stati Uniti e uno per l'Italia, che si sono rivelati molto asimmetrici per struttura e accessibilità.

**Stati Uniti:** La fonte primaria usata è stata la *Social Security Administration* (SSA), che dal 1997 pubblica annualmente l'archivio "Baby Names from Social Security Card Applications" (`https://www.ssa.gov/oact/babynames/names.zip`), rilasciato in dominio pubblico. L'archivio contiene un file per ogni anno dal 1880 al 2025, con record `nome,sesso,conteggio` per ogni combinazione osservata; l'unico limite dichiarato è una soglia di soppressione statistica per nomi con meno di 5 nascite. Dopo la pulizia, la tabella risultante conta oltre 2,18 milioni di combinazioni `nome/anno/sesso`.

**Italia:** Il piano di ricerca iniziale prevedeva, per l'Italia, un'acquisizione analoga a quella degli Stati Uniti, a partire da un archivio ufficiale scaricabile. Non è stato possibile perché l'ISTAT non pubblica una tabella cumulativa bulk `nome × anno × sesso × conteggio` attraverso i suoi canali ufficiali (dovrebbe essere disponibile tramite il portale "Open Data / High Value Datasets", ma quel dataset non è presente).

La raccolta manuale è stata svolta in una prima fase (2004 e 2006–2024), attingendo a 14 PDF ISTAT con nomix.it come fonte secondaria per gli anni non altrimenti reperibili, per poi passare, in una seconda fase, allo strumento ufficiale ISTAT "contanomi" disponibile online.

L'interfaccia pubblica di contanomi limita la visualizzazione ai primi 10–50 nomi per anno, ma una richiesta diretta al servizio ISTAT permette di accedere all'intera distribuzione. Analizzando il codice JavaScript dello strumento (`istat.it/dati/calcolatori/contanomi/`) è stato individuato il servizio web che lo alimenta: un endpoint JSONP non documentato pubblicamente, privo di restrizioni in `robots.txt`.

Il parametro `limit` della richiesta non è vincolato all'intervallo 10–50 mostrato dall'interfaccia: per il 2022–2024 restituisce l'intera distribuzione (~25.000 nomi distinti per sesso, percentuali che sommano a ~100%, nessuna soglia di soppressione osservabile), mentre per gli anni precedenti il servizio impone un limite massimo per richiesta non costante e non documentato, individuato per ciascun anno tramite ricerca binaria. La copertura media risultante è dell'86% delle nascite sui 26 anni, con un minimo del 66% nel 2021 (il caso peggiore; si veda Fig. 2 / `fig3_istat_coverage.png`). Poiché il servizio restituisce i nomi in ordine di frequenza decrescente, ciò che si perde negli anni a copertura parziale è la coda dei nomi più rari: i nomi catturati sono sempre i più diffusi, quelli con la quota di nascite maggiore.

Prima di adottare questi dati come fonte primaria sono stati eseguiti due controlli: (a) i valori estratti per il 2024 sono stati confrontati con quelli della raccolta manuale, risultando identici; (b) l'impatto della copertura variabile sulle metriche utilizzate è stato quantificato empiricamente, non assunto (si veda Sezione 2.4). La finestra comparabile USA/Italia risultante, **1999–2024** (26 anni), coincide con il limite reale oltre il quale l'ISTAT non dispone di dati a livello di singolo nome.

### 2.2 Pulizia e normalizzazione

Per gli Stati Uniti, ogni file annuale è stato aggregato in una tabella (`anno, nome, sesso, conteggio, nascite totali per sesso, frequenza relativa`), con la frequenza relativa calcolata sul totale delle nascite dello stesso sesso in quell'anno. Le metriche sono calcolate separatamente per sesso, scelta necessaria per la comparabilità con l'Italia.

Per l'Italia, la tabella (~219.000 righe) è ottenuta direttamente dal servizio web, con una colonna `percent` verificata essere stata calcolata sul totale reale delle nascite di quell'anno/genere, non solo sul sottoinsieme catturato dallo scraping. Questa proprietà rende possibile usare la quota di concentrazione come metrica robusta anche negli anni con copertura non totale.

### 2.3 La metrica di diversità primaria e il ruolo dell'entropia di Shannon

Il piano di ricerca originario prevedeva l'uso dell'entropia di Shannon come metrica primaria in entrambi i paesi:

```
H(anno, sesso) = - sum_i p_i * log2(p_i)
```

dove `p_i` è la frequenza relativa dell'i-esimo nome in quell'anno/sesso. Per gli Stati Uniti questo calcolo resta diretto (`fig2_us_entropy_1880_2025.png`): un minimo relativo attorno agli anni '40–'50 (baby boom), seguito da una crescita pressoché ininterrotta dagli anni '60 a oggi.

Per l'Italia, invece, la copertura variabile rende l'entropia calcolata sistematicamente distorta verso il basso, e in misura diversa da un anno all'altro; si è quindi mantenuta come metrica primaria la **quota di concentrazione dei primi N nomi** (top-10 e top-50), un proxy di diversità validato in letteratura (Ogihara, 2025; `r ≈ -0,96` a `-0,99` con un indice di varietà indipendente), che dipende solo dai nomi più popolari.

### 2.4 Validazione scientifica

Questa sezione distingue esplicitamente due categorie di verifica: **test di ipotesi formali** (`H0`/`H1`/`α = 0,05` dichiarati) e **controlli di robustezza/sensibilità**, che non testano un'ipotesi statistica ma quantificano quanto una conclusione cambierebbe con una scelta metodologica diversa.

- **Mann-Kendall** (Mann, 1945; Kendall, 1975). `H0`: nessun trend monotono; `H1`: trend monotono (crescente/decrescente). Su tutte le combinazioni testate sui dati USA, `H0` è respinta con `p < 0,001`.
- **Wilcoxon a coppie appaiate** (Wilcoxon, 1945; livello USA vs Italia, 26 anni appaiati, primi 10 e primi 50 nomi). `H0`: mediana delle differenze appaiate uguale a zero. Respinta per entrambi i sessi e a entrambe le soglie con `p = 2,98 × 10^-8`: l'Italia è sistematicamente più concentrata in ogni singolo anno, indipendentemente da quanti nomi si contano.
- **Mann-Kendall sulla serie differenza (USA−Italia)**, primi 10 e primi 50: per le femmine il risultato è coerente a entrambe le soglie, `H0` respinta (primi-10 `p = 1,6 × 10^-5`; primi-50 `p = 4,8 × 10^-3`), divario in riduzione. Per i maschi il risultato dipende dalla soglia: `H0` non respinta ai primi 10 (`p = 0,078`, divario stabile), ma respinta ai primi 50 (`p = 5,0 × 10^-7`, divario in lieve allargamento).
- **Mann-Kendall sulla similarità coseno USA-Italia**: `H0` respinta per entrambi i sessi (maschi `p = 2,4 × 10^-12`, `τ = 0,98`; femmine `p = 2,8 × 10^-11`): convergenza statisticamente robusta.
- **Intervalli di confidenza bootstrap** sulla pendenza di Sen (percentile, 2000 iterazioni): non costituiscono un test di ipotesi formale in senso stretto; la non sovrapposizione è riportata come conferma supplementare del test Mann-Kendall sulla serie differenza.
- **Controllo di robustezza alla profondità di copertura per concentrazione ed entropia**: il troncamento artificiale dei due anni italiani completi alle profondità reali degli altri anni mostra che la distorsione sulla quota primi-10/primi-50/primi-100 è **esattamente zero a ogni profondità testata**, mentre l'entropia di Shannon mostra una distorsione monotona dal `-19%` al `-50%` (`fig4_coverage_bias_check.png`): da qui la scelta di riportare l'entropia italiana solo per il 2022–2024.
- **Controllo di robustezza della similarità coseno rispetto alla copertura**: la distorsione resta sotto l'1,9% per la maggior parte delle profondità storiche osservate, sale fino al 7,2% al livello di troncamento più severo (profondità 137, anno 2021) e scende sotto lo 0,46% per tutte le profondità superiori a 1.000 nomi.
- **Controllo di robustezza geografica** (Sezione 3.6): usa i dati SSA per stato per verificare se i casi-studio RQ2 più solidi si muovono in modo uniforme su tutti gli stati o concentrato in pochi.
- **Controllo di robustezza strutturale sui conteggi rari** (Sezioni 2.6 e 3.9): applica l'*inference stress test* di Roccetti (2026), basato sull'intervallo esatto di Garwood (1936), per valutare la solidità intrinseca dei conteggi di RQ2 e dell'Event Study in modo completamente indipendente dalla dimensione del denominatore nazionale `N`.

### 2.5 Rilevamento di spike ed eventi culturali (RQ2)

Per ogni `nome/sesso/anno` si calcola il rapporto tra il conteggio dell'anno e la mediana dei 3 anni precedenti, con una soglia minima di conteggio per escludere rumore statistico su numeri piccoli. Il metodo produce solo candidati: nessuno è stato accettato senza (a) verifica della plausibilità della causa proposta tramite ricerca web indipendente, e (b) verifica di coerenza temporale (l'evento deve precedere il picco/crollo di un intervallo compatibile con concepimento e nascita, 9–18 mesi). Il metodo è stato validato recuperando correttamente tre casi noti in letteratura prima ancora di essere confermati via ricerca: Elsa (*Frozen*, 2013), Khaleesi (*Game of Thrones*), Isabella (*Twilight*); si veda anche l'ONS britannico (2015) per un precedente istituzionale.

Lo stesso metodo, invertito, individua i crolli con una soglia di base pre-crollo scalata alla popolazione (`≥300` nascite USA, `≥100` Italia). Durante questa ricerca sono stati intercettati e scartati due falsi positivi italiani ("Nicolò" e "Desirè"), rivelatisi puri artefatti di trascrizione ISTAT legati a un cambio nella codifica dell'accento a metà serie.

Per superare il rischio di *HARKing*, RQ2 include un **Event Study quantitativo** su un campione di `N = 152` eventi mediatici documentati oggettivamente (1999–2024, USA e Italia), estratti da archivi ufficiali (Box Office Mojo, Cinetel, Billboard Hot 100, FIMI Top of the Music, Auditel, FIFA, Lega Serie A). Per ogni nome esposto si calcola la variazione percentuale tra frequenza media pre-evento (3 anni precedenti) e post-evento (2 anni successivi), confrontata con la variazione *mediana* di un **gruppo di controllo** (tutti gli altri nomi dello stesso sesso e paese con frequenza pre-evento entro il `±35%`). L'**impatto netto DiD** (*Difference-in-Differences*) è la differenza tra la variazione del nome esposto e quella mediana dei controlli; la significatività è testata con Wilcoxon per ranghi con segno per categoria mediatica e sul totale.

### 2.6 Inference stress test per conteggi rari: Garwood e indice Z_R di Roccetti

Nell'analisi di fenomeni rari su basi dati di grandi dimensioni emerge una distorsione statistica ben precisa, diagnosticata da Roccetti (2026) nel contesto dell'epidemiologia e dell'intelligenza artificiale clinica: quando un database conta milioni di record, gli strumenti asintotici classici tendono a produrre p-value "ultra significativi" che riflettono la scala massiva del denominatore più che la reale solidità del fenomeno osservato. I nostri dati di RQ2 e dell'Event Study presentano esattamente questa struttura. Il numero di nascite associate a un singolo nome in un dato anno è spesso un *conteggio raro* (`n`), osservato però su un denominatore demografico enorme (`N`, pari a `2–3×10⁵` nati annui per sesso in Italia e `1–2×10⁶` negli Stati Uniti), con una proporzione osservata `p_hat = n / N` molto piccola (`n << N`).

**Perché l'approssimazione gaussiana di Wald è inadeguata.** Nell'approccio asintotico convenzionale (metodo di Wald), si assume che la variabilità di `p_hat = n / N` segua una curva gaussiana simmetrica con errore standard:

```
SE_Wald = sqrt( p_hat * (1 - p_hat) / N ),    IC_Wald(n) = n ± 1,96 · sqrt( n · (1 - p_hat) )
```

e si valuta la significatività contro l'ipotesi nulla `H0: p = 0` tramite `Z_Wald = p_hat / SE_Wald`. Come evidenzia Roccetti, applicare questa approssimazione normale e simmetrica a conteggi rari e discreti su gruppi molto numerosi introduce due distorsioni di fondo. Da un lato, un denominatore `N` enorme agisce da riduttore di varianza che comprime `SE_Wald` verso zero, stringendo artificialmente gli intervalli di confidenza e abbassando i p-value fino a creare una percezione gonfiata di precisione. Dall'altro, la distribuzione reale dei conteggi rari non è gaussiana ma discreta, vincolata allo zero e asimmetrica a destra. Sui nostri dati a numerosità minima questo significa che l'intervallo simmetrico di Wald può persino scendere sotto zero (nascite negative), e poiché `Z_Wald = sqrt(n / (1 - p_hat)) ≈ sqrt(n)`, il test contro `H0: p = 0` supera la soglia `1,96` (`p < 0,05`) già a partire da `n = 4`, confondendo la semplice diversità da zero con la solidità della stima.

**Intervallo esatto di Garwood e stress test Z_R di Roccetti.** Nel regime degli eventi rari (`n << N`), la distribuzione binomiale converge praticamente alla distribuzione di Poisson, la cui variabilità naturale è ancorata al solo conteggio osservato (`Var = μ`). L'errore standard esatto di Poisson per un tasso `λ_hat = n / N` è quindi `SE_Poisson(λ_hat) = sqrt(n) / N`, proporzionale alla scarsità reale degli eventi e non compresso artificialmente dai non-eventi.

Per evitare qualsiasi ipotesi di simmetria gaussiana, Garwood (1936) costruisce l'intervallo di confidenza esatto al 95% (`α = 0,05`) mappando i conteggi di Poisson sui quantili della distribuzione chi-quadrato (`χ²`):

```
L_G(n) = ½ · χ²(2n, α/2),
U_G(n) = ½ · χ²(2(n+1), 1 - α/2),
IC_Garwood(n) = [ L_G(n), U_G(n) ]
```

L'uso di `2n` e `2(n+1)` gradi di libertà rispetta il vincolo di positività allo zero (`L_G(n) > 0` per ogni `n ≥ 1`) e modella dinamicamente l'asimmetria a destra dei piccoli conteggi, convergendo verso l'intervallo simmetrico di Wald solo quando `n` diventa elevato.

Il passo metodologico introdotto da Roccetti (2026) consiste nel riutilizzare il limite inferiore esatto di Garwood non come semplice bordo descrittivo, ma come *soglia di resistenza* (benchmark nullo `H0 = L_G(n) / N`) in uno stress test attivo calcolato con l'errore standard esatto di Poisson. Scrivendo l'indice in scala di tassi (`λ_hat = n / N`), il denominatore `N` si cancella esattamente:

```
Z_R(n) = ( λ_hat − L_G(n)/N ) / SE_Poisson(λ_hat)
       = ( n/N − ½·χ²(2n, α/2)/N ) / ( √n / N )
       = ( n − ½·χ²(2n, α/2) ) / √n
```

Grazie a questa cancellazione algebrica, `Z_R(n)` dipende *unicamente dal conteggio grezzo osservato `n`*: l'indice è completamente invariante rispetto alla dimensione `N` del database e neutralizza l'inflazione di significatività dovuta alla scala dei grandi archivi.

Come chiarito esplicitamente da Roccetti, l'indice `Z_R(n)` non sostituisce un test di ipotesi frequentista tradizionale, ma agisce come **indice descrittivo standardizzato di distanza strutturale** (*"a standardized descriptive index of structural distance"*) che misura quanti errori standard di Poisson separano la stima osservata dal suo estremo inferiore esatto di incertezza. Al crescere di `n`, per gli sviluppi asintotici del quantile `χ²`, `Z_R(n)` cresce monotonicamente e converge in modo naturale al riferimento normale `1,96` per `α = 0,05`. Valori vicini a `1,96` indicano quindi conteggi strutturalmente solidi e ormai prossimi al regime gaussiano. Valori sensibilmente più bassi segnalano invece stime che poggiano su una base numerica esigua, dove l'incertezza intrinseca degli eventi rari resta elevata.

### 2.7 Limiti metodologici principali

1. La soglia di soppressione SSA sottostima leggermente la diversità storica USA; inoltre il dataset SSA registra richieste di Social Security Number, non nascite: per i nati prima del 1937 (anno di avvio delle assegnazioni) compaiono solo le persone sopravvissute fino a richiedere un numero da adulte. Rispetto alle nascite ufficiali registrate dal National Center for Health Statistics (NCHS, l'ufficio statistico dei CDC) manca oltre la metà dei nati fino al 1915 e ancora il 10–15% intorno al 1935, mentre dal 1955 il divario si stabilizza al 2–8%. La selezione non è casuale (il Social Security Act del 1935 escludeva lavoratori agricoli e domestici, categorie in cui era concentrata gran parte della popolazione afroamericana del Sud, la cui diversità onomastica risulta sottorappresentata nei dati di quegli anni). Le stime pre-1937 vanno quindi lette come indicative; restringendo Mann-Kendall al periodo 1937–2025 il trend di deconcentrazione resta fortemente significativo (`τ = -0,95` maschi, `-0,78` femmine, `p < 10^-26`). Le analisi comparative USA-Italia, l'Event Study e RQ3 (1999–2024) non sono interessate dal problema.
2. La copertura ISTAT variabile per anno non distorce la quota di concentrazione ma limita l'entropia italiana al 2022–2024.
3. Il servizio ISTAT usato non è un'API pubblicamente documentata, ma i dati grezzi sono conservati in repository per garantire riproducibilità.
4. Il confronto USA/Italia è limitato alla finestra 1999–2024.
5. Il legame tra un picco/crollo e un evento culturale resta correlazionale, non causale in senso stretto.
6. Il controllo di robustezza geografica ha copertura disomogenea tra i casi (da 7 a 51 stati con dati sufficienti), un rischio di survivorship bias sui casi a `n` più basso che viene quantificato in modo indipendente tramite l'indice `Z_R` di Garwood–Roccetti (Sezione 3.9).

---

## 3. Risultati

### 3.1 La diversità cresce in entrambi i paesi, ma l'Italia resta indietro

Negli Stati Uniti, la quota di nascite maschili coperta dai primi 10 nomi è passata da circa il 44% nel 1880 a circa l'8% nel 2025: un crollo di oltre cinque volte in 145 anni, monotono e statisticamente solidissimo (Mann-Kendall, `p < 0,001` su tutte le 18 combinazioni testate). Partendo dal 1937, primo anno di registrazione piena, la quota scende comunque dal 34% all'8%.

Sulla finestra comparabile 1999–2024 (`fig5_us_italy_top50_comparison.png`), l'Italia parte più concentrata degli Stati Uniti e resta più concentrata per tutti i 26 anni osservati, sia ai primi 10 sia ai primi 50 nomi: il test di Wilcoxon a coppie appaiate è fortemente significativo a entrambe le soglie (`p = 2,98 × 10^-8`, statistica pari a 0 su 26 confronti in tutti e quattro i casi sesso/soglia).

Emerge inoltre una marcata asimmetria strutturale tra i sessi in entrambi i paesi: i nomi femminili risultano stabilmente meno concentrati rispetto a quelli maschili. Negli USA, la quota primi-50 per le femmine scende dal 58,4% nel 1880 al 21,4% nel 2025 (pendenza di Sen `-0,0022`/anno, `p < 0,001`), mentre per i maschi scende dal 70,3% al 25,0% (Sen `-0,0022`/anno). Lo stesso divario si ritrova in Italia (primi-50 nel 1999: 56,4% femmine contro 67,3% maschi; nel 2024: 46,8% contro 53,3%).

Sulla velocità con cui il divario tra i due paesi si muove:
- **Femmine:** risultato coerente a entrambe le soglie: l'Italia diversifica significativamente più in fretta degli USA (Sen primi-10: `-0,0033` vs `-0,0011`/anno; primi-50: `-0,0041` vs `-0,0028`/anno; serie differenza significativa a primi-10 `p = 1,6 × 10^-5` e primi-50 `p = 4,8 × 10^-3`). Il divario femminile si sta chiudendo.
- **Maschi:** dipende dalla soglia. Ai primi 10 le pendenze sono statisticamente indistinguibili (USA `-0,0020`, Italia `-0,0023`/anno; serie differenza `p = 0,078`, divario stabile). Ai primi 50 gli USA diversificano più rapidamente dell'Italia (USA `-0,0064` vs Italia `-0,0055`/anno; serie differenza `p = 5,0 × 10^-7`, lieve allargamento).

### 3.2 I due paesi si stanno anche avvicinando tra loro

Misurando la similarità coseno tra le distribuzioni complete di nomi dei due paesi anno per anno e per sesso (`fig6_us_italy_convergence.png`), il trend è netto e statisticamente fortissimo per entrambi i sessi: per i maschi la similarità triplica quasi (da 0,066 a 0,176 tra il 1999 e il 2024, `p = 2,4 × 10^-12`, `τ = 0,98`), per le femmine più che raddoppia (da 0,119 a 0,302, `p = 2,8 × 10^-11`). Un esempio concreto: Liam e Noah, assenti dalla top-30 italiana nel 1999, ci sono entrati stabilmente entro il 2024.

### 3.3 Event Study Confermativo sugli Impatti Mediatici (RQ2)

Su un campione complessivo di `N = 152` eventi mediatici documentati oggettivamente (1999–2024), l'esito complessivo dell'Event Study conferma un impatto causale delle esposizioni mediatiche di massa (Wilcoxon per ranghi con segno complessivo: `W = 2761,5`, `p = 1,97 × 10^-8`; `fig7_event_study_categories.png`):

1. **Cinema & Serie TV (`N = 71`):** impatto netto medio DiD del **+232,1%** rispetto ai controlli (`p = 6,35 × 10^-5`, altamente significativo).
2. **Musica & Pop Culture (`N = 46`):** impatto netto medio DiD del **+263,3%** rispetto ai controlli (`p = 1,26 × 10^-4`, altamente significativo).
3. **Sport (`N = 35`):** impatto netto medio DiD del +79,2%, **non statisticamente significativo sull'intera popolazione** (`p = 0,093`).

Lungo un orizzonte temporale post-evento di 5 anni (`t+1, t+3, t+5`), per Cinema & Serie TV l'effetto netto DiD resta elevato e significativo anche a 5 anni (a `t+3`: media `+271,2%`, mediana `+15,7%`, `p = 6,54 × 10^-5`; a `t+5`: media `+367,4%`, mediana `+15,3%`, `p = 1,56 × 10^-3`). Per Musica & Pop Culture l'effetto resta significativo a 3 anni (media `+245,1%`, mediana `+13,3%`, `p = 0,013`), per poi perdere significatività a 5 anni (media `+200,0%`, mediana `+14,3%`, `p = 0,091`). Per lo Sport, invece, l'effetto non risulta significativo già a 3 anni (mediana `-1,2%`, media `+94,7%` trainata da pochi casi isolati, `p = 0,517`; a `t+5`: mediana `-2,2%`, `p = 0,920`).

### 3.4 Tredici storie di picchi ed il roster esplorativo supplementare

Accanto all'Event Study confermativo, l'analisi esplorativa meccanica e la ricerca sul campo hanno confermato storie emblematiche sia in USA (Shirley Temple 1935; Tammy 1957; Nevaeh 2001) sia in Italia (**Karol** +78× nel 2005; **Adele** USA 2011 / Italia 2012; **Elodie** Sanremo 2017; **Soleil** *Grande Fratello Vip* 2021; **Chanel** 2007).

### 3.5 L'effetto opposto: i crolli a seguito di eventi negativi

Sui quattro casi negativi verificati: **Hillary/Hilary** (USA 1993: `-58%` in 12 mesi e `-90%` entro il 1999); **Kobe** (USA 2003–2004); **Alexa** (USA dal 2015, "effetto Alexa"); e in Italia **Erica** (dimezzato tra 1999 e 2002 da 863 a 416 nascite, in coincidenza con il delitto di Novi Ligure e il processo; scartato il candidato *Enrica* per declino lineare preesistente).

### 3.6 Un controllo di realtà: gli stati sono tutti d'accordo?

Per i 9 casi-studio americani più solidi (6 positivi, 3 negativi; `fig8_state_concentration.png`), sette su nove superano il 90% di stati concordanti (Jaime 100%, Kobe e Alexa 97%). Le due eccezioni sono coerenti con il contesto: Jaslene (79%, aree a maggiore presenza ispanica) e Hillary (74%, polarizzazione politica differenziale). Sui nomi con baseline minuscola (Nevaeh `n = 7` stati, Devante `n = 11` stati), il 100% di concordanza va letto con maggiore cautela per potenziale selezione degli stati sopra soglia.

### 3.7 Le storie in comune tra i due paesi

Quattro casi diretti USA vs Italia sullo stesso evento: **Celine Dion** (crescita graduale USA, impennata fino a 6× in Italia da base più piccola); **Elsa** (*Frozen*, ritardo di ~1 anno e ampiezza più contenuta in Italia); **Khaleesi** (puramente americano); **Isabella** (*Twilight*, crescita italiana iniziata prima della saga in quanto nome classico già diffuso).

### 3.8 Una tabella esaustiva, non solo i casi scelti a mano

Una tabella puramente meccanica (USA: rapporto `≥6×` e conteggio finale `≥2.000`; Italia: rapporto `≥2,5×` e conteggio `≥150`) genera 87 righe (48 USA, 39 Italia) senza alcuna selezione manuale: le 13 storie curate ne sono un sottoinsieme rappresentativo.

### 3.9 Validazione strutturale sui conteggi rari (RQ2 ed Event Study): test di Garwood–Roccetti

Per sottoporre a verifica rigorosa la solidità numerica dei conteggi rari che sorreggono RQ2 e l'Event Study, applichiamo la metodologia esatta introdotta nella Sezione 2.6 a entrambi i sottoinsiemi.

#### 1) Applicazione alle 17 storie di picco/crollo (RQ2)

| nome | paese | anno | n_pre | n_post | Z_R (pre) | Z_R (post) |
|------|-------|------|-------|--------|-----------|------------|
| Shirley | USA | 1935 | 14.476 | 42.366 | 1,952 | 1,955 |
| Tammy | USA | 1957 | 193 | 4.365 | 1,891 | 1,946 |
| Nakia | USA | 1974 | 7 | 1.135 | 1,582 | 1,932 |
| Jaime | USA | 1976 | 259 | 7.838 | 1,900 | 1,949 |
| Devante | USA | 1991 | 10 | 131 | 1,646 | 1,876 |
| Mariah | USA | 1990 | 423 | 1.103 | 1,914 | 1,931 |
| Nevaeh | USA | 2001 | 8 | 1.199 | 1,607 | 1,932 |
| Jaslene | USA | 2007 | 6 | 501 | 1,551 | 1,917 |
| Karol | Italia | 2005 | 2 | 156 | 1,243 | 1,883 |
| Chanel | Italia | 2007 | 8 | 63 | 1,607 | 1,838 |
| Adele | Italia | 2012 | 449 | 1.075 | 1,915 | 1,931 |
| Elodie | Italia | 2017 | 13 | 135 | 1,686 | 1,877 |
| Soleil | Italia | 2022 | 98 | 474 | 1,863 | 1,916 |
| Hillary | USA | 1993 | 2.520 | 1.064 | 1,941 | 1,931 |
| Kobe | USA | 2004 | 1.392 | 625 | 1,934 | 1,922 |
| Alexa | USA | 2021 | 2.002 | 708 | 1,939 | 1,924 |
| Erica | Italia | 2002 | 863 | 416 | 1,928 | 1,913 |

I casi con baseline pre-evento più esiguo (Karol `n=2`, Nakia `n=7`, Jaslene `n=6`, Chanel `n=8`, Nevaeh `n=8`, Devante `n=10`) mostrano i valori di `Z_R` più distanti dal riferimento asintotico sul lato "baseline" (`1,24–1,65`): sono cioè i conteggi la cui stima di partenza è strutturalmente meno solida, coerentemente col fatto che i loro rapporti di crescita più spettacolari (es. Nevaeh `150×`, Jaslene `100×`, Karol `78×`) nascono da un conteggio iniziale a singola/doppia cifra, in linea con l'avvertenza sul rischio di survivorship bias per i casi a bassa numerosità. I conteggi post-evento sono quasi tutti molto più vicini al riferimento (`1,84–1,96`), incluso quando il valore assoluto resta contenuto (Chanel `n=63 → 1,838`): l'evento, una volta avvenuto, tende a essere misurato su una base numerica più solida anche quando è partito da un baseline fragile. I quattro casi di flessione (Hillary, Kobe, Alexa, Erica) mostrano valori pre e post entrambi ravvicinati al riferimento (`1,91–1,94`), partendo da conteggi già nell'ordine delle centinaia o migliaia.

#### 2) Applicazione all'Event Study confermativo (N = 152)

Per ciascuno dei 152 eventi mediatici, `Z_R` è stato calcolato sulla somma dei conteggi grezzi nella finestra post-evento (fino a 2 anni), la stessa finestra usata per la frequenza post-evento.

| categoria | N eventi | Z_R minimo | mediana | Z_R massimo | mediana n_post |
|---|---|---|---|---|---|
| Cinema & Serie TV | 71 | 1,455 | 1,935 | 1,956 | 1.483 |
| Musica & Pop Culture | 46 | 1,696 | 1,929 | 1,955 | 956 |
| Sport | 35 | 1,375 | 1,935 | 1,953 | 1.440 |
| **Totale** | **152** | **1,375** | **1,933** | **1,956** | **1.330** |

Le otto storie dell'Event Study strutturalmente più distanti dal riferimento asintotico (`Z_R` più basso):

| nome | categoria | paese | anno | n_pre | n_post | Z_R (post) |
|---|---|---|---|---|---|---|
| Lautaro | Sport | IT | 2024 | 4 | 3 | 1,375 |
| Harry | Cinema & Serie TV | IT | 2001 | 3 | 4 | 1,455 |
| Nemo | Cinema & Serie TV | US | 2003 | 6 | 5 | 1,510 |
| Dwyane | Sport | US | 2006 | 10 | 8 | 1,607 |
| Andriy | Sport | IT | 2003 | 4 | 13 | 1,686 |
| Cher | Musica & Pop Culture | US | 1999 | 20 | 14 | 1,696 |
| Woody | Cinema & Serie TV | US | 2010 | 17 | 18 | 1,728 |
| Arisa | Musica & Pop Culture | IT | 2012 | 17 | 19 | 1,735 |

La stragrande maggioranza dei 152 eventi (mediana `Z_R = 1,933`, coerente in tutte e tre le categorie) poggia su conteggi post-evento vicini al riferimento asintotico, cioè strutturalmente solidi. Una minoranza di code (meno di 10 eventi su 152) mostra conteggi post-evento a una o due cifre basse, dove la distanza dal riferimento è maggiore: un'informazione complementare, non contraddittoria, rispetto al test di Wilcoxon riportato in precedenza: quest'ultimo valuta se l'effetto (variazione percentuale rispetto ai controlli) è sistematico sull'insieme dei 152 eventi, mentre `Z_R` valuta quanto il conteggio grezzo di ciascun singolo evento sia strutturalmente solido come base per quella stima. Il caso "Lautaro, IT, 2024" (`n_post = 3`, legato anche alla chiusura della finestra ISTAT al 2024) risulta il più esposto in assoluto nella coda inferiore.

### 3.10 Divergenza nei Ruoli di Genere Anagrafici: Nomi Gender-Neutral (RQ3)

Analizzando i nomi attribuiti sia a nati maschi che femmine (`0,10 ≤ p_F ≤ 0,90`; `fig9_gender_neutral.png`), si osserva una drastica divergenza strutturale tra i due paesi:

1. **Stati Uniti (USA):** la quota di nascite con nomi neutri cresce dal **7,31%** nel 1999 all'**8,81%** nel 2024 (Mann-Kendall: `τ = 0,526`, `p = 1,79 × 10^-4`, altamente significativo; es. *Avery*, *Riley*, *Jordan*, *Charlie*, *Taylor*, *Peyton*, *Morgan*, *Quinn*).
2. **Italia (IT):** la quota rimane estremamente limitata, dallo **0,06%** nel 1999 allo **0,22%** nel 2024 (Mann-Kendall: `τ = 0,031`, `p = 0,842`, non significativo).

Questa divergenza riflette due fattori strutturali: la **morfologia linguistica** (struttura flessiva italiana marcata per genere in `-o`/`-a` vs inglese non flessivo) e l'**architettura giuridico-normativa** (Art. 35 del DPR 396/2000 e prassi anagrafiche tradizionali).

---

## 4. Discussione Finale

Il quadro che emerge da questo lavoro racconta una storia coerente attraverso le tre domande di ricerca (RQ1, RQ2, RQ3): la scelta del nome di un figlio, per quanto intima, resta sistematicamente esposta a forze culturali che vanno ben oltre il singolo nucleo familiare — cambiamenti generazionali di valori, globalizzazione dei media, shock narrativi/musicali e differenze socio-normative di genere.

Le metriche di concentrazione e diversificazione fungono da proxy quantitativo per l'**individualizzazione** (frammentazione delle scelte di consumo culturale), non come misura psicologica diretta o giudizio morale sul livello di individualismo dei genitori.

Quanto al perché l'Italia resti sistematicamente più concentrata degli Stati Uniti, diverse concause plausibili (non testate causalmente qui) emergono dalla letteratura: il tasso di immigrazione storicamente più elevato negli USA (che amplia il pool onomastico), la tradizione italiana di trasmettere il nome dei nonni, eventuali differenze nella distribuzione per istruzione, mentre la globalizzazione dei media agisce in direzione opposta assottigliando il divario (più nettamente per le femmine).

Sul piano della robustezza statistica dei risultati di RQ2, l'applicazione dell'*inference stress test* di Roccetti (2026) (Sezione 3.9) conferma un quadro pienamente coerente con i limiti discussi in precedenza: su entrambi i sottoinsiemi (i 17 casi-studio e i 152 eventi dell'Event Study), i conteggi con base numerica più esigua (singola/doppia cifra) risultano sistematicamente i più distanti dal riferimento asintotico gaussiano, mentre la stragrande maggioranza dei casi — inclusi quelli con rapporti di crescita percentualmente più eclatanti — poggia su una base numerica sufficientemente solida da collocarsi in prossimità del riferimento `1,96`. Questo affianca ai controlli di copertura e di concordanza geografica una misura esatta e indipendente dal denominatore del database, capace di individuare puntualmente i candidati più esposti al rischio di fragilità da bassa numerosità.

---

## 5. Conclusioni

In questo studio è stata analizzata l'evoluzione dell'onomastica in prospettiva comparata tra Stati Uniti (1880–2025) e Italia (1999–2024). L'indagine empirica evidenzia una crescita sistematica di lungo periodo della diversità in entrambi i paesi, una progressiva chiusura del divario di concentrazione femminile e una forte convergenza distributiva (RQ1). Gli shock mediatici legati a cinema/TV e musica pop esercitano un impatto causale significativo e duraturo, a differenza dello sport (RQ2). La verifica aggiuntiva mediante l'indice esatto di distanza strutturale Garwood–Roccetti conferma che tali segnali non sono artefatti prodotti dalla scala massiva dei database nazionali, pur isolando con precisione le poche code a bassa numerosità che richiedono cautela interpretativa. Infine, l'analisi dei nomi *gender-neutral* fa emergere una drastica divergenza socio-normativa tra USA e Italia (RQ3).

---

## Contributi

- **Matteo Raggi:** la direzione "da evento a nome" dell'individuazione dei picchi/crolli per RQ2 (partendo dagli eventi mediatici noti per verificarne l'impatto sui nomi) e la relativa organizzazione per settore (Cinema & Serie TV, Musica & Pop Culture, Sport) dell'Event Study, l'intera RQ3, e una quota prevalente della stesura del testo del lavoro.
- **Elia Friberg:** l'intera RQ1, la direzione "da nome a evento" dell'individuazione dei picchi/crolli per RQ2 (partendo dalle anomalie nei dati dei nomi per risalire alla causa mediatica), l'applicazione dell'inference stress test di Roccetti (2026) (Sezioni 2.6 e 3.9) con relativa validazione numerica indipendente, e la parte restante della stesura del testo del lavoro.

## Repository e riproducibilità

Codice, dati grezzi ed elaborati, figure e tabelle sono disponibili nel repository del progetto: `https://github.com/matteraggi/HDS_evolution_of_naming`.

## Riferimenti bibliografici

1. H. B. Mann, "Nonparametric Tests Against Trend," *Econometrica*, vol. 13, no. 3, pp. 245–259, 1945. doi: 10.2307/1907187.
2. M. G. Kendall, *Rank Correlation Methods*, 4th ed. London: Charles Griffin, 1975.
3. F. Wilcoxon, "Individual Comparisons by Ranking Methods," *Biometrics Bulletin*, vol. 1, no. 6, pp. 80–83, 1945. doi: 10.2307/3001968.
4. S. Lieberson, *A Matter of Taste: How Names, Fashions, and Culture Change*. New Haven: Yale University Press, 2000. ISBN 0-300-08385-8.
5. S. Lieberson and E. O. Bell, "Children's First Names: An Empirical Study of Social Taste," *American Journal of Sociology*, vol. 98, no. 3, pp. 511–554, 1992. doi: 10.1086/230048.
6. J. M. Twenge, E. M. Abebe, and W. K. Campbell, "Fitting In or Standing Out: Trends in American Parents' Choices for Children's Names, 1880-2007," *Social Psychological and Personality Science*, vol. 1, no. 1, pp. 19–25, 2010. doi: 10.1177/1948550609349515.
7. J. M. Twenge, L. Dawson, and W. K. Campbell, "Still Standing Out: Children's Names in the United States During the Great Recession and Correlations with Economic Indicators," *Journal of Applied Social Psychology*, vol. 46, pp. 663–670, 2016. doi: 10.1111/jasp.12409.
8. Y. Ogihara, "Popularity and Diversity: The Negative Relationship in Baby Names in the United Kingdom," *F1000Research*, vol. 14, p. 424, 2025. doi: 10.12688/f1000research.162476.1.
9. Z. Fan, V. Thouzeau, C. de Dampierre, C. Chevallier, and N. Baumard, "Name Uniqueness and the Rise of Individualism in the Western Hemisphere (1500-2000)," *Current Research in Ecological and Social Psychology*, vol. 9, art. 100235, 2025. doi: 10.1016/j.cresp.2025.100235.
10. UK Office for National Statistics, T. Davy and R. Lewis, "10 Pop Culture Influences on Baby Names: Game of Thrones, Marvel, Frozen and More," 17 August 2015.
11. M. Roccetti, "An AI for diseases or a sick AI? The epistemological pathology of big data overload and the loss of statistical significance," *Frontiers in Artificial Intelligence*, vol. 9, p. 1961525, 2026. doi: 10.3389/frai.2026.1961525.
12. F. Garwood, "Fiducial limits for the Poisson distribution," *Biometrika*, vol. 28, pp. 437–442, 1936. doi: 10.1093/biomet/28.3-4.437.
