# Research: sources/security/gnutls/tests/suite/ciphersuite/registry-ciphers.xslt

Source group: `group-026738-2c8e93677fd9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [README](/home/sansha/Github/learn_archlinux/sources/security/gnutls/tests/suite/ciphersuite/README)
- **Purpose:** Defines scope of this test suite: verify GnuTLS ciphersuite IDs and Cipher/MAC/KX composition against IANA assignments.
- **Important symbols/config:** No executable symbols; acts as intent metadata.
- **Dependencies:** Human-maintained context only.
- **Integration role:** Serves as the contract for the generator/check scripts in this directory.
- **Risks:** Minimal technically; can drift from actual behavior if scripts evolve without README updates.
- **Study notes:** Use this as the “truth statement” for why `registry-ciphers.js` and `test-ciphers.js` exist.

## [registry-ciphers.js](/home/sansha/Github/learn_archlinux/sources/security/gnutls/tests/suite/ciphersuite/registry-ciphers.js)
- **Purpose:** JS lookup table `registry_ciphersuites` mapping numeric TLS suite IDs to official registry names.
- **Important symbols/config:** Single global object `registry_ciphersuites`; keys are numeric hex literals (e.g., `0xC02F`), values are IANA-style suite strings.
- **Dependencies:** Loaded by Node test runner (`test-ciphers.js`) via `include(...)`.
- **Integration role:** Canonical expected-name database for ID/name validation against generated GnuTLS suite metadata.
- **Risks:** Appears snapshot/generated, not live; can become stale as IANA evolves. Includes legacy/deprecated suites and naming edge cases (e.g., `PSK_DHE` vs `DHE_PSK` forms).
- **Study notes:** Treat this as expected-output fixture, not runtime crypto policy.

## [registry-ciphers.xslt](/home/sansha/Github/learn_archlinux/sources/security/gnutls/tests/suite/ciphersuite/registry-ciphers.xslt)
- **Purpose:** Generates `registry-ciphers.js` from IANA TLS parameters XML.
- **Important symbols/config:**  
  - Template matches `/` and iterates `iana:registry[@id='tls-parameters-4']/iana:record` (cipher-suite registry only).  
  - Regex gate: `^0x[0-9A-Z]{2},0x[0-9A-Z]{2}$` keeps only exact 2-byte point values (skips ranges/unassigned records).  
  - Emits JS literal lines like `0xXXXX: "TLS_..."`.
- **Dependencies:** XSLT 2.0 processor (comment suggests `saxonb-xslt`), IANA namespace correctness, input XML structure.
- **Integration role:** Reproducible bridge from XML registry to test-consumable JS map.
- **Risks:** Fragile to upstream XML schema/format changes; ignores non-point records by design; includes unused variable `xref` (maintenance smell).
- **Study notes:** This is the authoritative generation path for `registry-ciphers.js`.

## [scan-gnutls.sh](/home/sansha/Github/learn_archlinux/sources/security/gnutls/tests/suite/ciphersuite/scan-gnutls.sh)
- **Purpose:** Generates `gnutls-ciphers.js` by extracting and normalizing ciphersuite definitions from GnuTLS C sources.
- **Important symbols/config:**  
  - Environment defaults: `srcdir=.`, `top_builddir=../..`.  
  - Preprocesses `lib/algorithms/ciphersuites.c` with feature defines (`ENABLE_DHE`, `ENABLE_ECDHE`, `ENABLE_PSK`, `ENABLE_ANON`, `ENABLE_SRP`, etc.).  
  - Pipeline (`awk|grep|sed|gawk|sort|cut|column`) builds objects with fields: `id`, `name`, `gnutlsname`, `cipher`, `kx`, `mac`, `min_version`, `min_dtls_version`, `prf`.
- **Dependencies:** `gcc`, GNU `awk/gawk`, GNU `sed`, `head`, `column`, source tree layout and macro names.
- **Integration role:** Produces the GnuTLS-side dataset consumed by `test-ciphers.js` for consistency checks.
- **Risks:** Parsing is text-shape dependent and toolchain-specific (GNU options like `--non-decimal-data`, `-r`, `head -n-1`); can break on source formatting or portability differences.
- **Study notes:** Most brittle part of the flow; failures may indicate parser drift rather than crypto logic errors.

## [test-ciphers.js](/home/sansha/Github/learn_archlinux/sources/security/gnutls/tests/suite/ciphersuite/test-ciphers.js)
- **Purpose:** Node-based validator that cross-checks generated GnuTLS suites against expected naming and IANA ID/name mapping.
- **Important symbols/config:**  
  - `include(path)` uses `fs.readFileSync` + `vm.runInThisContext` to load globals.  
  - Inputs from `builddir/gnutls-ciphers.js` and `srcdir/registry-ciphers.js`.  
  - Validations: internal name composition (`kx/cipher/mac/prf`), index/name equality, registry membership, official-name equality.  
  - Exceptions: TLS 1.3 naming bypass; GOST special-case; known `DHE_PSK`/`PSK_DHE` CCM_8 mismatch tolerance; SALSA20 warned as unofficial.
- **Dependencies:** Node.js runtime, prior generation of both JS data files.
- **Integration role:** Final gate asserting that GnuTLS ciphersuite metadata aligns with registry semantics.
- **Risks:** Stops on first hard failure (`process.exit(1)`), so multi-error diagnosis is limited; global-script loading via VM is legacy-style and non-modular.
- **Study notes:** Best place to understand expected invariants and tolerated historical naming quirks.

## [tls-parameters.xml](/home/sansha/Github/learn_archlinux/sources/security/gnutls/tests/suite/ciphersuite/tls-parameters.xml)
- **Purpose:** Local snapshot of IANA TLS parameters registry XML used as transform input.
- **Important symbols/config:**  
  - Root namespace `https://www.iana.org/assignments`.  
  - Includes many registries; ciphersuite generation specifically depends on `registry id="tls-parameters-4"`.  
  - Snapshot metadata shows `<updated>2013-10-03</updated>`.
- **Dependencies:** XSLT tooling and namespace-aware selection.
- **Integration role:** Offline/stable registry source for deterministic test fixtures.
- **Risks:** Stale relative to modern TLS registrations; broad file scope means most content is irrelevant to this test and can distract maintenance.
- **Study notes:** For this suite, only a subset (cipher-suite registry records with exact `0xNN,0xNN` values) is consumed by the XSLT.

