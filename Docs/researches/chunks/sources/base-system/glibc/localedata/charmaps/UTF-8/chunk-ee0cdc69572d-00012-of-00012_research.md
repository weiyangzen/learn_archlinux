### `sources/base-system/glibc/localedata/charmaps/UTF-8` (chunk `12/12`)

- **Purpose**
  - Finalizes the UTF-8 charmap with high-plane mappings, then defines Unicode display-width tables used by locale/ctype behavior.

- **Important symbols / structure**
  - `END CHARMAP` marks the end of codepoint→UTF-8 byte mapping entries.
  - Large contiguous mappings cover **Plane 15/16 Private Use** ranges, e.g. `<U000FE380>..<U000FFFFD>` and `<U00100000>..<U0010FFFD>`.
  - `WIDTH` section starts immediately after with explicit width rules (`0` or `2`) by Unicode range, then `END WIDTH`.
  - Commented precedence rules are critical config: special-case `U+00AD`, Hangul handling (`<U1100>..<U115F> = 2`, `<U1160>..<U11FF> = 0`), combining marks/default-ignorable = `0`, East Asian wide/fullwidth = `2`, default = `1`.
  - File declares it targets **Unicode 17.0.0** width semantics.

- **Dependencies**
  - Width data is documented as generated from Unicode upstream data files: `HangulSyllableType.txt`, `UnicodeData.txt`, `DerivedCoreProperties.txt`, `EastAsianWidth.txt`.
  - Depends on glibc `localedef`/locale build pipeline interpreting CHARMAP and WIDTH directives.

- **Integration role**
  - Supplies canonical UTF-8 mapping and wcwidth-style behavior for generated locales in glibc.
  - Affects terminal column calculations, text UI alignment, and multibyte character classification in libc consumers.

- **Risks / gotchas**
  - Unicode-version drift: if runtime tools/fonts/terminals use different Unicode versions, width mismatches can appear.
  - Private Use Area mappings are valid encoding-wise but semantically undefined across systems.
  - Emoji/East Asian width updates are high-churn; stale ranges can cause alignment regressions.
  - Excluding noncharacters at plane ends (`...FFFE/FFFF`) appears intentional; accidental edits here could break standards conformance.

- **Study notes**
  - This tail chunk is where mapping ends and width policy begins; both are equally important for “UTF-8 correctness” in practice.
  - For audits, verify generator inputs/version and confirm downstream `wcwidth` behavior matches these declared precedence rules.
