# Research: sources/input/xkeyboard-config/symbols/sun_vndr/solaris

Source group: `group-022870-2de4908ad4c5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/input/xkeyboard-config/symbols/sun_vndr/ara`
- **Purpose:** Sun Type 6/7 Arabic layout definition plus aliases to standard `ara(...)` variants.
- **Important symbols/config:** `sun_type6` remaps full alphanumeric area to Arabic letters/diacritics; uses explicit Unicode keysyms (`0x1000661` etc. Arabic-Indic digits) and Arabic presentation forms (`0x100fef*`).
- **Dependencies:** `include "sun_vndr/us(sun_type6)"`, `include "level3(ralt_switch)"`, and variant pass-through includes to `ara(...)`.
- **Integration role:** Sun vendor-specific Arabic default while keeping compatibility with upstream Arabic variants (`basic`, `azerty`, `digits`, `buckwalter`, etc.).
- **Risks/study notes:** Heavy four-level overloading can surprise users expecting standard PC Arabic behavior; presentation-form keysyms are legacy-sensitive.

## `sources/input/xkeyboard-config/symbols/sun_vndr/be`
- **Purpose:** Belgian Sun Type 6/7 (AZERTY-style) mapping with Belgian variant aliases.
- **Important symbols/config:** `sun_type6` sets Belgian-specific punctuation/accents (`eacute`, `ugrave`, dead keys), Euro on `<AD03>`.
- **Dependencies:** `sun_vndr/us(sun_type6)`, `level3(ralt_switch)`, and upstream `be(...)` variant includes.
- **Integration role:** Provides Sun-specific default and delegates non-Sun variants (`oss`, `iso-alternate`, `nodeadkeys`, etc.).
- **Risks/study notes:** Dead-key behavior differs across `oss`/`nodeadkeys`; verify expected compose workflows.

## `sources/input/xkeyboard-config/symbols/sun_vndr/br`
- **Purpose:** Brazilian Portuguese Sun Type 6/7 mapping with ABNT2 and other variant forwarding.
- **Important symbols/config:** Custom number-row third-level symbols, `ccedilla`/dead accents, and keypad decimal override (`<KPDL>` comma on level2).
- **Dependencies:** `sun_vndr/us(sun_type6)`, `level3(ralt_switch)`, plus `br(...)` variant includes.
- **Integration role:** Sun default for Brazil, preserving access to upstream layouts (`abnt2`, `nativo`, `dvorak`, etc.).
- **Risks/study notes:** Keypad decimal behavior may conflict with locale/app expectations.

## `sources/input/xkeyboard-config/symbols/sun_vndr/ca`
- **Purpose:** Canadian Multilingual Sun Type 6/7 plus aliases for Canadian variants.
- **Important symbols/config:** `sun_type6` defines multilingual symbols (`ccedilla`, `egrave`, `Agrave`, guillemets, dead keys).
- **Dependencies:** `sun_vndr/us(sun_type6)`, `level3(ralt_switch)`, and `ca(...)` variant includes.
- **Integration role:** Sun-specific multilingual baseline with routing to `fr`, `eng`, `kut`, `shs`, etc.
- **Risks/study notes:** Mixes FR-like and EN-like expectations; confirm user muscle-memory target variant.

## `sources/input/xkeyboard-config/symbols/sun_vndr/ch`
- **Purpose:** Swiss German/French Sun Type 6/7 mappings plus Swiss variant aliases.
- **Important symbols/config:** Two main blocks: `sun_type6_de` and `sun_type6_fr`, differing mainly in umlaut/acute placements.
- **Dependencies:** `sun_vndr/us(sun_type6)`, `level3(ralt_switch)`, and many `ch(...)` variants.
- **Integration role:** Sun default points to German Swiss (`basic` -> `sun_type6_de`), while exposing French and Mac/nodeadkey variants.
- **Risks/study notes:** Duplicate compatibility names (`de_Sundeadkeys` and `de_sundeadkeys`) are intentional aliasing, easy to misread as redundant errors.

## `sources/input/xkeyboard-config/symbols/sun_vndr/cz`
- **Purpose:** Czech Sun Type 6/7 mapping with Czech variant pass-through.
- **Important symbols/config:** Rich dead-key layers for diacritics; Czech letters on number row; Latin extensions (`dstroke`, `lstroke`).
- **Dependencies:** `sun_vndr/us(sun_type6)`, `level3(ralt_switch)`, and `cz(...)` variant includes.
- **Integration role:** Sun Czech baseline + forwarding to `bksl`, `qwerty`, `ucw`, etc.
- **Risks/study notes:** `name[Group1]="Czech (Sun Type 6/7"` appears to miss a closing `)` in the string; likely cosmetic but worth validating parser tolerance.

## `sources/input/xkeyboard-config/symbols/sun_vndr/de`
- **Purpose:** German Sun Type 6/7 mapping with extensive German variant aliases.
- **Important symbols/config:** `qwertz` swap (`<AD06>` = `z`, `<AB01>` = `y`), umlauts, Euro on `<AD03>`, includes `kpdl(comma)`.
- **Dependencies:** `sun_vndr/us(sun_type6)`, `level3(ralt_switch)`, `kpdl(comma)`, and many `de(...)` variants.
- **Integration role:** Primary Sun German default with broad compatibility aliases (`neo`, `adnw`, `mac`, etc.).
- **Risks/study notes:** `Sundeadkeys/sundeadkeys` mapped to `de(basic)` can differ from expectations of true deadkey variants.

## `sources/input/xkeyboard-config/symbols/sun_vndr/dk`
- **Purpose:** Danish Sun Type 6/7 layout + variant forwarding.
- **Important symbols/config:** Danish letters (`aring`, `ae`, `oslash`), dead accents, Euro on `<AD03>`, keypad comma include.
- **Dependencies:** `sun_vndr/us(sun_type6)`, `level3(ralt_switch)`, `kpdl(comma)`, and `dk(...)` variants.
- **Integration role:** Sun Danish base with upstream alternatives (`mac`, `dvorak`, `nodeadkeys`).
- **Risks/study notes:** Dead key placement on `<AE12>/<AD12>` can be user-sensitive.

## `sources/input/xkeyboard-config/symbols/sun_vndr/ee`
- **Purpose:** Estonian Sun Type 6/7 mapping with extended third/fourth-level symbols.
- **Important symbols/config:** Many non-Estonian extras (arrows, Greek Omega, fractions, typographic quotes, IPA-ish/legacy symbols).
- **Dependencies:** `sun_vndr/us(sun_type6)`, `level3(ralt_switch)`, plus `ee(...)` variants.
- **Integration role:** Sun-tailored rich Estonian layout; `basic` alias plus `nodeadkeys/dvorak/us`.
- **Risks/study notes:** High symbol density raises discoverability and accidental-input risk; document intended AltGr usage.

## `sources/input/xkeyboard-config/symbols/sun_vndr/es`
- **Purpose:** Spanish Sun Type 6/7 mapping and Spanish variant aliases.
- **Important symbols/config:** `ntilde`, inverted punctuation, dead accents, `periodcentered`, and bracket/brace access via higher levels.
- **Dependencies:** `sun_vndr/us(sun_type6)`, `level3(ralt_switch)`, and `es(...)` variants.
- **Integration role:** Sun default Spanish plus bridges to `cat`, `ast`, `dvorak`, `nodeadkeys`, OLPC variants.
- **Risks/study notes:** Includes both `Sundeadkeys` and `deadtilde` alias patterns; behavior differences should be tested in compose-heavy workflows.

## `sources/input/xkeyboard-config/symbols/sun_vndr/fi`
- **Purpose:** Finnish Sun Type 6/7 definition with Finnish variant forwarding.
- **Important symbols/config:** Nordic letters (`aring/adiaeresis/odiaeresis`), Euro on `<AD03>`, includes `kpdl(comma)`.
- **Dependencies:** `sun_vndr/us(sun_type6)`, `level3(ralt_switch)`, `kpdl(comma)`, `fi(...)` variants.
- **Integration role:** Sun Finnish base; exposes modern and legacy Finnish variants (`kotoistus`, `classic`, `fidvorak`, etc.).
- **Risks/study notes:** Multiple Finland variants can diverge substantially; choose variant explicitly in deployments.

## `sources/input/xkeyboard-config/symbols/sun_vndr/fr`
- **Purpose:** French Sun Type 6/7 (AZERTY-style) and rich French variant alias set.
- **Important symbols/config:** AZERTY swaps (`a/z/q/w` positions), French accents, Euro, and symbol row tuned for French typing.
- **Dependencies:** `sun_vndr/us(sun_type6)`, `level3(ralt_switch)`, extensive `fr(...)` includes.
- **Integration role:** Sun French default with pass-through to OSS, Latin9, Bepo, Dvorak, regional variants.
- **Risks/study notes:** Alias matrix is large; maintenance risk is drift between Sun defaults and upstream `fr(...)` behavior.

## `sources/input/xkeyboard-config/symbols/sun_vndr/gb`
- **Purpose:** UK English Sun Type 6/7 layout with UK variant forwarding.
- **Important symbols/config:** Minimal overrides from US Sun layout (`£`, `"` on `2`, `#~`, `@` on apostrophe key, extra `<LSGT>` mapping).
- **Dependencies:** `sun_vndr/us(sun_type6)`, `level3(ralt_switch)`, `gb(...)` variants.
- **Integration role:** Lightweight UK delta over Sun US baseline; keeps upstream UK variants available.
- **Risks/study notes:** Small diff means unexpected US-like behavior may remain where users expect full UK physical semantics.

## `sources/input/xkeyboard-config/symbols/sun_vndr/gr`
- **Purpose:** Greek Sun Type 6/7 mapping with Greek variant aliases.
- **Important symbols/config:** Full Greek alphabet on alphanumeric keys, dead-acute/diaeresis handling, punctuation and guillemets on higher levels.
- **Dependencies:** `sun_vndr/us(sun_type6)`, `level3(ralt_switch)`, and `gr(...)` variants.
- **Integration role:** Sun Greek baseline (`basic`) plus forwarding to `simple`, `polytonic`, `nodeadkeys`.
- **Risks/study notes:** Polytonic users should avoid `basic`; accent logic differs significantly.

## `sources/input/xkeyboard-config/symbols/sun_vndr/it`
- **Purpose:** Italian Sun Type 6/7 mapping with Italian variant aliases.
- **Important symbols/config:** Italian accented vowels on dedicated keys, Euro on `<AD03>`, bracket access on higher levels.
- **Dependencies:** `sun_vndr/us(sun_type6)`, `level3(ralt_switch)`, plus `it(...)` variants.
- **Integration role:** Sun Italian default with delegation to `nodeadkeys`, `mac`, `geo`, `ibm`, etc.
- **Risks/study notes:** `<TLDE>` mapped to `backslash/bar`; can differ from non-Sun Italian keyboard expectations.

## `sources/input/xkeyboard-config/symbols/sun_vndr/jp`
- **Purpose:** Complex Sun-compatible Japanese mappings for Type6/Type7 plus forwarding to standard `jp(...)` variants.
- **Important symbols/config:** `sun_type6_suncompat` defines dual-group Latin/Kana mappings, IME keys (`Kanji`, `Henkan_Mode`, `Kana_Lock`), Sun-specific keys (`COMP`, `SYRQ`), `modifier_map Mod3 { Kana_Lock }`; `sun_type7_suncompat` adjusts Alt/Henkan roles.
- **Dependencies:** `inet(evdev)`, `sun_vndr/us(sunbasic)`, self-includes among jp suncompat blocks, and upstream `jp(...)` variants.
- **Integration role:** Bridge between Sun hardware semantics and XKB Japanese ecosystem.
- **Risks/study notes:** Modifier semantics differ between Type6/Type7; IME toggling regressions are likely if remapped blindly.

## `sources/input/xkeyboard-config/symbols/sun_vndr/kr`
- **Purpose:** Korean Sun Type 6/7 baseline plus Korean variant forwarding.
- **Important symbols/config:** Built from `sun_vndr/us(sunbasic)` with key overrides: `<ALGR>` = `Hangul`, `<COMP>` = `Hangul_Hanja`, `<BKSL>` adds `brokenbar`.
- **Dependencies:** `sun_vndr/us(sunbasic)` and `kr(...)` function/alphanumeric variant includes.
- **Integration role:** Minimal Sun-specific KR adaptation; defers detailed layouts/hw key behavior to upstream KR blocks.
- **Risks/study notes:** Input method key placement is critical; test with target IME stack.

## `sources/input/xkeyboard-config/symbols/sun_vndr/lt`
- **Purpose:** Lithuanian Sun Type 6/7 mapping with extensive AltGr symbols and Lithuanian variants.
- **Important symbols/config:** Lithuanian letters on number row levels 1/2, digits on levels 3/4; includes many symbol/diacritic and quote characters.
- **Dependencies:** `sun_vndr/us(sun_type6)`, `level3(ralt_switch)`, and `lt(...)` variants.
- **Integration role:** Sun Lithuanian default plus routing to `std`, `ibm`, `lekp`, etc.
- **Risks/study notes:** Unusual digit placement can confuse users; training/documentation needed.

## `sources/input/xkeyboard-config/symbols/sun_vndr/lv`
- **Purpose:** Latvian Sun Type 6/7 mapping and many Latvian variant aliases.
- **Important symbols/config:** Latvian diacritics on third levels (`amacron`, `gcedilla`, etc.), rich punctuation/fractional symbols on number row.
- **Dependencies:** `sun_vndr/us(sun_type6)`, `level3(ralt_switch)`, `lv(...)` variants.
- **Integration role:** Sun Latvian base; large alias surface for ergonomic/dvorak/colemak variants.
- **Risks/study notes:** Very large variant family increases config-selection errors; pin explicit variant names.

## `sources/input/xkeyboard-config/symbols/sun_vndr/nl`
- **Purpose:** Dutch Sun Type 6/7 mapping with Dutch variant forwarding.
- **Important symbols/config:** Number-row third-level fractions/superscripts, dead keys on `<AE12>/<AC11>`, Euro on `<AD03>`.
- **Dependencies:** `sun_vndr/us(sun_type6)`, `level3(ralt_switch)`, and `nl(...)` variants.
- **Integration role:** Sun Dutch default with `std/mac` and sun deadkey alias compatibility.
- **Risks/study notes:** Dead-key handling and `+/-` placement differ from some modern NL layouts.

## `sources/input/xkeyboard-config/symbols/sun_vndr/no`
- **Purpose:** Norwegian Sun Type 6/7 layout + Norwegian variant aliases.
- **Important symbols/config:** Nordic letters (`aring`, `oslash`, `ae`), dead accents, Euro, includes keypad comma behavior.
- **Dependencies:** `sun_vndr/us(sun_type6)`, `level3(ralt_switch)`, `kpdl(comma)`, and `no(...)` variants.
- **Integration role:** Sun Norwegian baseline with variants for Sami, Mac, Colemak, etc.
- **Risks/study notes:** `<AE12>` carries `backslash/dead_grave/dead_acute`; can impact shell-heavy users.

## `sources/input/xkeyboard-config/symbols/sun_vndr/pl`
- **Purpose:** Polish Sun Type 6/7 mapping with Polish variant aliases.
- **Important symbols/config:** Standard Latin row with Polish diacritics on level3 (`aogonek`, `lstroke`, `zacute`, etc.), Euro on `<AD07>`.
- **Dependencies:** `sun_vndr/us(sun_type6)`, `level3(ralt_switch)`, and many `pl(...)` variants.
- **Integration role:** Sun Polish default plus forwarding to legacy/qwertz/dvorak/regional variants.
- **Risks/study notes:** Mixed use of AltGr for both Polish letters and symbols can conflict with shortcut-heavy workflows.

## `sources/input/xkeyboard-config/symbols/sun_vndr/pt`
- **Purpose:** Portuguese (Portugal) Sun Type 6/7 mapping with Portuguese variant aliases.
- **Important symbols/config:** Dead-tilde/circumflex keys, guillemets on `<AE12>`, `ccedilla`, `masculine/ordfeminine`.
- **Dependencies:** `sun_vndr/us(sun_type6)`, `level3(ralt_switch)`, and `pt(...)` variants.
- **Integration role:** Sun Portuguese base with nodeadkeys/mac/nativo family delegation.
- **Risks/study notes:** Multiple “sundeadkeys” aliases map to `pt(basic)`, not a separate deadkey profile.

## `sources/input/xkeyboard-config/symbols/sun_vndr/ro`
- **Purpose:** Romanian Sun Type 6/7 mapping and Romanian variant forwarding.
- **Important symbols/config:** Extensive dead-key set on number row, Romanian letters (`ș/ț/ă/â/î` via Unicode keysyms), keypad separator mapping on `<KPDL>`.
- **Dependencies:** `sun_vndr/us(sun_type6)`, `level3(ralt_switch)`, and `ro(...)` variants.
- **Integration role:** Sun Romanian baseline while exposing `std`, `winkeys`, and ergonomic variants.
- **Risks/study notes:** Unicode-specific Romanian code points make consistency dependent on font/app Unicode support.

## `sources/input/xkeyboard-config/symbols/sun_vndr/ru`
- **Purpose:** Russian Sun Type 6/7 layout with large Russian variant alias set.
- **Important symbols/config:** `key.type[group1]="FOUR_LEVEL"` globally for group; Cyrillic primary with Latin fallback on levels 3/4; special punctuation remaps (`<AB10>` = `ё`).
- **Dependencies:** `sun_vndr/us(sun_type6)`, `level3(ralt_switch)`, many `ru(...)` variant includes.
- **Integration role:** Core Sun Russian mapping and compatibility bridge to broad upstream Russian variants.
- **Risks/study notes:** Global four-level behavior can alter non-letter keys more than expected; regression-prone for shortcuts and terminals.

## `sources/input/xkeyboard-config/symbols/sun_vndr/se`
- **Purpose:** Swedish Sun Type 6/7 mapping + Swedish variant forwarding.
- **Important symbols/config:** Swedish letters (`aring/adiaeresis/odiaeresis`), Euro, dead keys, keypad comma include.
- **Dependencies:** `sun_vndr/us(sun_type6)`, `level3(ralt_switch)`, `kpdl(comma)`, and `se(...)` variants.
- **Integration role:** Sun Swedish default with support for Sami, Russian, Mac, Dvorak variants.
- **Risks/study notes:** Similar to FI/NO but not identical; cross-Nordic user migration can cause key-location errors.

## `sources/input/xkeyboard-config/symbols/sun_vndr/sk`
- **Purpose:** Slovak Sun Type 6/7 mapping with Slovak variant aliases.
- **Important symbols/config:** Slovak diacritics on number row and letters, heavy dead-key layer, extra symbol assignments (`division`, `multiply`, `U1E9E`).
- **Dependencies:** `sun_vndr/us(sun_type6)`, `level3(ralt_switch)`, and `sk(...)` variants.
- **Integration role:** Sun Slovak baseline plus `bksl`/`qwerty` alternates.
- **Risks/study notes:** Dense remapping increases learning curve; verify compatibility with legacy Slovak typing conventions.

## `sources/input/xkeyboard-config/symbols/sun_vndr/solaris`
- **Purpose:** Shared Solaris/Sun keyboard defaults and Sun compatibility key behavior.
- **Important symbols/config:** `defaults_common` maps Sun hardware/media keys (`MUTE`, `VOL+`, `STOP`, etc.), sets modifier maps (`Mod4`=Meta keys). `defaults` sets `Mod1`=`Alt_L`; `defaults_type7jp` adds `Alt_R` in `Mod1`. `sun_compat` defines legacy L1–L10/SunFn behavior and dual-level multimedia mappings.
- **Dependencies:** Internal includes (`sun_vndr/solaris(defaults_common)`); relies on keysyms like `SunF36`, `SunAudioMute`, `XF86*`.
- **Integration role:** Central non-language layer consumed by Sun layouts for hardware key semantics and modifier policy.
- **Risks/study notes:** Modifier-map choices can conflict with desktop environments expecting Super/Alt conventions.

## `sources/input/xkeyboard-config/symbols/sun_vndr/tr`
- **Purpose:** Turkish Sun Type 6 mapping with Turkish variant aliases.
- **Important symbols/config:** Turkish letters (`idotless`, `Iabovedot`, `gbreve`, `scedilla`, `odiaeresis`, `ccedilla`), Euro on `<AD03>`.
- **Dependencies:** `sun_vndr/us(sun_type6)`, `level3(ralt_switch)`, and `tr(...)` variants.
- **Integration role:** Sun Turkish base and forwarding to `f`, `alt`, Kurdish (`ku*`), international/OLPC variants.
- **Risks/study notes:** Turkish dotted/dotless I behavior is locale-critical; app-level case-folding issues should be tested.

## `sources/input/xkeyboard-config/symbols/sun_vndr/tw`
- **Purpose:** Taiwanese Sun Type 6/7 baseline and Taiwanese variant forwarding.
- **Important symbols/config:** Starts from `sun_vndr/us(sunbasic)`; key overrides: `<ALGR>` = `Henkan_Mode`, `<BKSL>` includes `brokenbar`.
- **Dependencies:** `sun_vndr/us(sunbasic)` and upstream `tw(...)` variants.
- **Integration role:** Minimal Sun-specific TW adaptation, leaving full Taiwanese schemes to upstream includes.
- **Risks/study notes:** `Henkan_Mode` on `AltGr` is non-obvious outside CJK workflows.

## `sources/input/xkeyboard-config/symbols/sun_vndr/ua`
- **Purpose:** Ukrainian Sun Type 6 mapping with Ukrainian variant aliases.
- **Important symbols/config:** Latin on levels 1/2 and Ukrainian/Cyrillic on levels 3/4 for many keys; includes `Ukrainian_ghe_with_upturn` on `<BKSL>`.
- **Dependencies:** `sun_vndr/us(sun_type6)`, `level3(ralt_switch)`, and `ua(...)` variants.
- **Integration role:** Sun bilingual-oriented Ukrainian baseline plus forwarding to `unicode`, `winkeys`, `phonetic`, etc.
- **Risks/study notes:** Hybrid layering differs from fully Cyrillic-primary layouts; shortcut and text-entry expectations may diverge.

## `sources/input/xkeyboard-config/symbols/sun_vndr/us`
- **Purpose:** Foundation for Sun vendor layouts; defines Sun-flavored US base and exposes standard US variants.
- **Important symbols/config:** `sunbasic` includes `us(basic)` + `capslock(capslock)` + `srvr_ctrl(xfree86)`; `sun_type6` adds `eurosign(4)`, `level3(ralt_switch)`, and Sun keys `<COMP>`/`<SYRQ>`.
- **Dependencies:** Upstream includes `us(...)`, `capslock(...)`, `srvr_ctrl(...)`, `eurosign(...)`, `level3(...)`.
- **Integration role:** Primary dependency imported by nearly all `sun_vndr/*` locale files for baseline semantics.
- **Risks/study notes:** Any change here has repo-wide blast radius across Sun language layouts.

