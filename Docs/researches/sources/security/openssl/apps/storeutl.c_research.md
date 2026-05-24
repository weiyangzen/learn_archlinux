# Research: sources/security/openssl/apps/storeutl.c

Source group: `group-026797-8c22bec0c0e5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/openssl/apps/speed.c`

**Purpose**
- Implements `openssl speed`: the main OpenSSL benchmarking command for symmetric ciphers, digests, MACs, RNG, RSA/DSA/ECDSA/ECDH/FFDH, provider KEMs, and provider signatures.

**Important symbols / configuration**
- Timing and run control: `SECONDS`, `PKEY_SECONDS`, `run`, `Time_F()`, `print_message()`, `print_result()`.
- CLI surface: `speed_options[]`, `OPTION_CHOICE`, algorithm selectors (`doit`, `rsa_doit`, `ecdsa_doit`, `kems_doit`, `sigs_doit`).
- Core per-worker state: `loopargs_t` (buffers, EVP contexts, per-algorithm scratch/results).
- Execution model: `run_benchmark()` (sync or async jobs), optional `do_multi()` fork fan-out merge mode.
- Dynamic provider discovery: `EVP_KEM_do_all_provided`, `EVP_SIGNATURE_do_all_provided`, `*_locate()` canonical-name mapping.
- Specialized loops: AEAD TLS-like loops, RSA/DSA/ECDSA sign/verify, ECDH/FFDH derive, KEM keygen/encaps/decaps, signature keygen/sign/verify.

**Dependencies**
- Heavy dependency on OpenSSL app framework (`apps.h`, `progs.h`) and EVP/provider APIs.
- Platform-specific timing/locking paths (`SIGALRM`, Win32 thread alarm emulation, Linux `mlock`, process `fork`).
- Uses test key material from `testrsa.h` and `testdsa.h`.

**Integration role**
- Primary performance diagnostics tool in `apps/`; validates algorithm availability via fetch, then measures throughput/ops and prints human or machine-readable output (`-mr`) used by automation.

**Risks / sharp edges**
- Very large monolithic function (`speed_main`) with many mutable globals; regression risk is high.
- Benchmark code intentionally sacrifices cryptographic hygiene realism for timing (fixed IV/tag workflows, repeated key/iv use in AEAD test loops, simplified message sizes).
- Many early `exit(1)` paths inside loop helpers bypass normal structured cleanup.
- Subtle platform behavior differences (signals, async FD handling, fork merge parsing) can skew reproducibility.
- Hard limits (`MAX_KEM_NUM`, `MAX_SIG_NUM`) can fail on future provider growth.

**Study notes**
- Read in layers: option parse → algorithm selection/discovery → per-family setup checks → `run_benchmark()` loop execution → result formatting/merge.
- Focus first on `loopargs_t`, `run_benchmark()`, and provider discovery (`collect_kem`, `collect_signatures`) to understand extensibility.

---

## `sources/security/openssl/apps/spkac.c`

**Purpose**
- Implements `openssl spkac`: generate, parse, print, and verify Netscape SPKAC structures.

**Important symbols / configuration**
- Entry point: `spkac_main`.
- Options: input/output, `-key` generation path, `-verify`, `-pubkey`, `-spkac` variable name, `-spksect` config section, `-digest` for signing.
- Defaults: `spkac="SPKAC"`, `spksect="default"`, digest default `"MD5"`.

**Dependencies**
- OpenSSL legacy SPKAC APIs (`NETSCAPE_SPKI_*`), EVP key/digest load, CONF parser.

**Integration role**
- Utility for browser-style SPKAC request workflows and compatibility with legacy enrollment formats.

**Risks / sharp edges**
- Uses legacy SPKAC format and MD5 default unless overridden.
- Behavior bifurcates sharply: `-key` means create/sign; otherwise loads from config and optionally verifies.
- Error handling is straightforward but command semantics are legacy-oriented.

**Study notes**
- Track the two execution modes separately:
  1. Generate/sign (`-key`)
  2. Load/decode/print/verify (`-in` config path)

---

## `sources/security/openssl/apps/srp.c`

**Purpose**
- Implements `openssl srp`: manage SRP verifier database entries (add/modify/delete/list users).

**Important symbols / configuration**
- Entry point: `srp_main`.
- DB helpers: `get_index`, `print_entry`, `update_index`, `lookup_conf`.
- Password/verifier helpers: `srp_verify_user`, `srp_create_user`.
- Config constants: `BASE_SECTION`, `ENV_DATABASE`, `ENV_DEFAULT_SRP`.
- Modes: `-add`, `-modify`, `-delete`, `-list` (exactly one required).

**Dependencies**
- Deprecated SRP APIs (`<openssl/srp.h>`), TXT_DB/CA_DB index file handling from apps layer, OpenSSL config/module loading.

**Integration role**
- Administrative CLI for SRP verifier files, including rotation via `save_index(...,"new")` + `rotate_index(...,"old")`.

**Risks / sharp edges**
- SRP itself is deprecated; code explicitly suppresses deprecation warnings.
- Direct mutable text-DB operations are error-prone; partial failures can leave inconsistent state if not carefully handled.
- Some user-facing messages include minor formatting/typo artifacts (`"operation ignored. t"`), suggesting low-maintenance legacy path.

**Study notes**
- Understand DB row semantics (`DB_srptype`, `DB_srpid`, `DB_srpgN`, verifier/salt/info fields) before editing behavior.
- Pay attention to status transitions (`v`/`V`/`R`/index rows) and final normalization pass before save.

---

## `sources/security/openssl/apps/storeutl.c`

**Purpose**
- Implements `openssl storeutl`: inspect/search objects via OpenSSL STORE URIs and optionally recurse into named sub-URIs.

**Important symbols / configuration**
- Entry point: `storeutl_main`.
- Worker: `process()` recursively loads `OSSL_STORE_INFO` items.
- Search controls: expected type (`certs/keys/crls/skeys`) and criteria (`subject`, `issuer+serial`, `fingerprint`, `alias`).
- Output controls: `-text`, `-noout`, `-out`, `-r` recursion.
- Digest handling for fingerprint criterion via unknown-option digest name (`OPT_MD` + `opt_set_unknown_name("digest")`).

**Dependencies**
- OSSL_STORE APIs (`OSSL_STORE_open_ex`, `*_expect`, `*_find`, `*_load`), X.509/EVP print and PEM write functions.

**Integration role**
- General-purpose store debugging and object extraction tool across URI-backed loaders/providers.

**Risks / sharp edges**
- Recursive traversal can generate many errors from mixed-content stores; code suppresses recursive load errors by clearing error queue.
- Global static `out` BIO is shared across recursion; simple but non-reentrant design.
- For symmetric-key entries (`OSSL_STORE_INFO_SKEY`), no universal print/output path yet.

**Study notes**
- For behavior tracing, follow `criterion` construction in `storeutl_main`, then `expected/search` application in `process()` before the main load loop.

---

## `sources/security/openssl/apps/testCA.pem`

**Purpose**
- Test fixture containing a PEM-encoded certificate request (`-----BEGIN CERTIFICATE REQUEST-----`), despite filename implying CA cert.

**Important symbols / configuration**
- Static PKCS#10 CSR blob; no code symbols.

**Dependencies**
- Consumed by tests/tools expecting PEM request input.

**Integration role**
- Sample request material for app/test flows.

**Risks / sharp edges**
- Naming mismatch (`testCA.pem` vs CSR content) can confuse consumers expecting an actual CA certificate.

**Study notes**
- Treat as immutable test data; verify consumer expects CSR semantics.

---

## `sources/security/openssl/apps/testdsa.h`

**Purpose**
- Provides embedded DSA test vectors and `get_dsa(int)` helper used by `speed.c` to create deterministic DSA keypairs for benchmarks.

**Important symbols / configuration**
- Public API: `EVP_PKEY *get_dsa(int);`
- Vector sets for 512/1024/2048-bit DSA (`dsa{bits}_{priv,pub,p,q,g}`).
- Macro `set_dsa_ptr` maps requested bit-size to vector buffers.
- Key construction via provider-style `EVP_PKEY_fromdata` with `OSSL_PARAM_BLD`.

**Dependencies**
- EVP/OSSL_PARAM APIs (`<openssl/evp.h>`, `<openssl/params.h>`, `<openssl/param_build.h>`, `core_names.h`).

**Integration role**
- Eliminates expensive/random keygen in benchmark loops; gives stable setup for DSA signing/verifying timing.

**Risks / sharp edges**
- Header defines large static arrays and non-`static` function; include discipline matters to avoid ODR/multiple-definition issues if reused incorrectly.
- Only supports three key sizes; unsupported sizes return `NULL`.

**Study notes**
- `get_dsa()` is effectively a deterministic key importer, not generator; useful pattern for other benchmark fixtures.

