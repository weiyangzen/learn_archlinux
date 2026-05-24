# Research: sources/base-system/glibc/localedata/charmaps/T.61-7BIT

Source group: `group-002382-83d470e6a57e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/localedata/charmaps/SHIFT_JIS`

**Purpose**
- Defines glibc charmap for Shift_JIS (alias `SJIS`): byte sequences to Unicode code points plus display width hints.

**Important symbols/configuration**
- Header: `<code_set_name> SHIFT_JIS`, `<mb_cur_min> 1`, `<mb_cur_max> 2` (mixed single/double-byte encoding).
- `CHARMAP` contains:
  - ASCII/control mappings (`0x00`–`0x7f`) with notable legacy substitutions (e.g. `0x5c -> U+00A5` YEN SIGN, `0x7e -> U+203E` OVERLINE).
  - Half-width katakana block (`0xa1`–`0xdf`).
  - Large double-byte JIS-based planes (`0x81..0x9f`, `0xe0..`) including kana, CJK, symbols, Greek/Cyrillic, box-drawing.
- `WIDTH` section: `<U3000>...<U7199> 2` sets wide East Asian display width.

**Dependencies**
- Consumed by glibc locale build tooling (`localedef`) and iconv/charmap conversion tables.
- Interacts with locale categories that rely on character width and encoding behavior.

**Integration role**
- Core legacy-Japanese encoding support in libc: decoding/encoding, collation inputs, classification, terminal width-sensitive behavior.

**Risks**
- Ambiguity/compatibility traps typical of Shift_JIS (vendor variants, Unicode normalization differences).
- Legacy substitutions can surprise software expecting ASCII semantics (`\` vs `¥`, tilde/overline differences).
- Width range is coarse; rendering assumptions may diverge from modern Unicode EastAsianWidth behavior for some code points.

**Study notes**
- Verify how this file compares to CP932 behavior in your stack.
- Pay attention to combining/compatibility characters and round-trip fidelity for application data migration.


## FILE: `sources/base-system/glibc/localedata/charmaps/T.101-G2`

**Purpose**
- Defines charmap for `T.101-G2` (alias `ISO-IR-128`), including base controls/printables and many diacritic composition mappings.

**Important symbols/configuration**
- Single-byte base mapping plus extended control range (`U+0080`–`U+009F` C1 controls).
- Many entries use pseudo-code points like `<UE002>...<UE011>` to represent **non-spacing diacritic selector bytes** (“not a real character” comments), followed by composed mappings (`/xc2/x41 -> U+00C1`, etc.).
- Includes technical/symbol blocks (fractions, arrows, box-drawing, ligatures, Icelandic/Sami letters).

**Dependencies**
- Used by glibc charset conversion infrastructure where ISO-IR registry-based telecom/office encodings are needed.
- Depends on parser semantics that allow pseudo private markers in charmaps.

**Integration role**
- Supports older international text interchange profiles that rely on G2 sets and accent composition conventions.

**Risks**
- Non-real `<UE...>` placeholders are implementation artifacts; external tooling may not interpret them consistently.
- Composition-vs-precomposed expectations can break round-trip conversions.
- Rare charset today; low test coverage risk in modern apps.

**Study notes**
- Track how glibc resolves these pseudo accent bytes during conversion.
- Test explicit round-trips for accented Latin letters and symbol-heavy text.


## FILE: `sources/base-system/glibc/localedata/charmaps/T.61-7BIT`

**Purpose**
- Defines 7-bit `T.61-7BIT` charmap (alias `ISO-IR-102`) for a restricted T.61 variant.

**Important symbols/configuration**
- Primarily ASCII-like control and alphanumeric set.
- Notable deviations from strict ASCII:
  - `0x24 -> U+00A4` (currency sign, not dollar).
  - Missing several ASCII punctuation mappings (`\`, `^`, `` ` ``, `{`, `}`, `~` are absent).
- No multibyte metadata and no width table; purely single-byte listed repertoire.

**Dependencies**
- Used by glibc/localedef/iconv as a legacy telecom/mail-era character repertoire.

**Integration role**
- Provides backward compatibility for systems/documents encoded with older T.61 7-bit constraints.

**Risks**
- Data loss on conversion due to missing common ASCII punctuation.
- Misinterpretation if software assumes ASCII identity mapping for all printable positions.
- Limited practical modern interoperability.

**Study notes**
- For migration, identify unsupported punctuation early and define fallback/transliteration policy.
- Validate whether upstream data is true T.61-7BIT vs mislabeled ASCII/ISO-8859 text.

