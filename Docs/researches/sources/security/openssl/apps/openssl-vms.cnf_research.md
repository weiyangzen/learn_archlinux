# Research: sources/security/openssl/apps/openssl-vms.cnf

Source group: `group-026794-1b09fb3438f3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/openssl/apps/ocsp.c`
- **Purpose:** Implements `openssl ocsp` CLI for both OCSP client operations (build/send/verify requests) and responder mode (serve status from CA index).
- **Important symbols/config:** `ocsp_main()`, option table `ocsp_options`, `MAX_VALIDITY_PERIOD`; request builders `add_ocsp_cert()` / `add_ocsp_serial()`; responder pipeline `do_responder()` -> `make_ocsp_response()` -> `send_ocsp_response()`; verification via `OCSP_basic_verify()` and nonce checks.
- **Dependencies:** OpenSSL OCSP/X509/EVP/SSL APIs, apps framework (`apps.h`, `progs.h`), HTTP server/client helpers (`http_server.h`, `app_http_post_asn1`), CA DB index helpers.
- **Integration role:** Bridges CLI arguments to OCSP wire protocol, responder signing, HTTP transport, and certificate verification policy.
- **Risks:** Many flags can intentionally weaken verification (`-noverify`, `-no_signature_verify`, etc.); default CertID digest fallback is SHA-1 unless overridden; `lookup_serial()` uses `OPENSSL_assert` (abort risk on allocation failures); responder correctness depends on CA index file integrity/reload behavior.

### `sources/security/openssl/apps/openssl-vms.cnf`
- **Purpose:** VMS-flavored sample OpenSSL config for CA/req/TSA/CMP workflows and provider loading.
- **Important symbols/config:** `openssl_conf = openssl_init`, `[provider_sect]`, `[CA_default]`, `[req]`, `[tsa_config1]`, CMP sections (`[insta]`, `[pbm]`, `[signature]`).
- **Dependencies:** Parsed by OpenSSL CONF module; consumed by multiple apps commands (`ca`, `req`, `x509`, `ts`, `cmp`).
- **Integration role:** Provides platform-specific path syntax (`sys$disk:[...]`) and default policy/extensions setup.
- **Risks:** Includes demo defaults and sample credentials/hosts; commented FIPS include may cause confusion if users expect FIPS enforcement without enabling it.

### `sources/security/openssl/apps/openssl.c`
- **Purpose:** Main `openssl` executable entrypoint and command dispatcher.
- **Important symbols/config:** `main()`, `apps_startup()`, `apps_shutdown()`, `do_cmd()`, `help_main()`, `prog_init()`; global BIO streams and `default_config_file`.
- **Dependencies:** Apps command registry (`functions[]` in generated `progs.c`), OpenSSL init/config/provider stack, optional tracing (`OPENSSL_TRACE`), optional secure memory env (`OPENSSL_SEC_MEM`).
- **Integration role:** Central router from argv -> command implementation, including dynamic fallback for digest/cipher aliases.
- **Risks:** Behavior can be significantly changed by environment variables; secure-memory misconfiguration is fatal; command lookup comparator (`strncmp(...,8)`) is a subtle design constraint.

### `sources/security/openssl/apps/openssl.cnf`
- **Purpose:** Default sample OpenSSL config (non-VMS) for provider loading plus CA/req/TSA/CMP examples.
- **Important symbols/config:** Same logical structure as VMS variant, with POSIX-like paths (`./demoCA/...`), extension defaults, TSA and CMP demo sections.
- **Dependencies:** OpenSSL CONF parser and apps commands that consume config sections.
- **Integration role:** Baseline config template used in many docs/tests/manual workflows.
- **Risks:** Demo values are not production-safe; optional FIPS include is disabled by default; easy to misuse sample trust/policy values unchanged.

### `sources/security/openssl/apps/passwd.c`
- **Purpose:** Implements `openssl passwd` (generate password hashes in md5/apr1/sha256/sha512/aixmd5 formats).
- **Important symbols/config:** `passwd_main()`, `do_passwd()`, `md5crypt()`, `shacrypt()`, `cov_2char`; mode enum `passwd_modes`.
- **Dependencies:** EVP digest APIs, RAND for salt generation, apps option/password input helpers.
- **Integration role:** CLI wrapper around legacy Unix-style password hash encodings.
- **Risks:** Supports weak/legacy schemes (MD5/apr1); static output buffers in hash helpers are not thread-safe; password truncation (`pw_maxlen` 256) can surprise callers.

### `sources/security/openssl/apps/pca-cert.srl`
- **Purpose:** Serial-number state file used by CA tooling.
- **Important symbols/config:** Contains current serial value `07`.
- **Dependencies:** Consumed by `ca`/related issuance scripts.
- **Integration role:** Tracks next certificate serial in demo/test flows.
- **Risks:** Tiny mutable state file; corruption or accidental reset can cause serial reuse.

### `sources/security/openssl/apps/pca-key.pem`
- **Purpose:** PEM-encoded private key (likely demo/test PCA key).
- **Important symbols/config:** PKCS#8 private key block.
- **Dependencies:** Readable by OpenSSL key-loading routines.
- **Integration role:** Used by sample signing/testing material in apps directory.
- **Risks:** Private key is committed in plain text; must never be reused in real environments.

### `sources/security/openssl/apps/pca-req.pem`
- **Purpose:** PEM certificate signing request for demo PCA.
- **Important symbols/config:** CSR subject fields and public key.
- **Dependencies:** Parseable by X509 request APIs and `req`/`ca` commands.
- **Integration role:** Example input artifact for cert issuance demos/tests.
- **Risks:** Static sample identity/keys; not suitable for real issuance.

### `sources/security/openssl/apps/pkcs12.c`
- **Purpose:** Implements `openssl pkcs12` for PKCS#12 import/export, bag inspection, chain assembly, and format conversion.
- **Important symbols/config:** `pkcs12_main()`, options in `pkcs12_options`, bag walkers `dump_certs_keys_p12()` / `dump_certs_pkeys_bag()`, chain builder `get_cert_chain()`, trust callback `jdk_trust()`, PBE parser `set_pbe()`.
- **Dependencies:** PKCS12/PKCS7/X509/EVP/KDF/provider APIs, apps password and certificate loading helpers.
- **Integration role:** Primary CLI path for PFX/P12 interoperability across platforms (including legacy and JDK-specific knobs).
- **Risks:** Complex option matrix (many options ignored depending on mode); legacy mode may require loading legacy provider and weaker algorithms; password/MAC compatibility fallbacks can mask encoding issues.

### `sources/security/openssl/apps/pkcs7.c`
- **Purpose:** Implements `openssl pkcs7` for parsing, printing, and converting PKCS#7 structures.
- **Important symbols/config:** `pkcs7_main()`, flags `-print`, `-print_certs`, `-text`, `-noout`.
- **Dependencies:** PKCS7, X509, PEM/DER I/O APIs.
- **Integration role:** Inspection and format conversion tool for signed/enveloped PKCS#7 data.
- **Risks:** Limited operation scope (mostly structure/cert extraction); direct field access into PKCS7 internals means tight coupling to library struct layout.

### `sources/security/openssl/apps/pkcs8.c`
- **Purpose:** Implements `openssl pkcs8` for encrypting/decrypting/converting private keys to/from PKCS#8.
- **Important symbols/config:** `pkcs8_main()`, `-topk8`, `-v1`/`-v2`/`-v2prf`, optional scrypt params (`-scrypt_N/r/p`), `-traditional`.
- **Dependencies:** EVP/PEM/PKCS12 PBE helpers, apps password and format framework.
- **Integration role:** Key-format transition point between traditional key encodings and modern PKCS#8 with configurable KDF/PBE.
- **Risks:** Misconfigured PBE/KDF parameters can hurt security or compatibility; interactive password branches rely on console support.

### `sources/security/openssl/apps/pkey.c`
- **Purpose:** Implements `openssl pkey` for key load/check/transform/output operations.
- **Important symbols/config:** `pkey_main()`, checks (`-check`, `-pubcheck`), output controls (`-pubout`, `-traditional`, `-text_pub`), EC encoding params (`-ec_conv_form`, `-ec_param_enc`).
- **Dependencies:** EVP_PKEY, PEM/DER encoders, apps key/password helpers, EC option tables.
- **Integration role:** Generic key utility for validation and re-encoding across algorithms.
- **Risks:** Cipher/passout combinations are format-sensitive; some flags silently downgrade/ignore others with warnings.

### `sources/security/openssl/apps/pkeyparam.c`
- **Purpose:** Implements `openssl pkeyparam` for reading, checking, and outputting key parameter objects.
- **Important symbols/config:** `pkeyparam_main()`, `-check`, `-text`, `-noout`.
- **Dependencies:** PEM parameter read/write APIs, EVP param check context.
- **Integration role:** Lightweight parameter-validation tool (e.g., DH/DSA/EC parameter artifacts).
- **Risks:** Limited diagnostics for invalid params (depends on provider/key type error reporting quality).

### `sources/security/openssl/apps/pkeyutl.c`
- **Purpose:** Implements `openssl pkeyutl` for low-level public-key ops: sign/verify/encrypt/decrypt/derive and KEM encap/decap.
- **Important symbols/config:** `pkeyutl_main()`, `init_ctx()`, `do_keyop()`, `do_raw_keyop()`, key loaders (`get_pkey()`, `setup_peer()`), `-rawin`/`-digest`, `-pkeyopt`, `-kdf`/`-kdflen`, `-kemop`.
- **Dependencies:** EVP_PKEY/EVP_MD contexts, provider-based init, file I/O/stat/mmap helpers, apps password/config helpers.
- **Integration role:** Advanced crypto operation harness for scripting and interop testing with algorithm-specific controls.
- **Risks:** Easy misuse (wrong key type/op combos, raw vs prehashed confusion); one-shot constraints for some algorithms depend on file-size detectability; many failure paths are configuration-driven.

### `sources/security/openssl/apps/prime.c`
- **Purpose:** Implements `openssl prime` to test primality or generate (safe) primes.
- **Important symbols/config:** `prime_main()`, `check_num()`, `process_num()`, `-generate`, `-safe`, `-bits`, `-in` file mode.
- **Dependencies:** BIGNUM APIs (`BN_check_prime`, `BN_generate_prime_ex`) and apps option framework.
- **Integration role:** Utility command for quick prime checks/generation in scripts or manual crypto workflows.
- **Risks:** `-checks` option is accepted but ignored (compatibility quirk); fixed input line buffer size can reject very large textual numbers.

### `sources/security/openssl/apps/privkey.pem`
- **Purpose:** PEM-encoded sample private key.
- **Important symbols/config:** PKCS#8 private key data.
- **Dependencies:** OpenSSL key parsers.
- **Integration role:** Test/demo fixture in apps tree.
- **Risks:** Plain private key in repo; strictly non-production.

### `sources/security/openssl/apps/progs.pl`
- **Purpose:** Build-time generator for command registry sources (`progs.h` and `progs.c`) by scanning `*_main` symbols.
- **Important symbols/config:** Regex `$cmdre`, `%commands`, generated `FUNCTION functions[]`, deprecation map `%cmd_deprecated`, disable guards from `configdata`.
- **Dependencies:** Perl, OpenSSL build metadata (`configdata` / `%unified_info`), source list for `apps/openssl`.
- **Integration role:** Defines CLI command table that `openssl.c` dispatches through.
- **Risks:** Regex-based discovery is acknowledged as fragile in comments; command inclusion/deprecation logic is split across several maps/ifdefs.

### `sources/security/openssl/apps/rand.c`
- **Purpose:** Implements `openssl rand` to output cryptographically secure random bytes in binary/base64/hex.
- **Important symbols/config:** `rand_main()`, size parsing with suffixes `K/M/G/T` and `max`, chunked generation via `RAND_bytes_ex()`.
- **Dependencies:** RAND APIs, BIO output/format helpers, apps option/RAND seeding framework.
- **Integration role:** Simple CLI entropy consumer for scripting and key-material generation workflows.
- **Risks:** Very large requests are bounded but still potentially expensive; suffix parsing mutates argv token in place; output format choice affects downstream safety.

### `sources/security/openssl/apps/rehash.c`
- **Purpose:** Implements `openssl rehash` to create/remove hashed cert/CRL symlinks for trust-store directories.
- **Important symbols/config:** `rehash_main()`, `do_dir()`, `do_file()`, `handle_symlink()`, bucket/collision structs (`BUCKET`, `HENTRY`), hash mode enum (`HASH_NEW/OLD/BOTH`), `MAX_COLLISIONS`.
- **Dependencies:** Filesystem APIs (`lstat`, `symlink`, `readlink`), directory iteration (`internal/o_dir.h`), X509 digest/name-hash APIs.
- **Integration role:** Maintains hashed lookup structure expected by OpenSSL certificate-store path loading.
- **Risks:** Platform-dependent behavior (symlink availability, VxWorks stubs); collision cap can overflow in pathological dirs; requires writable cert directories and can unlink existing links unless `-n` is used.

