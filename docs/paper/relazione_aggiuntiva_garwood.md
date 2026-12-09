# Applicazione dell'inference stress test di Roccetti a RQ2 e all'Event Study

## 1. Introduzione e metodologia

Nell'analisi di fenomeni rari su basi dati di grandi dimensioni emerge una distorsione statistica
ben precisa, diagnosticata da Roccetti (2026)¹ nel contesto dell'epidemiologia e dell'intelligenza
artificiale clinica: quando un database conta milioni di record, gli strumenti asintotici classici
tendono a produrre p-value "ultra significativi" che riflettono la scala massiva del denominatore
più che la reale solidità del fenomeno osservato.

I nostri dati di RQ2 e dell'Event Study presentano esattamente questa struttura. Il numero di
nascite associate a un singolo nome in un dato anno è spesso un *conteggio raro* (`n`), osservato
però su un denominatore demografico enorme (`N`, pari a `2–3×10⁵` nati annui per sesso in Italia e
`1–2×10⁶` negli Stati Uniti), con una proporzione osservata `p_hat = n / N` molto piccola
(`n << N`). In questa relazione applichiamo quindi l'*inference stress test* proposto da
Roccetti per verificare se i segnali emersi nei 17 casi-studio di picco/crollo e nei 152
eventi dell'Event Study poggino su una base numerica strutturalmente solida oppure siano esposti a
fragilità da piccoli numeri.

### 1.1 Perché l'approssimazione gaussiana di Wald è inadeguata

Nell'approccio asintotico convenzionale (metodo di Wald), si assume che la variabilità della
proporzione stimata `p_hat = n / N` segua una curva gaussiana simmetrica con errore standard:

```
SE_Wald = sqrt( p_hat * (1 - p_hat) / N ),    IC_Wald(n) = n ± 1,96 · sqrt( n · (1 - p_hat) )
```

e si valuta la significatività contro l'ipotesi nulla `H0: p = 0` tramite la statistica
`Z_Wald = p_hat / SE_Wald`.

Come evidenzia Roccetti, applicare questa approssimazione normale e simmetrica a conteggi
rari e discreti su gruppi molto numerosi introduce due distorsioni di fondo. Da un lato, un denominatore
`N` enorme agisce da riduttore di varianza che comprime `SE_Wald` verso zero, stringendo
artificialmente gli intervalli di confidenza e abbassando i p-value fino a creare una percezione
gonfiata di precisione. Dall'altro, la distribuzione reale dei conteggi rari non è gaussiana ma
discreta, vincolata allo zero e asimmetrica a destra. Sui nostri dati a numerosità minima questo significa che l'intervallo simmetrico di Wald può persino scendere sotto zero (nascite negative), e poiché `Z_Wald = sqrt(n / (1 - p_hat)) ≈ sqrt(n)`, il test contro `H0: p = 0` supera la soglia `1,96` (`p < 0,05`) già a partire da `n = 4`, confondendo la semplice diversità da zero con la solidità della stima.

### 1.2 Intervallo esatto di Garwood e stress test Z_R di Roccetti

Nel regime degli eventi rari (`n << N`), la distribuzione binomiale converge praticamente alla
distribuzione di Poisson, la cui variabilità naturale è ancorata al solo conteggio osservato
(`Var = μ`). L'errore standard esatto di Poisson per un tasso `λ_hat = n / N` è quindi
`SE_Poisson(λ_hat) = sqrt(n) / N`, proporzionale alla scarsità reale degli eventi e non compresso
artificialmente dai non-eventi.

Per evitare qualsiasi ipotesi di simmetria gaussiana, Garwood (1936) costruisce l'intervallo di
confidenza esatto al 95% (`α = 0,05`) mappando i conteggi di Poisson sui quantili della
distribuzione chi-quadrato (`χ²`):

```
L_G(n) = ½ · χ²(2n, α/2),
U_G(n) = ½ · χ²(2(n+1), 1 - α/2),
IC_Garwood(n) = [ L_G(n), U_G(n) ]
```

L'uso di `2n` e `2(n+1)` gradi di libertà rispetta il vincolo di positività allo zero
(`L_G(n) > 0` per ogni `n ≥ 1`) e modella dinamicamente l'asimmetria a destra dei piccoli
conteggi, convergendo verso l'intervallo simmetrico di Wald solo quando `n` diventa elevato.

Il passo metodologico introdotto da Roccetti (2026) consiste nel riutilizzare il limite inferiore
esatto di Garwood non come semplice bordo descrittivo, ma come *soglia di resistenza* (benchmark
nullo `H0 = L_G(n) / N`) in uno stress test attivo calcolato con l'errore standard esatto di
Poisson. Scrivendo l'indice in scala di tassi (`λ_hat = n / N`), il denominatore `N` si cancella
esattamente:

```
Z_R(n) = ( λ_hat − L_G(n)/N ) / SE_Poisson(λ_hat)
       = ( n/N − ½·χ²(2n, α/2)/N ) / ( √n / N )
       = ( n − ½·χ²(2n, α/2) ) / √n
```

Grazie a questa cancellazione algebrica, `Z_R(n)` dipende *unicamente dal conteggio grezzo
osservato `n`*: l'indice è completamente invariante rispetto alla dimensione `N` del database e
neutralizza l'inflazione di significatività dovuta alla scala dei grandi archivi.

Come chiarito esplicitamente da Roccetti, l'indice `Z_R(n)` non
sostituisce un test di ipotesi frequentista tradizionale, ma agisce come **indice descrittivo
standardizzato di distanza strutturale** (*"a standardized descriptive index of structural
distance"*) che misura quanti errori standard di Poisson separano la stima osservata dal suo
estremo inferiore esatto di incertezza. Al crescere di `n`, per gli sviluppi asintotici del
quantile `χ²`, `Z_R(n)` cresce monotonicamente e converge in modo naturale al riferimento normale
`1,96` per `α = 0,05`. Valori vicini a `1,96` indicano quindi conteggi strutturalmente solidi e ormai prossimi al regime gaussiano.
Valori sensibilmente più bassi segnalano invece stime che poggiano su una base numerica esigua, dove l'incertezza intrinseca degli eventi rari resta elevata.

## 2. Applicazione a RQ2: le 17 storie di picco/crollo

Per ciascuno dei 13 salti positivi e delle 4 flessioni verificate, abbiamo calcolato Z_R sul
conteggio grezzo pre-evento e post-evento (baseline e picco), usando i conteggi reali incrociati
con `us_names_long.csv` / `istat_contanomi_full.csv`:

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

**Lettura.** I casi con baseline pre-evento più esiguo (Karol n=2, Nakia n=7, Jaslene n=6, Chanel
n=8, Nevaeh n=8, Devante n=10) mostrano i valori di Z_R più distanti dal riferimento asintotico
sul lato "baseline" (1,24–1,65): sono cioè i conteggi la cui stima di partenza è strutturalmente
meno solida, coerentemente col fatto che i loro rapporti di crescita più spettacolari (es. Nevaeh
150×, Jaslene 100×, Karol 78×) nascono da un conteggio iniziale a singola/doppia cifra, in linea
con l'avvertenza già presente in tesi sul rischio di survivorship bias per i casi a bassa
numerosità. I conteggi post-evento sono quasi tutti molto più vicini al riferimento (1,84–1,96),
incluso quando il valore assoluto resta piccolo (Chanel n=63 → 1,838): l'evento, una volta
avvenuto, tende a essere misurato con una base numerica più solida anche quando è partito da un
baseline fragile. I quattro casi di flessione (Hillary, Kobe, Alexa, Erica) mostrano valori pre e
post entrambi ravvicinati al riferimento (1,91–1,94), partendo da conteggi già nell'ordine delle
centinaia/migliaia.

## 3. Applicazione all'Event Study confermativo (N=152)

Per ciascuno dei 152 eventi mediatici, Z_R è stato calcolato sulla somma dei conteggi grezzi nella
finestra post-evento (fino a 2 anni), la stessa finestra usata per il calcolo della frequenza
post-evento già riportato nella tesi.

| categoria | N eventi | Z_R minimo | mediana | Z_R massimo | mediana n_post |
|---|---|---|---|---|---|
| Cinema & Serie TV | 71 | 1,455 | 1,935 | 1,956 | 1.483 |
| Musica & Pop Culture | 46 | 1,696 | 1,929 | 1,955 | 956 |
| Sport | 35 | 1,375 | 1,935 | 1,953 | 1.440 |
| **Totale** | **152** | **1,375** | **1,933** | **1,956** | **1.330** |

Le otto storie strutturalmente più distanti dal riferimento asintotico (Z_R più basso, quelle il
cui impatto netto DiD in Tabella IV poggia sul conteggio grezzo post-evento più esiguo):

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

**Lettura.** La stragrande maggioranza dei 152 eventi (mediana Z_R=1,93 in tutte e tre le
categorie) poggia su conteggi post-evento vicini al riferimento asintotico, cioè strutturalmente
solidi. Una minoranza di code (meno di 10 eventi su 152) mostra conteggi post-evento a una o due
cifre basse, dove la distanza dal riferimento è maggiore: un'informazione complementare, non
contraddittoria, rispetto al test di Wilcoxon già riportato nella tesi: quest'ultimo valuta se
l'effetto (variazione percentuale rispetto ai controlli) è sistematico sull'insieme dei 152 eventi,
mentre Z_R valuta quanto il conteggio grezzo di ciascun singolo evento sia strutturalmente solido
come base per quella stima. Il caso "Lautaro, IT, 2024" (n_post=3, legato anche alla chiusura
della finestra ISTAT al 2024) risulta il più esposto in assoluto nella coda inferiore.

## 4. Sintesi

Su entrambi i sottoinsiemi (RQ2 e Event Study), l'indice di distanza strutturale conferma un
quadro coerente con quanto già discusso nella tesi in termini di limiti dei casi a bassa
numerosità: i conteggi con base numerica più esigua (singola/doppia cifra) sono sistematicamente
quelli strutturalmente più distanti dal riferimento asintotico, mentre la stragrande maggioranza dei
casi (inclusi quelli con rapporti di crescita percentualmente più eclatanti) poggia su una base
numerica sufficientemente solida da collocarsi vicino al riferimento. Questo rafforza, con una
misura indipendente dal denominatore del database, un limite già dichiarato nella tesi (il rischio
di survivorship bias sui casi a bassa numerosità), individuando puntualmente i candidati più
esposti a quel rischio.

## 5. Contributi

- Matteo Raggi: la direzione "da evento a nome" dell'individuazione dei picchi/crolli per
  RQ2 (partendo dagli eventi mediatici noti per verificarne l'impatto sui nomi) e la relativa
  organizzazione per settore (Cinema & Serie TV, Musica & Pop Culture, Sport) dell'Event Study,
  l'intera RQ3, e una quota prevalente della stesura del testo della tesi.
- Elia Friberg: l'intera RQ1, la direzione "da nome a evento" dell'individuazione dei picchi/crolli
  per RQ2 (partendo dalle anomalie nei dati dei nomi per risalire alla causa mediatica),
  l'applicazione dell'inference stress test di Roccetti (2026) descritta in questa relazione
  (Sezioni 1-4) con relativa validazione numerica indipendente, e la parte restante della
  stesura del testo della tesi.

---

¹ Roccetti, M. (2026). *An AI for diseases or a sick AI? The epistemological pathology of big data
overload and the loss of statistical significance.* Frontiers in Artificial Intelligence, 9:1961525.
doi: 10.3389/frai.2026.1961525.
