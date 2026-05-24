# Research: sources/desktop/gnome-shell/data/cldr2json/test/test_cldr2json.py

Source group: `group-010204-faa72513118d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/gnome-shell/data/cldr2json/test/__init__.py`

- **Purpose**: Empty package marker for the `test` directory.
- **Important symbols/configuration**: None (no code).
- **Dependencies**: None directly.
- **Integration role**: Ensures the test directory is importable as a package in environments that still care about explicit package layout.
- **Risks**: No behavioral risk by itself.
- **Study notes**: Can remain empty unless shared test fixtures/helpers are later centralized.

### FILE: `sources/desktop/gnome-shell/data/cldr2json/test/test_cldr2json.py`

- **Purpose**: End-to-end and unit-level regression coverage for CLDR keyboard XML → JSON conversion and locale-to-XKB mapping logic.
- **Important symbols/configuration**:
  - `TestParseSingleKey`: validates Unicode escape decoding (`\u{...}`) and passthrough for ASCII/non-ASCII.
  - `TestParseRow`: validates row/key extraction and long-press expansion from `<keyMap>`.
  - `TestConvertXml`: validates full converted structure: `locale`, `name`, `levels`, `mode`.
  - `TestConvertFile`: converts fixture XML (`test/data/fr-t-k0-android.xml`) and compares to fixture JSON (`test/data/fr.json`).
  - `TestLocaleToXKB`: validates direct match, fallback matching, and override behavior.
  - `LoadXKBMapplings`: validates `load_xkb_mappings()` returns a dict and contains `"French" -> "fr"`.
- **Dependencies**:
  - Stdlib: `json`, `tempfile`, `unittest`, `xml.etree.ElementTree`.
  - Local module: `cldr2json` (which itself depends on `gi`/`GnomeDesktop` at import time).
  - Fixture files under `test/data/`.
- **Integration role**:
  - Acts as contract tests for the converter pipeline:
    1. token/key parsing,
    2. keymap row shaping,
    3. XML document conversion,
    4. filesystem output generation,
    5. XKB layout mapping resolution.
- **Risks**:
  - **Environment-coupled**: importing `cldr2json` requires GI + `GnomeDesktop` runtime; tests may fail in minimal CI containers.
  - **CWD-sensitive paths**: uses relative fixture paths (`test/data/...`), so running tests outside module root can break.
  - **Potential schema drift**: tests lock exact output structure/order; if converter schema changes (even validly), tests fail loudly.
  - **Observed mismatch risk in this workspace**: current `cldr2json.parse_rows` implementation emits key objects (`{"strings": ...}`), while this test expects nested raw string lists; this suggests tests and implementation may be from different revisions or currently inconsistent.
- **Study notes**:
  - Good coverage of core behaviors and edge Unicode parsing.
  - Missing explicit negative/error-path assertions (invalid ISO names, duplicate output file handling, mapping miss behavior).


