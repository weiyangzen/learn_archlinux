# Research: sources/base-system/util-linux/tests/ts/findmnt/df-options

Source group: `group-009423-f329eb7c10c1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/util-linux/tests/ts/findmnt/df-options`
- **Purpose**: Verifies `findmnt` column presets for disk-usage style modes: `-D/--df` and `-I/--dfi`.
- **Important symbols/config**:
  - `D_expectation`, `I_expectation`: exact expected header rows.
  - Uses `--raw` + `head -1` to compare first line only.
  - Emits `"-D: OK"` / `ERROR` style markers into test output.
- **Dependencies**:
  - Test harness: `functions.sh`, `ts_init`, `ts_finalize`.
  - Binaries: `$TS_CMD_FINDMNT`, `head`.
- **Integration role**: Regression guard for CLI compatibility of output schema; catches accidental column-set changes.
- **Risks**:
  - Header-string equality is brittle to intentional renames/reordering.
  - Locale or formatting changes could break expectations if raw header behavior changes.
- **Study notes**:
  - Script tests both short and long options redundantly (`-D` vs `--df`, `-I` vs `--dfi`) to ensure alias parity.

## FILE: `sources/base-system/util-linux/tests/ts/findmnt/filter`
- **Purpose**: Exercises legacy/simple filtering options (`--types`, `--options`) against fixture mountinfo.
- **Important symbols/config**:
  - Subtests cover single/multi type matches, negation (`noext3`, `norelatime`), option key/value matching, and `+no...` option semantics.
  - Input source forced with `--kernel --tab-file "$TS_SELF/files/mountinfo"`.
  - Appends `rc=$?` per subtest for exit-code validation in golden outputs.
- **Dependencies**:
  - Harness helpers: `ts_init_subtest`, `ts_finalize_subtest`.
  - `findmnt` filter parser and fixture file format.
- **Integration role**: Confirms compatibility of user-facing shorthand filters and option-negation grammar.
- **Risks**:
  - Heavy coupling to fixture contents; fixture edits may cascade failures.
  - `--kernel` + `--tab-file` interaction behavior is assumed stable.
- **Study notes**:
  - Complements `filterQ` by validating equivalent behavior through non-expression CLI flags.

## FILE: `sources/base-system/util-linux/tests/ts/findmnt/filterQ`
- **Purpose**: Tests expression-based filtering via `--filter` query language.
- **Important symbols/config**:
  - Uses equality/regex operators (`==`, `=~`, `!~`) and boolean conjunction (`&&`).
  - Regex token boundaries (`\<...\>`) ensure whole-option matching inside `OPTIONS`.
  - Mirrors many cases from `filter` for behavior parity.
- **Dependencies**:
  - `findmnt` expression parser/evaluator.
  - Same mountinfo fixture and test harness machinery as `filter`.
- **Integration role**: Coverage for advanced query syntax and semantic equivalence to legacy filtering options.
- **Risks**:
  - Regex dialect/escaping behavior changes can silently alter match results.
  - Quoting/escape fragility in shell strings.
- **Study notes**:
  - Useful side-by-side reference for translating option-style filters into query expressions.

## FILE: `sources/base-system/util-linux/tests/ts/findmnt/listmount`
- **Purpose**: Validates `findmnt` support for `--kernel=listmount`/`statmount` data path and key output fields.
- **Important symbols/config**:
  - Capability gates: `"$TS_HELPER_SYSINFO" statmount-ok/listmount-ok`; skips when kernel/helpers lack support.
  - `check_field()` fetches one column for `--target /proc` and reports `<name> empty` if missing.
  - Fields tested: `TARGET`, `VFS-OPTIONS`, `FS-OPTIONS`, `OPTIONS`, `FSTYPE`, `PROPAGATION`, `FSROOT`, `PARENT`, `ID`.
- **Dependencies**:
  - `$TS_HELPER_SYSINFO` helper.
  - Kernel/runtime support for listmount/statmount interfaces.
- **Integration role**: Smoke-test for newer kernel mount API plumbing and column population.
- **Risks**:
  - Environment-sensitive: results depend on host kernel features and `/proc` mount availability.
  - Only checks non-empty output, not semantic correctness.
- **Study notes**:
  - Good minimal liveness test for API wiring; deeper validation would require value-specific assertions.

## FILE: `sources/base-system/util-linux/tests/ts/findmnt/outputs`
- **Purpose**: Broad integration suite for many `findmnt` output modes, selectors, formatting options, and edge cases.
- **Important symbols/config**:
  - Format/mode coverage: `--all`, `--list`, `--raw`, `--pairs`, `--json`, `--ascii`, `--real`, `--pseudo`, inversion, direction, `--output-all`, `--id`.
  - Locale pinning (`LC_ALL=C.UTF-8`) for deterministic text layout in selected subtests.
  - `bytes` subtest normalizes numeric variability via `sed` replacement to `<bytes>`.
  - `verify` subtest intentionally uses a failing table (“expected fail” comment).
  - `hyperlink` subtest checks OSC8 sequence presence via hexdump of first 5 chars.
  - `canonicalization` uses a temporary symlink to compare `--canonicalize` vs `--nocanonicalize`.
- **Dependencies**:
  - `$TS_CMD_FINDMNT`, `$TS_CMD_HEXDUMP`, plus shell tools `awk`, `sed`, `sort`, `comm`, `cat`, `ln`, `rm`, `touch`.
  - Fixture files: `mountinfo`, `mountinfo-messy`.
- **Integration role**: High-surface regression net for CLI behavior and output contract stability.
- **Risks**:
  - Large scope can make failures noisy and harder to localize quickly.
  - External tool behavior (`sed -i`, locale, `awk` formatting) may vary across environments.
  - Some checks are structural/minimal (presence/shape) rather than full semantic assertions.
- **Study notes**:
  - `output-all` comparison intentionally excludes unstable/special columns (`ACTION`, `OLD-OPTIONS`, `OLD-TARGET`).
  - Good map of command-line feature coverage for findmnt.

## FILE: `sources/base-system/util-linux/tests/ts/findmnt/target`
- **Purpose**: Tests `--target "/"` behavior with normal and non-root style mountinfo fixtures.
- **Important symbols/config**:
  - Two subtests: `root` using `mountinfo`, `non-root` using `mountinfo-nonroot`.
  - Runs with `--kernel --tab-file ...` and records `rc=$?`.
- **Dependencies**:
  - Harness + `findmnt`.
  - Fixture variants representing different mount namespace/root contexts.
- **Integration role**: Ensures target resolution logic works across root/non-root mountinfo forms.
- **Risks**:
  - Assertions rely on golden output diffing outside this script; script itself only captures output/rc.
  - Behavior tied to fixture fidelity.
- **Study notes**:
  - Minimal focused test; useful when investigating target lookup regressions in alternate mountinfo layouts.

