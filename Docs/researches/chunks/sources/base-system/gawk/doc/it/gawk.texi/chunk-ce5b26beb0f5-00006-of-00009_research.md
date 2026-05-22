# Chunk Research Report

- Worker slot: 44
- Chunk id: `chunk-ce5b26beb0f5-00006-of-00009`
- Source: `sources/base-system/gawk/doc/it/gawk.texi`
- Byte range: `1310720-1572864`

## Scope Snapshot
Questo chunk copre una porzione ampia del manuale italiano di `gawk`, con contenuti principalmente documentali e specificativi (non codice runtime del repo), tra cui:
- coda della sezione su coprocessi e `pty`
- programmazione di rete TCP/IP via filename speciali `/inet...`
- profilazione e pretty-print (`--profile`, `--pretty-print`, segnali)
- memoria persistente (PMA)
- filosofia estensioni vs funzionalità built-in
- internazionalizzazione (`gettext`) lato programmatore/traduttore
- debugger integrato (`-D/--debug`) e comandi
- spazi-dei-nomi (`@namespace`, `@nsinclude`)
- aritmetica MPFR/GMP (`-M`, `PREC`, `ROUNDMODE`)
- avvio capitolo estensioni dinamiche e introduzione API C/C++ (`gawkapi.h`)

## Visible APIs / CLI / Config / Data

### 1) Rete e I/O bidirezionale
- Operatore/coproc. bidirezionale: `|&`
- File speciali di rete:
  - `/inet/...`
  - `/inet4/...`
  - `/inet6/...`
- Sintassi endpoint rete:
  - `/<tipo-rete>/<protocollo>/<porta-locale>/<host-remoto>/<porta-remota>`
- Parametri principali:
  - `tipo-rete`: `inet`, `inet4`, `inet6`
  - `protocollo`: `tcp` / `udp` (UDP indicato obsoleto nel testo)
  - porte numeriche o nomi servizio (`smtp`, `http`, `daytime`)
- Error reporting: `ERRNO` su fallimento apertura socket
- Config runtime per coprocessi:
  - `PROCINFO[cmd, "pty"] = 1` per forzare pseudo-terminal ed evitare deadlock dovuti a buffering

### 2) Profilazione / pretty-print
- Opzioni:
  - `--profile`
  - `--profile=<file>`
  - `--pretty-print`
- Output profilo default: `awkprof.out`
- Semantica profiling:
  - conteggi per regole/pattern/azioni/if/else/cicli/funzioni
  - ordinamento output: `BEGIN`, `BEGINFILE`, regole, `ENDFILE`, `END`, funzioni
- Segnali di controllo profiling runtime:
  - Unix-like: `USR1` (dump + continua), `HUP` (dump + esci)
  - MS-Windows: `INT`/`QUIT` in sostituzione pratica

### 3) Memoria persistente (PMA)
- Feature flag runtime/build:
  - presenza stringa `PMA ...` in `gawk --version`
  - variabile ambiente build-time: `REALLY_USE_PERSIST_MALLOC`
  - `configure --disable-pma`
- Variabili ambiente runtime:
  - `GAWK_PERSIST_FILE` (path backing file PMA)
  - `PMA_VERBOSITY` (0..3)
- Flusso d’uso:
  - creare file sparse (`truncate -s 4G dati.pma`)
  - proteggere permessi (`chmod 0600`)
  - eseguire `gawk` con `GAWK_PERSIST_FILE=...`
- Vincoli dichiarati:
  - sistemi 64-bit con `mmap()/munmap()`
  - stessa build/eseguibile `gawk`
  - coerenza uso `-M` tra run successivi
  - non usare backing su CIFS
  - disabilitato per esecuzione come `root`

### 4) Internazionalizzazione (I18N)
- Variabile awk:
  - `TEXTDOMAIN` (default `"messages"`)
- Stringhe marcate traducibili:
  - prefisso `_"..."`
- Funzioni awk esposte:
  - `dcgettext(stringa [, dominio [, categoria]])`
  - `dcngettext(stringa1, stringa2, numero [, dominio [, categoria]])`
  - `bindtextdomain(directory [, dominio])`
- Estrazione catalogo:
  - `--gen-pot`
- Formati cataloghi:
  - `.pot`, `.po`, `.gmo/.mo`
- Variabili ambiente localizzazione citate:
  - `LANGUAGE`, `LC_ALL`, `LANG`, `LC_MESSAGES`
  - categorie: `LC_MESSAGES`, `LC_COLLATE`, `LC_CTYPE`, `LC_MONETARY`, `LC_NUMERIC`, `LC_TIME`, `LC_ALL`
  - `GAWK_LOCALE_DIR` per test traduzioni messaggi di `gawk`
- `printf` con positional specifiers per traduzioni:
  - `%2$d`, `%1$s`, ecc.
  - divieto di mescolare formati posizionali e non-posizionali nella stessa format string

### 5) Debugger
- Avvio:
  - `-D` / `--debug`
  - input via `-f` (esplicitamente descritto)
- Famiglie comandi:
  - breakpoint/watchpoint: `break`, `clear`, `condition`, `delete`, `disable`, `enable`, `ignore`, `tbreak`, `watch`, `unwatch`
  - controllo esecuzione: `run`, `continue`, `next`, `step`, `nexti`, `stepi`, `until`, `finish`, `return`
  - ispezione/modifica dati: `print/p`, `printf`, `set`, `display`, `undisplay`, `eval`
  - stack: `backtrace/bt/where`, `frame/f`, `up`, `down`
  - info: `info args|break|display|frame|functions|locals|source|sources|variables|watch`
  - misc: `list`, `help`, `dump`, `trace`, `save`, `source`, `quit/exit`, `option`
- Persistenza stato debugger:
  - `.gawk_history`
  - `.gawkrc`

### 6) Namespace
- Direttive parser:
  - `@namespace "..."`
  - `@include` (con reset implicito namespace `awk` per file incluso)
  - `@nsinclude` (include senza cambiare namespace corrente)
- Nome qualificato:
  - `namespace::componente`
- Namespace default:
  - `awk`
- Comportamento parser:
  - assegnazione namespace avviene in parse-time, non runtime

### 7) MPFR/GMP e numerica
- Opzioni:
  - `-M` / `--bignum`
- Variabili speciali:
  - `PREC`
  - `ROUNDMODE` (`N/n`, `U/u`, `D/d`, `Z/z`, `A/a`)
- Stringhe precisione predefinite per `PREC`:
  - `half`, `single`, `double`, `quad`, `oct`
- Distinzioni comportamentali:
  - interi GMP arbitrari per integer arithmetic con `-M`
  - float MPFR per operazioni floating
- Utility pattern:
  - funzione `adequate_math_precision(n)` per verificare precisione effettiva

### 8) Estensioni dinamiche e API C/C++ (inizio sezione)
- Prerequisiti runtime:
  - `dlopen()`, `dlsym()`
- Disabilitazione in sandbox:
  - `--sandbox` disattiva estensioni
- Header API:
  - `gawkapi.h`
- Strutture/tipi API introdotti nel chunk:
  - `awk_ext_id_t`, `awk_bool_t`, `awk_string_t`, `awk_valtype_t`, `awk_value_t`, `awk_number_t`, `awk_scalar_t`, `awk_value_cookie_t`
- Vincoli memoria API:
  - stringhe passate a `gawk` devono venire da allocator API (`gawk_malloc/calloc/realloc`)
  - valori MPFR/MPZ passati a `gawk` vengono copiati; deallocazione resta responsabilità estensione

## Control Flow / Behavioral Semantics

### Coprocessi e pty
- Flusso tipico: `print |& cmd` -> `cmd |& getline`.
- Rischio di deadlock se entrambi i processi bloccano su scrittura e nessuno legge.
- `pty` modifica buffering (line-buffered in molti casi), riducendo deadlock da stdout bufferizzato del processo figlio.

### Networking
- Il "controllo di flusso" è filename-driven: aprire una redirezione `|&` con path `/inet...` crea canale socket.
- Fallimenti sono non-fatali e segnalati via `ERRNO`.

### Profiling
- Profilo generato a fine esecuzione o su segnale.
- `USR1` accumula snapshot multipli nello stesso file.
- `HUP` combina dump + terminazione.
- `--pretty-print` ora non esegue programma, produce solo riformattazione.

### Persistenza PMA
- Stato utente (variabili/array/funzioni utente) viene condiviso tramite file backing tra run separati.
- Variabili speciali (es. `NR`) vengono reinizializzate per run.
- Compatibilità esecutore/flag numerici determina possibilità di riuso store.

### I18N pipeline
- Marcatura stringhe -> `--gen-pot` -> traduzioni `.po` -> compilazione `.mo/.gmo` -> lookup runtime via dominio/categoria.
- `bindtextdomain` cambia root lookup cataloghi per test/deploy.

### Debugger
- Loop interattivo command-driven con prompt dedicato.
- Break/watch con condizioni evaluate-on-hit.
- Esecuzione controllata a livello riga (`next/step`) e opcode (`nexti/stepi` + `trace`).
- Possibile scriptabilità via file comandi (`source`, `-D file`).

### Namespace
- Binding nomi è statico (parse-time), non dinamico.
- Include standard resetta namespace a `awk`; `@nsinclude` preserva contesto.
- Regole sintattiche vietano keyword built-in come componenti di qualified names.

### MPFR/GMP
- Con `-M`, precisione e rounding globali influenzano tutte le operazioni e anche conversioni numero->stringa (`OFMT`/`CONVFMT` interplay).
- Equality floating può cambiare con precisione diversa; raccomandato confronto con delta.

### Extension API
- Modello a function pointers registrati da/verso `gawk`.
- Estensione chiama API `gawk`; `gawk` chiama entrypoint estensione registrate.
- Gestione tipi opachi (`cookies`) per scalari/valori nascosti.

## Dependencies (Explicit/Implicit)

### Dipendenze software/librerie
- libc / POSIX I/O e segnali (`kill`, `USR1`, `HUP`)
- networking stack IPv4/IPv6, `getaddrinfo()`
- GNU `gettext` toolchain (`xgettext`, `msgfmt`, runtime catalog lookup)
- GNU Readline (debugger completions/history, se compilato)
- PMA allocator + syscall `mmap/munmap`
- MPFR + GMP (opzione `-M`)
- Dynamic loader (`dlopen`, `dlsym`) per estensioni

### Dipendenze OS / filesystem
- supporto file sparse per PMA consigliato
- warning specifico su CIFS
- differenze semantiche in ambiente MS-Windows per segnali debugger/profiler

### Dipendenze documentali interne (cross-section)
- frequenti riferimenti a sezioni esterne al chunk (`Installazione`, `Variabili auto-assegnate`, `Funzioni numeriche`, `Estensioni dinamiche` dettagli, `Progetto estensioni`, ecc.)

## Risks / Pitfalls Called Out

1. Deadlock coprocessi: design fragile con I/O bidirezionale non bilanciato.
2. UDP networking deprecato: comportamento storico inaffidabile, rimozione annunciata nel testo.
3. Profiling overhead: rallentamento significativo (~fino a 45% indicato).
4. PMA operational hazards:
- mismatch `-M` tra run (fatal)
- path estensioni caricate cambiato tra run PMA (fatal)
- crescita/frammentazione backing file nel tempo
- rischio sicurezza, motivo di blocco uso come `root`
5. I18N fragilità ambientale:
- `LANGUAGE` può sovrascrivere aspettative `LC_*`
- portabilità limitata di feature GNU su awk non-GNU
6. `printf` positional specifiers:
- mixing con formati standard causa errore o comportamento inatteso
7. Floating-point correctness:
- uguaglianza diretta spesso errata
- accumulo errori, non associatività/distributività pratica
- round mode influenza anche conversione output
8. Estensioni C/C++:
- ownership memoria stringhe/MPFR-GMP non banale
- possibili leak/dangling se non rispettato protocollo API
- feature disabilitata in `--sandbox`

## Data Structures / Formats Seen
- Cataloghi localizzazione: `.pot`, `.po`, `.mo/.gmo`
- File debugger state: `.gawk_history`, `.gawkrc`
- Profilo: `awkprof.out` (o nome custom)
- PMA backing store file (sparse consigliato)
- API structs (inizio):
  - `awk_string_t { char* str; size_t len; }`
  - `awk_number_t { double d; enum type; void* ptr; }`
  - `awk_value_t` con `val_type` + `union`

## Unresolved Cross-Chunk References

Il chunk contiene molte sezioni che dipendono da definizioni fuori range o che iniziano/terminano a metà:

1. Inizio chunk in medias res
- apre sulla coda della discussione coprocessi/pty, senza contesto completo della sezione precedente.

2. Sezioni referenziate ma non complete qui
- dettagli completi `Variabili auto-assegnate` (`ERRNO`, `PROCINFO`)
- installazione/build (`configure`, opzioni build PMA/MPFR)
- funzioni numeriche (`intdiv0()` in relazione ad altre parti)
- sezioni estensioni successive (registrazione completa, symbol table API, array API, redirect API, versioning API)

3. Fine chunk troncata
- la sezione "Tipi di dati di impiego generale" dell’Extension API si interrompe a metà; dettagli operativi su funzioni API restano nel chunk successivo.

4. Riferimenti a manuali esterni citati nel testo
- `gawkinet`, documento PMA dedicato, articoli MPFR/PMA: qui solo puntati, non espansi.

## Practical Takeaways for Repository Research
- Questo chunk è ad alta densità specificativa: utile come base di behavior contracts e compatibilità operativa di `gawk` (profiling/debug/I18N/namespaces/MPFR/PMA).
- Per una mappa completa delle API estensioni C serve il chunk successivo (qui c’è solo l’avvio e i tipi base).
- Le principali superfici di rischio tecnico emerse sono: deadlock I/O, variabilità floating-point, governance PMA (coerenza runtime) e ownership memoria nell’API estensioni.
