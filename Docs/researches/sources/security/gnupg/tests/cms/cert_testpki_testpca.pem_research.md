# Research: sources/security/gnupg/tests/cms/cert_testpki_testpca.pem

Source group: `group-026488-417e6c882c0e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/security/gnupg/tests/cms/32100C27173EF6E9C4E9A25D3D69F86D37A4F939`
- **Purpose:** Test fixture containing an RSA private key in GnuPG S-expression format.
- **Important symbols/configuration:** `oid.1.2.840.113549.1.1.1` (RSA), RSA components `n/e/d/p/q/u`.
- **Dependencies:** Loaded by `gpgsm-defs.scm` via copy into `private-keys-v1.d/<fingerprint>.key`.
- **Integration role:** Enables decrypt/sign test paths that require the test secret key.
- **Risks:** Real private-key material is in-repo (intended for tests); accidental reuse outside tests is unsafe.
- **Study notes:** Fingerprint-style filename ties directly to trustlist and key installation logic.

## FILE: `sources/security/gnupg/tests/cms/567064FE6D14A17B2D811ABB407728BC558AA455`
- **Purpose:** Another private-key fixture file in same S-expression format.
- **Important symbols/configuration:** Contents appear identical to the `3210...` key.
- **Dependencies:** Not referenced by current `KEYS` or setup copy list.
- **Integration role:** Likely legacy/extra fixture; currently dormant.
- **Risks:** Duplicate sensitive fixture can confuse maintenance and key provenance tracking.
- **Study notes:** Worth checking history for why a second filename maps to same key material.

## FILE: `sources/security/gnupg/tests/cms/Makefile.am`
- **Purpose:** Automake definition for CMS test suite orchestration.
- **Important symbols/configuration:** `required_pgms`, `TESTS_ENVIRONMENT`, `XTESTS`, `KEYS`, `CERTS`, `TEST_FILES`, `EXTRA_DIST`, `xcheck`, `inittests.stamp`.
- **Dependencies:** Requires built `gpg`, `gpg-agent`, `gpg-connect-agent`, `gpgscm`, plus `gpgsm`.
- **Integration role:** Build-system entrypoint; wires setup/cleanup and runs `run-tests.scm` through `gpgscm`.
- **Risks:** Mix of old (`OLD_TESTS_ENVIRONMENT`/`inittests`) and new (`gpgscm`) paths increases fragility; comments already acknowledge legacy scripts are unreliable.
- **Study notes:** `TESTS` intentionally undefined to bypass automake default `check`; custom `xcheck` is authoritative path.

## FILE: `sources/security/gnupg/tests/cms/all-tests.scm`
- **Purpose:** Discovers and exports all CMS tests by parsing `Makefile.am`.
- **Important symbols/configuration:** `parse-makefile-expand`, `setup` environment cache, `XTESTS` extraction.
- **Dependencies:** `makefile.scm` parser helpers, `tests/cms/setup.scm`, gpgscm test harness functions.
- **Integration role:** Dynamic test list generator so declared `XTESTS` drives runnable suite.
- **Risks:** Tight coupling to Makefile variable naming (`XTESTS`); parser breakage can silently drop tests.
- **Study notes:** Good example of avoiding duplicated test lists across build and runner layers.

## FILE: `sources/security/gnupg/tests/cms/cert_cci_sphinx_ca.pem`
- **Purpose:** PEM CA certificate fixture (CCI/SPHINX naming).
- **Important symbols/configuration:** Standard X.509 PEM with issuer/subject and extensions.
- **Dependencies:** Used only if imported by scripts/manual tests (not directly referenced in shown `.scm`).
- **Integration role:** Additional trust-chain test material for CMS/X.509 handling.
- **Risks:** Legacy cert dates/algorithms may be expired/weak by modern policy (expected in deterministic tests).
- **Study notes:** Keep as static compatibility corpus, not policy guidance.

## FILE: `sources/security/gnupg/tests/cms/cert_cci_test_wzs.pem`
- **Purpose:** PEM wrapper whose body is itself base64 text encoding of PEM-like content.
- **Important symbols/configuration:** Nonstandard-looking nested/base64 payload.
- **Dependencies:** Likely negative/edge fixture, not in main scripted flow.
- **Integration role:** Exercises parser robustness on odd certificate encodings.
- **Risks:** Easy to misinterpret as valid cert; may fail normal import paths by design.
- **Study notes:** Treat as malformed/special-case artifact unless proven otherwise.

## FILE: `sources/security/gnupg/tests/cms/cert_cci_test_zs.pem`
- **Purpose:** PEM certificate fixture for CCI test identity.
- **Important symbols/configuration:** X.509 fields include CCI/Sphinx identifiers and CRL/AIA-style extensions.
- **Dependencies:** Optional fixture for import/verification scenarios.
- **Integration role:** Broadens certificate corpus beyond g10/DFN fixtures.
- **Risks:** Expired legacy certificate timeline; modern validation may reject unless time is faked.
- **Study notes:** Useful for chain/revocation parsing tests.

## FILE: `sources/security/gnupg/tests/cms/cert_cci_user02.pem`
- **Purpose:** End-entity PEM cert fixture (`Sphinx User02`).
- **Important symbols/configuration:** Includes email SAN and issuer links to `SPHINX-Test-ZS`.
- **Dependencies:** Can participate in signature/verification import tests.
- **Integration role:** User-level cert sample for CCI corpus.
- **Risks:** Old RSA profile and historical validity windows.
- **Study notes:** Compare with user03/user04/user06/user07 to study serial/subject variation.

## FILE: `sources/security/gnupg/tests/cms/cert_cci_user03.pem`
- **Purpose:** End-entity PEM cert fixture (`Sphinx User03`).
- **Important symbols/configuration:** Similar template to user02 with distinct key/serial/subject CN.
- **Dependencies:** Same as other CCI user cert fixtures.
- **Integration role:** Multi-cert data set for identity selection and parsing variance.
- **Risks:** Legacy cert semantics; may trigger trust/time edge cases.
- **Study notes:** Pairwise diff with user02 shows expected uniqueness dimensions in test corpus.

## FILE: `sources/security/gnupg/tests/cms/cert_cci_user04.pem`
- **Purpose:** End-entity PEM cert fixture (`Sphinx User04`).
- **Important symbols/configuration:** Reuses same issuer and extension style as sibling fixtures.
- **Dependencies:** Optional import/verify scenarios.
- **Integration role:** Adds certificate diversity for CMS/X.509 operations.
- **Risks:** Outdated validity period and crypto defaults.
- **Study notes:** Maintains backward-compatibility coverage rather than modern best-practice coverage.

## FILE: `sources/security/gnupg/tests/cms/cert_cci_user06.pem`
- **Purpose:** End-entity PEM cert fixture (`Sphinx User06`).
- **Important symbols/configuration:** Same certificate profile family as user02/03/04.
- **Dependencies:** Used when tests need additional signed identities.
- **Integration role:** Fixture pool expansion.
- **Risks:** Potential false failures without controlled trust/time environment.
- **Study notes:** Keep grouped with other CCI users for maintainability.

## FILE: `sources/security/gnupg/tests/cms/cert_cci_user07.pem`
- **Purpose:** End-entity PEM cert fixture (`Sphinx07`).
- **Important symbols/configuration:** Includes standard key usage and issuer linkage.
- **Dependencies:** Optional fixture for parser/verification tests.
- **Integration role:** Another variant in the CCI set.
- **Risks:** Legacy cryptographic profile.
- **Study notes:** Useful when testing behavior across multiple similar cert chains.

## FILE: `sources/security/gnupg/tests/cms/cert_dfn_pca01.der`
- **Purpose:** Binary DER certificate fixture for DFN top-level CA.
- **Important symbols/configuration:** Imported in `import.scm` and mapped to expected fingerprint `DFA56F...`.
- **Dependencies:** `gpgsm --import`, `sm-have-public-key?` checks.
- **Integration role:** Positive import test for root CA object.
- **Risks:** Binary fixture rendered as mojibake in text views; easy to corrupt if edited.
- **Study notes:** Treat as opaque binary asset; verify via fingerprints, not visual diff.

## FILE: `sources/security/gnupg/tests/cms/cert_dfn_pca15.der`
- **Purpose:** Binary DER certificate fixture for DFN server CA.
- **Important symbols/configuration:** Expected fingerprint `2C8F3C...`, issuer fingerprint references pca01.
- **Dependencies:** Imported after pca01 in `import.scm`.
- **Integration role:** Tests intermediate/issued CA import path and issuer relationship handling.
- **Risks:** Same binary-edit fragility as other DER fixtures.
- **Study notes:** Import order in test reflects chain relationship assumptions.

## FILE: `sources/security/gnupg/tests/cms/cert_g10code_test1.der`
- **Purpose:** Binary DER certificate for primary g10 test identity (`test cert 1`).
- **Important symbols/configuration:** Fingerprint in `gpgsm-defs.scm` as `3CF405...`.
- **Dependencies:** Imported during `create-gpgsmhome`.
- **Integration role:** Core public cert used by encrypt/sign/verify/export workflows.
- **Risks:** Central fixture; breakage cascades across most CMS tests.
- **Study notes:** This cert + matching private key are the minimal trust anchor pair for suite.

## FILE: `sources/security/gnupg/tests/cms/cert_testpki_testpca.pem`
- **Purpose:** TEST_PKI CA certificate fixture in PEM.
- **Important symbols/configuration:** Subject/issuer `TEST_PCA`; appears self-signed.
- **Dependencies:** Related to `crl_testpki_testpca.pem` revocation data.
- **Integration role:** Legacy PKI/CRL scenario support.
- **Risks:** Not directly referenced in active `.scm` scripts shown; potential dead fixture.
- **Study notes:** Useful for revocation-chain experiments outside default XTESTS.

## FILE: `sources/security/gnupg/tests/cms/crl_testpki_testpca.pem`
- **Purpose:** CRL fixture (though wrapped with `BEGIN CERTIFICATE` header text).
- **Important symbols/configuration:** Encodes revocation entries and CRL metadata for TEST_PCA ecosystem.
- **Dependencies:** Intended with `cert_testpki_testpca.pem`.
- **Integration role:** Revocation behavior test corpus.
- **Risks:** Header labeling inconsistency can confuse tooling and human readers.
- **Study notes:** Confirm actual ASN.1 object type before using in new tests.

## FILE: `sources/security/gnupg/tests/cms/decrypt.scm`
- **Purpose:** Validates decryption of prebuilt CMS encrypted files.
- **Important symbols/configuration:** Iterates `plain-files`; `tr:open`, `tr:gpgsm --decrypt`, `tr:assert-identity`.
- **Dependencies:** `gpgsm-defs.scm` environment setup and transaction helpers from shared defs.
- **Integration role:** Regression guard for CMS decrypt path against known ciphertext samples.
- **Risks:** Depends on exact fixture/key alignment; fixture drift causes broad failures.
- **Study notes:** Directly tests compatibility with archived encrypted message artifacts.

## FILE: `sources/security/gnupg/tests/cms/encrypt.scm`
- **Purpose:** Round-trip encrypt/decrypt tests over all sample plaintext files.
- **Important symbols/configuration:** Recipient `certs::test-1::uid::CN`; variant args include `--armor`, `--cipher-algo`, `--base64`, `--digest-algo`.
- **Dependencies:** `all-files`, `all-cipher-algos`, `all-hash-algos`, `gpgsm-defs` wrappers.
- **Integration role:** Checks encryption output modes and decrypt interoperability.
- **Risks:** Uses dynamically chosen algorithms (`cadr`/`car` selections); changes in algorithm lists may alter coverage.
- **Study notes:** Good map of CMS option combinations currently considered “smoke test” level.

## FILE: `sources/security/gnupg/tests/cms/export.scm`
- **Purpose:** Tests certificate export/import roundtrip.
- **Important symbols/configuration:** `--export` by CN, ephemeral home dir, `sm-have-public-key?`.
- **Dependencies:** `all-certs`, `with-ephemeral-home-directory`, agent control helpers.
- **Integration role:** Ensures exported cert blobs remain importable and discoverable.
- **Risks:** CN-based selection can be ambiguous if duplicate CNs appear in keybox.
- **Study notes:** Ephemeral home directory isolates side effects and is a reusable pattern.

## FILE: `sources/security/gnupg/tests/cms/gpgsm-defs.scm`
- **Purpose:** Shared CMS test definitions, fixture metadata, and environment bootstrap.
- **Important symbols/configuration:** `certs` package, `gpgsm` command tuple, `sm-have-public-key?`, `sm-have-secret-key?`, `create-gpgsmhome`, trustlist entries, fake time.
- **Dependencies:** `tests/openpgp/defs.scm`, tool discovery (`tool 'gpgsm` etc.), agent lifecycle helpers.
- **Integration role:** Foundation for nearly all `.scm` tests in this directory.
- **Risks:** Hardcoded fingerprints, filenames, and time (`1008241200`) tightly couple tests to fixtures.
- **Study notes:** Key place to inspect when adding new CMS fixtures or changing trust model.

## FILE: `sources/security/gnupg/tests/cms/import.scm`
- **Purpose:** Positive tests for certificate import and key listing.
- **Important symbols/configuration:** `certs-for-import` table with expected fingerprints/UIDs; checks absence before import, presence after.
- **Dependencies:** `gpgsm-defs` lookup helpers and DFN DER fixtures.
- **Integration role:** Guards parser/storage path for external cert imports.
- **Risks:** Fingerprint expectations make this sensitive to fixture replacement/regeneration.
- **Study notes:** Demonstrates declarative test vector structure (`(:name, :cert)` accessors).

## FILE: `sources/security/gnupg/tests/cms/inittests`
- **Purpose:** Legacy shell initializer/cleaner for old asschk-based CMS tests.
- **Important symbols/configuration:** `sample_certs`, `private_keys`, generated `gpgsm.conf`, `gpg-agent.conf`, `trustlist.txt`, `--clean`.
- **Dependencies:** Shell, `GPGSM`, local `samplekeys/`, `GNUPGHOME` and `GPG_AGENT_INFO` constraints.
- **Integration role:** Still used by `Makefile.am` (`inittests.stamp`, `clean-local`) for backward compatibility.
- **Risks:** Hardcoded pinentry path (`/home/wk/work/...`) and typo in comment indicate maintenance age; may be brittle cross-environment.
- **Study notes:** Coexists with newer gpgscm setup path; legacy behavior should be retired carefully.

## FILE: `sources/security/gnupg/tests/cms/key_g10code_pete1.pem`
- **Purpose:** Encrypted PEM RSA private key fixture.
- **Important symbols/configuration:** OpenSSL traditional format with `DES-EDE3-CBC`.
- **Dependencies:** Not directly used in shown active `.scm` flows; shipped via `EXTRA_DIST`.
- **Integration role:** Legacy/manual fixture for PKCS#12/PEM import experimentation.
- **Risks:** Weak legacy encryption scheme by modern standards; still acceptable for historical test vectors.
- **Study notes:** Ensure this remains test-only and never used for security examples.

## FILE: `sources/security/gnupg/tests/cms/key_g10code_theo1.pem`
- **Purpose:** Another encrypted PEM RSA private key fixture, with inline passphrase hint.
- **Important symbols/configuration:** Comment says passphrase `"test"`; `DES-EDE3-CBC` envelope.
- **Dependencies:** Legacy/manual test scenarios.
- **Integration role:** Additional key material for parsing/import coverage.
- **Risks:** Plaintext passphrase disclosure in file header is intentional but sensitive pattern.
- **Study notes:** Useful for deterministic passphrase-driven import tests.

## FILE: `sources/security/gnupg/tests/cms/plain-1.cms.asc`
- **Purpose:** Pre-encrypted CMS message fixture (ASCII armored).
- **Important symbols/configuration:** `BEGIN ENCRYPTED MESSAGE` block.
- **Dependencies:** Consumed by `decrypt.scm` (`plain-1` stem).
- **Integration role:** Decrypt regression corpus for larger payload.
- **Risks:** Opaque blob; accidental line-wrap changes corrupt fixture.
- **Study notes:** One of multiple size/content variants used in decrypt loop.

## FILE: `sources/security/gnupg/tests/cms/plain-2.cms.asc`
- **Purpose:** Another encrypted CMS fixture, larger than `plain-1`.
- **Important symbols/configuration:** Armored CMS encrypted object.
- **Dependencies:** `decrypt.scm`.
- **Integration role:** Exercises decryption on large multi-block ciphertext.
- **Risks:** Same binary-text fragility.
- **Study notes:** Good for stressing buffering/streaming paths in decrypt code.

## FILE: `sources/security/gnupg/tests/cms/plain-3.cms.asc`
- **Purpose:** Small encrypted CMS fixture.
- **Important symbols/configuration:** Compact armored encrypted payload.
- **Dependencies:** `decrypt.scm`.
- **Integration role:** Minimal-size decrypt case.
- **Risks:** Limited coverage alone; relies on sibling fixtures for breadth.
- **Study notes:** Useful baseline when isolating decrypt regressions.

## FILE: `sources/security/gnupg/tests/cms/run-tests.scm`
- **Purpose:** Test runner entry script for CMS suite.
- **Important symbols/configuration:** Validates `abs_top_srcdir`; optional test-name filtering from args; shared `setup` cache.
- **Dependencies:** gpgscm runtime, `setup.scm`, `load-tests`.
- **Integration role:** Called by Makefile `xcheck`; central launch point.
- **Risks:** Environment variable requirement is strict; misconfigured CI fails early.
- **Study notes:** Supports focused execution by passing selected test filenames.

## FILE: `sources/security/gnupg/tests/cms/runtest`
- **Purpose:** Tiny compatibility wrapper for old asschk tests.
- **Important symbols/configuration:** If arg1 executable, run it; otherwise run `asschk` with `-DGPGSM`.
- **Dependencies:** Shell, `asschk`, `GPGSM` env.
- **Integration role:** Bridges legacy script formats.
- **Risks:** Ambiguous execution path depending on file mode/executable bit.
- **Study notes:** Mostly historical; modern flow uses gpgscm tests.

## FILE: `sources/security/gnupg/tests/cms/setup.scm`
- **Purpose:** Creates a reproducible gpgsm home tarball for test environments.
- **Important symbols/configuration:** Requires `--create-tarball <file>`; calls `create-gpgsmhome`; archives with `gpgtar`.
- **Dependencies:** `gpgsm-defs.scm`, `gpgtar`, writable cwd/GNUPGHOME.
- **Integration role:** Setup helper used by environment-cache bootstrap.
- **Risks:** Argument contract is strict; misuse throws explicit error.
- **Study notes:** Encapsulates fixture provisioning into portable artifact.

## FILE: `sources/security/gnupg/tests/cms/shell.scm`
- **Purpose:** Interactive shell into prepared CMS test environment.
- **Important symbols/configuration:** `setup-gpgsm-environment`, `interactive-shell`.
- **Dependencies:** gpgscm runtime + shared defs.
- **Integration role:** Developer debugging aid, not an automated assertion test.
- **Risks:** Can mutate local test state if used carelessly.
- **Study notes:** Useful for reproducing failures manually with preloaded keys/config.

## FILE: `sources/security/gnupg/tests/cms/sign.scm`
- **Purpose:** Round-trip sign/verify tests over sample files and hash algorithms.
- **Important symbols/configuration:** Iterates `all-files` and `(force all-hash-algos)`; uses `--sign --digest-algo`.
- **Dependencies:** Shared defs, gpgsm transaction helpers.
- **Integration role:** Validates signing pipeline and digest algorithm interoperability.
- **Risks:** Coverage depends on runtime hash list; algorithm policy changes can alter expectations.
- **Study notes:** Mirrors `encrypt.scm` style for systematic option coverage.

## FILE: `sources/security/gnupg/tests/cms/skey_g10code_test1.pem`
- **Purpose:** Encrypted PEM private key for `test cert 1`.
- **Important symbols/configuration:** Traditional RSA PEM encrypted with 3DES.
- **Dependencies:** Extra fixture; active tests primarily use S-expression key file instead.
- **Integration role:** Legacy key format coverage.
- **Risks:** Duplicate representation of same identity can create confusion about authoritative key source.
- **Study notes:** Distinguish `skey_*.pem` from `private-keys-v1.d` s-expression workflow.

## FILE: `sources/security/gnupg/tests/cms/sm-sign+verify`
- **Purpose:** Legacy asschk script for sign then verify operations.
- **Important symbols/configuration:** Uses `pipeserver`, `SIGN`, `VERIFY`, status counters `GOODSIG`/`TRUST_FULLY`, and output comparison.
- **Dependencies:** `asschk` DSL runtime and `$GPGSM`.
- **Integration role:** Historical regression script; currently disabled from main run due reliability concerns.
- **Risks:** Old protocol assumptions and environment variability (noted in Makefile comments).
- **Study notes:** Valuable reference for low-level gpgsm server protocol interactions.

## FILE: `sources/security/gnupg/tests/cms/sm-verify`
- **Purpose:** Legacy asschk verification scenarios for good/bad opaque and detached signatures.
- **Important symbols/configuration:** Checks `BADSIG`, `GOODSIG`, `TRUST_FULLY` across multiple fixture files.
- **Dependencies:** asschk DSL, signature fixtures, `$GPGSM`.
- **Integration role:** Earlier verification corpus; largely replaced by gpgscm tests.
- **Risks:** Same reliability issues as other asschk scripts.
- **Study notes:** Contains richer negative-case matrix than current minimal gpgscm verify script.

## FILE: `sources/security/gnupg/tests/cms/text-1.dsig.pem`
- **Purpose:** Detached CMS signed-message fixture for `text-1.txt`.
- **Important symbols/configuration:** `BEGIN SIGNED MESSAGE` blob containing cert and signature structures.
- **Dependencies:** Used in `sm-verify` detached-signature branch.
- **Integration role:** Detached verification compatibility sample.
- **Risks:** Structural corruption from whitespace edits.
- **Study notes:** Pair with raw `text-1.txt` for detached-verify behavior.

## FILE: `sources/security/gnupg/tests/cms/text-1.osig-bad.pem`
- **Purpose:** Tampered opaque signature fixture (explicitly marked in preface text).
- **Important symbols/configuration:** Same style as `text-1.osig.pem` but altered content/signature.
- **Dependencies:** `sm-verify` negative check.
- **Integration role:** Ensures bad signatures are detected (`BADSIG` true, `GOODSIG` false).
- **Risks:** If parser behavior changes, failure mode may shift from badsig to parse error.
- **Study notes:** Keep as canonical integrity-failure vector.

## FILE: `sources/security/gnupg/tests/cms/text-1.osig-badusage.pem`
- **Purpose:** Signature fixture violating keyUsage constraints.
- **Important symbols/configuration:** Preface states misuse (`keyEncipherment`).
- **Dependencies:** Present in tree but not used in shown active scripts.
- **Integration role:** Potential policy-validation test vector.
- **Risks:** Dormant fixture can drift from runtime policy expectations unnoticed.
- **Study notes:** Candidate to add into modern `verify.scm` for keyUsage enforcement coverage.

## FILE: `sources/security/gnupg/tests/cms/text-1.osig.pem`
- **Purpose:** Valid opaque signed-message fixture corresponding to `text-1.txt`.
- **Important symbols/configuration:** CMS signed object with embedded cert chain/signature.
- **Dependencies:** Used in legacy `sm-verify`.
- **Integration role:** Positive baseline for opaque signature verification.
- **Risks:** Time/trust assumptions may require faked time and trustlist.
- **Study notes:** Baseline counterpart to `text-1.osig-bad.pem`.

## FILE: `sources/security/gnupg/tests/cms/text-1.txt`
- **Purpose:** Plaintext source fixture (Monty Python quote) for signing/verification comparisons.
- **Important symbols/configuration:** Exact textual content is assertion target after verify/decrypt.
- **Dependencies:** Used by legacy and modern tests (`all-files`, `sm-verify`).
- **Integration role:** Canonical known plaintext for roundtrip identity checks.
- **Risks:** Any formatting change (tabs/newlines) breaks signature and cmp-based tests.
- **Study notes:** Treat as immutable golden file.

## FILE: `sources/security/gnupg/tests/cms/text-2.osig-bad.pem`
- **Purpose:** Tampered signature-time fixture for negative verification.
- **Important symbols/configuration:** Preface indicates altered signing time.
- **Dependencies:** `sm-verify` negative path.
- **Integration role:** Tests detection of signed-attribute tampering.
- **Risks:** Could fail differently depending on strictness (badsig vs parse/attr error).
- **Study notes:** Complements content-tamper vector with metadata-tamper vector.

## FILE: `sources/security/gnupg/tests/cms/text-2.osig.pem`
- **Purpose:** Valid opaque signed message for `text-2` content.
- **Important symbols/configuration:** Compact CMS signed object.
- **Dependencies:** `sm-verify` positive path without output extraction.
- **Integration role:** Confirms verification succeeds even when caller does not request decoded output.
- **Risks:** Trust/time prerequisites as with other signed fixtures.
- **Study notes:** Exercises alternative verify invocation style.

## FILE: `sources/security/gnupg/tests/cms/text-2.txt`
- **Purpose:** Plaintext quote fixture for secondary content tests.
- **Important symbols/configuration:** Short ASCII text; paired with `text-2.osig*`.
- **Dependencies:** Referenced by legacy verify script.
- **Integration role:** Supports detached/opaque verification scenarios.
- **Risks:** Small file may miss edge conditions covered by larger text fixtures.
- **Study notes:** Useful minimal data point when debugging signature parsing.

## FILE: `sources/security/gnupg/tests/cms/text-3.txt`
- **Purpose:** Additional plaintext quote fixture.
- **Important symbols/configuration:** Simple one-liner text with tab/spacing.
- **Dependencies:** Included in `all-files`/sample corpus.
- **Integration role:** Extra input diversity for encrypt/sign loops.
- **Risks:** Trailing spaces/newline semantics matter for signature identity checks.
- **Study notes:** Keep whitespace stable; it affects deterministic test outcomes.

## FILE: `sources/security/gnupg/tests/cms/verify.scm`
- **Purpose:** gpgscm verification tests for bogus data, valid detached signature, and invalid signature case.
- **Important symbols/configuration:** Creates synthetic 64-byte junk files, inlined `test-sig1`, checks nonzero exit for invalid cases.
- **Dependencies:** `gpgsm-defs.scm`, temporary file helpers, `gpgsm --verify`.
- **Integration role:** Modern minimal verify regression suite replacing much legacy asschk logic.
- **Risks:** Coverage is intentionally narrow versus richer legacy scripts; may miss nuanced status-code regressions.
- **Study notes:** Good starting point to port additional negative vectors (`badusage`, tampered fixtures) into current framework.

