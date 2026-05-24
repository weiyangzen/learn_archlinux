# Research: sources/desktop/glib/tests/check-missing-install-tag.py

Source group: `group-010002-b0b65e2e9c70`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/glib/tests/black.sh`
- **Purpose:** TAP-wrapped lint entrypoint for `black` formatting checks on tracked Python files.
- **Important symbols/configuration:** sets `TEST_NAME=black`; `TEST_REQUIRES_TOOLS="black git"`; `run_lint()` runs `black --diff --check` over `git ls-files '*.py' 'tests/lib/*.py.in'`.
- **Dependencies:** `bash`, `black`, `git`, and shared harness `tests/lint-common.sh`; optional `G_TEST_SRCDIR` env override.
- **Integration role:** delegates execution flow, skip/error policy, and TAP result emission to `lint-common.sh`.
- **Risks:** relies on shell word-splitting for file list; behavior depends on git checkout contents; non-git environments are skipped.
- **Study notes:** pattern mirrors `flake8.sh`/`shellcheck.sh`; reusable template for adding new lint tools.

### `sources/desktop/glib/tests/check-missing-install-tag.py`
- **Purpose:** validates Meson install plan metadata to ensure every installed file has a non-empty `tag`.
- **Important symbols/configuration:** reads `meson-info/intro-install_plan.json`; tracks `count`/`bad`; emits TAP v13 lines (`ok`/`not ok`, plan line).
- **Dependencies:** Python 3 stdlib (`argparse`, `json`, `pathlib`); expects Meson-generated JSON structure with `destination` and `tag`.
- **Integration role:** standalone lint-style Meson test (only when not building as subproject).
- **Risks:** hard-fails if JSON file missing/malformed; assumes install-plan schema shape and truthy `info["tag"]`.
- **Study notes:** returns process code aligned with TAP status (`0` success, `1` violations).

### `sources/desktop/glib/tests/flake8.sh`
- **Purpose:** TAP-wrapped static analysis for Python style/quality via `flake8`.
- **Important symbols/configuration:** `TEST_NAME=flake8`; `TEST_REQUIRES_TOOLS="flake8 git"`; ignores formatting-centric warning families (`E*`, `W*`) because `black` owns formatting; `--max-line-length=88`.
- **Dependencies:** `bash`, `flake8`, `git`, `lint-common.sh`.
- **Integration role:** complements `black` by focusing on non-format lint checks in the same shared TAP harness.
- **Risks:** ignore list may hide some style issues; uses git-tracked file set only.
- **Study notes:** separation of concerns (`black` formatting vs `flake8` semantics/style) is explicit in comments and flags.

### `sources/desktop/glib/tests/lint-common.sh`
- **Purpose:** shared TAP harness for lint shell scripts.
- **Important symbols/configuration:** `skip_all()` emits TAP skip plan; `main()` checks tools from `TEST_REQUIRES_TOOLS`, detects if `git` is required, enforces git checkout presence, calls `run_lint`, and gates failures via `LINT_WARNINGS_ARE_ERRORS`.
- **Dependencies:** `bash`; caller-provided `run_lint`; caller-provided `TEST_NAME`/`TEST_REQUIRES_TOOLS`; `G_TEST_SRCDIR`.
- **Integration role:** centralizes consistent skip/pass/todo semantics for multiple lint scripts.
- **Risks:** contract is implicit (caller must define `run_lint`); TODO-pass mode can mask lint regressions when `LINT_WARNINGS_ARE_ERRORS` is unset.
- **Study notes:** key behavior switch is warning-as-error env var; useful when comparing CI strictness vs developer local runs.

### `sources/desktop/glib/tests/meson.build`
- **Purpose:** registers test/lint targets for this `tests` directory in Meson.
- **Important symbols/configuration:** defines `test_env` with `G_TEST_SRCDIR`/`G_TEST_BUILDDIR`; `lint_scripts` list; conditional `if have_bash`; all tests use TAP protocol and suites `['lint', 'no-valgrind']`; Python check excluded for subprojects.
- **Dependencies:** Meson variables/tools (`bash`, `python`, `have_bash`, `meson.is_subproject()`), test scripts, and `subdir('lib')`.
- **Integration role:** orchestration layer tying scripts into Meson test execution and environment.
- **Risks:** missing `bash` disables all shell lint tests; subproject mode skips install-tag validation.
- **Study notes:** single source of truth for which lint scripts are active in CI via Meson.

### `sources/desktop/glib/tests/reuse.sh`
- **Purpose:** enforces REUSE licensing/copyright hygiene against a baseline threshold.
- **Important symbols/configuration:** checks `git`/`reuse`; updates submodules; runs `reuse lint || true`; parses human-readable output with `awk`; compares computed “without info” counts to max baselines (`336`, `386`); honors `LINT_WARNINGS_ARE_ERRORS`.
- **Dependencies:** `bash`, `git`, `reuse`, `awk`; git checkout with submodules.
- **Integration role:** licensing compliance guardrail with gradual-improvement policy instead of absolute compliance.
- **Risks:** parsing fragile because it depends on specific human-readable `reuse lint` output format; baseline numbers can become stale; submodule update adds network/state variability.
- **Study notes:** intentionally allows existing debt but blocks increases; comments track future move to structured/diff-based checks.

### `sources/desktop/glib/tests/shellcheck.sh`
- **Purpose:** TAP-wrapped shell script linting via `shellcheck`.
- **Important symbols/configuration:** `TEST_NAME=shellcheck`; `TEST_REQUIRES_TOOLS="git shellcheck"`; `run_lint()` lints git-tracked `*.sh` plus `gio/completion/`, excluding vendor/irrelevant paths through `grep -Ev`.
- **Dependencies:** `bash`, `git`, `shellcheck`, `grep`, `lint-common.sh`.
- **Integration role:** shell-quality counterpart to Python lint scripts under common harness.
- **Risks:** exclude regex may unintentionally suppress/allow files; file list generated through shell pipeline/word splitting.
- **Study notes:** local exclusion policy is hardcoded here, not centralized in Meson.

### `sources/desktop/glib/tests/template-tap.test.in`
- **Purpose:** installed-test template for programs emitting TAP output.
- **Important symbols/configuration:** `[Test]`, `Type=session`, `Exec=@env@@installed_tests_dir@/@program@`, `Output=TAP`.
- **Dependencies:** Meson substitution variables `@env@`, `@installed_tests_dir@`, `@program@`.
- **Integration role:** metadata blueprint used when generating installed test descriptors for TAP-producing binaries/scripts.
- **Risks:** correctness depends on substitution values and runtime environment prefix.
- **Study notes:** differs from non-TAP template only by env prefix and explicit `Output=TAP`.

### `sources/desktop/glib/tests/template.test.in`
- **Purpose:** installed-test template for non-TAP session tests.
- **Important symbols/configuration:** `[Test]`, `Type=session`, `Exec=@installed_tests_dir@/@program@`.
- **Dependencies:** Meson substitution variables `@installed_tests_dir@`, `@program@`.
- **Integration role:** generic installed-test descriptor counterpart to TAP-specific template.
- **Risks:** minimal metadata; output parsing expectations must be handled elsewhere.
- **Study notes:** simplest baseline template; useful for comparing installed test runner behavior with TAP variant.

