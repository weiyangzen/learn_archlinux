# Research: sources/security/gnutls/src/certtool-options.json

Source group: `group-026689-ceb3e399783f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/gnutls/src/Makefile.am`
- **Purpose**: Automake build recipe for GnuTLS `src/` CLI tools (`certtool`, `gnutls-cli`, `gnutls-serv`, `psktool`, optional SRP/OCSP/DANE/PKCS#11/TPM tools) plus internal helper libs.
- **Important symbols/config**:
  - Generated option sources: `OPTIONS_JSON` → `.stamp` → `*-options.c/h` via `cligen/cli-codegen.py` and `CLIGEN_ARGS`.
  - Feature gates: `ENABLE_SRP`, `ENABLE_OCSP`, `ENABLE_DANE`, `ENABLE_PKCS11`, `ENABLE_TROUSERS`, `ENABLE_MINITASN1`.
  - Internal link units like `libcmd-*.la`, `libcerttool-cfg.la`; shared flags in `AM_CPPFLAGS`, `AM_CFLAGS`.
- **Dependencies**: `../lib/libgnutls.la`, `../gl/libgnu.la`, `gl/libgnu_gpl.la`, optional `../libdane`, `libtasn1`/`minitasn1`, `LIBIDN_LIBS`, PKCS#11 CFLAGS/libs, sockets/time libs.
- **Integration role**: Central orchestration point connecting generated CLI parsers, source files, and conditional crypto feature builds.
- **Risks**:
  - Option codegen pipeline (`.json/.stamp`) is a build-time single point of failure.
  - Conditional blocks can cause feature drift or link errors if configure flags/libs mismatch.
- **Study notes**: Track how each `libcmd_*` wraps generated options and is linked into user-facing binaries.

## `sources/security/gnutls/src/benchmark-cipher.c`
- **Purpose**: Micro-benchmarks for cipher, MAC, and cipher+MAC operations used by benchmark tooling.
- **Important symbols/config**:
  - Core routines: `cipher_bench`, `mac_bench`, `cipher_mac_bench`, entry `benchmark_cipher`.
  - Timer lifecycle via `start_benchmark`/`stop_benchmark`; loop controlled by global `benchmark_must_finish`.
  - Memory macros `ALLOCM/ALLOC/INC` with `MAX_MEM` ring-style input traversal.
- **Dependencies**: GnuTLS crypto APIs (`gnutls_cipher_*`, `gnutls_hmac_*`, `gnutls_aead_cipher_*`, `gnutls_rnd`), `benchmark.h`.
- **Integration role**: Implements non-TLS primitive throughput measurements called from benchmark frontend.
- **Risks**:
  - Uses `assert` for runtime checks; disabled asserts would reduce safety.
  - Fixed payload/loop style may not represent real-world workloads.
  - `force_memcpy` hack for NULL cipher benchmark is non-obvious and easy to misread.
- **Study notes**: Compare AEAD path vs non-AEAD path; XTS special-case key split is notable correctness detail.

## `sources/security/gnutls/src/benchmark-tls.c`
- **Purpose**: TLS-level benchmark suite for throughput and handshake latency across priority strings/ciphersuites.
- **Important symbols/config**:
  - Priority profiles: `PRIO_*` constants for TLS1.0/1.2/1.3, RSA/ECDHE/X25519/EdDSA/GOST cases.
  - Main tests: `test_ciphersuite` (record throughput), `test_ciphersuite_kx` (handshake timing + stats).
  - Embedded PEM cert/key fixtures (RSA, RSA-PSS, ECC, Ed25519, optional GOST).
- **Dependencies**: GnuTLS session/credential APIs, test transport helpers from `../tests/eagain-common.h`, benchmark helpers from `benchmark.h`, math (`sqrt`).
- **Integration role**: End-to-end in-memory client/server benchmark harness for TLS configuration performance comparison.
- **Risks**:
  - Hardcoded test cert material and fixed buffer sizing constrain realism.
  - Benchmark validity depends on in-memory transport behavior, not network stack.
  - Multiple `exit(1)` failure paths reduce graceful error recovery.
- **Study notes**: `gnutls_priority_init` reuse in KX loop is an optimization worth retaining when extending tests.

## `sources/security/gnutls/src/benchmark.c`
- **Purpose**: Shared benchmark runtime utilities (time-boxing, signal/timer handling, throughput formatting).
- **Important symbols/config**:
  - Global stop flag: `volatile int benchmark_must_finish`.
  - Duration constant: `BSECS` (5s run window).
  - API: `start_benchmark`, `stop_benchmark`, internal `value2human`.
- **Dependencies**: POSIX `alarm/signal` or Win32 waitable timer/thread path.
- **Integration role**: Common timing/control layer used by both cipher and TLS benchmark modules.
- **Risks**:
  - Signal/timer approach can be platform-sensitive.
  - Throughput units use decimal (KB/MB/GB) thresholds; interpretation should be explicit.
- **Study notes**: Inspect how `quiet` and `metric` alter output semantics for caller-facing reports.

## `sources/security/gnutls/src/benchmark.h`
- **Purpose**: Public interface and helpers for benchmark modules.
- **Important symbols/config**:
  - `struct benchmark_st` (start time, size counter, previous signal handler; Windows timer handles).
  - `gettime` macro override to `CLOCK_PROCESS_CPUTIME_ID` when available.
  - Inline helpers: `timespec_sub_ms`, `timespec_sub_ns`.
- **Dependencies**: `timespec.h`, signal/time headers, optional Win32 headers.
- **Integration role**: Contract between benchmark driver files and timing backend.
- **Risks**:
  - CPU-time clock choice may differ from wall-clock expectations.
  - `timespec_sub_ns` returns `unsigned long`; large intervals could overflow on narrower platforms.
- **Study notes**: Verify portability assumptions when porting benchmark outputs across OS/toolchains.

## `sources/security/gnutls/src/certtool-cfg.c`
- **Purpose**: Configuration/template parsing and interactive input logic for `certtool` certificate/CRQ/CRL generation workflows.
- **Important symbols/config**:
  - Global config state `cfg_ctx cfg`; initialized by `cfg_init`, populated by `template_parse`.
  - Option schema in `available_options[]` with types (`OPTION_*`) and wildcard handling (`policy*`).
  - Rich setter helpers for DN/SAN/extensions/policies/name constraints, serial/date/key-usage fields.
  - Serial/date safety logic (`serial_decode`, `get_serial_value`, RFC 5280 20-byte/positive constraints).
- **Dependencies**: GnuTLS X.509/crypto APIs, libtasn1 DER encoding, gnulib parsing/time helpers (`parse-datetime`, `intprops`, `timespec`), `cfg.h`.
- **Integration role**: Main policy/input bridge between CLI options/templates and concrete X.509 object mutation calls.
- **Risks**:
  - Global mutable `cfg` state and many `exit(1)` paths reduce composability/test isolation.
  - Heavy macro-based parsing (`READ_MULTI_LINE*`) can hide control flow and error edge cases.
  - Interactive vs batch branching is pervasive; behavior differences must be tested carefully.
- **Study notes**: Start from `template_parse` to map field population, then follow `get_*_set` functions by extension type.

## `sources/security/gnutls/src/certtool-cfg.h`
- **Purpose**: Header contract for config parsing, user input helpers, and certificate/CRQ mutation routines used by `certtool`.
- **Important symbols/config**:
  - Core parse/input APIs: `cfg_init`, `template_parse`, `read_*`.
  - High-level setters/getters for DN/SAN/extensions/serial/dates/key-usage/proxy/CRQ extension honoring.
- **Dependencies**: `gnutls/x509.h`, std bool/int types.
- **Integration role**: Exposes `certtool-cfg.c` capabilities to other certtool implementation units.
- **Risks**: Large API surface increases coupling; no opaque context type (uses hidden global state from `.c`).
- **Study notes**: Useful map of all configurable certificate-generation behaviors supported by templates/prompts.

## `sources/security/gnutls/src/certtool-common.c`
- **Purpose**: Shared certtool utility implementation for key/cert/CRL/CRQ loading, key generation params, printing/export, and algorithm mapping.
- **Important symbols/config**:
  - Input loaders: `load_private_key`, `load_x509_private_key`, `load_cert(_list)`, `load_crl_list`, `load_request`, `load_ca_*`, `load_pubkey`.
  - Output/inspection: `print_private_key`, `print_pubkey_info`, RSA/DSA/ECC/GOST raw printers.
  - Crypto selection helpers: `get_bits`, `str_to_sec_param`, `str_to_curve`, `figure_key_type`, `hash_to_id`, `cipher_to_flags`.
  - Shared buffer management: global `lbuffer`, `fix_lbuffer`.
- **Dependencies**: Broad GnuTLS APIs (x509/pkcs11/pkcs12/abstract/openpgp), gnulib `read-file`, local cfg/common utilities.
- **Integration role**: Backbone utility layer consumed by certtool commands for IO, conversions, and human/machine-friendly output.
- **Risks**:
  - Global reusable buffer and static storage can complicate reentrancy/thread safety.
  - Many fatal exits on parse/import failures; limited recovery paths.
  - Mixed file/URL loading paths must stay behaviorally consistent.
- **Study notes**: Follow one flow end-to-end (e.g., `--load-privkey` + export) to understand password/format fallback logic.

## `sources/security/gnutls/src/certtool-common.h`
- **Purpose**: Declarations and shared data model (`common_info_st`) for certtool common utilities.
- **Important symbols/config**:
  - `common_info_st` centralizes CLI-derived settings (formats, passwords, key params, flags, verification profile, etc.).
  - `switch_to_pkcs8_when_needed` inline auto-upgrades output mode for key types requiring PKCS#8.
  - Public utility declarations matching loaders/printers/mappers in `certtool-common.c`.
- **Dependencies**: GnuTLS x509/abstract headers, local `attribute.h`.
- **Integration role**: Cross-module interface and configuration carrier for certtool operations.
- **Risks**:
  - Struct growth/cross-module usage can create fragile implicit contracts.
  - Inline behavior mutates caller state (`cinfo->pkcs8/password`) and can surprise callers.
- **Study notes**: Treat `common_info_st` as the main state object when tracing certtool command execution.

## `sources/security/gnutls/src/certtool-extras.c`
- **Purpose**: Extra certtool helper, mainly multi-key loader (`load_privkey_list`) for reading multiple PEM private keys.
- **Important symbols/config**:
  - `MAX_KEYS` fixed upper bound.
  - Iterative PEM scanning via `strstr(ptr, "---END")` and repeated `gnutls_x509_privkey_import2`.
- **Dependencies**: GnuTLS file/key import APIs, password helpers from common/cfg modules.
- **Integration role**: Complements `certtool-common.c` by handling list-style private key inputs.
- **Risks**:
  - Static key array and fixed `MAX_KEYS` can truncate large inputs.
  - PEM boundary scanning is simplistic and format-sensitive.
  - Exits on first hard error; no partial-result strategy beyond loop break condition.
- **Study notes**: Verify behavior with encrypted PEM bundles and mixed-format inputs.

## `sources/security/gnutls/src/certtool-options.json`
- **Purpose**: Declarative CLI schema for `certtool` used by codegen to produce option parser/help text.
- **Important symbols/config**:
  - Tool metadata (`name/title/detail`) and grouped `sections` (`cert-options`, `key-options`, `crl-options`, etc.).
  - Option-level metadata: argument types/ranges, conflicts/requires, defaults, deprecations, aliases.
  - Covers operational modes: cert/CRQ/CRL/PKCS#7/PKCS#12/keygen/verification and I/O/password/provider controls.
- **Dependencies**: Consumed by `cligen/cli-codegen.py` (wired in `Makefile.am`) to generate `certtool-options.c/h`.
- **Integration role**: Single source of truth for certtool CLI contract; drives parser behavior and documentation text.
- **Risks**:
  - Schema/code mismatch can break generated parser or user-visible semantics.
  - Deprecated aliases must remain synchronized with implementation expectations.
- **Study notes**: When adding/removing options, update JSON first and trace generated artifacts plus runtime handling in certtool code.

