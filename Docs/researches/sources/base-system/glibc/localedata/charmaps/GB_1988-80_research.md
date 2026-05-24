# Research: sources/base-system/glibc/localedata/charmaps/GB_1988-80

Source group: `group-002374-902669517d77`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/localedata/charmaps/GB2312`

- **Purpose**
  - Defines the glibc charmap for `GB2312` (commented as EUC-CN/GB2312 union with ASCII), mapping Unicode code points to 1-byte/2-byte encoded values.
  - Serves as conversion metadata for locale/iconv pipelines that need legacy Simplified Chinese encoding behavior.

- **Important symbols/configuration**
  - Header keys: `<code_set_name> GB2312`, `<mb_cur_min> 1`, `<mb_cur_max> 2`, plus `%` comment and `/` escape chars.
  - `CHARMAP` section contains:
    - ASCII/control mappings (`U+0000`..`U+007F`) as single-byte.
    - Large two-byte mapping table (e.g. `/xa1/xa1` onward) for punctuation, fullwidth forms, kana/greek/cyrillic/bopomofo, CJK ideographs, etc.
  - `WIDTH` section: `<U3000>...<U9F44> 2` marks broad CJK range as double-width.

- **Dependencies**
  - Depends on glibc/localedef charmap grammar and parser behavior.
  - Used together with locale definition files (e.g., Chinese locales) and iconv conversion tables generated from localedata inputs.

- **Integration role**
  - Canonical source file for GB2312 byte↔Unicode mapping in this tree.
  - Width data directly affects terminal/display column calculations in locales using this charmap.

- **Risks**
  - Very large static table: high typo/regression risk during edits.
  - Any duplicate or incorrect mapping can cause conversion ambiguity or silent mojibake.
  - Wide-range width rule may not match all modern rendering expectations for borderline symbols.

- **Study notes**
  - Validate with tooling, not manual review: check byte-sequence uniqueness and round-trip conversion.
  - Pay special attention to:
    - ASCII vs fullwidth pairs,
    - punctuation/symbol blocks (`A1`/`A2`/`A3` rows),
    - end-of-file range/coverage and width policy consistency.


## FILE: `sources/base-system/glibc/localedata/charmaps/GB_1988-80`

- **Purpose**
  - Defines the 7-bit Chinese national variant of ISO 646 (`GB_1988-80`), with aliases `ISO-IR-57`, `CN`, `ISO646-CN`.
  - Provides a compact single-byte charmap mostly ASCII-like but with CN-specific substitutions.

- **Important symbols/configuration**
  - Header: `<code_set_name> GB_1988-80`, `%` comment and `/` escape chars.
  - `CHARMAP` entries are single-byte `0x00..0x7F`.
  - Notable substitutions from ASCII:
    - `0x24` maps to `U+00A5` (YEN SIGN) instead of dollar.
    - `0x7E` maps to `U+203E` (OVERLINE) instead of tilde.

- **Dependencies**
  - Same localedef charmap parser path as other glibc charmaps.
  - Interacts with locale selection and iconv aliases that reference ISO646-CN/CN names.

- **Integration role**
  - Legacy compatibility mapping for environments/protocols expecting ISO646-CN semantics.
  - Alias set makes it a resolution target when users request older CN code set names.

- **Risks**
  - Easy misinterpretation as plain ASCII can corrupt currency and punctuation semantics (`$`/`~` assumptions).
  - Alias-based selection can produce surprising behavior if applications hardcode ASCII expectations.

- **Study notes**
  - Treat this as an ASCII-variant, not ASCII itself.
  - When debugging conversion bugs, check whether alias resolution selected `GB_1988-80` unexpectedly.

