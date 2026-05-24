# Research: sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/8eeba5a371d851296f327cc3158b3f2aecc7cfec

Source group: `group-026572-6366b26d7ff8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/7a560184cfd0e6f09f97d5adcd4a161df8372b63`
- **Purpose / symbols / integration:** Extremely large PSK-client corpus seed made of many chained TLS records (`0x16 0x03 0x03`, frequent 1-byte payload records, repeated handshake-like blocks). It drives deep state-machine transitions, record reassembly, and repeated parse loops in `gnutls_psk_client_fuzzer`.
- **Dependencies / risks / study notes:** Exercises TLS record parser + handshake/X.509 paths; major risk target is O(n²) behavior, state desync, or bounds issues under long repetitive streams. Study with record-level segmentation and transition tracing to see where repetition changes behavior.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/7a663a3591532090e5f49a5eb2e3afe8ed3added`
- **Purpose / symbols / integration:** Short mutated handshake followed by dense alert-like fragments (`0x15 0x03 0x03` patterns, repeated `0x02`-length units). Targets alert handling while in/after early handshake states.
- **Dependencies / risks / study notes:** Depends mainly on record+alert parser paths; risk is malformed-alert loops and inconsistent close/fatal handling. Useful for debugging alert-state transition guards.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/7b07f323fe0e0fcc97f9b3fcb7abbfdbda19a007`
- **Purpose / symbols / integration:** Multi-part handshake seed with repeated tiny records and duplicated message trains; includes many micro-records (`len=1`) and repeated control bytes.
- **Dependencies / risks / study notes:** Stresses fragmentation/replay handling across handshake phases. Watch for parser re-entry bugs and state rollback errors.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/7c3592efb9deec741654ae23cacceb92b133e61e`
- **Purpose / symbols / integration:** Very short malformed record with odd version/content mix (`0x16 0x03 0x5b`-style corruption). Targets header validation.
- **Dependencies / risks / study notes:** Primarily record-header parser; risk is unchecked version/length combinations. Good minimal reproducer for fast-fail correctness.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/7c75dcd004f11d55c424e88df7944a6398b24b4c`
- **Purpose / symbols / integration:** Variant of short ClientHello + repeated alert chunks; `%`-filled random blocks and truncated tail.
- **Dependencies / risks / study notes:** Exercises transition from handshake parse into alert parse with partial records. Check for inconsistent EOF handling.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/7d1cf3a5e6bbbb4d7cfd714c9db0d5739d10647e`
- **Purpose / symbols / integration:** Very large repetitive tiny-record corpus similar to `7a560...`, emphasizing many 1-byte record payloads.
- **Dependencies / risks / study notes:** Heavy on record-loop logic and memory churn. Study for performance cliffs and repeated-state leaks.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/7e073401f523a25ba93413a1c581a2c4cb65cabf`
- **Purpose / symbols / integration:** Starts with plausible handshake then injects very large opaque/encrypted-like block and trailer records.
- **Dependencies / risks / study notes:** Touches handshake + encrypted record decode paths; risk is oversized payload handling and post-handshake state confusion.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/7eae6f0bdacbc0f885fa700df056a469f69eddd2`
- **Purpose / symbols / integration:** Handshake with long zero/padding runs (`}` repeated) and mixed structured+garbage payload.
- **Dependencies / risks / study notes:** Exercises parser tolerance to large low-entropy regions. Watch for compression-like worst cases and over-trust of embedded lengths.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/807454cff4a68be32cc62592a2ac4dfae67f2eb7`
- **Purpose / symbols / integration:** Large composite seed with repeated full-sized handshake/certificate-like sections and long binary blocks.
- **Dependencies / risks / study notes:** Hits record parser, handshake parser, X.509/cert handling, and repeated pass logic. High-value for memory safety and timeout regressions.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/808abde786b4d8e4a3b928675bff9cab7d787dd4`
- **Purpose / symbols / integration:** Tiny malformed control sequence with mostly zero fields.
- **Dependencies / risks / study notes:** Header/path sanity checks only; useful for quick invalid-structure rejection behavior.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/809fb0cea7a549a3ffaf057ff0f98ccadf284843`
- **Purpose / symbols / integration:** Truncated ClientHello-like seed with incomplete extension blocks.
- **Dependencies / risks / study notes:** Stresses partial-read and EOF-safe parsing in early handshake.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/80fc2a9bf4ac34b2f9f0b9b18eccd1afb088ded5`
- **Purpose / symbols / integration:** Similar to `7a663...`: short hello + repeated tiny alert records with descriptor mutations.
- **Dependencies / risks / study notes:** Focuses alert decoder stability and state cleanup after repeated malformed alerts.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/81c5cd995df44ce01d1b5138ae9ab9fd988c900a`
- **Purpose / symbols / integration:** Duplicated large handshake/certificate streams concatenated multiple times.
- **Dependencies / risks / study notes:** Targets idempotence/replay handling and repeated parser initialization paths.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/822554b1e805f47d55db5a6700405e02f332fb8c`
- **Purpose / symbols / integration:** Compact malformed handshake with repeated `'e'- %` motif and short control records.
- **Dependencies / risks / study notes:** Exercises small-length boundary checks and parser recovery from malformed minimal frames.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/82eee9036143e9c38ec0c29ab24ec7333986f19c`
- **Purpose / symbols / integration:** Corrupted hello with many zeroed fields and mismatched follow-up record headers.
- **Dependencies / risks / study notes:** Good for cross-record consistency checks; risk is trusting stale context after malformed record.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/8321e37223e09882ea6ae836e037c775c26e1e7d`
- **Purpose / symbols / integration:** Short malformed record chain with invalidly small/partial fields.
- **Dependencies / risks / study notes:** Header parsing and early state gating only; verify no out-of-bounds on tiny lengths.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/8356b900c426d511b9bf09647fbd8430a75488ee`
- **Purpose / symbols / integration:** Server-hello-like structure mutation with repeated `0x27`-style lengths and abrupt termination.
- **Dependencies / risks / study notes:** Challenges message-type assumptions in PSK client flow; check unexpected server-side structure handling.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/85d4906a76d6dcf3468cc62b513501d6200e1147`
- **Purpose / symbols / integration:** Mostly plausible hello then short alert/termination records.
- **Dependencies / risks / study notes:** Tests downgrade from normal parse to error path; verify cleanup consistency.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/86e963d1073ae60365f7ad762c28f176d639c3da`
- **Purpose / symbols / integration:** Valid-looking handshake prefix followed by very large opaque blob and final short records.
- **Dependencies / risks / study notes:** Exercises deep decode + large-buffer handling; likely useful for allocator pressure and parser timeouts.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/873f07a05c9fd7cdd39c499961088172aa1961a6`
- **Purpose / symbols / integration:** 5-byte junk-like fragment, not coherent TLS flow.
- **Dependencies / risks / study notes:** Minimal fast-reject case; useful sanity check that invalid leading bytes do not crash.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/87ca6a91a443b1b07cf75de621a58853cbe34786`
- **Purpose / symbols / integration:** Long repetitive tiny-record sequence with minor mutation from other “1-byte record storm” seeds.
- **Dependencies / risks / study notes:** Same stress class as `7d1c...`; compare coverage deltas to see which byte changes open new states.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/8855d26c8ad9ecfdbdcbabeb7b200429e345b5a4`
- **Purpose / symbols / integration:** Mixed malformed handshake + embedded short records with inconsistent versions/lengths.
- **Dependencies / risks / study notes:** Targets parser’s cross-layer assumptions (record vs handshake boundaries).

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/88e924351de76700cf4b590c0e3f84d59694702a`
- **Purpose / symbols / integration:** Duplicated prefix blocks and repeated tiny records with broken tail.
- **Dependencies / risks / study notes:** Useful for incremental-parse robustness and tail truncation behavior.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/89484878c0365192d38da15e92f55f9caa109900`
- **Purpose / symbols / integration:** Shorter repetitive tiny-record stream variant.
- **Dependencies / risks / study notes:** Same integration role (record/state loop stress), but reduced length can isolate first failure point faster.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/8a0336adc8fa224f28dda9199ee57d44bd752d2f`
- **Purpose / symbols / integration:** Contains certificate-like DER blobs (`0x30 0x82...`, `U4` OIDs visible) embedded in TLS records.
- **Dependencies / risks / study notes:** Explicitly exercises X.509 parser integration within handshake. Risk: cert parsing edge cases and length-field trust.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/8b5900b5d41d8ad9cb331a469d9b46befc660d24`
- **Purpose / symbols / integration:** Tiny malformed sequence with unusual content/version bytes and abrupt cut.
- **Dependencies / risks / study notes:** Header-validation edge seed; check graceful invalid-version handling.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/8bec2b4906fb4ec71bcd54b6fc201f8b52e4a77c`
- **Purpose / symbols / integration:** TLS1.3-like stream with `DOWNGRD` marker and multiple encrypted record blocks.
- **Dependencies / risks / study notes:** Hits modern handshake logic and post-handshake traffic parsing; risk is downgrade-marker handling and encrypted-record framing.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/8cf68675f4d4d846067799ecb5543dfb0d3c2ea8`
- **Purpose / symbols / integration:** Repeated alert records with unusual protocol version (`0x03 0x3b`) and alternating desc bytes.
- **Dependencies / risks / study notes:** Primarily alert parser/version gate stress; useful to ensure strict version checks.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/8d74bca36dd7f55bab5dec1bc05d43043857f85e`
- **Purpose / symbols / integration:** Very large duplicated certificate-heavy handshake corpus.
- **Dependencies / risks / study notes:** Same X.509+record stress class as `8a0336...`, with higher repetition for memory/perf fault amplification.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/8d80e95e8d1e743988f4ad76acea796f5d89e458`
- **Purpose / symbols / integration:** Short hello-like input with inconsistent length and abrupt terminator.
- **Dependencies / risks / study notes:** Boundary/EOF checks; good for reproducing early parser misreads quickly.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/8eeba5a371d851296f327cc3158b3f2aecc7cfec`
- **Purpose / symbols / integration:** Massive repetitive tiny-record loop (`]d` motif) with frequent near-duplicate blocks.
- **Dependencies / risks / study notes:** Designed for parser loop, dedup/cache, and memory growth stress. Check for pathological runtime and watchdog behavior.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/8fe3840a246a4fbc4ea44011583669df44e7c047`
- **Purpose / symbols / integration:** Handshake-like seed with visible `DHE-PSK` string in extension area and odd lengths.
- **Dependencies / risks / study notes:** Exercises PSK ciphersuite/extension parsing path specifically; verify string/len parsing does not assume validity.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/91af8087a89d794c3db1145b66f7d6e4e6ef7e66`
- **Purpose / symbols / integration:** Corrupted short handshake with mutated version/content bytes.
- **Dependencies / risks / study notes:** Early sanity checks; useful for ensuring parser rejects mixed-version frames safely.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/91bb84e2b2fe27b8bd73a0cc0f92d669c38f2545`
- **Purpose / symbols / integration:** Extremely long filler-heavy stream (`0x01` runs) wrapped in malformed TLS record scaffolding.
- **Dependencies / risks / study notes:** Stresses scan loops and potential quadratic behavior in repeated-byte regions.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/91dcccbd8606b8f2a2b4533f0b043a7ed5945bae`
- **Purpose / symbols / integration:** Short ClientHello variant with custom tokens (`PPPP`) and duplicated tail fragments.
- **Dependencies / risks / study notes:** Targets extension parsing and duplicate-field handling in early handshake.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/93433701016f99905d9982eb22b84057a96d79bc`
- **Purpose / symbols / integration:** Handshake-like prefix with interleaved short alert/application-looking bytes and protocol confusion.
- **Dependencies / risks / study notes:** Cross-content-type transition stress; check for desync between record type and active state.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/941d13b155fc7a551b8e6f7cc04f8b64f556a219`
- **Purpose / symbols / integration:** Tiny malformed chained records mixing handshake/control bytes.
- **Dependencies / risks / study notes:** Minimal crash-finder for header parsing and state initialization.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/9524d9eb4559711ae4b0d23e58ad9792cf5c76f5`
- **Purpose / symbols / integration:** Plausible hello+key block followed by dense tiny-record storm and malformed ending.
- **Dependencies / risks / study notes:** Combines normal-path entry with adversarial tail; useful for finding post-parse cleanup bugs.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/9604c0d342d4d51cc4c204daab78b79ecce9719b`
- **Purpose / symbols / integration:** Large high-entropy handshake/certificate-like corpus with repeated sections.
- **Dependencies / risks / study notes:** Broad integration seed (record, handshake, cert); monitor memory usage and loop bounds.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/9629c05a476729028478e3a6b9921483ba3148fb`
- **Purpose / symbols / integration:** Minimal 4-record fragment around `0x16 0x03 0x03` and `Q` one-byte records.
- **Dependencies / risks / study notes:** Good for isolating first-state transitions with smallest payload.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/96695e9f311638ce2716db792252e8c4ded9c744`
- **Purpose / symbols / integration:** Long repetitive tiny-record pattern with repeated handshake-like cadence.
- **Dependencies / risks / study notes:** Similar risk profile to other repetition seeds; compare with `7d1c...` for differential coverage.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/9878d98582f86168c73feb039e2331b7800a70a2`
- **Purpose / symbols / integration:** Highly corrupted multiplexed stream with many embedded pseudo-records, sentinel text (`eeee...`), and nested fragments.
- **Dependencies / risks / study notes:** Strong stress for resynchronization logic. High risk for parser confusion and runaway loops.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/9884c0bbc6cdc53e6327ed15f5960d26f728c97d`
- **Purpose / symbols / integration:** Compact malformed hello with heavy zero fields and odd length declarations.
- **Dependencies / risks / study notes:** Header-length trust and bounds checks are primary targets.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/9897884a90fede8564cc352034b67e7a61e77286`
- **Purpose / symbols / integration:** Repetitive tiny-record train with occasional corruption (`0x03 0x07`-like version skew).
- **Dependencies / risks / study notes:** Tests robustness to minor header mutations inside otherwise repetitive flows.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/9943b4fd962cdacf6f3bd50c25bef8d5b296549e`
- **Purpose / symbols / integration:** Short malformed hello with many zeroed fields and synthetic extension lengths.
- **Dependencies / risks / study notes:** Targets early parser assumptions on session/ext lengths.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/994c18ec9d59fabe10a8cdcdb666df6a01eec275`
- **Purpose / symbols / integration:** Version-mutated hello (`0x03 0x01` style) plus truncated follow-up records.
- **Dependencies / risks / study notes:** Good for legacy-version negotiation edge cases and truncation handling.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/99b18233d1a6fd99f5e3c1cfaf2d8bb475fa9872`
- **Purpose / symbols / integration:** Mostly sparse/zero payload with isolated control fields; extreme low-entropy corpus.
- **Dependencies / risks / study notes:** Useful for testing parser behavior on degenerate/noise inputs and avoiding uninitialized-read assumptions.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/99fc0754341debb294749c58b43764e887da40eb`
- **Purpose / symbols / integration:** Very short truncated ClientHello-like record.
- **Dependencies / risks / study notes:** EOF and partial-structure checks; should fail fast and safely.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/9a6f5627183e64b944986c69963efffb5964ebf1`
- **Purpose / symbols / integration:** Mutated hello with visible key-exchange-like token (`DHE-SSO`/similar bytes) and short extension list.
- **Dependencies / risks / study notes:** Targets ciphersuite/extension string parsing and malformed extension lengths.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/9a79ef1f4a6c3192b7df7a48ea0c43e3127789ee`
- **Purpose / symbols / integration:** Short record with invalid protocol version (`0x03 0x07`) and abrupt cut.
- **Dependencies / risks / study notes:** Version gate and record-length strictness.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/9b882b08b80684ed7e9c4b33f83fdd263a3653cf`
- **Purpose / symbols / integration:** Tiny malformed header variant similar to `7c359...`.
- **Dependencies / risks / study notes:** Minimal invalid-header regression seed.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/9ba78b3fbb5a26875cb71730e38a327693b512d6`
- **Purpose / symbols / integration:** Begins as alert-like record then carries long handshake/blob payload and trailer.
- **Dependencies / risks / study notes:** Cross-type transition stress; check if alert path accidentally accepts handshake payload bytes.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/9c74cc06cb28ea62f7e41fde017b97dde3a4ef97`
- **Purpose / symbols / integration:** Large handshake/cert-like corpus variant with slight field perturbations.
- **Dependencies / risks / study notes:** Same integration class as `7e073...`; compare crashes for sensitivity to small header mutations.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/9cff7913e8a5839dae2a730a65dfdb3b60355bc2`
- **Purpose / symbols / integration:** Short malformed hello with `%` filler and abrupt length mismatch.
- **Dependencies / risks / study notes:** Length validation around very small packets.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/9d0f420c2984732d99121bd960b58385f81b6b26`
- **Purpose / symbols / integration:** Minimal 7-byte handshake header + tiny tail.
- **Dependencies / risks / study notes:** First-byte classifier and tiny-buffer bounds path.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/9d9cb3a4f282d3e9d0e9cac066df875b7408653c`
- **Purpose / symbols / integration:** Long handshake/blob seed close to `86e963...`, with some zeroed/mutated subsections.
- **Dependencies / risks / study notes:** Useful for comparing parser behavior under same structure but altered interior bytes.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/9d9dd04ba0150073d7d2608cb0def0b4ba4623d3`
- **Purpose / symbols / integration:** Tiny malformed control/handshake mix with strong truncation.
- **Dependencies / risks / study notes:** Fast-fail seed for invalid short control frames.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/9db755831c0aea25910b54cdf3e16b9b431db070`
- **Purpose / symbols / integration:** Short malformed record variant with unusual version byte and tiny body.
- **Dependencies / risks / study notes:** Header consistency checks and record-type gating.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/9e1b75f74cb5e4f76eac623b5f07b797db6d3243`
- **Purpose / symbols / integration:** Two alert-only records (`0x15`) with small payloads.
- **Dependencies / risks / study notes:** Isolates alert parser and termination logic without handshake context.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/9f2aa5994126107e22c84f279671be1d69d6b5a9`
- **Purpose / symbols / integration:** Short malformed hello with suspicious duplicated length fields.
- **Dependencies / risks / study notes:** Targets parser’s trust in nested lengths and immediate follow-up record handling.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/a0725b6eae74549524c0a05b067114e298402b11`
- **Purpose / symbols / integration:** Compact mixed record with random length/extension bytes and abrupt finish.
- **Dependencies / risks / study notes:** Good for edge-case header plus extension parser interactions.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/a1d343f4cd84fa335686c3b4913fddc576379098`
- **Purpose / symbols / integration:** Small malformed handshake duplicated inline with altered headers.
- **Dependencies / risks / study notes:** Minimal reproduction for parser restart logic on repeated malformed prefix.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/a1d382ccd304e6f8f7ddea3c616f6ca5de791ec3`
- **Purpose / symbols / integration:** Alert-prefixed long blob variant (similar family to `9ba78...`).
- **Dependencies / risks / study notes:** Tests error-path handling when large payload follows fatal-like bytes.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/a311a658dcdad3d7e948da2086e283a781677ae2`
- **Purpose / symbols / integration:** Massive synthetic corpus with repeated filler, `PERF` marker blocks, and mixed TLS-like scaffolding.
- **Dependencies / risks / study notes:** Primary performance/robustness stress seed; high risk for CPU blowups, allocator churn, and parser desync.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/a32d993c79536fe7097fe2164102c4a841bcfb1b`
- **Purpose / symbols / integration:** Tiny malformed handshake/control fragment.
- **Dependencies / risks / study notes:** Quick validity-gate regression seed.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/a40bffd9fd477e06119f55e8faa6c024fae9d048`
- **Purpose / symbols / integration:** Non-TLS junk string dominated by `?`, minimal structural bytes.
- **Dependencies / risks / study notes:** Ensures classifier rejects arbitrary non-TLS payload safely.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/a44bf2781db41a88e77a53eb6e049fc46c012ddd`
- **Purpose / symbols / integration:** Large blob seed in same family as `86e963...`, with small content mutations.
- **Dependencies / risks / study notes:** Good differential pair for identifying byte-sensitive parser branches.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/a63ec22fd6403c184642a55bfe2183a0c385e345`
- **Purpose / symbols / integration:** Repeated long certificate-like blob segments plus inserted zero blocks.
- **Dependencies / risks / study notes:** Stresses partial-cert parse and concatenation handling.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/a681c00aef8cfc4998b8b684526177f8584d7ce5`
- **Purpose / symbols / integration:** Very large multi-phase corpus mixing several handshake templates and nested malformed substreams.
- **Dependencies / risks / study notes:** Broad integration coverage seed (record+handshake+cert+re-entry). Study with chunked replay to isolate crash-triggering subsegment.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/a796cbe62ade0a74234c764cd8cb8e598721bc4a`
- **Purpose / symbols / integration:** Repetitive tiny-record sequence with occasional malformed insertions.
- **Dependencies / risks / study notes:** State-machine loop stress; compare with other repetitive seeds for unique coverage edges.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/a8a4af3536e86700a45872b298d16e47636659f5`
- **Purpose / symbols / integration:** Mutated ClientHello with PSK-related token bytes and inconsistent extension lengths.
- **Dependencies / risks / study notes:** Targets extension parser resilience and string/length boundary checks.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/a9e2c118167dcf9b7b8295fe9bb42ae5d866671a`
- **Purpose / symbols / integration:** Short malformed hello (near `9f2aa...`) ending in tiny alert-style suffix.
- **Dependencies / risks / study notes:** Good for fuzzing early handshake parse + immediate error transition.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/a9f12f20ce1e998a673eaaa284ca8735a9753d56`
- **Purpose / symbols / integration:** Compact malformed sequence with duplicated short alerts/records.
- **Dependencies / risks / study notes:** Alert decoder + short-record bounds logic.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/aacb97fbaedde005d430c0978df99e710272680e`
- **Purpose / symbols / integration:** Large composite seed with repeated full-size binary handshake blocks and interleaved malformed records.
- **Dependencies / risks / study notes:** High-value broad stress seed; likely to expose long-path parser state leaks or timeout regressions.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/ab9ae9c8f184e1465c6b26016225f7a24b517610`
- **Purpose / symbols / integration:** Truncated split between two handshake-like records.
- **Dependencies / risks / study notes:** Tests behavior on mid-message cut and partial follow-up.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/b0511e5968f7cbb04d78047f3d20fa98fef14b6e`
- **Purpose / symbols / integration:** Small malformed repeated-header seed (same family as `a1d343...`).
- **Dependencies / risks / study notes:** Useful for regression checks on compact malformed headers.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/b16434290b77e13d7a983d1da801fb3c6d1f7f846f227721e221adea08aa319c`
- **Purpose / symbols / integration:** Complex concatenated corpus with duplicated long sections, partial clones, and repeated trailer records (`fd` markers visible).
- **Dependencies / risks / study notes:** Exercises parser restart/resync and duplicate-stream handling; high risk of hidden state carryover bugs.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/b19058e59dabd0f3d1135eb36574fe1873461ff0`
- **Purpose / symbols / integration:** Tiny malformed record with minimal body and zero-heavy tail.
- **Dependencies / risks / study notes:** Header-path robustness and minimal-input safety.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/b1cf2ec99132684ff93944af34dbb85b0ad24147`
- **Purpose / symbols / integration:** Handshake-like stream with explicit `DHE-PSK` token injected before large opaque blob.
- **Dependencies / risks / study notes:** Specifically relevant to PSK ciphersuite negotiation parser and extension decoding under corruption.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/b24041563c3810b033ad56d13252786a2ebe1802`
- **Purpose / symbols / integration:** Repetitive tiny-record sequence, truncated at end.
- **Dependencies / risks / study notes:** Loop/fragmentation stress with malformed final boundary.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/b29d3063ab4974051305123fc10214751ea7190e`
- **Purpose / symbols / integration:** Large handshake/cert blob seed with small mutated bytes and semi-valid structure.
- **Dependencies / risks / study notes:** Good for detecting parser assumptions that rely on specific magic values.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/b2deb0ff10b8a5704c2e386791d12d2f5b50944a`
- **Purpose / symbols / integration:** Corrupted hello with many zero fields, nested short records, and malformed lengths.
- **Dependencies / risks / study notes:** Targets robustness against deeply inconsistent internal lengths.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/b2f59d7c10613186dbe9a607d265b7b38b7e7931`
- **Purpose / symbols / integration:** 6-byte malformed frame.
- **Dependencies / risks / study notes:** Pure fast-reject boundary case.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/b5be3935f14cae8b951c038eb46b323b156629e8`
- **Purpose / symbols / integration:** Mutated hello with long zero-heavy body, duplicated structural blocks, and malformed lengths.
- **Dependencies / risks / study notes:** Combines structure and sparse entropy; useful for parser branch exploration without high randomness.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/b5fdd3a45d55478b11616ddebc6093152565936e`
- **Purpose / symbols / integration:** Mixed malformed control + hello with odd version bytes and short tail.
- **Dependencies / risks / study notes:** Version/content-type validation and chained short-record parsing.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/b9385654b9bf022a583ef3903c945714d82f9d16`
- **Purpose / symbols / integration:** Very short record with repeated alert-like chunks.
- **Dependencies / risks / study notes:** Alert parser minimal regression seed.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/bb0a76b2d80ab8fd458263813aa58cdc6cc6f62f`
- **Purpose / symbols / integration:** Tiny malformed record containing short extension-like suffix.
- **Dependencies / risks / study notes:** Minimal header+extension boundary case.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/bbae413b92dc349b0d2baa30261bce4cb0cb91eb`
- **Purpose / symbols / integration:** Very short malformed handshake/control fragment.
- **Dependencies / risks / study notes:** Fast failure path validation.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/bc9e11403cc59964c8d9b138eb5369f90afa24aa`
- **Purpose / symbols / integration:** Truncated short hello with `%` filler.
- **Dependencies / risks / study notes:** Early parser truncation handling.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/bcf65ecb4da5c8ab5c7380689b7f49928717d409`
- **Purpose / symbols / integration:** Same family as `80fc...`/`7a663...`: short hello + repeated malformed alerts.
- **Dependencies / risks / study notes:** Alert-state robustness and repeated malformed-record consumption.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/bdb847506e64994a4c2e3c070f0047368daecd44`
- **Purpose / symbols / integration:** Bare 4-byte malformed header-like payload.
- **Dependencies / risks / study notes:** Absolute minimal bounds-check case.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/be0865c5b9b20102049eb2490c20264ed98bebb3`
- **Purpose / symbols / integration:** Short malformed hello variant ending almost immediately.
- **Dependencies / risks / study notes:** Useful for handshake parser short-read regression.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/be22f0b985328fe9eb1184e417777b63b016fe73`
- **Purpose / symbols / integration:** Long corpus with visible `DHE-PSK` token followed by large opaque blocks.
- **Dependencies / risks / study notes:** PSK negotiation + long payload decode stress; check extension-length integrity handling.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in/befe836adf8e96d54527367956d334d818917201`
- **Purpose / symbols / integration:** Similar to `be22...` with slight byte-level mutations and truncated middle section.
- **Dependencies / risks / study notes:** Differential pair for minimizing crash-inducing bytes and confirming deterministic parser behavior.

