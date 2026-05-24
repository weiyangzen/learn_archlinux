# Research: sources/desktop/gnome-shell/data/osk-layouts/number.json

Source group: `group-010216-14e0df737892`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gnome-shell/data/osk-layouts/nl.json`
- **Purpose:** Dutch OSK letter layout (`locale: nl`, `name: Dutch`).
- **Important config/symbols:** 4 levels (`default`, `shift`, `opt`, `opt+shift`); Dutch-specific long-press variants include `ĳ/Ĳ`, plus broad Latin diacritics.
- **Dependencies:** GNOME Shell OSK JSON schema (`levels/rows/strings/action/iconName/keyval/width/leftOffset`) and symbolic icons (`osk-*`).
- **Integration role:** Primary alphabetic Dutch input; falls back to shared symbol/number layers for punctuation and math/special chars.
- **Risks:** `ĳ` appears under both `y` and `i`, which may be intentional but could feel redundant in UX.
- **Study notes:** Mostly standard GNOME OSK template; locale-specific value is in default/shift long-press sets.

### `sources/desktop/gnome-shell/data/osk-layouts/no.json`
- **Purpose:** Norwegian Bokmål OSK (`locale: nb`, file name `no` aliasing Norway).
- **Important config/symbols:** Includes dedicated `å`, `ø`, `æ` keys; extended Latin alternates on vowels/consonants.
- **Dependencies:** Same GNOME OSK actions/icons; enter key uses `keyval: 0xff0d`.
- **Integration role:** Nordic Latin typing with localized letter row shape (extra column vs many other Latin layouts).
- **Risks:** File code `no` vs locale `nb` can be a mapping trap if code assumes filename equals locale.
- **Study notes:** `opt`/`opt+shift` are effectively shared template blocks.

### `sources/desktop/gnome-shell/data/osk-layouts/number.json`
- **Purpose:** Generic numeric keypad (“Numeric Keyboard”).
- **Important config/symbols:** Single `default` level; keypad grid with `delete`, tall `enter` (`height: 2`), and bottom-row `- + E`, decimal `.,`.
- **Dependencies:** OSK action handling (`delete`, `hide`) and key geometry (`height`).
- **Integration role:** Numeric/text-field optimized entry (including scientific notation via `E`).
- **Risks:** No `locale` field; decimal separator includes both `.` and `,`, which may require app-side interpretation.
- **Study notes:** Minimal schema usage; good reference for compact specialized layouts.

### `sources/desktop/gnome-shell/data/osk-layouts/ph.json`
- **Purpose:** Filipino OSK (`locale: fil`).
- **Important config/symbols:** Latin QWERTY core with limited diacritic long-press in alpha layers; full symbol layers in `opt`/`opt+shift`.
- **Dependencies:** Standard GNOME OSK actions/icons and level switching.
- **Integration role:** Default alphabetic input for Filipino locale contexts.
- **Risks:** Sparse locale-specific alternates in alpha rows may under-serve some orthographic variants.
- **Study notes:** Closest to baseline Latin layout among this group.

### `sources/desktop/gnome-shell/data/osk-layouts/phone.json`
- **Purpose:** Telephone dial-pad layout (“Phone”).
- **Important config/symbols:** Single level; `*`, `0/+`, `#`; tall `enter` and `hide`.
- **Dependencies:** Same OSK schema, especially `height` for keypad-like geometry.
- **Integration role:** Telephony fields (numbers + DTMF-style symbols).
- **Risks:** No `locale`; semantics depend entirely on field/context selecting this layout.
- **Study notes:** Parallel to `number.json` but tuned for phone entry, not decimals/scientific input.

### `sources/desktop/gnome-shell/data/osk-layouts/pl.json`
- **Purpose:** Polish OSK (`locale: pl`).
- **Important config/symbols:** Polish diacritics across long-press (`ą`, `ę`, `ł`, `ń`, `ó`, `ś`, `ź`, `ż`) plus broader Latin alternates.
- **Dependencies:** Shared GNOME OSK action/icon contract.
- **Integration role:** Polish language typing with preserved access to common international diacritics.
- **Risks:** Heavy long-press stacks can reduce discoverability and speed on touch.
- **Study notes:** Locale-specific richness is concentrated in `default`/`shift`; symbol layers are standardized.

### `sources/desktop/gnome-shell/data/osk-layouts/pt.json`
- **Purpose:** Portuguese (Portugal) OSK (`locale: pt-PT`).
- **Important config/symbols:** Portuguese-specific letters/variants (`ã`, `õ`, `ç`) and ordinal indicators (`ª`, `º`) on `a/o`.
- **Dependencies:** Standard OSK schema with `levelSwitch`, `emoji`, `languageMenu`.
- **Integration role:** EU Portuguese text entry with full symbol layers.
- **Risks:** `º` appears in both lower/upper `O` variants; may be intentional but is semantically not uppercase-specific.
- **Study notes:** Good example of locale precision via long-press instead of extra base keys.

### `sources/desktop/gnome-shell/data/osk-layouts/ro.json`
- **Purpose:** Romanian OSK (`locale: ro`).
- **Important config/symbols:** Romanian letters included via long-press (`ă`, `â`, `î`, `ș`, `ț`).
- **Dependencies:** GNOME OSK parser/actions/icons.
- **Integration role:** Romanian typing while keeping generic Latin base key positions.
- **Risks:** Romanian-special letters are mostly long-press, not primary keys; can impact typing efficiency for native users.
- **Study notes:** Balanced localization with broad fallback diacritics.

### `sources/desktop/gnome-shell/data/osk-layouts/rs.json`
- **Purpose:** Serbian Cyrillic OSK (`locale: sr`, file alias `rs`).
- **Important config/symbols:** Full Cyrillic base rows with Serbian letters (`љ`, `њ`, `џ`, `ђ`, `ћ`) and accented alternates (`ѐ`, `ѝ`).
- **Dependencies:** Same level/action/icon mechanics as other layouts.
- **Integration role:** Native Serbian-script input, plus standard numeric/symbol levels.
- **Risks:** Alias mismatch (`rs` file vs `sr` locale) can break naïve lookup logic.
- **Study notes:** Structure mirrors Russian/Ukrainian files but with Serbian-specific alphabet mapping.

### `sources/desktop/gnome-shell/data/osk-layouts/ru.json`
- **Purpose:** Russian Cyrillic OSK (`locale: ru`).
- **Important config/symbols:** Russian key map with alternates like `е/ё` and `ь/ъ`.
- **Dependencies:** GNOME OSK actions/icons; shared opt/opt+shift template.
- **Integration role:** Primary Russian script entry in touch contexts.
- **Risks:** Hard sign `ъ` only as long-press under `ь`; may not match all user expectations.
- **Study notes:** Consistent Cyrillic layout architecture with localized base rows.

### `sources/desktop/gnome-shell/data/osk-layouts/se.json`
- **Purpose:** Swedish OSK (`locale: sv`, file alias `se`).
- **Important config/symbols:** Nordic letters (`å`, `ä`, `ö`) with many extra long-press alternates.
- **Dependencies:** Standard OSK schema and icon names.
- **Integration role:** Swedish/Nordic typing while retaining broad multilingual alternates.
- **Risks:** Filename `se` vs locale `sv` requires explicit mapping awareness.
- **Study notes:** One of the densest long-press variant sets in Latin layouts here.

### `sources/desktop/gnome-shell/data/osk-layouts/si.json`
- **Purpose:** Slovenian OSK (`locale: sl`, file alias `si`).
- **Important config/symbols:** Slovenian letters via long-press (`š`, `ž`, `č`) and regional `ć`, `đ`.
- **Dependencies:** Same GNOME OSK actions/icons/geometry model.
- **Integration role:** Slovenian alphabetic input with shared symbol layers.
- **Risks:** Alias mismatch (`si` filename vs `sl` locale) could confuse tooling.
- **Study notes:** Leaner than Slovak/Swedish in alternate density; straightforward localization.

### `sources/desktop/gnome-shell/data/osk-layouts/sk.json`
- **Purpose:** Slovak OSK (`locale: sk`).
- **Important config/symbols:** Extensive Central European diacritics (`ľ`, `ĺ`, `ň`, `ť`, `č`, `ž`, etc.) plus many fallback variants.
- **Dependencies:** GNOME OSK schema with standard action set.
- **Integration role:** Rich Slovak/Central-European typing support from one layout.
- **Risks:** Duplicate `ń` entry in `n` long-press list; possible data-quality issue. Shift `I` list ends with `I` (duplicate-like) which may be unintended normalization artifact.
- **Study notes:** High variant density makes this a good file for validating de-duplication/tooling checks.

### `sources/desktop/gnome-shell/data/osk-layouts/th.json`
- **Purpose:** Thai OSK (`locale: th`), not QWERTY-like; script-specific arrangement.
- **Important config/symbols:** Thai characters, Thai numerals as alternates, 5-row alpha layout, Thai Baht `฿` in shift/opt, expanded punctuation long-press (`๏`, `๛`, `๚`, etc.).
- **Dependencies:** Same action/icon schema, with heavier reliance on long-press for script-specific marks.
- **Integration role:** Core Thai script input with dedicated national symbols and tones/diacritics.
- **Risks:** One punctuation candidate appears as `" ๎"` (leading space), potentially an accidental whitespace artifact.
- **Study notes:** Structurally different from Latin/Cyrillic files; important for testing row-count and width assumptions.

### `sources/desktop/gnome-shell/data/osk-layouts/tr.json`
- **Purpose:** Turkish OSK (`locale: tr`).
- **Important config/symbols:** Turkish-specific letters (`ı/İ`, `ş`, `ğ`, `ç`, `ö`, `ü`) integrated via base and long-press entries.
- **Dependencies:** Standard OSK JSON/action contract.
- **Integration role:** Turkish typing with proper dotted/dotless-I behavior in default/shift levels.
- **Risks:** Shift `i` key offers both `İ` and `I`; downstream text normalization/casing logic must handle correctly.
- **Study notes:** Good reference for locale-sensitive case pairs.

### `sources/desktop/gnome-shell/data/osk-layouts/ua.json`
- **Purpose:** Ukrainian OSK (`locale: uk`, file alias `ua`).
- **Important config/symbols:** Ukrainian letters (`ґ` on `г`, `ї` on `і`, `є` key) and hryvnia sign `₴` in symbol layer.
- **Dependencies:** GNOME OSK parser/actions/icons and shared symbol-level template.
- **Integration role:** Ukrainian Cyrillic input with country-specific currency support.
- **Risks:** Filename-locale mismatch (`ua` vs `uk`) is an integration footgun for code that derives locale from filename.
- **Study notes:** Closely parallels Russian structure but with Ukrainian orthographic distinctions and currency localization.

