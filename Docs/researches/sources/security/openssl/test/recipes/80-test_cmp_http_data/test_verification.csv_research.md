# Research: sources/security/openssl/test/recipes/80-test_cmp_http_data/test_verification.csv

Source group: `group-027186-c8d7633ee288`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/openssl/test/recipes/80-test_cmp_http_data/test_commands.csv`
- **Purpose:** Data-driven validation of CMP command/request options, mainly parser/semantic checks for `-cmd` flows (`ir`, `cr`, `rr`, `genm`) plus request/response file choreography.
- **Important symbols/configuration:** `expected` (pass/fail oracle), `BLANK` (omitted arg), `_RESULT_DIR` artifacts, `_PBM_SECRET`; command-specific options like `-revreason`, `-infotype`, `-geninfo`, `-reqout/-rspout/-reqin/-rspin`, `-reqout_only`, `-popo`, `-centralkeygen`.
- **Dependencies:** Reuses generated files across rows (`test.cert.pem`, `test.cacerts*.pem`, `*.der`, `*.crlout*`, `newkeyout*.pem`), so row order is meaningful.
- **Integration role:** Feeds a recipe harness that expands placeholders and executes `openssl cmp` invocations; this file is the core option-contract matrix for command behavior.
- **Risks:** Stateful coupling across rows can cause cascading failures; quoting/CSV spacing is fragile; overflow and malformed integer tests are sensitive to platform parsing behavior.
- **Study notes:** Track by feature blocks: command presence, revocation reason map (notably `7` invalid), `genm` infotype-specific required options, `geninfo` grammar, and central-keygen/PoP interaction (`-popo -1` semantics).

### `sources/security/openssl/test/recipes/80-test_cmp_http_data/test_connection.csv`
- **Purpose:** Validates CMP HTTP transport option parsing and boundary handling.
- **Important symbols/configuration:** `-server`, `-proxy`, `-no_proxy`, `-tls_used`, `-path`, `-msg_timeout`, `-total_timeout`, `-keep_alive`; placeholders `_SERVER_HOST/_PORT/_PATH/_TLS`.
- **Dependencies:** Requires reachable test server endpoints for positive cases; some rows are environment-sensitive (`disabled...`, `TBD`).
- **Integration role:** Guards networking-layer CLI correctness before credential/enrollment logic is exercised.
- **Risks:** Host/DNS/IP environment differences can flip expected outcomes; strict host:port and path syntax checks may fail differently across platforms.
- **Study notes:** No implicit default port accepted; path matching is case-sensitive; `keep_alive` range appears constrained to `0..2`.

### `sources/security/openssl/test/recipes/80-test_cmp_http_data/test_credentials.csv`
- **Purpose:** Tests authentication material handling for PBM (`-secret/-ref`) and signature-based auth (`-cert/-key/-keypass`) plus related knobs.
- **Important symbols/configuration:** `-extracerts`, `-digest`, `-unprotected_requests`; mixed cases where one credential type should override/ignore another.
- **Dependencies:** Certificate/key fixtures (`signer.crt`, `signer.p12`, `issuing.crt`, `random.bin`, `empty.txt`) and PBM server placeholder values (`_PBM_REF/_PBM_SECRET/_PBM_PORT`).
- **Integration role:** Defines acceptance/rejection rules for client auth inputs and digest selection.
- **Risks:** Ambiguity-prone behavior (e.g., “wrong cert/key ignored” when valid PBM present) can hide regressions if precedence changes.
- **Study notes:** Useful as a matrix: PBM correctness, cert/key completeness, file validity, chain extras, digest validity, and enforced protection (`unprotected request` expected fail).

### `sources/security/openssl/test/recipes/80-test_cmp_http_data/test_enrollment.csv`
- **Purpose:** Broad enrollment/renewal scenario matrix for CMP request construction and validation (`ir`, `cr`, `kur`, `p10cr`).
- **Important symbols/configuration:** Key generation and protection (`-newkey`, `-newkeypass`, `-popo`), subject/issuer/time (`-subject`, `-issuer`, `-days`), extensions (`-reqexts`, `-sans`, `-san_nodefault`), confirmation flags, outputs (`-certout`, `-chainout`, `-out_trusted`), and revocation/csr compatibility.
- **Dependencies:** Heavy reuse of produced artifacts in `_RESULT_DIR`; requires specific server ports (`_KUR_PORT`) and CA/cert fixtures.
- **Integration role:** Main behavioral contract for enrollment path correctness, covering both positive issuance and extensive invalid-input rejection.
- **Risks:** Highly stateful and order-dependent; some rows intentionally rely on previous outputs and overwrite behavior; includes unresolved marker (`TODO`).
- **Study notes:** Best studied per command family: IR/CR baseline, KUR preconditions (`oldcert`/auth), CSR conversion rules, PoP constraints, and trust-output handling.

### `sources/security/openssl/test/recipes/80-test_cmp_http_data/test_verification.csv`
- **Purpose:** Verifies server identity/trust validation and sender/recipient DN checks.
- **Important symbols/configuration:** `-recipient`, `-expect_sender`, `-srvcert`, `-trusted`, `-untrusted`, `-ignore_keyusage`, `-unprotected_errors`, `-extracertsout`, `-srvcertout`.
- **Dependencies:** Uses generated cert outputs for reuse tests (`test.srvcertout.pem`, `test.extracerts*.pem`) and configured server DN/cert placeholders.
- **Integration role:** Encodes trust model behavior: explicit server cert vs trust anchor verification, DN syntax strictness, and optional output persistence/reuse.
- **Risks:** Reuse tests are sequence-sensitive; DN parsing edge cases are brittle; behavior with unknown DN attributes vs malformed syntax must stay consistent.
- **Study notes:** Distinguish accepted unknown attributes from rejected malformed DNs; `-srvcert` can stand in for `-trusted`, but neither present is expected failure.

