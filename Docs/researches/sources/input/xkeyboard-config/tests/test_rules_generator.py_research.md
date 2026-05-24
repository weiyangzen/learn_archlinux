# Research: sources/input/xkeyboard-config/tests/test_rules_generator.py

Source group: `group-022872-d84036a84686`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/input/xkeyboard-config/tests/__init__.py`
- **Purpose:** Empty package marker for `tests` (no runtime logic).
- **Important symbols/config:** None.
- **Dependencies:** None directly.
- **Integration role:** Lets Python treat `tests/` as a package where needed.
- **Risks:** None in file; behavior depends entirely on surrounding test modules.
- **Study notes:** Safe to ignore for behavior analysis.

### `sources/input/xkeyboard-config/tests/conftest.py`
- **Purpose:** Shared pytest setup for this test subtree.
- **Important symbols/config:**
  - `pytest_xdist_auto_num_workers()` returns `FDO_CI_CONCURRENT` when `xdist` is installed.
  - `pytest_addoption()` adds `--layout-compat-config` (appendable `Path` list).
  - Prepends `tests_dir` to `sys.path`.
- **Dependencies:** `pytest`, optional `xdist`, stdlib `os/sys/pathlib`.
- **Integration role:** Controls test parametrization inputs and CI parallelism knob.
- **Risks:** `sys.path` injection can shadow imports; behavior changes if `xdist` missing; env var value is unvalidated.
- **Study notes:** Key entry point for CLI-driven mapping files used by compatibility tests.

### `sources/input/xkeyboard-config/tests/reg2ll.xsl`
- **Purpose:** XSLT transform from `rules/base*.xml` layout metadata to normalized text lines `layout(variant):"description"`.
- **Important symbols/config:**
  - Suppresses non-layout nodes (`modelList`, `optionList`, etc.).
  - Emits layout lines and variant lines with parent layout name lookup.
- **Dependencies:** XSLT 1.0 processor (used later via `xsltproc`).
- **Integration role:** Feeds `verify-group-names.sh` comparison pipeline.
- **Risks:** Format-sensitive output; any XML schema drift can silently break extraction.
- **Study notes:** Output is intentionally plain text for shell diff workflows.

### `sources/input/xkeyboard-config/tests/test_compat_rules.py`
- **Purpose:** Verifies layout alias compatibility: keymap compiled via alias must equal target keymap.
- **Important symbols/config:**
  - `Layout` dataclass with parser (`layout(variant)`), custom ordering, and mapping-file reader.
  - `pytest_generate_tests()` reads `--layout-compat-config` files into `mapping` tuples.
  - `xkb_base` fixture requires `XKB_CONFIG_ROOT`, optional `XKB_CONFIG_EXTRA_PATH`.
  - `compile_keymap()` builds `xkbcommon.ForeignKeymap` from composed layout/variant lists.
  - `COMPONENT_NAME_PATTERN` strips component instance names before string comparison.
  - Parametrized over rules `("base", "evdev")`.
- **Dependencies:** `pytest`, `xkbcommon`, env vars, mapping file format.
- **Integration role:** Regression guard for alias definitions and rules resolution consistency.
- **Risks:** String-level keymap comparison is brittle across libxkbcommon versions (explicit `de` hack present); malformed mapping lines raise `ValueError`.
- **Study notes:** Most critical logic is normalization before equality check (component stripping + de-specific remap workaround).

### `sources/input/xkeyboard-config/tests/test_regressions.py`
- **Purpose:** Stateful regression suite for known XKB issues, validating modifier/group behavior from real key events.
- **Important symbols/config:**
  - `KEYCODE_PATTERN` + validation tests enforce acceptable synthetic keycode format.
  - `Keymap` wrapper encapsulates state updates (`press/release/tap`) and assertions (`tap_and_check`), computes modifier bitmasks (`Alt/Meta/Super/Hyper/Level3/Level5`).
  - `_KeyDown` context manager ensures modifier press/release lifecycle.
  - Fixtures for RMLVO parameters defaulting to `None`; `keymap` fixture creates `ForeignKeymap` + `ForeignState`.
  - Large issue-specific classes: `TestIssue382`, `TestIssues90And346`, `TestIssue383`, `TestIssue500`, `TestIssue512`.
- **Dependencies:** `pytest`, `xkbcommon` API/constants, env `XKB_CONFIG_ROOT` (+ optional extra path).
- **Integration role:** High-value behavior regression net for layout options, group switching, and modifier conflicts.
- **Risks:** Heavy dependence on exact xkbcommon semantics/version capabilities (`has_vmod_queries` branch); broad parameterization can be slow/flaky across environments.
- **Study notes:** This is the best reference for expected runtime semantics, not just static rule syntax.

### `sources/input/xkeyboard-config/tests/test_rules_generator.py`
- **Purpose:** Unit tests for rules generator/parser/template internals.
- **Important symbols/config:**
  - Validates `Template.parse/render` control blocks and formatting.
  - Tests `Rule.to_numeric_index`, `RulesSet.to_numeric_indices`, and serialization for `Version.V2` vs `Version.V3`.
  - Tests parsing/serialization of `Group` and full `RulesFile` structures.
- **Dependencies:** `rules.generator.parser` types (`MLVO`, `RulesSet`, etc.), `rules.generator.template.Template`, stdlib `dataclasses/textwrap`.
- **Integration role:** Guards correctness of rule text generation/parsing transformations.
- **Risks:** Assertions compare exact serialized text (tab/spacing sensitive), so formatting changes can cause failures without semantic regressions.
- **Study notes:** Useful for understanding versioned output contracts of the rules generator.

### `sources/input/xkeyboard-config/tests/test_rules_xml.py`
- **Purpose:** Validates consistency and metadata quality of `rules/*.xml` registry files.
- **Important symbols/config:**
  - `_xkb_config_root()` resolves roots from `XKB_CONFIG_ROOT` (+ optional `XKB_CONFIG_EXTRA_PATH`) with structural check.
  - Dynamic test generation for `rules_xml`, `layout`, `config_item`.
  - `Layout` and `ConfigItem` wrappers normalize inheritance and metadata extraction.
  - Checks: duplicate layouts/variants/models, `popularity` exotic policy, `shortDescription`, ISO3166/ISO639 validity.
  - Optional dependency gating via `pytest.importorskip("pycountry")`.
- **Dependencies:** `pytest`, `xml.etree.ElementTree`, `pycountry` (optional at runtime), filesystem rules XML.
- **Integration role:** Schema/content QA for registry metadata consumed by tooling/UI.
- **Risks:** External dataset/version sensitivity (`pycountry` special skips), expensive full-XML traversal under broad parametrization.
- **Study notes:** Encodes policy exceptions (`expected_without_country/language`, special language codes) that are effectively spec decisions.

### `sources/input/xkeyboard-config/tests/test_xkb_symbols.py`
- **Purpose:** Compile-check each discovered symbols section via `xkbcomp`.
- **Important symbols/config:**
  - Discovers entries by scanning `symbols/*` for `xkb_symbols "..."`.
  - Parametrizes `xkb_symbols` as `(layout_file, section)`.
  - `test_xkbcomp()` builds a minimal keymap including `pc+{layout}({variant})` and runs `xkbcomp -w0 -xkb -I ...`.
- **Dependencies:** `pytest`, external `xkbcomp` binary, env root vars, stdlib `subprocess`.
- **Integration role:** End-to-end syntax/inclusion sanity check for symbol definitions.
- **Risks:** Requires host tool availability and environment correctness; ignores `_vndr` dirs by design (coverage gap).
- **Study notes:** Strong practical validator because it exercises actual compiler path rather than custom parser logic.

### `sources/input/xkeyboard-config/tests/verify-group-names.sh`
- **Purpose:** Shell consistency check between registry names (`rules/base*.xml`) and `name[Group1]` strings in `symbols/*`.
- **Important symbols/config:**
  - Uses `xsltproc tests/reg2ll.xsl` to generate registry list.
  - Filters empty/custom/sun_type entries; normalizes via `sort|uniq`.
  - Uses `gawk` state machine flags (`isDefault`, `isHwSpecificDefault`, `isUnregistered`) to extract symbol-side names.
  - Final `diff -u` between registry and symbols lists.
- **Dependencies:** POSIX shell, `mktemp`, `realpath`, `xsltproc`, `grep`, `sort`, `uniq`, `find`, `gawk`, `diff`.
- **Integration role:** Cross-source synchronization test between XML registry and symbol file declarations.
- **Risks:** Text parsing is heuristic and comment/format sensitive; temporary directory lifecycle is manual; `set -e` can make debugging abrupt.
- **Study notes:** Good place to inspect when registry/symbol naming drift appears in CI diffs.

