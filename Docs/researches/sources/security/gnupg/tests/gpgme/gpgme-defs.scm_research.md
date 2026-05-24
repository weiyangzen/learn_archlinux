# Research: sources/security/gnupg/tests/gpgme/gpgme-defs.scm

Source group: `group-026493-2643cc883698`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/gnupg/tests/gpgme/Makefile.am`
- **Purpose:** Defines how the GnuPG-side GPGME integration tests are invoked (`xcheck`) and which runtime/build prerequisites must exist first.
- **Important symbols/config:** `required_pgms`, `TESTS_ENVIRONMENT` (notably `GNUPG_BUILD_ROOT`, `GNUPG_IN_TEST_SUITE`, `GPGSCM_PATH`), custom `check: xcheck`, `EXTRA_DIST`, `CLEANFILES`.
- **Dependencies:** Built binaries from `g10`, `agent`, `tools`, and `tests/gpgscm`; Scheme test runner `run-tests.scm`.
- **Integration role:** Bridges automake and the Scheme-based test harness, ensuring tests run against build-tree binaries and expected environment variables.
- **Risks:** Relies on a workaround that avoids Automake `TESTS`; if upstream automake behavior changes, this custom flow is fragile. Environment/path assumptions are strong and can cause silent skips or mis-execution.
- **Study notes:** Key entrypoint is `xcheck`, not standard `TESTS`. Track how `GNUPG_IN_TEST_SUITE`/`GNUPG_BUILD_ROOT` are consumed by loaded Scheme defs.

## `sources/security/gnupg/tests/gpgme/all-tests.scm`
- **Purpose:** Discovers and materializes the full test list by parsing GPGME makefiles and wrapping each test with common setup.
- **Important symbols/config:** `expander`, `parse`, `setup-c`, `setup-py`, `compiled?`, `have-gpgme?`, `run-python-tests?`.
- **Dependencies:** `gpgme-defs.scm`, `makefile.scm`, parsed `Makefile.am` keys (`c_tests`, `py_tests`, `TESTS`), wrapper `wrap.scm`, setup script `setup.scm`.
- **Integration role:** Central test enumeration layer; converts makefile declarations into `test::scm` invocations with per-language setup and executable/source path resolution.
- **Risks:** Parsing logic depends on makefile variable naming and structure; makefile format drift can break discovery. Win32 branch handling is special-cased and easy to regress.
- **Study notes:** `compiled?` decides source-tree vs build-tree resolution; this is critical for mixed interpreted/compiled test sets.

## `sources/security/gnupg/tests/gpgme/gpgme-defs.scm`
- **Purpose:** Provides shared GPGME test environment primitives: locating GPGME trees, validating prerequisites, preparing GNUPGHOME contents, and Python-test capability detection.
- **Important symbols/config:** `gpgme-srcdir`, `gpgme-builddir`, `have-gpgme?`, `create-gpgmehome`, `setup-gpgme-environment`, `python`, `run-python-tests?`; env vars `PINENTRY_USER_DATA`, `PATH`.
- **Dependencies:** Base OpenPGP test defs (`tests/openpgp/defs.scm`), tools (`gpg`, `gpg-agent`, `gpgtar`, `pinentry`), key material under GPGME test directories.
- **Integration role:** Shared foundation loaded by `all-tests.scm`, `setup.scm`, and `wrap.scm`; ensures tests execute with build-tree GnuPG components and expected keyring/trust state.
- **Risks:** Hardcoded key fingerprints/files and trust setup are brittle to fixture changes. `setup-gpgme-environment` calls `create-gpgme-gpghome` while this file defines `create-gpgmehome`; correctness depends on external alias/definition.
- **Study notes:** Environment validation intentionally returns skip behavior via `have-gpgme?`; this controls whether the entire GPGME suite is materialized.

## `sources/security/gnupg/tests/gpgme/run-tests.scm`
- **Purpose:** Minimal suite entrypoint that loads and runs all tests under `tests/gpgme`.
- **Important symbols/config:** Single call `run-tests (load-tests "tests" "gpgme")`.
- **Dependencies:** gpgscm framework’s `run-tests`/`load-tests` and the test loader files in this directory.
- **Integration role:** Invoked from `Makefile.am` (`xcheck`) as the top-level Scheme script for this suite.
- **Risks:** Very thin wrapper; failures are mostly from downstream loaders/setup, so debugging requires tracing into loaded files.
- **Study notes:** Treat as dispatcher only; substantive behavior lives in `all-tests.scm`, `setup.scm`, and `wrap.scm`.

## `sources/security/gnupg/tests/gpgme/setup.scm`
- **Purpose:** Creates a tarball snapshot of a prepared GPGME test home/environment for reuse.
- **Important symbols/config:** `--create-tarball` flag parsing, component parsing after `--`, `with-temporary-working-directory`, `GNUPGHOME`, `gpgtar --create`.
- **Dependencies:** `gpgme-defs.scm` (`create-gpgmehome`, agent lifecycle), `gpgtar`.
- **Integration role:** Prepares portable environment artifacts used by the test harness setup path.
- **Risks:** Strict argument expectations cause hard errors if invocation format differs. Behavior assumes component paths map to known test fixture layout.
- **Study notes:** Sequence matters: create home, stop agent, then tar current temp directory.

## `sources/security/gnupg/tests/gpgme/wrap.scm`
- **Purpose:** Per-test wrapper that initializes environment, handles language-specific launch behavior, and executes/skips a concrete test binary/script.
- **Important symbols/config:** `--executable` parsing, `setup-gpgme-environment`, exported env (`top_srcdir`, `srcdir`, etc.), `run` dispatch for `.py`, `LD_LIBRARY_PATH` augmentation, special-case for `t-keylist`.
- **Dependencies:** `gpgme-defs.scm`, resolved test executable path, Python harness `lang/python/tests/run-tests.py`, GPG import fixtures.
- **Integration role:** Final execution adapter used by entries generated in `all-tests.scm`; normalizes runtime env across C/Qt/Python tests.
- **Risks:** Python execution depends on interpreter discovery and shared-library path correctness. Special-casing `t-keylist` introduces ordering/data coupling to import state.
- **Study notes:** Exit code `77` is used as skip semantics when Python interpreter is unavailable; missing built executable also results in explicit skip.

