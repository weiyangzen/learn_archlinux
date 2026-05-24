# Research: sources/desktop/gnome-shell/data/osk-layouts/in+bolnagri.json

Source group: `group-010214-542c83a6af4c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `ee.json` (Estonian)
- **Purpose:** Estonian OSK layout with full letter, shifted, and symbol planes (`default`, `shift`, `opt`, `opt+shift`).
- **Key config/symbols:** `locale: "et"`, dedicated `ü/ö/ä` keys plus long-press diacritics; standard control actions (`delete`, `enter`, `levelSwitch`, `emoji`, `languageMenu`, `hide`).
- **Dependencies:** GNOME Shell OSK JSON schema support for `levels/rows/strings`, key widths, icon names, and Unicode output.
- **Integration role:** Locale-specific alpha layers paired with shared symbol layers used across many layouts.
- **Risks/study notes:** Duplicate `ń` in `n` alternates; shift `I` alternates include repeated plain `I` (likely harmless but worth consistency review).

### `email.json` (Email keymap)
- **Purpose:** Context layout optimized for email entry.
- **Key config/symbols:** No `locale`; explicit `name: "Email keymap"`; dedicated `@` key on base/shift bottom row; has `default/shift/opt/opt+shift`.
- **Dependencies:** Same OSK schema plus app-level context switching to this keymap when editing email fields.
- **Integration role:** Specialized non-locale layout that prioritizes email punctuation over language-specific letters.
- **Risks/study notes:** Uses `start` offset fields (while most files use `leftOffset`); check parser supports both. No emoji key on base row (intentional UX difference).

### `epo.json` (Esperanto)
- **Purpose:** Esperanto-focused OSK with direct access to circumflex/breve letters.
- **Key config/symbols:** `locale: "eo"`; Esperanto letters (`ŝ ĝ ĉ ĵ ŭ`) are first-class on base keys; rich long-press alternates.
- **Dependencies:** Unicode-capable text stack and OSK long-press handling.
- **Integration role:** Enables direct Esperanto typing without dead-key workflows.
- **Risks/study notes:** Some unusual alternates (`ʼN`, Greek `Μ` in one alternate list) look potentially inconsistent/typo-prone.

### `es+cat.json` (Catalan)
- **Purpose:** Catalan layout variant.
- **Key config/symbols:** `locale: "ca"` despite filename prefix; includes Catalan `l·l`/`L·L` on `l` key and dedicated `ç`.
- **Dependencies:** Same OSK schema and Unicode composition.
- **Integration role:** Regional language variant under Spanish-family naming.
- **Risks/study notes:** Filename (`es+cat`) vs locale (`ca`) mapping is easy to mishandle in tooling; punctuation set differs slightly from plain Spanish.

### `es.json` (Spanish)
- **Purpose:** Standard Spanish OSK.
- **Key config/symbols:** `locale: "es"`; dedicated `ñ` key; punctuation long-press includes inverted marks `¡` and `¿`.
- **Dependencies:** Standard GNOME OSK parser and Unicode output.
- **Integration role:** Core Spanish locale keyboard with shared numeric/symbol levels.
- **Risks/study notes:** Minimal risk; verify punctuation placement matches expected mobile Spanish conventions.

### `fi.json` (Finnish)
- **Purpose:** Finnish OSK with Nordic letters.
- **Key config/symbols:** `locale: "fi"`; dedicated `å`, `ö`, `ä`; broad long-press alternates on vowels.
- **Dependencies:** Standard OSK schema and Unicode.
- **Integration role:** Nordic Latin layout variant with wider space key (`width: 6`).
- **Risks/study notes:** Mostly stable; check consistency of alternate sets (some vowels sparse vs others dense).

### `fr.json` (French)
- **Purpose:** French AZERTY-style OSK.
- **Key config/symbols:** `locale: "fr"`; row ordering starts `a z e r t y`; rich accented vowels.
- **Dependencies:** Standard schema, Unicode, and long-press selection behavior.
- **Integration role:** Primary French keyboard profile.
- **Risks/study notes:** Multiple `%` entries appear inside vowel alternate arrays (default and shift), which looks like placeholder/data-quality noise.

### `ge.json` (Georgian)
- **Purpose:** Georgian OSK (`locale: "ka"`) with modern and historical letter alternates.
- **Key config/symbols:** Georgian script in base layer; shift mixes Georgian letters and Latin placeholders.
- **Dependencies:** Strict JSON parsing and Unicode rendering.
- **Integration role:** Georgian locale keyboard.
- **Risks/study notes:** **Critical:** file snippet contains invalid JSON (missing comma before `"width": 1.5` in default level, row 3, trailing shift key). This can break loading entirely.

### `gr.json` (Greek)
- **Purpose:** Greek OSK with tonos/dialytika support.
- **Key config/symbols:** `locale: "el"`; base includes final sigma `ς`; shift includes accented capitals and composed diaeresis+tonos forms.
- **Dependencies:** Unicode normalization/rendering path must preserve combining sequences.
- **Integration role:** Greek locale keyboard with full accented-letter entry from long-press.
- **Risks/study notes:** Composed strings like `Ϋ́`/`Ϊ́` may be normalization-sensitive across apps.

### `hr.json` (Croatian)
- **Purpose:** Croatian OSK (QWERTZ family).
- **Key config/symbols:** `locale: "hr"`; `z` on top row, `y` on lower row; Croatian diacritics via long-press (`š`, `đ`, `č`, `ć`).
- **Dependencies:** Standard OSK schema and Unicode.
- **Integration role:** South Slavic Latin locale keyboard variant.
- **Risks/study notes:** Low risk; mostly template-consistent with locale-specific letters.

### `hu.json` (Hungarian)
- **Purpose:** Hungarian OSK (QWERTZ) with double-accent vowels.
- **Key config/symbols:** `locale: "hu"`; `ő`/`ű` included in vowel long-press lists; `z`/`y` swapped versus QWERTY.
- **Dependencies:** Standard schema/Unicode.
- **Integration role:** Hungarian locale keyboard with expected accented vowel access.
- **Risks/study notes:** Low risk; verify accented ordering prioritizes common Hungarian letters.

### `id.json` (Indonesian)
- **Purpose:** Indonesian OSK with straightforward Latin mapping.
- **Key config/symbols:** `locale: "id"`; mostly plain A–Z layout; shared symbol/number planes unchanged.
- **Dependencies:** Standard OSK schema only.
- **Integration role:** Baseline Latin locale keyboard with minimal specialization.
- **Risks/study notes:** Potential maintenance duplication with other plain-Latin layouts; little locale-specific differentiation.

### `il.json` (Hebrew)
- **Purpose:** Hebrew RTL OSK with final forms and punctuation suited to Hebrew typing.
- **Key config/symbols:** `locale: "he"`; no alphabetic `shift` level (only `default`, `opt`, `opt+shift`); includes final letters (`ן ם ך ף ץ`) and geresh forms (`ג׳`, `ז׳`, etc.).
- **Dependencies:** BiDi-aware rendering/input behavior; OSK action handling without a shift alpha layer.
- **Integration role:** Hebrew primary layout, including locale currency (`₪`) and RTL-friendly bracket variants.
- **Risks/study notes:** Directionality-sensitive symbol pairing (`(`/`)` rows and `<`/`>` alternates) must be validated in actual RTL UI behavior.

### `in+bolnagri.json` (Hindi Bolnagri)
- **Purpose:** Hindi phonetic/bolnagri Devanagari OSK.
- **Key config/symbols:** `locale: "hi"`; many combining vowel signs shown with dotted-circle labels (`◌ा`, `◌ि`, etc.); no alphabetic shift layer; Devanagari digits in `opt`; includes `₹`.
- **Dependencies:** Complex-script shaping (Devanagari), combining mark behavior, and Unicode rendering.
- **Integration role:** Script-specific Hindi entry method tuned for matras and conjunct-related marks.
- **Risks/study notes:** Combining marks can produce invalid standalone sequences if typed without a base consonant; `%` appears in some alternates (possible placeholder/noise).

