# Research: sources/security/gnupg/tests/openpgp/import-revocation-certificate.scm

Source group: `group-026498-9b4dc0e77838`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnupg/tests/openpgp/export.scm`
- **Purpose:** Validates `gpg --export` and `--export-secret-keys` packet structure for several key IDs.
- **Important symbols/config:** `check-exported-key`, `check-exported-public-key`, `check-exported-private-key`, temp passphrase/log files, `PINENTRY_USER_DATA`.
- **Dependencies:** `defs.scm`, gpgscm trace/pipe helpers, fake pinentry behavior.
- **Integration role:** Regression coverage for export correctness and passphrase-consumption behavior in legacy test environment.
- **Risks:** String-prefix/suffix matching is format-sensitive to `--list-packets`; comments note passphrase prompt behavior may change over time.

### `sources/security/gnupg/tests/openpgp/fake-pinentry.c`
- **Purpose:** Test double for pinentry, serving scripted passphrases and logging Assuan traffic.
- **Important symbols/config:** `get_passphrase`, `parse_pinentry_user_data`, `OPTION pinentry-user-data=`, `--logfile`, `--passphrasefile`.
- **Dependencies:** Standard C libc/filesystem calls; driven via `PINENTRY_USER_DATA`.
- **Integration role:** Enables deterministic non-interactive passphrase flows in OpenPGP test suite.
- **Risks:** In-place option-string mutation; small fixed buffers (`linebuf[80]`, `buffer[1024]`); file rewrite/remove/rename behavior is platform-sensitive.

### `sources/security/gnupg/tests/openpgp/forged-keyring.gpg`
- **Purpose:** Binary forged keyring fixture for signature-verification negative testing.
- **Important symbols/config:** Not source code; crafted packet content is the key artifact.
- **Dependencies:** Consumed by `gpgv-forged-keyring.scm`.
- **Integration role:** Exercises trust/signature-cache hardening against malicious key material substitution.
- **Risks:** Opaque binary blob; difficult to audit without packet dump tooling.

### `sources/security/gnupg/tests/openpgp/genkey1024.scm`
- **Purpose:** Tests batch key generation for 1024-bit DSA/ELG and optional RSA.
- **Important symbols/config:** `genkey` helper piping batch config into `gpg --generate-key`; `%no-protection`, `%transient-key`.
- **Dependencies:** `defs.scm`, algorithm availability check `have-pubkey-algo?`.
- **Integration role:** Baseline coverage for legacy/low-size key generation paths.
- **Risks:** Uses weak sizes intentionally; may fail on builds/configs disabling such algorithms.

### `sources/security/gnupg/tests/openpgp/gpgconf.scm`
- **Purpose:** Verifies read/update/clear cycles of selected gpg options via gpgconf integration layer.
- **Important symbols/config:** Iterative updates for `compliance`, `verbose`, `quiet`; `opt::update/value/clear`.
- **Dependencies:** `gpg-config` abstraction from test libs, progress helpers.
- **Integration role:** Confirms config plumbing and type handling through repeated writes.
- **Risks:** Strongly tied to option semantics/types; failures likely when option metadata changes.

### `sources/security/gnupg/tests/openpgp/gpgtar.scm`
- **Purpose:** End-to-end tests for `gpgtar` create/list/extract with plain, signed, asymmetric, and symmetric modes.
- **Important symbols/config:** `do-test`, dynamic `gpgargs`, passphrase-file setup, `--skip-crypto`, `--encrypt`, `--sign`, `--symmetric`.
- **Dependencies:** `gpgtar`, `gpg`, fixture file lists (`plain-files`, `data-files`), cipher list.
- **Integration role:** Broad regression coverage for archive workflows and CLI mode combinations.
- **Risks:** Relies on tool availability and crypto option support; file-content checks are presence-based, not deep integrity comparisons.

### `sources/security/gnupg/tests/openpgp/gpgv-forged-keyring.scm`
- **Purpose:** Ensures a signed message is **not** validated when using a forged keyring.
- **Important symbols/config:** Embedded `msg_signed_asc`, explicit `--keyring forged-keyring.gpg`.
- **Dependencies:** `defs.scm`, `gpgv`, forged keyring fixture.
- **Integration role:** Security regression test around key substitution/signature-cache confusion.
- **Risks:** Single fixture path; may not generalize to other forgery shapes.

### `sources/security/gnupg/tests/openpgp/gpgv.scm`
- **Purpose:** Core verification tests for valid/invalid signatures, bogus inputs, and Ed25519 cases.
- **Important symbols/config:** Keyboxd variant handling (`--use-keyboxd`), dynamic keyring selection, signed message sets from `signed-messages.scm`.
- **Dependencies:** `defs.scm`, `signed-messages.scm`, `gpg`, `gpgv`.
- **Integration role:** Main verification regression coverage across formats and algorithms.
- **Risks:** Depends on environment mode (kbx/pubring/keyboxd) and fixture-key import sequencing.

### `sources/security/gnupg/tests/openpgp/import-revocation-certificate.scm`
- **Purpose:** Verifies revocation certificate import marks secret key material as revoked.
- **Important symbols/config:** Redefines `gpg` without `--always-trust`; checks `sec/uid/ssb` records have revoked flag `r`.
- **Dependencies:** `defs.scm`, sample revocation message.
- **Integration role:** Regression for revocation state propagation in key listings.
- **Risks:** Assumes colon output field layout and trustdb behavior.

### `sources/security/gnupg/tests/openpgp/import.scm`
- **Purpose:** Regression tests for specific historical import bugs (segv, revoker merge, colliding long key IDs).
- **Important symbols/config:** Bug-specific fixtures (`bug894`, `bug1223`, colliding sample keys), colon-output scans.
- **Dependencies:** `defs.scm`, multiple key fixtures.
- **Integration role:** Protects import pipeline from known crash/merge/collision regressions.
- **Risks:** String-based matching (no regex library) can be brittle to format changes.

### `sources/security/gnupg/tests/openpgp/issue2015.scm`
- **Purpose:** Tests gpg-agent passphrase cache preset/retrieval flow.
- **Important symbols/config:** `gpg-preset-passphrase --preset`, `gpg-connect-agent GET_PASSPHRASE --no-ask`, expected hex payload.
- **Dependencies:** Agent tools and running agent socket flow.
- **Integration role:** Confirms cache interoperability across helper tools.
- **Risks:** Environment-sensitive; agent configuration/policy can cause false negatives.

### `sources/security/gnupg/tests/openpgp/issue2346.scm`
- **Purpose:** Validates import status counters (`IMPORT_RES`) for a known issue case.
- **Important symbols/config:** `--status-fd=1 --import`, exact substring check of import statistics tuple.
- **Dependencies:** `issue2346.gpg` sample key.
- **Integration role:** Guards status accounting correctness.
- **Risks:** Exact tuple comparison is fragile if status field semantics evolve.

### `sources/security/gnupg/tests/openpgp/issue2417.scm`
- **Purpose:** Tests robustness when empty `trustdb.gpg`, `pubring.gpg`, `pubring.kbx` exist.
- **Important symbols/config:** `touch` helper creating empty DB files, then key import.
- **Dependencies:** `rsa-rsa-sample-1.asc` fixture.
- **Integration role:** Startup/import hardening for damaged/empty local key databases.
- **Risks:** Platform/filemode nuances may affect empty-file behavior.

### `sources/security/gnupg/tests/openpgp/issue2419.scm`
- **Purpose:** Reproduces iobuf peek corner case and expects invalid-packet error.
- **Important symbols/config:** Dearmor step, `--list-packets`, assert `*error*` contains `"invalid packet"`.
- **Dependencies:** `samplemsgs/issue2419.asc`.
- **Integration role:** Negative parsing robustness regression.
- **Risks:** Error-message text matching can break on wording changes.

### `sources/security/gnupg/tests/openpgp/issue2929.scm`
- **Purpose:** Checks TOFU trust model behavior with ultimately trusted generated keys.
- **Important symbols/config:** Capability gate via `--trust-model=tofu --list-config`; redefines `gpg` with TOFU.
- **Dependencies:** TOFU-enabled build/runtime.
- **Integration role:** Regression for signing/verifying under TOFU model.
- **Risks:** Skipped if TOFU unsupported; limited assertions (success path only).

### `sources/security/gnupg/tests/openpgp/issue2941.scm`
- **Purpose:** Ensures invalid file-descriptor options fail for multiple `--*-fd` arguments.
- **Important symbols/config:** `check-failure` wrapper, test matrix for `status-fd`, `logger-fd`, etc.
- **Dependencies:** `defs.scm`, `gpg` CLI option validation.
- **Integration role:** Input validation hardening for fd-based options.
- **Risks:** Depends on exact error semantics; may vary across platforms/runtime wrappers.

### `sources/security/gnupg/tests/openpgp/issue5120.scm`
- **Purpose:** Regression for Ed25519 import/signing with edge SOS representations (leading zeros / leading bit).
- **Important symbols/config:** Embedded private key blocks, deterministic fake-time signing for one case.
- **Dependencies:** `gpg` import/sign operations.
- **Integration role:** ECC parser/signer correctness for subtle key-encoding forms.
- **Risks:** Embedded key material is opaque; failures can be hard to triage without packet-level analysis.

### `sources/security/gnupg/tests/openpgp/issue8049.scm`
- **Purpose:** Tests rejection of oversized signature packets (>30k) by creating huge notation data.
- **Important symbols/config:** `genlongstr` (29,894 `G`s), `--set-notation`, sign then verify expecting failure.
- **Dependencies:** Local signer key `"Alpha"`, fixture `plain-3`.
- **Integration role:** Bounds-check regression for signature parsing/verification.
- **Risks:** Inefficient string construction (recursive `string-append`) and environment dependence on available signer key.

### `sources/security/gnupg/tests/openpgp/key-selection.scm`
- **Purpose:** Exhaustive key-selection ranking test for `--locate-key` across powerset combinations.
- **Important symbols/config:** Fixed fake time (`2004-01-01`), ordered `keys` list, `powerset` iteration, expected best key = last imported in ranking order.
- **Dependencies:** Fixture keys in `key-selection/*.asc`, colon parser helper.
- **Integration role:** Protects key lookup heuristics (capability, expiry, recency) from regressions.
- **Risks:** Combinatorial test size and strict dependency on key metadata/time assumptions.

### `sources/security/gnupg/tests/openpgp/mds.scm`
- **Purpose:** Verifies digest outputs for known inputs against canonical vectors.
- **Important symbols/config:** `empty-string-hashes`, `abc-hashes`, `test-hashes` over `gpg --print-mds`.
- **Dependencies:** Hash algorithm availability/output format.
- **Integration role:** Ensures digest computation compatibility for legacy hash listing behavior.
- **Risks:** Vector set is fixed; algorithm deprecation/removal may alter output set.

### `sources/security/gnupg/tests/openpgp/mkdemodirs`
- **Purpose:** Shell utility to build per-user demo GnuPG homedirs from demo keyrings.
- **Important symbols/config:** `GPG` with `--no-options`, name list Alpha..Zulu, `--clean` mode, temporary trustdb.
- **Dependencies:** Built `gpg`, `secdemo.asc`/`pubdemo.asc`, filesystem operations.
- **Integration role:** Generates reusable test/demo key homes and exported secret/public key files.
- **Risks:** Destructive directory removal under listed names; assumes legacy keyring flags compatibility.

### `sources/security/gnupg/tests/openpgp/multisig.scm`
- **Purpose:** Tests verification behavior for ambiguous/invalid packet ordering in multi-signature-like data.
- **Important symbols/config:** Many embedded armored samples tagged valid/invalid; dearmor + verify workflow.
- **Dependencies:** Demo keys (Lima/Mike) and `gpg` verify path.
- **Integration role:** Negative parser/validator coverage for packet-sequence ambiguity.
- **Risks:** Comment notes feature is no longer supported; test intent partly historical and potentially stale.

### `sources/security/gnupg/tests/openpgp/pgp263-test.pub.asc`
- **Purpose:** Legacy PGP 2.6.3 public key fixture.
- **Important symbols/config:** Header metadata + armored public key block.
- **Dependencies:** Used by compatibility/import tests.
- **Integration role:** Coverage for old-format key parsing/interoperability.
- **Risks:** Very old key format; behavior may differ if legacy support is reduced.

### `sources/security/gnupg/tests/openpgp/pgp263-test.sec.asc`
- **Purpose:** Legacy PGP 2.6.3 secret key fixture.
- **Important symbols/config:** Header metadata + armored secret key block.
- **Dependencies:** Compatibility tests requiring secret-key import/use.
- **Integration role:** Exercises historical secret-key parsing paths.
- **Risks:** Sensitive fixture handling; old format may trigger stricter modern policy checks.

### `sources/security/gnupg/tests/openpgp/plain-1-pgp.asc`
- **Purpose:** Ciphertext fixture encrypted for PGP test key `0xCB879DE9` (3DES).
- **Important symbols/config:** Armored `PGP MESSAGE`, explicit plaintext description header.
- **Dependencies:** Corresponding private key availability in tests.
- **Integration role:** Decryption/interoperability baseline with PGP-style material.
- **Risks:** Algorithm/key availability required; large fixture can slow I/O-heavy tests.

### `sources/security/gnupg/tests/openpgp/plain-1.asc`
- **Purpose:** Armored encrypted message fixture (GnuPG v1.3.5-cvs era).
- **Integration role:** General decrypt/regression input.
- **Dependencies:** Matching keys in test keyrings.
- **Risks:** Opaque ciphertext; failures need external packet inspection.

### `sources/security/gnupg/tests/openpgp/plain-1o.asc`
- **Purpose:** Old-style armored-file fixture (`PGP ARMORED FILE`) containing base64 text payload.
- **Integration role:** Compatibility tests for older armor formats/dearmor paths.
- **Dependencies:** Legacy armor parser behavior.
- **Risks:** Nonstandard old headers/comments may be parser-sensitive.

### `sources/security/gnupg/tests/openpgp/plain-2.asc`
- **Purpose:** Another encrypted message fixture for decryption/regression scenarios.
- **Integration role:** Expands ciphertext corpus coverage.
- **Dependencies:** Test key material matching recipient.
- **Risks:** Same opaque-fixture debugging challenges as other large ciphertext samples.

### `sources/security/gnupg/tests/openpgp/plain-2o.asc`
- **Purpose:** Old armored-file fixture with base64 payload and legacy headers/comments.
- **Integration role:** Legacy armor/dearmor compatibility input.
- **Dependencies:** Parser support for historical formatting.
- **Risks:** Format quirks can cause false regressions if parser strictness changes.

### `sources/security/gnupg/tests/openpgp/plain-3.asc`
- **Purpose:** Short encrypted message fixture.
- **Integration role:** Lightweight decrypt test input.
- **Dependencies:** Proper keys in test environment.
- **Risks:** Minimal metadata, so root-cause attribution requires packet dump tools.

### `sources/security/gnupg/tests/openpgp/plain-3o.asc`
- **Purpose:** Special old armored-file fixture intentionally lacking trailing LF in decoded content.
- **Important symbols/config:** Comment explicitly states stored to preserve no-trailing-LF condition.
- **Integration role:** Edge-case text handling/parsing test.
- **Risks:** Editors/tools may normalize line endings and accidentally invalidate fixture intent.

### `sources/security/gnupg/tests/openpgp/plain-large.asc`
- **Purpose:** Very large encrypted message fixture for stress/performance/streaming paths.
- **Integration role:** Exercises large-input decryption and I/O handling.
- **Dependencies:** Matching decryption key and sufficient runtime resources.
- **Risks:** Heavy test runtime/memory pressure; difficult manual inspection due to size.

### `sources/security/gnupg/tests/openpgp/pubdemo.asc`
- **Purpose:** Primary demo public-key corpus (26 named demo identities + armored keyblock).
- **Important symbols/config:** Human-readable key list plus full public key material.
- **Dependencies:** Referenced by multiple tests and helper scripts (`mkdemodirs`, forged-keyring narrative, many recipient/user IDs).
- **Integration role:** Foundational trust/key fixture set for OpenPGP test scenarios.
- **Risks:** Large static artifact; any accidental edits can cascade across many tests.

### `sources/security/gnupg/tests/openpgp/pubring.asc`
- **Purpose:** Large public ring fixture containing multiple test keys and signatures.
- **Important symbols/config:** Mixed key generations/formats; includes test identities and embedded public blocks.
- **Dependencies:** Import/list/verify tests requiring richer ring state.
- **Integration role:** Broad compatibility regression input for pubring parsing and key operations.
- **Risks:** Extremely dense fixture; hard to maintain and audit; output-dependent tests may be brittle.

### `sources/security/gnupg/tests/openpgp/pubring.pkr.asc`
- **Purpose:** PGP5-era test pubring fixture (`.pkr`) with DSS/DH keys.
- **Important symbols/config:** Includes textual key table and armored file block.
- **Dependencies:** Legacy keyring format handling.
- **Integration role:** Interoperability coverage with historical PGP 5 structures.
- **Risks:** Legacy-format support can regress when modern defaults tighten.

### `sources/security/gnupg/tests/openpgp/quick-key-manipulation.scm`
- **Purpose:** Comprehensive tests for quick key operations: generate, add/revoke/set-primary UID, set expiry, add subkeys.
- **Important symbols/config:** Helpers `exact`, `count-uids-of-secret-key`, date/time_t boundary logic (`2038` vs `2105`), subkey argument matrix with validations.
- **Dependencies:** `defs.scm`, `time.scm`, colon-output field accessors, pinentry test mode.
- **Integration role:** Major regression suite for modern “quick-*” key management CLI.
- **Risks:** Time-based assertions (tolerance windows), environment-dependent algorithm defaults, and heavy reliance on colon-output field semantics.

### `sources/security/gnupg/tests/openpgp/run-tests.scm`
- **Purpose:** OpenPGP test-suite entrypoint and variant dispatcher.
- **Important symbols/config:** Requires `abs_top_srcdir`, sets `objdir`, environment cache setup, optional `use-keyboxd` variant handling.
- **Dependencies:** gpgscm test harness (`test::scm`, `load-tests`, `run-tests`), `setup.scm`.
- **Integration role:** Central orchestration for full-suite and selected-test execution.
- **Risks:** Variant selection comes from args/env; misconfiguration can silently change coverage.

### `sources/security/gnupg/tests/openpgp/seat.scm`
- **Purpose:** Tests combined sign+encrypt+armored output (`-seat`) and successful decrypt round-trip.
- **Important symbols/config:** Runs over `plain-files`; uses recipient `two@example.com` and passphrase on fd 0.
- **Dependencies:** `defs.scm`, existing keys and passphrase fixture `usrpass1`.
- **Integration role:** Functional regression for combined operation mode and output identity preservation.
- **Risks:** Depends on key/passphrase setup and interactive-path emulation correctness.

