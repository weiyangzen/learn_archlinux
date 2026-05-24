# Research: sources/security/openssl/apps/vms_decc_init.c

Source group: `group-026798-d6eddab74292`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/openssl/apps/testrsa.h`
**Purpose**
- Header-only fixture data: static byte arrays containing prebuilt RSA key material for app/test usage.

**Important symbols / configuration**
- Include guard: `OSSL_APPS_TESTRSA_H`.
- Static arrays: `test512`, `test1024`, `test2048`, `test3072`, `test4096`, `test7680`, `test15360`.
- Data appears to be DER-encoded PKCS#1 `RSAPrivateKey` blobs (starts with ASN.1 SEQUENCE bytes like `0x30 0x82 ...`).

**Dependencies**
- No runtime dependencies; pure data header.

**Integration role**
- Provides deterministic RSA fixtures to code in `apps/` that needs known key inputs without generating keys at runtime.

**Risks**
- Very large static payload increases compile/object size.
- Easy to misuse if someone confuses fixture keys with secure/production material.
- Historical key sizes include weak values (e.g., 512-bit), fine for tests but dangerous outside test scope.

**Study notes**
- Good file to map key-size coverage quickly.
- If investigating RSA parsing/signing regressions, these arrays are likely canonical test vectors.

---

### `sources/security/openssl/apps/timeouts.h`
**Purpose**
- Central timeout constants for datagram I/O in apps.

**Important symbols / configuration**
- `DGRAM_RCV_TIMEOUT 250000`
- `DGRAM_SND_TIMEOUT 250000`
- Comment clarifies units are microseconds.

**Dependencies**
- None (macro-only header).

**Integration role**
- Shared compile-time defaults for recv/send timeout behavior in UDP-style app paths.

**Risks**
- Fixed values may be too aggressive/too lenient depending on network conditions.
- Because they are macros, changing requires rebuild and affects all include sites.

**Study notes**
- 250000 µs = 250 ms; useful when analyzing retry/latency behavior.

---

### `sources/security/openssl/apps/ts.c`
**Purpose**
- Implements `openssl ts` command: generate timestamp queries, produce TSA replies, and verify timestamp responses/tokens.

**Important symbols / configuration**
- `NONCE_LENGTH` = 64 bits.
- `ENV_OID_FILE` = `"oid_file"` config key for loading extra OIDs.
- `EXACTLY_ONE(a,b,c)` enforces verify input exclusivity.
- Main modes (`OPTION_CHOICE`): `-query`, `-reply`, `-verify`.
- Defaults digest to `sha256` when unspecified.

**Key functional blocks**
- Query path: `query_command()`, `create_query()`, `create_digest()`, `create_nonce()`.
- Reply path: `reply_command()`, `create_response()`, `serial_cb()`, `next_serial()`, `save_ts_serial()`, `read_PKCS7()`.
- Verify path: `verify_command()`, `create_verify_ctx()`, `create_cert_store()`.
- Config bootstrap: `load_config_file()` + optional OID loading + `add_oid_section()`.

**Dependencies**
- OpenSSL TS/PKI stack: `TS_*`, `PKCS7`, `X509_STORE`, `CONF`, `EVP_MD`, `RAND`.
- App framework utilities from `apps.h/progs.h` (`opt_*`, `bio_open_default`, config/module loading, cert loading).

**Integration role**
- CLI front-end over OpenSSL timestamping APIs.
- Bridges config-driven TSA server behavior with raw request/response encoding and validation.

**Risks**
- Serial-number persistence uses file I/O; races/corruption possible under concurrent responders.
- Verify callback currently just returns `ok` (no custom policy tightening).
- Input mode combinations are strict; misuse causes operational confusion.
- Nonce length fixed at 64 bits (adequate for many cases, but hardcoded).

**Study notes**
- Good reference for TS API orchestration patterns (`TS_RESP_CTX` setup is especially dense).
- Parameter consistency checks in `ts_main()` explain expected CLI contracts better than docs alone.

---

### `sources/security/openssl/apps/tsget.in`
**Purpose**
- Perl client utility to POST timestamp queries (`.tsq`) to TSA HTTP endpoints and save replies.

**Important symbols / configuration**
- Uses `WWW::Curl::Easy`.
- Reads defaults from `TSGET` environment variable before command-line parsing.
- Core callbacks:
  - `read_body()` for upload streaming.
  - `write_body()` to accumulate response.
- Main request function: `get_timestamp()` validates curl status and content type (`application/timestamp-reply` / `application/timestamp-response`).
- Output suffix default: `.tsr` (`-e` override).

**Dependencies**
- Perl modules: `Getopt::Std`, `File::Basename`, `IO::Handle`, `WWW::Curl::Easy`.

**Integration role**
- Companion tool around `openssl ts`; useful for interacting with remote TSA services without writing custom HTTP code.

**Risks**
- Verbose/debug modes may expose sensitive request/connection details in logs.
- Fatal `die` on transport/content-type mismatch halts batch processing.
- Legacy Perl/curl binding dependency may not exist in minimal environments.

**Study notes**
- Clear example of TSA wire-level client behavior and expected MIME types.
- Useful for reproducing server interoperability issues outside C codepath.

---

### `sources/security/openssl/apps/verify.c`
**Purpose**
- Implements `openssl verify` for certificate chain validation and policy diagnostics.

**Important symbols / configuration**
- CLI options include trust sources (`-CAfile/-CApath/-CAstore`, `-trusted`, `-untrusted`), CRLs, and verify params.
- Global behavior flags: `v_verbose`, `vflags`.
- Core flow:
  - `verify_main()` parses options, builds `X509_STORE`, runs `check()` per cert.
  - `check()` loads cert, applies `vfyopt`, calls `X509_verify_cert()`.
  - `cb()` custom verify callback: prints context-rich errors and optionally tolerates specific failures to continue chain analysis.

**Dependencies**
- OpenSSL X.509 validation stack (`X509_STORE`, `X509_STORE_CTX`, CRL handling).
- App helper loaders (`load_certs`, `load_crls`, `setup_verify`, `opt_verify`, etc.).

**Integration role**
- Primary command-line validator for chain debugging and trust-store testing.

**Risks**
- Callback intentionally suppresses some errors to continue processing; this is diagnostic-friendly but can surprise readers expecting fail-fast semantics.
- Interactions between `-trusted` and default CA loading are subtle (explicitly mutually constrained).

**Study notes**
- `cb()` is key for understanding OpenSSL CLI verification diagnostics vs strict acceptance.
- `show_chain` output distinguishes untrusted vs trusted chain segments.

---

### `sources/security/openssl/apps/version.c`
**Purpose**
- Implements `openssl version` output modes.

**Important symbols / configuration**
- Options map to specific metadata:
  - `-v` version text
  - `-b` build date
  - `-d` config dir
  - `-m` modules dir
  - `-f` compile flags
  - `-o` datatype/options (`BN_options()`)
  - `-p` platform
  - `-r` seeding source
  - `-c` CPU info
  - `-a` all
  - Windows-only: `-w` install context
- Uses `OpenSSL_version()` and `OPENSSL_info()`.

**Dependencies**
- Core OpenSSL info APIs and BN module.

**Integration role**
- Lightweight introspection tool for runtime/build diagnostics and support data collection.

**Risks**
- Mostly informational; primary risk is accidental disclosure of build/environment details in shared logs.

**Study notes**
- Good map of which metadata comes from `OpenSSL_version()` vs `OPENSSL_info()`.

---

### `sources/security/openssl/apps/vms_decc_init.c`
**Purpose**
- VMS-specific initialization hook to set DECC C runtime features early via `LIB$INITIALIZE`.

**Important symbols / configuration**
- Build gating: `USE_DECC_INIT` requires VMS + DECC + non-VAX + suitable CRTL version + not `OPENSSL_NO_DECC_INIT`.
- Feature list in `decc_feat_array[]`, notably:
  - `DECC$ARGV_PARSE_STYLE`
  - `DECC$EFS_CASE_PRESERVE`
  - `DECC$EFS_CHARSET`
- Debug env var: `OPENSSL_DEBUG_DECC_INIT`.
- Global state: `decc_init_done`.

**Dependencies**
- VMS runtime APIs (`decc$feature_*`, `LIB$INITIALIZE` sections/pragmas, `unixlib.h`).

**Integration role**
- Ensures expected argument parsing and ODS5 filename semantics before normal app startup on relevant VMS targets.

**Risks**
- Platform-specific pragma/linker behavior is brittle and compiler-version sensitive.
- Mis-set feature values can alter process-wide runtime behavior unexpectedly.

**Study notes**
- Useful example of non-portable startup wiring and why OpenSSL keeps this isolated behind compile guards.

---

### `sources/security/openssl/apps/x509.c`
**Purpose**
- Implements `openssl x509`: inspect, transform, sign, validate, and trust-annotate certificates.

**Important symbols / configuration**
- Constants:
  - `DEFAULT_DAYS 30`
  - `UNSET_DAYS -2`
  - `POSTFIX ".srl"` for serial files.
- Massive option surface: printing (`-text`, hashes, dates, OCSP URI), checks (`-checkend`, host/email/ip), conversion (`-x509toreq`, `-req`), signing (`-key`, `-CA`, `-CAkey`), extension handling (`-extfile`, `-extensions`, `-copy_extensions`, `-clrext`), trust flags, micro-CA serial management.
- Core helpers:
  - `x509_to_req()` (with SKID/AKID filtering)
  - `x509_load_serial()`
  - `parse_ext_names()` / `print_x509v3_exts()`
  - verification callback `callb()`
  - purpose printer `purpose_print()`.

**Dependencies**
- Broad OpenSSL stack: X.509/ASN.1/EVP/BN/RSA/DSA + app framework utilities.
- Uses config parsing for extension sections and provider/digest option plumbing.

**Integration role**
- Central Swiss-army CLI for certificate lifecycle tasks and ad-hoc CA operations.

**Risks**
- Option interactions are complex; many paths are mutually exclusive and easy to misuse.
- Micro-CA serial file workflow can race under concurrent use.
- Trust/reject metadata modifications (`trustout`, `addtrust`, `addreject`) can be misunderstood as cryptographic changes rather than metadata wrapping.
- `-badsig` intentionally corrupts signatures; dangerous if used outside testing.

**Study notes**
- Read `x509_main()` as a state machine: parse -> load inputs -> mutate cert/request -> sign -> ordered print/output.
- Extension-copy rules (`-copy_extensions`, `-clrext`, filtering by `-ext`) are a common source of subtle behavior; this file is the authoritative logic.

