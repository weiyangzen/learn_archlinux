# Research: sources/security/gnupg/tests/pkits/private-certificate-extensions

Source group: `group-026507-b153d552f527`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/gnupg/tests/pkits/ChangeLog-2011`
- **Purpose:** Historical maintenance record for PKITS test suite changes through 2011.
- **Important symbols/configuration:** Notes switch on **2011-12-01** from hand-maintained ChangeLogs to Git log generated at `make dist`; records addition of PKITS 4.1–4.16 scripts and `/bin/pwd` environment hardening.
- **Dependencies:** References `Makefile.am`, `inittests`, `common.sh`, and PKITS data packaging.
- **Integration role:** Documents why many test scripts exist as placeholders and why test data distribution policy changed.
- **Risks:** Historical file is stale by design post-2011; relying on it for current behavior is misleading.
- **Study notes:** Use Git history for post-2011 evolution; treat this file as migration context only.

## `sources/security/gnupg/tests/pkits/Makefile.am`
- **Purpose:** Automake definition for PKITS test setup/cleanup and ad-hoc test execution.
- **Important symbols/configuration:** `TESTS_ENVIRONMENT` sets `GNUPGHOME=/bin/pwd`, unsets agent use via empty `GPG_AGENT_INFO`, sets `GNUPG_IN_TEST_SUITE=fact`; `testscripts` enumerates PKITS scripts; `run-all-tests` runs each and treats exit `77` as skip.
- **Dependencies:** `inittests`, `common.sh`, all listed test scripts, Automake toolchain.
- **Integration role:** Primary orchestration point; ensures environment consistency before running per-feature scripts.
- **Risks:** `TESTS =` is empty, so default `make check` may not run these as Automake TESTS unless invoked via local targets; potential CI coverage gap.
- **Study notes:** Verify how top-level `make check` wires into `all-local`/`run-all-tests` in parent makefiles.

## `sources/security/gnupg/tests/pkits/README`
- **Purpose:** Human-facing guide to PKITS dataset origin, file layout, and execution modes.
- **Important symbols/configuration:** Dataset source date (`2006-05-02`), password for `.p12` files (`password`), `make run-all-tests` behavior, `.log` output convention.
- **Dependencies:** Assumes presence of `PKITS_data.tar.bz2` and listed scripts.
- **Integration role:** Operational doc for running suite outside full build flow.
- **Risks:** Source URL and data snapshot are old; doc may not reflect later behavior or missing implementations.
- **Study notes:** Useful for understanding intent/scope mapping from PKITS section numbers to scripts.

## `sources/security/gnupg/tests/pkits/basic-certificate-revocation`
- **Purpose:** Intended PKITS 4.4 entrypoint.
- **Important symbols/configuration:** Sets `section=4.4`, `description`, logs start, immediately calls `final_result`.
- **Dependencies:** `common.sh` only.
- **Integration role:** Placeholder script included in batch runs.
- **Risks:** No test logic; yields “all tests passed” with zero assertions.
- **Study notes:** Coverage for revocation behavior is currently absent here.

## `sources/security/gnupg/tests/pkits/certificate-policies`
- **Purpose:** Intended PKITS 4.8 entrypoint.
- **Important symbols/configuration:** `section=4.8`, description, `final_result` only.
- **Dependencies:** `common.sh`.
- **Integration role:** Placeholder in `testscripts`.
- **Risks:** False confidence from pass-without-tests.
- **Study notes:** Policy validation largely delegated to bulk import data tests, not dedicated cases here.

## `sources/security/gnupg/tests/pkits/common.sh`
- **Purpose:** Shared harness for PKITS scripts: environment checks, reporting, status accounting, cert import helpers.
- **Important symbols/configuration:** Locale reset; `GPGSM`, `SCRATCH`, `MYTIME=20080508T120000`; gate checks for `GNUPGHOME` and unset `GPG_AGENT_INFO`; skip (`77`) when `PKITS_data.tar.bz2` absent; APIs `start_test/end_test`, `need_cert`, `need_crl`, `set_status`, `final_result`.
- **Dependencies:** Shell utilities (`awk`, `sed`, `expr`, `grep`), `gpgsm`, PKITS data layout.
- **Integration role:** Core contract all test scripts depend on for consistent execution semantics/logging.
- **Risks:** `need_crl` is a no-op (revocation signals untested); `final_result` prints `$unsupported_count` though counter is `skip_count` (reporting bug); `set -e` can make unguarded command failures brittle.
- **Study notes:** Understanding this file is prerequisite for interpreting every script’s pass/fail behavior.

## `sources/security/gnupg/tests/pkits/delta-crls`
- **Purpose:** Intended PKITS 4.15 entrypoint.
- **Important symbols/configuration:** Only metadata + `final_result`.
- **Dependencies:** `common.sh`.
- **Integration role:** Registered placeholder.
- **Risks:** No delta-CRL assertions despite topic being security-critical.
- **Study notes:** Actual delta-CRL signal appears only indirectly in `import-all-certs(.data)` expectations.

## `sources/security/gnupg/tests/pkits/distribution-points`
- **Purpose:** Intended PKITS 4.14 entrypoint.
- **Important symbols/configuration:** Metadata + `final_result`.
- **Dependencies:** `common.sh`.
- **Integration role:** Placeholder script.
- **Risks:** Distribution point processing not directly exercised here.
- **Study notes:** Cross-check with certificates named `distributionPoint*` in data file for indirect coverage.

## `sources/security/gnupg/tests/pkits/import-all-certs`
- **Purpose:** Bulk certificate import expectation test across PKITS corpus.
- **Important symbols/configuration:** Reads `import-all-certs.data` rows (`flag dummy section name`), imports `certs/$name`, maps `p/f/?/u` to pass/fail/unresolved/skip.
- **Dependencies:** `common.sh`, `gpgsm`, PKITS cert files, `import-all-certs.data`.
- **Integration role:** Broad regression sweep for parser/import acceptance behavior.
- **Risks:** Import-only semantics do not prove chain validation correctness; relies heavily on correctness of static flag table.
- **Study notes:** Good baseline for parser compatibility drift over time.

## `sources/security/gnupg/tests/pkits/import-all-certs.data`
- **Purpose:** Large expectation manifest for import and validation outcomes per PKITS certificate.
- **Important symbols/configuration:** Column 1 = import expectation, column 2 = validation expectation, column 3 = PKITS section, column 4 = certificate filename; includes inline rationale comments for unsupported/unknown cases.
- **Dependencies:** Consumed by `import-all-certs` and `validate-all-certs`; requires matching files in `certs/`.
- **Integration role:** Central oracle driving bulk coverage and known exceptions.
- **Risks:** Manual oracle can drift from `gpgsm` behavior; many `?`/`u` entries encode unresolved gaps.
- **Study notes:** High-value artifact for mapping unsupported X.509 features and historical bug pockets.

## `sources/security/gnupg/tests/pkits/inhibit-any-policy`
- **Purpose:** Intended PKITS 4.12 entrypoint.
- **Important symbols/configuration:** Metadata only, no test bodies.
- **Dependencies:** `common.sh`.
- **Integration role:** Placeholder in suite.
- **Risks:** No direct coverage for `inhibitAnyPolicy` path-processing rules.
- **Study notes:** Related expectations exist in data file but not scenario-driven script tests.

## `sources/security/gnupg/tests/pkits/inhibit-policy-mapping`
- **Purpose:** Intended PKITS 4.11 entrypoint.
- **Important symbols/configuration:** Metadata + `final_result`.
- **Dependencies:** `common.sh`.
- **Integration role:** Placeholder.
- **Risks:** Policy-mapping inhibition behavior untested in dedicated workflow.
- **Study notes:** Investigate unresolved entries in data file for this feature area.

## `sources/security/gnupg/tests/pkits/inittests`
- **Purpose:** Initializes/cleans PKITS test workspace and writes local `gpgsm`/agent/trust config.
- **Important symbols/configuration:** `--clean` removes generated dirs/files; unpacks `PKITS_data.tar.bz2` if present; emits `gpgsm.conf` (`disable-crl-checks`, `disable-dirmngr`, `no-common-certs-import`), `policies.txt`, `gpg-agent.conf`, `trustlist.txt`; enforces `GNUPGHOME=/bin/pwd` and unset `GPG_AGENT_INFO`.
- **Dependencies:** `bunzip2`, `tar`, shell coreutils, local agent path `../../agent/gpg-agent`.
- **Integration role:** Required precondition for all PKITS scripts (`inittests.stamp`, `clean-local`, `run-all-tests`).
- **Risks:** Disabled CRL/dirmngr weakens realism for revocation/network path tests; unpack is conditional so missing data silently yields later skips.
- **Study notes:** This script defines the effective security model under test more than individual test files do.

## `sources/security/gnupg/tests/pkits/key-usage`
- **Purpose:** Intended PKITS 4.7 entrypoint.
- **Important symbols/configuration:** Metadata; no test bodies.
- **Dependencies:** `common.sh`.
- **Integration role:** Placeholder.
- **Risks:** KeyUsage extension behavior not directly asserted.
- **Study notes:** Only bulk manifest tests currently touch relevant certs.

## `sources/security/gnupg/tests/pkits/name-constraints`
- **Purpose:** Intended PKITS 4.13 entrypoint.
- **Important symbols/configuration:** Metadata + immediate `final_result`.
- **Dependencies:** `common.sh`.
- **Integration role:** Placeholder.
- **Risks:** NameConstraints path enforcement not scenario-tested here.
- **Study notes:** Data file contains many NameConstraints vectors and unresolved edge cases worth prioritizing.

## `sources/security/gnupg/tests/pkits/policy-mappings`
- **Purpose:** Intended PKITS 4.10 entrypoint.
- **Important symbols/configuration:** Metadata only.
- **Dependencies:** `common.sh`.
- **Integration role:** Placeholder.
- **Risks:** Dedicated policy mapping logic remains unimplemented in script form.
- **Study notes:** Bulk validation table contains some “unknown reason bad signature” notes in this family.

## `sources/security/gnupg/tests/pkits/private-certificate-extensions`
- **Purpose:** Intended PKITS 4.16 entrypoint.
- **Important symbols/configuration:** Metadata + `final_result`.
- **Dependencies:** `common.sh`.
- **Integration role:** Placeholder.
- **Risks:** No direct checks for private/unknown extension handling.
- **Study notes:** Should be paired with targeted cert imports/verify assertions to be meaningful.

## `sources/security/gnupg/tests/pkits/require-explicit-policy`
- **Purpose:** Intended PKITS 4.9 entrypoint.
- **Important symbols/configuration:** Metadata only.
- **Dependencies:** `common.sh`.
- **Integration role:** Placeholder.
- **Risks:** Explicit policy requirement transitions not directly tested.
- **Study notes:** Some related paths are marked unresolved in `import-all-certs.data`.

## `sources/security/gnupg/tests/pkits/runtest`
- **Purpose:** Minimal launcher helper for scripts with/without execute bit.
- **Important symbols/configuration:** `exec $1 $2` if executable else `exec sh $1 $2`.
- **Dependencies:** POSIX shell.
- **Integration role:** Compatibility shim for test invocation in diverse environments.
- **Risks:** Only forwards first two args; extra parameters are dropped.
- **Study notes:** Simple but can truncate argument lists if callers ever pass more than one optional parameter.

## `sources/security/gnupg/tests/pkits/signature-verification`
- **Purpose:** Implements substantive PKITS 4.1 tests for signature-chain scenarios.
- **Important symbols/configuration:** Uses `start_test/end_test`, `clean_homedir`, `need_cert/need_crl`; verifies chain state via `--with-colons --with-validation --list-key`; verifies signed mail via `gpgsm --verify --assume-base64 --status-fd 1` and `grep TRUST_*`; marks 4.1.5/4.1.6 as `nys`.
- **Dependencies:** `common.sh`, `gpgsm`, PKITS certs/CRLs, `smime/*.eml`, shell tools (`awk`, `grep`, `sed`).
- **Integration role:** Main concrete, scenario-level test file in this group; validates both cert import state and S/MIME trust results.
- **Risks:** Depends on `need_crl` which is currently no-op; some logic around parsed `crt` status is brittle and format-coupled.
- **Study notes:** Best reference for how to author the missing section scripts.

## `sources/security/gnupg/tests/pkits/validate-all-certs`
- **Purpose:** Bulk import+validation sweep over PKITS corpus.
- **Important symbols/configuration:** Reads second expectation flag from data file (`dummy flag section name`), runs `gpgsm --import --with-validation --disable-crl-checks certs/$name`, maps `p/f/?/u`.
- **Dependencies:** `common.sh`, `gpgsm`, `import-all-certs.data`, cert corpus.
- **Integration role:** Complements import-only test by adding path validation phase.
- **Risks:** Explicit `--disable-crl-checks` weakens revocation signal; per-cert isolated validation may miss multi-cert path interactions.
- **Study notes:** Useful for broad compatibility deltas, less strong for full RFC path-processing semantics.

## `sources/security/gnupg/tests/pkits/validity-periods`
- **Purpose:** PKITS 4.2 validity-date tests; partially implemented.
- **Important symbols/configuration:** Implements 4.2.1 with `--faked-system-time $MYTIME`, cert load/validation checks, and signed-message verification; test stubs 4.2.2–4.2.8 are documented but not implemented.
- **Dependencies:** `common.sh`, `gpgsm`, PKITS cert/CRL/smime files, `tee/grep/sed/awk`.
- **Integration role:** Demonstrates date-bound validation approach; template for remaining temporal tests.
- **Risks:** In 4.2.1, unconditional `set_status fail` after conditional block appears to force failure even after pass logic; large unimplemented surface.
- **Study notes:** Priority candidate for fixing control-flow bug and filling stubs, since date handling is security-sensitive.

## `sources/security/gnupg/tests/pkits/verifying-basic-constraints`
- **Purpose:** Intended PKITS 4.6 entrypoint.
- **Important symbols/configuration:** Metadata + `final_result`.
- **Dependencies:** `common.sh`.
- **Integration role:** Placeholder.
- **Risks:** No direct coverage for BasicConstraints handling.
- **Study notes:** Should mirror style of `signature-verification` once implemented.

## `sources/security/gnupg/tests/pkits/verifying-name-chaining`
- **Purpose:** Intended PKITS 4.3 entrypoint.
- **Important symbols/configuration:** Metadata only.
- **Dependencies:** `common.sh`.
- **Integration role:** Placeholder script in batch list.
- **Risks:** Name chaining correctness not tested via explicit scenarios.
- **Study notes:** Existing data entries include relevant vectors but lack narrative test procedures.

## `sources/security/gnupg/tests/pkits/verifying-paths-self-issued`
- **Purpose:** Intended PKITS 4.5 entrypoint.
- **Important symbols/configuration:** Metadata + `final_result`.
- **Dependencies:** `common.sh`.
- **Integration role:** Placeholder.
- **Risks:** Self-issued path handling gaps remain hidden by pass-without-tests behavior.
- **Study notes:** Correlate with numerous self-issued unresolved entries in manifest for implementation targets.

