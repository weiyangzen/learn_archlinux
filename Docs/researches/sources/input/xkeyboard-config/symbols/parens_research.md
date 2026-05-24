# Research: sources/input/xkeyboard-config/symbols/parens

Source group: `group-022858-5836690992e8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/input/xkeyboard-config/symbols/my`
- **Purpose:** Defines Malay Jawi keyboard variants: `basic` (Arabic-keyboard style) and `phonetic` (sound-based mapping).
- **Important symbols/config:** Heavy use of Arabic letters plus Malay extensions (`U0686`, `U06A4`, `U06A9`, etc.); both variants end with `include "level3(ralt_switch)"` for AltGr access.
- **Dependencies:** Relies on XKB symbol names for Arabic script and level/type semantics; no base Latin include, so mappings are mostly explicit.
- **Integration role:** Regional script layout module selected as `my(basic)` / `my(phonetic)` in XKB rules.
- **Risks:** Some keys are overloaded or duplicated (e.g., repeated Arabic letters on multiple positions), which can hurt discoverability; users need proper RTL/font/rendering support.
- **Study notes:** Compare physical key positions between `basic` and `phonetic`; verify ZWNJ (`U200C`) behavior in real IME/text stack.

### `sources/input/xkeyboard-config/symbols/nbsp`
- **Purpose:** Reusable spacebar behavior presets for NBSP/NNBSP/ZWNJ/ZWJ placement.
- **Important symbols/config:** Variants like `level2`, `level4`, `level3n`, `zwnj2zwj3nb4`; uses `TWO_LEVEL`, `FOUR_LEVEL`, `EIGHT_LEVEL`, and `EIGHT_LEVEL_BY_CTRL`.
- **Dependencies:** Intended to be `include`d by language layouts; depends on level chooser options (AltGr, Level5, Ctrl+Shift types).
- **Integration role:** Cross-layout utility module for typography and script-joining controls.
- **Risks:** Easy accidental insertion of invisible chars; comments note this explicitly (NBSP moved to level 4 by default).
- **Study notes:** Track which layouts include which `nbsp(...)` variant; test copy/paste/search behavior with invisible characters.

### `sources/input/xkeyboard-config/symbols/ng`
- **Purpose:** Nigeria layouts: base English plus Yoruba, Igbo, Hausa, and OLPC variant.
- **Important symbols/config:** `ng(basic)` starts from `us`; language variants override a few keys with diacritics (`ẹ`, `ọ`, `ṣ`, `ị`, `ṅ`, etc.); `olpc` has extensive combining-mark access.
- **Dependencies:** Includes `us`, `ng(basic)`, `level3(ralt_switch)`.
- **Integration role:** Thin inheritance tree where language-specific variants are delta overlays on shared Nigerian base.
- **Risks:** Combining mark heavy OLPC map can be hard for users without composition knowledge; mixed symbol density across variants.
- **Study notes:** Validate that overridden keys match orthography priorities for each language; check OLPC-specific key `<I219>` behavior on non-OLPC hardware.

### `sources/input/xkeyboard-config/symbols/nl`
- **Purpose:** Dutch layouts: historical `basic`, official `std`, `us`, `mac`, and Sun extras.
- **Important symbols/config:** Dead-key rich mappings, Euro on `AD03`, quote/guillemet and punctuation-rich level3 assignments.
- **Dependencies:** Includes `latin`, `us(euro)`, `level3(ralt_switch)`, `sun_vndr/nl(...)`.
- **Integration role:** Provides both compatibility and standards-oriented Dutch options under one locale.
- **Risks:** Multiple variants with similar names can confuse deployment defaults; dead keys may surprise users expecting literal symbols.
- **Study notes:** Compare `basic` vs `std` against current hardware legends; verify third/fourth-level behavior in common DEs.

### `sources/input/xkeyboard-config/symbols/no`
- **Purpose:** Norwegian ecosystem: `basic`, `nodeadkeys`, `winkeys`, Dvorak/Colemak/Colemak-DH, Sami, Mac, Sun.
- **Important symbols/config:** `basic` pulls in `nbsp(level3n)`, `keypad(ossmath)`, `kpdl(comma)`; many ergonomic and language variants inherit then patch.
- **Dependencies:** Strong include-based composition (`latin(type2/type4)`, `us(dvorak)`, `us(colemak...)`, `eurosign(5)`, etc.).
- **Integration role:** Large variant hub balancing standard Norwegian, minority language (Northern Sami), and alternative typing systems.
- **Risks:** High maintenance surface; variant drift is possible when upstream base changes.
- **Study notes:** Map inheritance graph before editing; test decimal keypad and NBSP interactions across variants.

### `sources/input/xkeyboard-config/symbols/np`
- **Purpose:** Nepali layouts: `basic` and OLPC-specific variant.
- **Important symbols/config:** Direct Unicode codepoints for Devanagari; includes ZWJ/ZWNJ and virama handling; OLPC map uses private placeholders (`0x10FFFF*`) for sequences.
- **Dependencies:** Mostly explicit mappings; `olpc` includes `group(olpc)`.
- **Integration role:** Script-specific layout enabling native Nepali typing without IME transliteration.
- **Risks:** Sequence placeholders and combining behavior can be fragile across toolkits/fonts; comments imply hardware-specific assumptions.
- **Study notes:** Validate rendering/order of combining signs; verify OLPC placeholders are transformed as intended in the target stack.

### `sources/input/xkeyboard-config/symbols/nz`
- **Purpose:** New Zealand English base and Māori variant with macrons.
- **Important symbols/config:** `basic` delegates to `us(basic)`; `mao` adds `amacron/emacron/imacron/omacron/umacron` and custom `<RALT>` dual-role (`ISO_Level3_Shift`, `Multi_key`).
- **Dependencies:** Includes `us(basic)` or `latin`; custom modifier map sets `Mod5` on `<RALT>`.
- **Integration role:** Minimal regional extension with targeted language support.
- **Risks:** Right Alt as both Level3 and Compose may conflict with user expectations/app shortcuts.
- **Study notes:** Confirm compose-chain usability for Māori users and compatibility with desktop-level compose settings.

### `sources/input/xkeyboard-config/symbols/olpc`
- **Purpose:** OLPC hardware add-on symbol map for game keys and special XF86 keys.
- **Important symbols/config:** Starts from `pc(pc105)`; remaps keypad game keys into `Mod1/Mod3/Mod4/Mod5`; defines keys like `XF86Search`, `XF86Meeting`, `XF86Start`.
- **Dependencies:** Requires `pc(pc105)` baseline and OLPC physical keycodes (`I220`, `I221`, etc.).
- **Integration role:** Hardware capability layer reused by OLPC language layouts.
- **Risks:** Non-OLPC systems may carry harmless but confusing mappings; modifier repurposing can clash with apps.
- **Study notes:** Check which keycodes actually exist on target OLPC revisions (`olpcm` comments indicate partial population).

### `sources/input/xkeyboard-config/symbols/parens`
- **Purpose:** Simple option to swap brackets and parentheses positions.
- **Important symbols/config:** `replace key` statements for `<AE09>`, `<AE10>`, `<AD11>`, `<AD12>`.
- **Dependencies:** Assumes host layout has standard meanings on those keycodes.
- **Integration role:** Small tweak layer likely exposed as an XKB option include.
- **Risks:** Can break muscle memory and conflict with programming-oriented expectations.
- **Study notes:** Verify interaction with layouts that already redefine these keys heavily.

### `sources/input/xkeyboard-config/symbols/pc`
- **Purpose:** Core `pc105` baseline symbols and modifier maps for standard keyboards.
- **Important symbols/config:** Defines fundamental keys, modifier maps (`Shift`, `Lock`, `Control`, `Mod1`, `Mod2`, `Mod4`), virtual keys (`LVL3`, `LVL5`, `ALT`, `META`, `SUPR`, `HYPR`), navigation, keypad, JP/KR extras, XF86 brightness/display keys.
- **Dependencies:** Includes `srvr_ctrl(fkey2vt)` and `keypad(x11)`.
- **Integration role:** Foundational layer almost all layouts depend on directly or indirectly.
- **Risks:** Any change here is high blast-radius; modifier conflicts (noted for Hyper vs LevelFive) are critical.
- **Study notes:** Treat as ABI-like; test VT switching, keypad behavior, and modifier resolution after any edits.

### `sources/input/xkeyboard-config/symbols/ph`
- **Purpose:** Philippines layouts, including national Latin layout plus multiple alternative ergonomic layouts and Baybayin script variants.
- **Important symbols/config:** Very large variant set (`basic`, `qwerty-bay`, `capewell-*`, `colemak-*`, `dvorak-*`), many `VoidSymbol` slots, rich AltGr typography set (₱, combining marks, guillemets, arrows, punctuation).
- **Dependencies:** Frequent `include "level3(ralt_switch)"`; mostly explicit per-key maps.
- **Integration role:** Comprehensive locale pack covering both modern Latin usage and historic Baybayin input across several physical arrangements.
- **Risks:** Size and duplication increase maintenance risk; Baybayin variants rely on sparse maps and may confuse users expecting full key coverage.
- **Study notes:** Build a matrix of Latin vs Baybayin and arrangement type; prioritize tests for virama (`U1714`) and punctuation marks (`U1735/U1736`).

### `sources/input/xkeyboard-config/symbols/pk`
- **Purpose:** Pakistan-related layouts for Urdu/Sindhi/Arabic plus OLPC and newer phonetic variant.
- **Important symbols/config:** Multiple Urdu standards (`urd-phonetic`, `urd-crulp`, `urd-nla`, `urd-navees`, `pak_urdu_phonetic`), Sindhi (`snd`), Arabic (`ara`), OLPC overlay; extensive Arabic-script Unicode and religious ligatures.
- **Dependencies:** Mostly explicit mappings; shared use of `level3(ralt_switch)`, `group(olpc)`, `nbsp(zwnj2)` in Navees.
- **Integration role:** Multi-standard compatibility layer for different institutions/user communities.
- **Risks:** Variant fragmentation can cause interoperability confusion; invisible controls (ZWJ/ZWNJ/LRM/RLM) can create debugging issues.
- **Study notes:** Compare digit behavior (ASCII vs extended Arabic-Indic) across variants; verify RTL punctuation and bidi marks in common editors.

### `sources/input/xkeyboard-config/symbols/pl`
- **Purpose:** Extensive Polish layouts: modern/default, legacy, lefty, QWERTZ, Dvorak family, programmer Dvorak, Colemak/Colemak-DH, Silesian/Kashubian, Slaviature, Glagolica, Russian phonetic-for-Polish users.
- **Important symbols/config:** Strong use of AltGr Polish diacritics (`ą ę ł ń ó ś ź ż`), many quote styles, dead keys, `kpdl(comma)` inclusion in most variants.
- **Dependencies:** Includes `latin*`, `us(...)`, `sun_vndr/pl`, and internal cross-includes among `pl(...)` variants.
- **Integration role:** High-coverage locale module for standard typing plus scholarly/experimental scripts.
- **Risks:** Very high complexity and legacy accretion; regressions likely if shared assumptions (e.g., AltGr positions) shift.
- **Study notes:** Separate “core mainstream” vs “specialized” variants when reviewing; run focused tests on quotation/dead-key-heavy variants.

### `sources/input/xkeyboard-config/symbols/pt`
- **Purpose:** Portuguese layouts for Portugal: standard, no-deadkeys, Mac variants, Nativo family, Colemak, Sun extras.
- **Important symbols/config:** `pt(basic)` from `latin(type4)` with Portuguese punctuation/dead keys; Nativo is Dvorak-inspired with broad symbol/diacritic design and special US/Esperanto subvariants.
- **Dependencies:** Includes `pt(basic)` recursively for variants, `level3(ralt_switch)`, `sun_vndr/pt`.
- **Integration role:** Provides both conventional national layout and alternative high-efficiency layouts for Portuguese.
- **Risks:** Dead key density and uncommon symbols can reduce approachability; Caps remap to BackSpace in `pt(colemak)` is surprising.
- **Study notes:** Validate Nativo ergonomics and dead-key placement assumptions; explicitly test Caps behavior where remapped.

### `sources/input/xkeyboard-config/symbols/ro`
- **Purpose:** Romanian layouts aligned with SR 13392:2004 plus Windows-legacy and ergonomic/crh extras.
- **Important symbols/config:** Default `basic` is Romanian programmers layout on top of `us`; `std` is primary standard layout; uses correct comma-below letters (`ș/ț`) and extensive dead-key layer.
- **Dependencies:** Includes `us`, `level3(ralt_switch)`, plus extra include `ua(crh)` for Dobruja Crimean Tatar variant.
- **Integration role:** Balances standards compliance, historical user preference, and hardware legacy.
- **Risks:** Confusion between cedilla vs comma-below legacy expectations; multiple similar variants can cause misconfiguration.
- **Study notes:** Check interoperability with fonts/input methods for `U0219/U021B`; verify keypad decimal/separator behavior per variant.

### `sources/input/xkeyboard-config/symbols/rs`
- **Purpose:** Serbian layouts for Cyrillic/Latin plus QWERTY swaps, Unicode digraph letters, quote variants, Rusyn, and combining-accent variant.
- **Important symbols/config:** Modular internal architecture via hidden building blocks: `common`, `cyralpha`, `latalpha`, `latlevel3`, `cyrlevel3`, `twoletter`.
- **Dependencies:** Uses `latin(type3)`, `kpdl(comma)`, `level3(ralt_switch)`, and internal `rs(...)` includes.
- **Integration role:** Good example of compositional XKB design: shared core + script-specific overlays + optional behavior variants.
- **Risks:** Internal include coupling means small hidden changes can cascade; digraph titlecase handling (`SEPARATE_CAPS_AND_SHIFT_ALPHABETIC`) is subtle.
- **Study notes:** Start from include graph before editing; test script switching, quote variants, and Unicode digraph capitalization paths.

