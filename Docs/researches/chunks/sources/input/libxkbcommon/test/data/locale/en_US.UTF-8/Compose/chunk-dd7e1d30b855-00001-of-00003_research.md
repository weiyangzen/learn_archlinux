## CHUNK: `sources/input/libxkbcommon/test/data/locale/en_US.UTF-8/Compose` (bytes 0–262144)

- **Purpose**
  - Locale-specific Compose table used as test data for `libxkbcommon` compose handling.
  - Defines how key sequences (Compose key and dead keys) map to Unicode output.

- **Important symbols/configuration**
  - Core triggers: `<Multi_key>` and many `dead_*` keysyms (`dead_acute`, `dead_caron`, `dead_horn`, etc.).
  - Rule shape: `sequence : "UTF-8 char(s)" keysym # comment`.
  - Supports multiple aliases per character (different input sequences producing same output).
  - Includes manually curated section (“Part 1”), auto-generated Hangul Jamo composition section (“Part 2”), and large multilingual extensions (“Part 3”).
  - Uses both named keysyms (`Greek_alpha`, `Cyrillic_IE`) and hex-like keysym tokens (`<U1100>`, `<U1E00>`, etc.).

- **Dependencies**
  - Depends on XKB/X11 keysym naming conventions and compose-file parser behavior.
  - Depends on UTF-8 correctness in file parsing and output handling.
  - Tied to locale test context: `en_US.UTF-8`.

- **Integration role**
  - Acts as a broad-coverage fixture for compose engine behavior: Latin diacritics, punctuation/symbols, ligatures, Hangul, Greek, Cyrillic, Arabic, Indic scripts, Tibetan, etc.
  - Exercises sequence length/ordering complexity (2+ key sequences, dead-key chaining, overlapping aliases).
  - Validates compatibility-style behavior rather than minimal ruleset behavior.

- **Risks**
  - High rule volume and duplication increase risk of precedence/ambiguity bugs.
  - Comment explicitly notes conflicts in generated Hangul sequences were left unresolved.
  - Easy to introduce regressions through manual edits (escaping, ordering, accidental duplicate overrides).
  - This is only chunk 1/3, so full-file conflict/resolution behavior cannot be concluded yet.

- **Study notes**
  - When analyzing parser behavior, focus on sequence conflict resolution order and “first match vs best match” semantics.
  - Pay special attention to dead-key + `Multi_key` mixed paths and multi-script sections where aliases are dense.
  - For verification, compare generated Hangul block assumptions with parser/tests that assert deterministic winner selection.
