# Research: sources/security/gnutls/tests/nist-pkits/pkits_test_list_generator.patch

Source group: `group-026723-9a692043a9a0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/gnutls/tests/nist-pkits/README`
- **Purpose:** Describes how GnuTLS reuses NIST PKITS artifacts for X.509 path-validation-related self-tests, including parsing of cert/CRL/PKCS#12/S/MIME data and optional HTML matrix generation.
- **Important symbols/config:** External files and checksums (`PKITS_data.zip`, `PKITS.pdf`, `pkits_test_list_generator.tgz`), fixed PKCS#12 password (`password`), scripts (`pkits`, `pkits_crt`, `pkits_crl`, `pkits_pkcs12`, `pkits_smime`, `pkits_test`, `gnutls_test_entry`, `build-chain`).
- **Dependencies:** NIST PKITS bundle, `certtool`, unzip/tar/build toolchain, GTK/Glade tooling for generator UI.
- **Integration role:** Acts as the operator guide and contract for this test subdirectory.
- **Risks:** Upstream artifacts not distributed due to unclear license; test reproducibility depends on manually obtained third-party files.
- **Study notes:** Distinguishes “format parsing sanity checks” from deeper chain-validation matrix generation.

## `sources/security/gnutls/tests/nist-pkits/build-chain`
- **Purpose:** Perl helper that walks issuer links by matching AKI from one cert against SKI values indexed from all certs.
- **Important symbols/config:** Args: `certdir`, `certfile`; cache file `certinfo.txt`; AKI regex extraction; `certtool --inder -i`.
- **Dependencies:** Perl, `certtool`, shell utilities (`grep`, `tail`, `cat`), cert corpus in `certdir`.
- **Integration role:** Called by `gnutls_test_entry` to derive chain material from an EE cert.
- **Risks:** Infinite `do...while (1)` with no explicit trust-anchor stop; hard failure if AKI/issuer not found; shell command composition is fragile.
- **Study notes:** Logic assumes AKI/SKI continuity in NIST cert set and relies on generated `certinfo.txt` side cache.

## `sources/security/gnutls/tests/nist-pkits/gnutls-nist-tests.html`
- **Purpose:** Snapshot report of PKITS expected vs actual outcomes for one GnuTLS run profile.
- **Important symbols/config:** HTML matrix with `Expected Result`/`Actual Result`, color coding (`green` success/reject, `red` unexpected success), gray/italic skipped tests.
- **Dependencies:** Produced by patched PKITS generator + `gnutls_test_entry`.
- **Integration role:** Human-readable compliance gap artifact, not executable test logic.
- **Risks:** Static, stale output; does not enforce CI pass/fail by itself.
- **Study notes:** Large number of `Unexpected success` entries indicates permissive behavior vs strict PKITS expectations in several policy/constraint areas.

## `sources/security/gnutls/tests/nist-pkits/gnutls_test_entry`
- **Purpose:** Executes one test entry: build chain, run cert verification, emit HTML fragment for result cell.
- **Important symbols/config:** Positional args `TITLE`, `EECERT`, `RESULT`; temp files `chain.pem`, `output.txt`; result mapping via `Verification output:` text grep.
- **Dependencies:** `build-chain`, `certtool`, POSIX shell tools.
- **Integration role:** Invoked by patched generator C code for each PKITS row.
- **Risks:** Result semantics are implicit (`RESULT=0` expects success, `1` expects reject); grep-based parsing is brittle to output format changes.
- **Study notes:** Produces HTML `<font>` snippets directly, tightly coupling test logic to report presentation.

## `sources/security/gnutls/tests/nist-pkits/pkits`
- **Purpose:** Top-level runner for four PKITS format-parsing smoke tests.
- **Important symbols/config:** `set -e`; `srcdir` override; sequential calls to `pkits_crt`, `pkits_crl`, `pkits_pkcs12`, `pkits_smime`.
- **Dependencies:** Shell + downstream scripts and certtool binary.
- **Integration role:** Simple orchestrator entry point for this sub-suite.
- **Risks:** Fails fast on first script error due to `set -e`; no summary beyond script outputs.
- **Study notes:** Focuses on parser robustness, not full PKIX behavioral compliance.

## `sources/security/gnutls/tests/nist-pkits/pkits_crl`
- **Purpose:** Verifies every PKITS CRL can be parsed by certtool.
- **Important symbols/config:** `CERTTOOL` env override (default `../../src/certtool${EXEEXT}`); auto-unzip if `crls/` absent; loop over `crls/*`.
- **Dependencies:** `unzip`, certtool `--crl-info --inder`.
- **Integration role:** One quarter of parsing smoke coverage in `pkits`.
- **Risks:** Writes fixed temp file `out`; assumes zip extraction layout and local write permissions.
- **Study notes:** Exit code aggregates failures via `ret` instead of failing first bad CRL.

## `sources/security/gnutls/tests/nist-pkits/pkits_crt`
- **Purpose:** Verifies every PKITS certificate can be parsed.
- **Important symbols/config:** Same pattern as CRL script, with `--certificate-info --inder`.
- **Dependencies:** `unzip`, certtool.
- **Integration role:** Certificate parser coverage in umbrella `pkits` run.
- **Risks:** Same temp-file/dir-layout assumptions as sibling scripts.
- **Study notes:** Pure parse validation; no chain semantics checked here.

## `sources/security/gnutls/tests/nist-pkits/pkits_pkcs12`
- **Purpose:** Verifies PKCS#12 blobs parse with known password.
- **Important symbols/config:** `--p12-info --inder --password password`; auto-unzip if `pkcs12/` missing.
- **Dependencies:** certtool PKCS#12 support, unzip.
- **Integration role:** Container-format coverage in `pkits`.
- **Risks:** Hard-coded password from NIST bundle; same temp file handling and extraction assumptions.
- **Study notes:** Confirms decoding/structure parsing, not key material trust semantics.

## `sources/security/gnutls/tests/nist-pkits/pkits_smime`
- **Purpose:** Verifies S/MIME samples convert to PKCS#7 and resulting PKCS#7 parses.
- **Important symbols/config:** `--smime-to-p7` then `--p7-info`; temp files `out`, `out2`.
- **Dependencies:** certtool S/MIME + PKCS#7 functionality, unzip.
- **Integration role:** Messaging/container parsing coverage in `pkits`.
- **Risks:** Two-step pipeline with shared temp filenames; potential clobbering if parallelized.
- **Study notes:** Broadens coverage beyond cert/CRL to signed-message container handling.

## `sources/security/gnutls/tests/nist-pkits/pkits_test`
- **Purpose:** Builds and launches upstream PKITS HTML test-list generator (patched) for interactive matrix production.
- **Important symbols/config:** `#!/bin/sh -x`, `set -e`, conditional unpack/patch of `pkits_test_list_generator`, `make -C .../src`, then run GUI binary.
- **Dependencies:** `tar`, `patch`, `make`, compiler toolchain, GTK2 dev libs/runtime.
- **Integration role:** Bridge from NIST generator UI to GnuTLS-specific per-test execution path.
- **Risks:** Interactive GUI step limits automation; patch/apply state can drift across reruns.
- **Study notes:** Unlike `pkits`, this path targets behavioral validation reporting.

## `sources/security/gnutls/tests/nist-pkits/pkits_test_list_generator.patch`
- **Purpose:** Adapts upstream generator build and injects GnuTLS execution hook into HTML row rendering.
- **Important symbols/config:** Makefile switches from `gtk-config` to `pkg-config`; `generate_html.c::print_test_entry()` now runs `./gnutls_test_entry ... > out.txt` and inlines output.
- **Dependencies:** GTK2 pkg-config packages (`gtk+-2.0`, `gdk-2.0`, `atk`), local `gnutls_test_entry`.
- **Integration role:** Critical glue that turns static NIST test definitions into GnuTLS-evaluated HTML results.
- **Risks:** `system()` command string built from test metadata (quoting/injection fragility); fixed `cmd[1024]` truncation risk; temp file `out.txt` reuse.
- **Study notes:** Patch is the key customization point enabling per-row runtime verdict insertion.

