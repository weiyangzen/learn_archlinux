# Research: sources/security/openssl/test/certs/echdir/echconfig_bad_fuzz1.pem

Source group: `group-027110-86453deaaf6b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/security/openssl/test/certs/echdir/ech-b511.pem`
- **Purpose:** Boundary ECH PEM vector with decoded ECHConfigList size `511` bytes (just below `OSSL_ECH_BUFCHUNK=512`).
- **Important symbols/config:** Contains X25519 private key PEM plus `ECHCONFIG` (version bytes include `0xfe0d` entries; multi-entry list).
- **Dependencies:** `OSSL_ECHSTORE_read_pem()` -> `OSSL_ECHSTORE_set1_key_and_read_pem()` -> `ech_read_priv_echconfiglist()` in `ssl/ech/ech_store.c`.
- **Integration role:** Not directly referenced by name in test tables; still part of `echdir` corpus loaded by `s_server -ech_dir/-ech_noretry_dir` directory tests.
- **Risks:** Easy to break chunk-boundary parsing coverage if regenerated with different length; private/public mismatch would cause load failure.
- **Study notes:** Pairs with `ech-b512.pem`/`ech-b513.pem` as a size-step trio.

## FILE: `sources/security/openssl/test/certs/echdir/ech-b512.pem`
- **Purpose:** Exact chunk-boundary vector (`512` decoded bytes).
- **Important symbols/config:** Same private key and near-identical ECHConfig structure as `ech-b511/513`; only size-driving bytes differ.
- **Dependencies:** Same ECH store PEM ingest path and RFC9849 version checks (`OSSL_ECH_RFC9849_VERSION`).
- **Integration role:** Directory-corpus input for `-ech_dir` loading behavior.
- **Risks:** If removed, parser behavior exactly-at-512 boundary is less covered.
- **Study notes:** Good comparator for off-by-one handling around `ech_bio2buf()` growth logic.

## FILE: `sources/security/openssl/test/certs/echdir/ech-b513.pem`
- **Purpose:** One-byte-over-boundary vector (`513` decoded bytes), likely forcing second read-chunk/realloc path.
- **Important symbols/config:** Same format family as `b511/b512`.
- **Dependencies:** `ech_bio2buf()` iterative BIO reads (`OSSL_ECH_MAXITER`, chunk growth), then normal ECH decode path.
- **Integration role:** Directory corpus for robustness tests.
- **Risks:** Sensitive to parser/buffer changes; malformed edits can silently shift from boundary test to generic failure.
- **Study notes:** Trio (`511/512/513`) is a strong signal this is deliberate boundary coverage.

## FILE: `sources/security/openssl/test/certs/echdir/ech-big.pem`
- **Purpose:** Large-but-accepted ECHConfigList (`1242` bytes decoded).
- **Important symbols/config:** Repeated `0xfe0d` ECHConfig entries in one list.
- **Dependencies:** `OSSL_ECH_MAX_ECHCONFIG_LEN` (`1500`) upper bound in `ech_store.c`.
- **Integration role:** Explicitly referenced in `test/ech_test.c` filename table with expected read success (`{ "echdir/ech-big.pem", 1 }`).
- **Risks:** If size creeps above max, expected success flips and breaks tests.
- **Study notes:** Serves as positive “near large input” counterpart to `ech-giant.pem`.

## FILE: `sources/security/openssl/test/certs/echdir/ech-eg.pem`
- **Purpose:** Small canonical valid ECH key+config sample (`eg.com`), interoperability anchor.
- **Important symbols/config:** X25519 private key + single compact RFC9849 ECHConfigList (`59` decoded bytes).
- **Dependencies:** Full PEM ingest, key association, public-name validation.
- **Integration role:** Heavily used: `test/ech_test.c`, `82-test_ech_client_server.t`, and external ECH interop scripts (BoringSSL/NSS recipes).
- **Risks:** High blast radius; changing this file can break many ECH tests at once.
- **Study notes:** This is effectively the baseline “known-good” on-disk ECH vector.

## FILE: `sources/security/openssl/test/certs/echdir/ech-giant.pem`
- **Purpose:** Oversized negative vector (`1986` decoded bytes) to exceed ECHConfig length cap.
- **Important symbols/config:** Same repeated-entry style as `ech-big` but beyond max.
- **Dependencies:** Fails at `encodedlen >= OSSL_ECH_MAX_ECHCONFIG_LEN` / decode length guards.
- **Integration role:** Explicitly expected to fail in `test/ech_test.c` (`{ "echdir/ech-giant.pem", 0 }`).
- **Risks:** If max constants or parsing logic change, expected failure semantics may drift.
- **Study notes:** Primary regression guard for oversized-list rejection.

## FILE: `sources/security/openssl/test/certs/echdir/ech-mid.pem`
- **Purpose:** Mid-sized valid ECHConfigList (`498` decoded bytes).
- **Important symbols/config:** Multi-entry RFC9849 list, no private key anomalies.
- **Dependencies:** Same ECH decode/flatten/final checks path.
- **Integration role:** Referenced in `test/ech_test.c` (expected success) and in `82-test_ech_client_server.t` as `badconfig_pem` for client/server negative handshake behavior.
- **Risks:** Semantically “bad” in handshake flow but syntactically parseable; easy to confuse parse-failure vs protocol-failure intent.
- **Study notes:** Useful distinction: file load succeeds, connection behavior may still fail ECH.

## FILE: `sources/security/openssl/test/certs/echdir/ech-rsa.pem`
- **Purpose:** Key-type mismatch negative vector.
- **Important symbols/config:** RSA private key paired with ECHConfig carrying X25519 HPKE public key bytes.
- **Dependencies:** Private/public association in `ech_decode_one_entry()` uses encoded-public extraction from private key (`EVP_PKEY_get_octet_string_param`), which is incompatible for RSA here.
- **Integration role:** Explicit expected read failure in `test/ech_test.c` (`{ "echdir/ech-rsa.pem", 0 }`).
- **Risks:** If ingest logic weakens key-match checks, this could wrongly load and mask real config issues.
- **Study notes:** Good sentinel for “must match private key to ECH public key.”

## FILE: `sources/security/openssl/test/certs/echdir/echconfig-10.pem`
- **Purpose:** Legacy-version ECHConfig (`0xfe0a`) vector.
- **Important symbols/config:** Contains private key + ECHCONFIG, but version is not current (`0xfe0d`).
- **Dependencies:** Version switch in `ech_decode_one_entry()` only supports `OSSL_ECH_RFC9849_VERSION`; others are skipped.
- **Integration role:** No direct filename references found; likely corpus material for version-compat regression/manual checks.
- **Risks:** With private key present, skipped config can lead to no key match and read failure via `check_priv_matches()`.
- **Study notes:** Distinct from malformed data; this is structurally valid-but-unsupported versioning.

## FILE: `sources/security/openssl/test/certs/echdir/echconfig-256.pem`
- **Purpose:** Unsupported-version plus different key form (EC P-256 private key) vector.
- **Important symbols/config:** ECH version also `0xfe0a`; KEM/public-key shape differs from X25519 samples.
- **Dependencies:** Same unsupported-version handling path as `echconfig-10.pem`.
- **Integration role:** Not directly referenced by name; likely retained as compatibility/negative corpus.
- **Risks:** Ambiguous intent (version rejection vs key-form differences) can complicate debugging if used indirectly.
- **Study notes:** Useful when studying parser behavior across both version and key-family variation.

## FILE: `sources/security/openssl/test/certs/echdir/echconfig_bad_fuzz1.pem`
- **Purpose:** Raw fuzz-style malformed payload seed (no PEM armor, single short base64-ish line).
- **Important symbols/config:** Lacks `BEGIN/END` PEM framing and private key block.
- **Dependencies:** Exercises error paths in PEM/ECHConfig ingestion (`PEM_read_bio` and decode failures).
- **Integration role:** No direct references found; likely fuzz/regression artifact in corpus.
- **Risks:** If accidentally treated as valid input in scripts expecting PEM files, failures may look non-obvious.
- **Study notes:** Keep as negative parser corpus; do not normalize to PEM format.

## FILE: `sources/security/openssl/test/certs/echdir/echmaxname.pem`
- **Purpose:** Max-name-length-field coverage vector.
- **Important symbols/config:** Valid small config with `maximum_name_length` byte set (seen as `0x20`), `public_name=example.com`.
- **Dependencies:** `max_name_length` and public-name checks in `ech_decode_one_entry()` + `ech_final_config_checks()`.
- **Integration role:** No direct named references detected; likely boundary corpus for config-field handling.
- **Risks:** Misinterpreting this as max public-name *string length* test (it is max-name-length field in config, not a 255-char name sample).
- **Study notes:** Complements API-level checks around `OSSL_ECH_MAX_MAXNAMELEN`.

## FILE: `sources/security/openssl/test/certs/echdir/echwithexts.pem`
- **Purpose:** Extension-bearing ECHConfigList vector (`543` decoded bytes), including non-empty extension payloads.
- **Important symbols/config:** Contains multiple extensions after `public_name`, including binary blob content.
- **Dependencies:** Extension parsing in `ech_decode_echconfig_exts()` and extension policy checks in `ech_final_config_checks()` (mandatory-extension bit handling, size limits).
- **Integration role:** Not directly named in test tables; likely corpus for extension decode/init/error handling.
- **Risks:** Extension-type semantics are strict; edits can flip between “parse OK then policy reject” and early decode failure.
- **Study notes:** Valuable for studying ECH extension path, which is otherwise sparse in on-disk fixtures.

