## `sources/desktop/glib/glib/tests/NormalizationTest.txt` (chunk `...00011-of-00011`)

### Purpose
This final chunk is normalization conformance data, not executable code. It stress-tests Unicode normalization behavior in edge-heavy areas: combining-mark reordering, canonical composition/decomposition closure, and chained composites near the end of the file.

### Important symbols / structure
- Data lines use **5 semicolon-separated fields** plus a comment with glyphs/names (the standard normalization test layout).
- Section markers in this chunk:
  - `@Part3 # PRI #29 Test`
  - `@Part4 # Canonical closures (excluding Hangul)`
  - `@Part5 # Chained primary composites`
  - `# EOF`
- Coverage highlights in this chunk:
  - Complex combining-mark order cases mixing scripts (Hebrew, Adlam, Mende Kikakui, etc.).
  - Script-specific vowel-sign composition/decomposition (e.g., Tulu-Tigalari, Gurung Khema, Kirat Rai).
  - Large Greek polytonic canonical-closure matrix (many equivalent decomposition/composition paths).
  - Musical symbol combining flags (`1D16E..1D172`) and Hebrew presentation-form closure checks.

### Dependencies
- Depends on Unicode normalization rules/tables (canonical combining classes, decomposition mappings, composition exclusions) used by GLib’s normalization implementation.
- Consumed by GLib test harness that parses this file and validates normalization outputs per field.

### Integration role
- Acts as the authoritative regression corpus for Unicode normalization correctness.
- This chunk specifically closes out high-complexity equivalence classes and chained composition cases that catch subtle algorithmic regressions.

### Risks
- **Unicode version drift:** if GLib tables and this test file are out of sync, failures can be noisy or misleading.
- **Parser fragility:** very long lines, non-BMP code points, and multi-mark sequences can break simplistic parsers.
- **False confidence risk:** passing common Latin cases is insufficient; these tail sections are where rare-script and closure bugs surface.

### Study notes
- Read by section intent (`Part3` reorder stress, `Part4` closure completeness, `Part5` chained composition behavior).
- For debugging failures, compare failing row across all 5 fields and inspect combining class order before/after normalization.
- Prioritize failures in new-script blocks (Gurung Khema/Kirat Rai/Tulu-Tigalari), since they often reveal table-update or composition-chain bugs.
