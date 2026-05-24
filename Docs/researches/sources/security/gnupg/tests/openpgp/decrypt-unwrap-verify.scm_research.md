# Research: sources/security/gnupg/tests/openpgp/decrypt-unwrap-verify.scm

Source group: `group-026497-b3dc53f16871`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/gnupg/tests/openpgp/4gb-packet.asc`
- **Purpose:** Binary OpenPGP test artifact used to reproduce/guard a packet-size boundary condition near `2^32-1`.
- **Important symbols/config:** No code symbols; data file only.
- **Dependencies:** Consumed by `4gb-packet.scm` via `gpg --list-packets`.
- **Integration role:** Regression input in OpenPGP parser tests.
- **Risks:** Very large/opaque payload; brittle if regenerated differently.
- **Study notes:** Treat as fixture, not human-readable source.

## `sources/security/gnupg/tests/openpgp/4gb-packet.scm`
- **Purpose:** Regression test for historical invalid handling of packet size `2^32-1` (noted up to GnuPG 2.1.7).
- **Important symbols/config:** `have-compression-algo? "BZIP2"`, `skip`, `call-check`, `GPG --list-packets`.
- **Dependencies:** `defs.scm`; fixture `4gb-packet.asc`; BZIP2-enabled build.
- **Integration role:** Ensures parser does not reject boundary-size packets.
- **Risks:** Conditional skip can hide regressions on builds without BZIP2.
- **Study notes:** Failure likely indicates packet-length parsing regression.

## `sources/security/gnupg/tests/openpgp/ChangeLog-2011`
- **Purpose:** Historical test-suite evolution log (pre-2011 manual entries; post-2011 points to git logs).
- **Important symbols/config:** Mentions many legacy tests/bug IDs and harness changes.
- **Dependencies:** Informational only.
- **Integration role:** Provenance and context for why older fixtures/tests exist.
- **Risks:** Not authoritative for modern changes after Dec 1, 2011.
- **Study notes:** Useful for mapping legacy bug fixtures to originating issues.

## `sources/security/gnupg/tests/openpgp/Makefile.am`
- **Purpose:** Declares OpenPGP test build/run metadata and test inventory.
- **Important symbols/config:** `required_pgms`, `TESTS_ENVIRONMENT`, `XTESTS`, `TEST_FILES`, `EXTRA_DIST`, `CLEANFILES`, `check: xcheck`.
- **Dependencies:** Automake, built binaries (`gpg`, `gpg-agent`, `gpgscm`, etc.), run-tests driver.
- **Integration role:** Source of truth for which `.scm` tests/fixtures are distributed and executed.
- **Risks:** Large fixture lists are easy to desync from scripts; custom `check` hack depends on automake behavior assumptions.
- **Study notes:** `all-tests.scm` parses `XTESTS` from this file.

## `sources/security/gnupg/tests/openpgp/README`
- **Purpose:** Operator/developer guide for running, debugging, and writing OpenPGP tests.
- **Important symbols/config:** `TESTFLAGS=--parallel`, `verbose`, `with_valgrind`, env vars (`srcdir`, `GPGSCM_PATH`, `GNUPG_BUILD_ROOT`).
- **Dependencies:** `gpgscm`, `run-tests.scm`, helper APIs from `defs.scm`.
- **Integration role:** Documentation for harness behavior and expected invocation patterns.
- **Risks:** Docs may drift from implementation.
- **Study notes:** Good reference for `pipe`/`tr` monads and troubleshooting approach.

## `sources/security/gnupg/tests/openpgp/add-recipient.scm`
- **Purpose:** Tests packet/key management flows for `--add-recipient` and `--change-recipient`.
- **Important symbols/config:** `privkey1/2`, `tr:gpg`, `tr:unlink`, key dearmor reimport, `failed?` assertion path.
- **Dependencies:** `defs.scm`, legacy key material in `private-keys-v1.d`.
- **Integration role:** Validates recipient mutation semantics and decryptability transitions.
- **Risks:** Mutates key files mid-test; typo/comment quality suggests maintenance risk.
- **Study notes:** Explicitly verifies negative and positive decrypt paths after recipient changes.

## `sources/security/gnupg/tests/openpgp/all-tests.scm`
- **Purpose:** Programmatically builds full test list from `Makefile.am`; supports multi-variant runs.
- **Important symbols/config:** `parse-makefile-expand`, `setup*`, `keyboxd-enabled?`, `*run-all-tests*`.
- **Dependencies:** `makefile.scm`, `setup.scm`, `kbx/Makefile`, run-tests framework.
- **Integration role:** Central orchestration for standard/keyboxd/keyring passes.
- **Risks:** Parsing makefiles at runtime can break on format drift.
- **Study notes:** Important for understanding why tests run multiple times under different storage backends.

## `sources/security/gnupg/tests/openpgp/armdetach.scm`
- **Purpose:** Verifies armored detached signing and verification per file.
- **Important symbols/config:** `-sab`, `--verify`, `call-popen` with `usrpass1`, `pipe:open/spawn`.
- **Dependencies:** `defs.scm`, `plain-files` + `data-files`.
- **Integration role:** Covers detached + armored signature path.
- **Risks:** Depends on passphrase preset and stream handling.
- **Study notes:** Uses binary-safe reads (`O_BINARY`) for source feed.

## `sources/security/gnupg/tests/openpgp/armdetachm.scm`
- **Purpose:** Verifies armored detached signatures over multiple concatenated files.
- **Important symbols/config:** `-sab ... ,@files`, deferred pipe splicing across all files.
- **Dependencies:** `defs.scm`, list of test files.
- **Integration role:** Multi-file detached/armored verification coverage.
- **Risks:** Ordering-sensitive; concatenation semantics must match signer/verify expectations.
- **Study notes:** Demonstrates `pipe:defer` fan-in pattern.

## `sources/security/gnupg/tests/openpgp/armencrypt.scm`
- **Purpose:** Roundtrip armored public-key encryption/decryption.
- **Important symbols/config:** `-ea --recipient`, then `--decrypt`, `tr:assert-identity`.
- **Dependencies:** `defs.scm`, key `usrname2`, passphrase handling.
- **Integration role:** Basic armored encryption regression.
- **Risks:** Fails if recipient key setup/preset differs.
- **Study notes:** Simple baseline for armor + encrypt interoperability.

## `sources/security/gnupg/tests/openpgp/armencryptp.scm`
- **Purpose:** Same as `armencrypt.scm` but using pipe transforms.
- **Important symbols/config:** `tr:pipe-do`, `pipe:gpg`.
- **Dependencies:** `defs.scm`, pipe monad.
- **Integration role:** Ensures streaming pipeline path matches file-based behavior.
- **Risks:** Pipe/source-sink edge cases in single-threaded gpgscm.
- **Study notes:** Useful when diagnosing stream-mode regressions.

## `sources/security/gnupg/tests/openpgp/armor.scm`
- **Purpose:** Regression tests for armor parser edge cases (exact block lengths, missing pad behavior).
- **Important symbols/config:** Huge inline fixtures (`armored_key_8192`, `nopad_armored_msg`, `alpha_seckey`), `--debug-set-iobuf-size=8`.
- **Dependencies:** `defs.scm`, import/decrypt paths.
- **Integration role:** Guards historical iobuf/radix64 bugs (#1179 and earlier armor read issues).
- **Risks:** Very large embedded literals are hard to maintain and review.
- **Study notes:** High-value file for understanding armor boundary failures.

## `sources/security/gnupg/tests/openpgp/armsignencrypt.scm`
- **Purpose:** Roundtrip armored sign+encrypt+decrypt.
- **Important symbols/config:** `-sea --recipient`.
- **Dependencies:** `defs.scm`, secret/public key presence.
- **Integration role:** Combined operation path coverage.
- **Risks:** Coupled to both signing and encryption setup.
- **Study notes:** Good “stacked operation” smoke test.

## `sources/security/gnupg/tests/openpgp/armsigs.scm`
- **Purpose:** Armored signing/decrypt verification roundtrip.
- **Important symbols/config:** `-sa`, then `--decrypt`.
- **Dependencies:** `defs.scm`.
- **Integration role:** Armored signature packet creation and verification path.
- **Risks:** Passphrase/agent state dependency.
- **Study notes:** Companion to binary-signature tests.

## `sources/security/gnupg/tests/openpgp/bug1223-bogus.asc`
- **Purpose:** Fixture for designated-revoker signature merge bug (#1223), intentionally malformed/bogus variant.
- **Important symbols/config:** ASCII-armored public key with problematic revoker sig metadata.
- **Dependencies:** Consumed by `import` bug tests.
- **Integration role:** Negative control against proper merge behavior.
- **Risks:** Fixture semantics are subtle; accidental edits undermine test intent.
- **Study notes:** Compare directly with `bug1223-good.asc`.

## `sources/security/gnupg/tests/openpgp/bug1223-good.asc`
- **Purpose:** Valid counterpart fixture for bug #1223 designated-revoker handling.
- **Important symbols/config:** Similar key body but corrected revoker-related fields.
- **Dependencies:** Import/merge tests.
- **Integration role:** Positive control for expected merge outcome.
- **Risks:** Small armored differences may be hard to audit manually.
- **Study notes:** Pairwise diff with bogus file is key to understanding expected behavior.

## `sources/security/gnupg/tests/openpgp/bug537-test.data.asc`
- **Purpose:** Fixture for historical zlib decryptor issue (referenced in header comments).
- **Important symbols/config:** Encrypted payload with documented expected SHA-1 after decrypt.
- **Dependencies:** Used by `signencrypt`/bug-specific tests.
- **Integration role:** Regression guard for decompression/decrypt edge path.
- **Risks:** Opaque payload; difficult to regenerate.
- **Study notes:** Header comment includes authoritative expected hash for validation.

## `sources/security/gnupg/tests/openpgp/bug894-test.asc`
- **Purpose:** Fixture for bug 894 (segfault when importing key with duplicated user ID).
- **Important symbols/config:** Large public-key block(s) containing problematic duplication pattern.
- **Dependencies:** Import tests.
- **Integration role:** Crash/regression prevention on hostile key material.
- **Risks:** Very large noisy fixture can hide corruption.
- **Study notes:** Keep immutable; treat as crash corpus sample.

## `sources/security/gnupg/tests/openpgp/clearsig.scm`
- **Purpose:** Tests clear-sign/verify behavior across normal and edge plaintext cases.
- **Important symbols/config:** `check-signing`, `check-identity` vs `check-execution`, vector table, `plain-3` newline special-case.
- **Dependencies:** `defs.scm`, gpg clear-sign pipeline.
- **Integration role:** Ensures cleartext signature canonicalization/verification behavior.
- **Risks:** Line-ending/whitespace rules can differ subtly across implementations.
- **Study notes:** Vector list documents intended semantics (equality-required vs verify-only).

## `sources/security/gnupg/tests/openpgp/compression.scm`
- **Purpose:** Encrypt/decrypt roundtrip for each supported compression algorithm.
- **Important symbols/config:** `all-compression-algos`, `--compress-algo`.
- **Dependencies:** `defs.scm`, algorithm availability from runtime config.
- **Integration role:** Feature-compat matrix over compression layer.
- **Risks:** Build/runtime algorithm set changes alter coverage.
- **Study notes:** Useful to detect backend/library-induced compression regressions.

## `sources/security/gnupg/tests/openpgp/conventional-mdc.scm`
- **Purpose:** Symmetric encryption tests with forced MDC plus sign+symencrypt path.
- **Important symbols/config:** `s2k`, passphrase, `--force-mdc`, `-c`, `-cs`.
- **Dependencies:** `defs.scm`, all cipher algos.
- **Integration role:** Validates MDC-protected conventional encryption behavior.
- **Risks:** Legacy options (`allow-old-cipher-algos`) can affect expectations.
- **Study notes:** Distinguishes plain symmetric from MDC-enforced mode.

## `sources/security/gnupg/tests/openpgp/conventional.scm`
- **Purpose:** Baseline conventional (symmetric) encryption tests, default and per-cipher.
- **Important symbols/config:** `s2k`, `-c`, `--cipher-algo`.
- **Dependencies:** `defs.scm`, cipher algorithm inventory.
- **Integration role:** Core symmetric encryption regression coverage.
- **Risks:** Algorithm availability/environment differences.
- **Study notes:** Complements `conventional-mdc.scm` for non-forced-MDC behavior.

## `sources/security/gnupg/tests/openpgp/decrypt-dsa.scm`
- **Purpose:** Decrypt pre-supplied DSA-encrypted fixture and compare output.
- **Important symbols/config:** Reads `<name>-pgp.asc` fixture and asserts identity.
- **Dependencies:** `defs.scm`, DSA fixture file.
- **Integration role:** Compatibility path for legacy DSA-encrypted data.
- **Risks:** Fixture naming/availability assumptions.
- **Study notes:** Single-file focused regression.

## `sources/security/gnupg/tests/openpgp/decrypt-multifile.scm`
- **Purpose:** Tests `--multifile` decryption behavior on copied encrypted fixtures.
- **Important symbols/config:** temp working dir, `call-check --decrypt --multifile`, `file=?`.
- **Dependencies:** `defs.scm`, source fixtures, filesystem semantics.
- **Integration role:** Multi-input decrypt and output-file placement behavior.
- **Risks:** Relies on CWD and copying; path mistakes can cause false results.
- **Study notes:** Explicitly avoids writing into source dir by copying first.

## `sources/security/gnupg/tests/openpgp/decrypt-session-key.scm`
- **Purpose:** Extracts session key via status output, then decrypts with `--override-session-key`.
- **Important symbols/config:** `get-session-key`, `[GNUPG:] SESSION_KEY` parsing, ephemeral home.
- **Dependencies:** `defs.scm`, status protocol format.
- **Integration role:** Validates session-key disclosure/override workflow.
- **Risks:** Fragile to status output format changes.
- **Study notes:** Good reference for robust status parsing patterns.

## `sources/security/gnupg/tests/openpgp/decrypt-sym.scm`
- **Purpose:** Decrypts known symmetric sample messages (CFB and OCB) and checks exact plaintext.
- **Important symbols/config:** `passphrase "password"`, `plaintext "Hello, world!\n"`.
- **Dependencies:** `defs.scm`, `samplemsgs/enc-sym-*.asc`.
- **Integration role:** Symmetric message interoperability vectors.
- **Risks:** Fixed test vectors can mask broader edge conditions.
- **Study notes:** Fast signal for symmetric decrypt regressions.

## `sources/security/gnupg/tests/openpgp/decrypt-unwrap-verify.scm`
- **Purpose:** Tests `--decrypt --unwrap` then standalone signature verification in clean keyring.
- **Important symbols/config:** exports Steve’s pubkey, unwrapped temp, ephemeral homedir import/verify.
- **Dependencies:** `defs.scm`, `samplemsgs/encsig-2-keys-*`.
- **Integration role:** Ensures unwrap path preserves verifiable signed content.
- **Risks:** Depends on specific key IDs/fixtures existing.
- **Study notes:** Separates decryption identity from verification trust context.

## `sources/security/gnupg/tests/openpgp/decrypt.scm`
- **Purpose:** Basic decrypt roundtrip for supplied encrypted plain fixtures.
- **Important symbols/config:** loops `plain-files`, `--decrypt`, `tr:assert-identity`.
- **Dependencies:** `defs.scm`.
- **Integration role:** Baseline decrypt smoke test.
- **Risks:** Narrow coverage (plain-files only).
- **Study notes:** First check to run when decrypt path regresses.

## `sources/security/gnupg/tests/openpgp/default-key.scm`
- **Purpose:** Validates default signing/encryption subkey selection semantics.
- **Important symbols/config:** imports sample key, checks `VALIDSIG ...1EA97479`, packet parsing for `45117079`, uses `--default-key` and `--encrypt-to-default-key`.
- **Dependencies:** `defs.scm`, sample key fixture.
- **Integration role:** Guards key-selection policy behavior.
- **Risks:** Hardcoded key fingerprints/subkey IDs; fixture updates require synchronized assertions.
- **Study notes:** Distinguishes default signing-subkey and encryption-subkey resolution.

## `sources/security/gnupg/tests/openpgp/defs.scm`
- **Purpose:** Core OpenPGP test harness library: constants, tool discovery, env setup, helpers, key setup, and utility APIs.
- **Important symbols/config:** users/passwords, `keys` package, `GPG/GPGV`, `tr:gpg`, `pipe:gpg`, algo discovery (`all-*` delays), environment builders (`setup-legacy-environment`, `create-gpghome`, `start-agent`), passphrase preset.
- **Dependencies:** gpgscm runtime, built GnuPG binaries, filesystem fixtures.
- **Integration role:** Foundation imported by nearly every test.
- **Risks:** Centralized mutable behavior; small changes ripple across whole suite.
- **Study notes:** Highest-priority file for understanding test semantics and failures.

## `sources/security/gnupg/tests/openpgp/delete-keys.scm`
- **Purpose:** Exercises secret/public/subkey deletion command behaviors and asserts resulting key state.
- **Important symbols/config:** `have-public-key?`, `have-secret-key?`, `have-secret-key-file?`, `--delete-secret-keys`, `--delete-keys`, `--delete-secret-and-public-key`.
- **Dependencies:** `defs.scm`, predefined `keys`.
- **Integration role:** Regression checks for key deletion semantics (including documented design quirks).
- **Risks:** Expected behavior includes non-obvious cascades; comments mark known surprises.
- **Study notes:** Valuable for understanding operational deletion side effects.

## `sources/security/gnupg/tests/openpgp/detach.scm`
- **Purpose:** Detached binary signature generation and verification per file.
- **Important symbols/config:** `-sb`, verify with signature + streamed source.
- **Dependencies:** `defs.scm`, passphrase preset.
- **Integration role:** Core detached signature path.
- **Risks:** Stream/FD behavior sensitivity.
- **Study notes:** Binary counterpart to `armdetach.scm`.

## `sources/security/gnupg/tests/openpgp/detachm.scm`
- **Purpose:** Detached signature/verify over multiple files as one message stream.
- **Important symbols/config:** `-sb ... ,@files`, `pipe:defer` concatenation.
- **Dependencies:** `defs.scm`.
- **Integration role:** Multi-file detached signature coverage.
- **Risks:** File ordering and concatenation consistency critical.
- **Study notes:** Mirrors `armdetachm.scm` without armor.

## `sources/security/gnupg/tests/openpgp/ecc.scm`
- **Purpose:** Extensive ECC test suite: import, verify known signatures, decrypt known messages, encrypt/decrypt, sign/verify, and secret-key-only import flows.
- **Important symbols/config:** `have-pubkey-algo? "ECDH"` gating, `keygrips`, `mainkeyids`, multiple inline ECC fixtures, `--allow-non-selfsigned-uid`.
- **Dependencies:** `defs.scm`, ECC-capable libgcrypt, sample ECC keys.
- **Integration role:** Major compatibility/regression net for ECC operations.
- **Risks:** Large fixture-heavy script; skip on old crypto backend can reduce coverage.
- **Study notes:** Best end-to-end reference for ECC behavior in this suite.

## `sources/security/gnupg/tests/openpgp/enarmor.scm`
- **Purpose:** Verifies `--enarmor` then `--dearmor` identity roundtrip.
- **Important symbols/config:** `tr:gpg (--enarmor)` + `tr:gpg (--dearmor)`.
- **Dependencies:** `defs.scm`.
- **Integration role:** Basic armor codec integrity check.
- **Risks:** Primarily smoke-level; may miss subtle armor edge cases.
- **Study notes:** Minimal codec sanity check complementary to `armor.scm`.

## `sources/security/gnupg/tests/openpgp/encrypt-dsa.scm`
- **Purpose:** Encrypt/decrypt using DSA-related recipient context, including per-cipher variants.
- **Important symbols/config:** recipient `dsa-usrname2`, `--cipher-algo`.
- **Dependencies:** `defs.scm`, DSA keys, cipher inventory.
- **Integration role:** Legacy DSA workflow coverage with cipher matrix.
- **Risks:** Legacy key assumptions and algorithm availability variability.
- **Study notes:** Useful for backward-compatibility checks.

## `sources/security/gnupg/tests/openpgp/encrypt-multifile.scm`
- **Purpose:** Tests `--multifile` encryption and subsequent decrypt verification for each produced `.gpg`.
- **Important symbols/config:** single `call-check` encrypt invocation, per-file decrypt/assert loop.
- **Dependencies:** `defs.scm`, file set from plain+data.
- **Integration role:** Multi-input encryption path coverage.
- **Risks:** Output naming conventions (`.gpg`) are assumed.
- **Study notes:** Pair with `decrypt-multifile.scm` for bidirectional multi-file behavior.

## `sources/security/gnupg/tests/openpgp/encrypt.scm`
- **Purpose:** Broad encryption coverage: basic public-key, per-cipher, recipient-from-file, and OCB behavior checks.
- **Important symbols/config:** `--recipient`, `--cipher-algo`, `--recipient-file`, `--hidden-recipient-file`, OCB status assertions via `tr:gpgstatus` and `[GNUPG:] BEGIN_ENCRYPTION`.
- **Dependencies:** `defs.scm`, sample key imports for OCB scenarios.
- **Integration role:** Central encryption regression suite with policy/feature checks.
- **Risks:** Hardcoded expected status strings and sample identities can be brittle.
- **Study notes:** One of the most behavior-dense scripts in this group.

## `sources/security/gnupg/tests/openpgp/encryptp.scm`
- **Purpose:** Encrypt/decrypt roundtrip using pipe-based process chaining.
- **Important symbols/config:** `tr:pipe-do`, `pipe:gpg (--encrypt ...)`, `pipe:gpg (--decrypt)`.
- **Dependencies:** `defs.scm`.
- **Integration role:** Streaming/pipeline encryption path validation.
- **Risks:** Pipe mode can fail differently from file mode.
- **Study notes:** Quick detector for regressions in streaming transform APIs.

