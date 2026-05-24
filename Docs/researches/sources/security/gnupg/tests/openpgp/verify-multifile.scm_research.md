# Research: sources/security/gnupg/tests/openpgp/verify-multifile.scm

Source group: `group-026499-b5ec8b35ef53`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/security/gnupg/tests/openpgp/secdemo.asc`
- **Purpose:** Large demo secret-key corpus (26 identities A–Z) for OpenPGP test environments.
- **Important symbols/config:** Header explicitly says passphrase is `"abc"`; includes many `sec`/`ssb` pairs and user IDs; armored private key block produced by old GnuPG.
- **Dependencies:** Consumed by test setup/import flows in `tests/openpgp`; not executable itself.
- **Integration role:** Provides deterministic multi-user key material for signing, trust, and interoperability cases.
- **Risks:** Contains real private key material (test-only); weak/legacy 1024-bit DSA/ElGamal keys; accidental reuse outside tests would be unsafe.
- **Study notes:** Treat as fixture data, not logic; map key IDs/user IDs when tracing tests.

## FILE: `sources/security/gnupg/tests/openpgp/secring.asc`
- **Purpose:** Small legacy-style secret keyring fixture meant to be diff-friendly.
- **Important symbols/config:** Three test keys (`Test one/two/three`), with mixed passphrase states (`pp=def`, no passphrase), plus armored private key block.
- **Dependencies:** Imported by legacy/OpenPGP test scenarios that require compact keyrings.
- **Integration role:** Baseline secret ring for regression tests around secret key handling.
- **Risks:** Embedded private keys and weak/old algorithms/key sizes.
- **Study notes:** Useful for minimal reproducible trust/sign tests versus the larger `secdemo.asc`.

## FILE: `sources/security/gnupg/tests/openpgp/secring.skr.asc`
- **Purpose:** PGP5-generated secret-ring fixture for compatibility/interoperability testing.
- **Important symbols/config:** DSS + DH keypair, 768-bit, no password, `PGP ARMORED FILE` format/comments.
- **Dependencies:** Used where parser behavior against old PGP5 export formats matters.
- **Integration role:** Ensures GnuPG test suite still handles non-native historical key material.
- **Risks:** Legacy cryptography and unprotected private key.
- **Study notes:** Distinct from normal OpenPGP armored private key block format; good for format-path coverage.

## FILE: `sources/security/gnupg/tests/openpgp/setup.scm`
- **Purpose:** Build a prepared OpenPGP test home and package it into a tarball.
- **Important symbols/config:** `cache` from `--create-tarball`; calls `create-gpghome`, `start-agent`, `create-legacy-gpghome`, `stop-agent`; `gpgtar --create`.
- **Dependencies:** `defs.scm`, gpg tooling (`gpg`, `gpg-agent`, `gpgtar`, etc.).
- **Integration role:** Environment bootstrap helper for reproducible test execution/caching.
- **Risks:** Strict CLI contract; assumes tool availability and writable working dir/GNUPGHOME.
- **Study notes:** Verbose mode prints resolved tool paths, useful for CI/toolchain debugging.

## FILE: `sources/security/gnupg/tests/openpgp/shell.scm`
- **Purpose:** Interactive inspection utility for OpenPGP test environments (not a normal assertion test).
- **Important symbols/config:** Prompts for legacy vs current env, optional removal of `batch` from `gpg.conf`, then opens shell or REPL.
- **Dependencies:** `defs.scm`, external shell, prompt helpers, tool path resolution.
- **Integration role:** Manual debugging entrypoint for developers investigating test behavior.
- **Risks:** Interactive flow unsuitable for unattended CI; local state can be altered during exploration.
- **Study notes:** `PATH` is prepended with GnuPG tool directories for immediate manual command use.

## FILE: `sources/security/gnupg/tests/openpgp/signdemokey`
- **Purpose:** Tiny shell wrapper to sign a demo key non-interactively.
- **Important symbols/config:** Usage requires `name user_id user_id_no`; pipes `"abc"` to `gpg --sign-key --batch --yes --passphrase-fd 0`.
- **Dependencies:** `../g10/gpg`, local `gpg.conf`, per-user homedir argument.
- **Integration role:** Convenience script for maintaining cross-signatures in demo key material.
- **Risks:** Hardcoded passphrase and relative binary path; brittle outside expected tree layout.
- **Study notes:** `user_id_no sign save` tokens indicate scripted interaction with key-edit/sign flow.

## FILE: `sources/security/gnupg/tests/openpgp/signed-messages.scm`
- **Purpose:** Defines canonical signed-message fixtures (valid and intentionally invalid).
- **Important symbols/config:** Many constants (`msg_ols_asc`, `bad_ls_asc`, `msg_ed25519_rshort`, etc.) covering packet-structure edge cases and cleartext signatures.
- **Dependencies:** Loaded by verification tests (not executable alone).
- **Integration role:** Central fixture catalog for signature parsing/verification regressions.
- **Risks:** Easy to break tests by “fixing” message text/format; comments call out intentional quirks.
- **Study notes:** Names encode packet layouts (`ols`, `ools`, `fols`, etc.); use this naming to understand expected verifier behavior.

## FILE: `sources/security/gnupg/tests/openpgp/signencrypt-dsa.scm`
- **Purpose:** Regression tests for sign+encrypt flows using DSA signer keys.
- **Important symbols/config:** Uses `setup-legacy-environment`; `tr:*` pipeline on `plain-files`/`data-files`; optional digest set includes RIPEMD160 if available.
- **Dependencies:** `defs.scm`, gpg test runner abstractions, legacy test key setup.
- **Integration role:** Confirms DSA signing + recipient encryption round-trips and digest selection.
- **Risks:** Algorithm availability differs by build/features; hash capability gating is essential.
- **Study notes:** Good reference for `tr:do`/`tr:gpg` testing style in this suite.

## FILE: `sources/security/gnupg/tests/openpgp/signencrypt.scm`
- **Purpose:** General sign+encrypt round-trip tests plus a specific historical regression (bug 537).
- **Important symbols/config:** Iterates files, performs `-se` then decrypt + identity assert; extra check decrypts `bug537-test.data.asc` and validates SHA1.
- **Dependencies:** `defs.scm`, sample bug fixture file, hash helper `gpg-hash-string`.
- **Integration role:** Core functional coverage for combined signing/encryption pipeline.
- **Risks:** Fixed hash literal makes fixture integrity critical; legacy packet behavior sensitivity.
- **Study notes:** Bug-537 block documents expected digest for MDC/compression regression detection.

## FILE: `sources/security/gnupg/tests/openpgp/sigs-dsa.scm`
- **Purpose:** Signature-only tests with DSA keys, default and explicit digests.
- **Important symbols/config:** Signs, decrypts (verifies), and asserts identity; digest list conditional on RIPEMD160 support.
- **Dependencies:** `defs.scm`, legacy environment, `tr:*` helpers.
- **Integration role:** Ensures DSA signing path works across supported hash settings.
- **Risks:** Build-time hash support differences can alter path coverage.
- **Study notes:** Mirrors `sigs.scm` structure but DSA-focused.

## FILE: `sources/security/gnupg/tests/openpgp/sigs.scm`
- **Purpose:** Generic signing tests across default and all hash algorithms.
- **Important symbols/config:** Branches by pubkey algo capability (RSA vs DSA constraints); skips MD5 for DSA path.
- **Dependencies:** `defs.scm`, `all-hash-algos`, capability probes.
- **Integration role:** Broad signing compatibility matrix test.
- **Risks:** Behavior depends on available algorithms and key types in test env.
- **Study notes:** Key example of conditional expectations based on crypto backend capabilities.

## FILE: `sources/security/gnupg/tests/openpgp/ssh-export.scm`
- **Purpose:** Validate `--export-ssh-key` output format/content.
- **Important symbols/config:** Key tuple contains file/fingerprint/subkey-fingerprint/type; checks first token equals key type and comment suffix matches subkey fingerprint tail.
- **Dependencies:** `defs.scm`, sample key `authenticate-only.sec.asc`.
- **Integration role:** Covers OpenPGP→SSH public key export behavior.
- **Risks:** Test knowingly tolerates short-keyid-style comment (not ideal, marked by `XXX`).
- **Study notes:** `string-common-suffix?` helper encapsulates relaxed comment matching logic.

## FILE: `sources/security/gnupg/tests/openpgp/ssh-import.scm`
- **Purpose:** Validate importing SSH private keys into gpg-agent/sshcontrol via `ssh-add`.
- **Important symbols/config:** Sets `SSH_AUTH_SOCK` from `gpgconf`; detects `ssh`/`ssh-add`/`ssh-keygen`; `ssh-supports?` oracle via invalid key size errors; verifies MD5 fingerprints; regression for issue2316.
- **Dependencies:** `defs.scm`, OpenSSH tools, sample ssh keys.
- **Integration role:** Tests GnuPG’s SSH agent interoperability and key management behavior.
- **Risks:** Environment-sensitive (tool availability/version/output wording); algorithm support varies by OpenSSH version.
- **Study notes:** Ed25519 support is version-gated (`>= 6.5`) due oracle limitations.

## FILE: `sources/security/gnupg/tests/openpgp/tofu.scm`
- **Purpose:** Comprehensive TOFU trust-model regression suite: policy, trust derivation, stats, and conflict-attack scenarios.
- **Important symbols/config:** `GPGTIME`, `faketime`, local `GPG` override, helpers `getpolicy`/`checkpolicy`/`setpolicy`/`check-counts`; key conflict sets; TOFU DB reset via `unlink tofu.db`.
- **Dependencies:** `defs.scm`, `time.scm`, many fixture keys/messages under `tofu/`.
- **Integration role:** Critical behavioral coverage for TOFU semantics and historical attack handling.
- **Risks:** Time-sensitive assertions rely on fake time; fixture coupling is high; policy/trust char codes are easy to misread.
- **Study notes:** Includes two major attack models: cross-signature conflict handling and ultimately-trusted-key interaction.

## FILE: `sources/security/gnupg/tests/openpgp/trust-pgp-1.scm`
- **Purpose:** Baseline Web-of-Trust behavior under classic trust model.
- **Important symbols/config:** `initscenario "scenario1"`; checks trust letters while mutating ownertrust and config (`max-cert-depth`, `completes-needed`).
- **Dependencies:** `trust-pgp/common.scm`.
- **Integration role:** Validates core WoT propagation and threshold/depth controls.
- **Risks:** Depends on scenario graph correctness in shared fixture setup.
- **Study notes:** Good map of how ownertrust and config knobs change validity outcomes.

## FILE: `sources/security/gnupg/tests/openpgp/trust-pgp-2.scm`
- **Purpose:** WoT behavior with trust signatures (PGP trust model).
- **Important symbols/config:** `scenario2`; verifies trust-signature-conferred ownertrust and rule that unauthorized tsigs act like normal signatures.
- **Dependencies:** `trust-pgp/common.scm`.
- **Integration role:** Ensures trust-sig semantics align with policy/authorization constraints.
- **Risks:** Subtle expectation boundaries around tsig authority.
- **Study notes:** Highlights distinction between key validity and authority to delegate trust.

## FILE: `sources/security/gnupg/tests/openpgp/trust-pgp-3.scm`
- **Purpose:** Validate trust-signature chain depth limits.
- **Important symbols/config:** `scenario3`; expected trust drop when tsig chain exceeds allowed effective depth.
- **Dependencies:** `trust-pgp/common.scm`.
- **Integration role:** Guards against over-propagation of delegated trust.
- **Risks:** Easy to regress if tsig depth accounting changes.
- **Study notes:** Minimal focused scenario; useful for debugging depth logic alone.

## FILE: `sources/security/gnupg/tests/openpgp/trust-pgp-4.scm`
- **Purpose:** Validate domain-restricted trust signatures.
- **Important symbols/config:** `scenario4`; checks acceptance/rejection based on email-domain constraints in tsigs.
- **Dependencies:** `trust-pgp/common.scm`.
- **Integration role:** Covers scoped trust delegation semantics.
- **Risks:** Domain matching rules can be subtle (exact vs broader scope assumptions).
- **Study notes:** Demonstrates mixed accept/reject outcomes within one scenario graph.

## FILE: `sources/security/gnupg/tests/openpgp/use-exact-key.scm`
- **Purpose:** Ensure signing key selection behavior is correct with and without exact-key (`!`) selector.
- **Important symbols/config:** Imports multi-subkey sample; default should choose newest valid signing subkey; explicit `-u KEY!` must force selected key.
- **Dependencies:** `defs.scm`, sample key file `E657...0111.asc`, status parsing via `VALIDSIG`.
- **Integration role:** Prevents regressions in signer subkey resolution/selection logic.
- **Risks:** Relies on fixture key metadata ordering and status-output format.
- **Study notes:** Covers both primary key and signing-capable subkey selector semantics.

## FILE: `sources/security/gnupg/tests/openpgp/verify-multifile.scm`
- **Purpose:** Verify `gpg --verify --multifile` status behavior across multiple signature files.
- **Important symbols/config:** Parses `[GNUPG:]` status lines and asserts exactly two `GOODSIG` entries for expected signer.
- **Dependencies:** `defs.scm`, sample messages in `samplemsgs/`.
- **Integration role:** Tests batch/multifile verification reporting correctness.
- **Risks:** Sensitive to status-line token positions and signer UID text.
- **Study notes:** Good example of structured status-fd parsing in Scheme tests.

## FILE: `sources/security/gnupg/tests/openpgp/verify.scm`
- **Purpose:** Main signature verification regression suite for valid/invalid/malformed messages.
- **Important symbols/config:** Loads `signed-messages.scm`; tests bogus binary inputs, valid formats, rejected multi-message blobs, malformed packet arrangements, and Ed25519 short-R/short-S edge cases.
- **Dependencies:** `defs.scm`, `signed-messages.scm`, `key-file2` fixture.
- **Integration role:** Central parser/verifier correctness coverage.
- **Risks:** High fixture sensitivity; packet-level negatives can fail for parser changes.
- **Study notes:** Strong starting point for debugging verify-path regressions due breadth of cases.

## FILE: `sources/security/gnupg/tests/openpgp/version.scm`
- **Purpose:** Smoke test that `gpg --version` is callable and reports major version 2.
- **Important symbols/config:** Asserts output contains `"gpg (GnuPG) 2."`.
- **Dependencies:** `defs.scm`, runtime gpg binary.
- **Integration role:** Fast sanity check for baseline tool availability/version family.
- **Risks:** String match is coarse; won’t catch finer version/tool mismatch issues.
- **Study notes:** Minimal guardrail, mainly useful as early failure signal in test pipelines.

