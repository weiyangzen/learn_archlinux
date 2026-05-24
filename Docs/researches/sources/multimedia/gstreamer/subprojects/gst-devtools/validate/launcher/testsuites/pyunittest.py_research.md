# Research: sources/multimedia/gstreamer/subprojects/gst-devtools/validate/launcher/testsuites/pyunittest.py

Source group: `group-023774-61bd2abbc5b3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-devtools/validate/launcher/testsuites/check.py`

- **Purpose**: Defines the `check` testsuite policy for the gst-validate launcher, mainly by configuring skip/blacklist behavior and known expected failures for GStreamer C/unit tests.
- **Important symbols/configuration**:
  - `TEST_MANAGER = "check"`: suite identifier.
  - `KNOWN_NOT_LEAKY`: regex shortcut used when `options.gst_check_leak_trace_testnames == 'known-not-leaky'`.
  - `LONG_VALGRIND_TESTS`: heavy tests skipped when running valgrind and long-test allowance is low.
  - `VALGRIND_BLACKLIST`: valgrind-specific exclusions (driver leaks, flaky races, known unresolved issues).
  - `BLACKLIST`: default exclusions for flaky/broken tests in regular runs.
  - `CI_BLACKLIST`: CI-only extra skip list gated by `CI_COMMIT_SHA`.
  - `KNOWN_ISSUES`: structured expected-failure map keyed by issue URL; supports `max_retries`, returncode/timeout expectations, and validate issue metadata.
  - `setup_tests(test_manager, options)`: central wiring logic.
- **Dependencies**:
  - `launcher.utils` for `utils.LONG_TEST`.
  - `os.environ` for CI detection.
  - External `test_manager` API: `set_default_blacklist`, `add_expected_issues`, `register_tests`.
  - External `options` contract: `valgrind`, `long_limit`, `gst_check_leak_trace_testnames`.
- **Integration role**:
  - Acts as policy layer between launcher runtime options/environment and actual test registration.
  - Encodes operational stability decisions (what to skip, what to treat as known intermittent/problematic) without changing test binaries themselves.
- **Risks**:
  - Regex overreach can unintentionally suppress valid tests.
  - Stale issue links/comments may hide fixed regressions.
  - Blacklist stacking semantics depend on `test_manager.set_default_blacklist` behavior; if it overwrites instead of appending, earlier lists could be lost.
  - Large hardcoded policy surface is maintenance-heavy and easy to drift from real test health.
- **Study notes**:
  - Verify `set_default_blacklist` merge semantics in launcher core first.
  - Audit entries marked `[FIXME -- SHOULD BE FIXED]` and `?` regularly.
  - Treat `KNOWN_ISSUES` as a schema contract; changes in expected-issue matching logic can silently alter outcomes.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-devtools/validate/launcher/testsuites/meson.build`

- **Purpose**: Installs testsuite descriptors into launcher runtime data directory.
- **Important symbols/configuration**:
  - `install_data(sources: ['check.py', 'pyunittest.py'], install_dir: _launcherdir + '/testsuites')`.
- **Dependencies**:
  - Meson variable `_launcherdir` defined elsewhere.
  - Files `check.py` and `pyunittest.py` must exist and remain named as listed.
- **Integration role**:
  - Build/install bridge that makes the Python testsuite modules discoverable at runtime.
- **Risks**:
  - Renaming/moving suite files without updating this list breaks installation/discovery.
  - `_launcherdir` misconfiguration causes runtime missing-testsuite failures.
- **Study notes**:
  - Confirm launcher module-loading path aligns with installed `testsuites` directory.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-devtools/validate/launcher/testsuites/pyunittest.py`

- **Purpose**: Minimal testsuite adapter for Python unit tests driven by external config.
- **Important symbols/configuration**:
  - `TEST_MANAGER = "pyunittest"`.
  - `setup_tests(test_manager, options)` calls `test_manager.list_tests()` then returns `True`.
- **Dependencies**:
  - External `test_manager` method `list_tests()`.
  - No direct use of `options` in current implementation.
- **Integration role**:
  - Provides a lightweight registration hook so launcher can enumerate/run Python unittest-based cases.
- **Risks**:
  - Very thin wrapper means behavior is almost entirely delegated; failures in discovery/config won’t be contextualized here.
  - Unused `options` implies no local toggles for filtering/blacklisting unlike `check.py`.
- **Study notes**:
  - If feature parity with `check.py` is needed (blacklists, expected issues), this is the extension point.
  - Confirm where “external configuration” is sourced since this file itself does not define it.

