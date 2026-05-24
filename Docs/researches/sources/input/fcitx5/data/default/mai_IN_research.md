# Research: sources/input/fcitx5/data/default/mai_IN

Source group: `group-022543-0134bcd00024`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/input/fcitx5/data/default/ar_DZ`
- **Purpose:** Locale seed for Algerian Arabic defaults.
- **Key config:** `[ExtraLayout] 0=ara-azerty` (XKB layout id).
- **Dependencies/Integration:** Consumed by fcitx5 default profile initialization; requires `xkeyboard-config` entry `ara-azerty`.
- **Risks/Study notes:** If layout id is unavailable on target distro, initialization may fall back to generic layout.

### `sources/input/fcitx5/data/default/as_IN`
- **Purpose:** Locale seed for Assamese (India).
- **Key config:** `[DefaultInputMethod] 0=` (empty slot).
- **Dependencies/Integration:** Parsed by fcitx5 as “no explicit IM engine default”.
- **Risks/Study notes:** Likely relies on global fallback or keyboard layout only; verify expected UX on first login.

### `sources/input/fcitx5/data/default/ast_ES`
- **Purpose:** Locale seed for Asturian (Spain).
- **Key config:** `[DefaultInputMethod] 0=m17n_as_phonetic`.
- **Dependencies/Integration:** Requires fcitx5 m17n backend and `as_phonetic` mapping.
- **Risks/Study notes:** `ast_ES` mapped to Assamese phonetic looks suspicious; likely needs validation against intended language default.

### `sources/input/fcitx5/data/default/az_AZ`
- **Purpose:** Azerbaijani locale keyboard default.
- **Key config:** `[ExtraLayout] 0=az`.
- **Dependencies/Integration:** XKB `az` layout must exist.
- **Risks/Study notes:** Keyboard-only default; no IM engine fallback defined here.

### `sources/input/fcitx5/data/default/be_BY`
- **Purpose:** Belarus locale keyboard default.
- **Key config:** `[ExtraLayout] 0=by`.
- **Dependencies/Integration:** Depends on XKB `by`.
- **Risks/Study notes:** If only Latin layout is desired by users, this default may be surprising.

### `sources/input/fcitx5/data/default/bg_BG`
- **Purpose:** Bulgarian locale keyboard default.
- **Key config:** `[ExtraLayout] 0=bg-phonetic`.
- **Dependencies/Integration:** XKB phonetic variant availability required.
- **Risks/Study notes:** Chooses phonetic instead of standard BDS; verify this policy is intentional.

### `sources/input/fcitx5/data/default/bn_IN`
- **Purpose:** Bengali (India) IM default.
- **Key config:** `[DefaultInputMethod] 0=m17n_bn_inscript`.
- **Dependencies/Integration:** fcitx5 m17n plugin + `bn_inscript`.
- **Risks/Study notes:** Missing m17n package would leave locale without intended script input.

### `sources/input/fcitx5/data/default/cat_ES`
- **Purpose:** Catalan (Spain) keyboard default.
- **Key config:** `[ExtraLayout] 0=es-cat`.
- **Dependencies/Integration:** XKB `es-cat`.
- **Risks/Study notes:** Regional variant-specific; ensure broad availability across distros.

### `sources/input/fcitx5/data/default/cs_CZ`
- **Purpose:** Czech keyboard default.
- **Key config:** `[ExtraLayout] 0=cz`.
- **Dependencies/Integration:** XKB `cz`.
- **Risks/Study notes:** Straightforward keyboard-only seeding.

### `sources/input/fcitx5/data/default/de_CH`
- **Purpose:** Swiss German keyboard default.
- **Key config:** `[ExtraLayout] 0=ch`.
- **Dependencies/Integration:** XKB `ch`.
- **Risks/Study notes:** No explicit IM engine; expected for Latin-script locale.

### `sources/input/fcitx5/data/default/de_DE`
- **Purpose:** German keyboard default.
- **Key config:** `[ExtraLayout] 0=de`.
- **Dependencies/Integration:** XKB `de`.
- **Risks/Study notes:** Standard baseline mapping.

### `sources/input/fcitx5/data/default/el_CY`
- **Purpose:** Greek (Cyprus) keyboard default.
- **Key config:** `[ExtraLayout] 0=gr`.
- **Dependencies/Integration:** XKB `gr`.
- **Risks/Study notes:** Country-specific locale reuses generic Greek layout.

### `sources/input/fcitx5/data/default/el_GR`
- **Purpose:** Greek (Greece) keyboard default.
- **Key config:** `[ExtraLayout] 0=gr`.
- **Dependencies/Integration:** XKB `gr`.
- **Risks/Study notes:** Same as `el_CY`; check if locale-specific variant is ever needed.

### `sources/input/fcitx5/data/default/en_GB`
- **Purpose:** UK English keyboard default.
- **Key config:** `[ExtraLayout] 0=gb`.
- **Dependencies/Integration:** XKB `gb`.
- **Risks/Study notes:** Clear region-specific physical keyboard baseline.

### `sources/input/fcitx5/data/default/en_US`
- **Purpose:** US English keyboard default.
- **Key config:** `[ExtraLayout] 0=us`.
- **Dependencies/Integration:** XKB `us`.
- **Risks/Study notes:** Common fallback for many locales.

### `sources/input/fcitx5/data/default/en_ZA`
- **Purpose:** South African English keyboard default.
- **Key config:** `[ExtraLayout] 0=za`.
- **Dependencies/Integration:** XKB `za`.
- **Risks/Study notes:** Verify XKB `za` present in minimal keyboard packages.

### `sources/input/fcitx5/data/default/es_ES`
- **Purpose:** Spanish (Spain) keyboard default.
- **Key config:** `[ExtraLayout] 0=es`.
- **Dependencies/Integration:** XKB `es`.
- **Risks/Study notes:** Standard Iberian mapping.

### `sources/input/fcitx5/data/default/es_GT`
- **Purpose:** Spanish (Guatemala) keyboard default.
- **Key config:** `[ExtraLayout] 0=latam`.
- **Dependencies/Integration:** XKB Latin American layout.
- **Risks/Study notes:** Shared regional default with other LATAM locales.

### `sources/input/fcitx5/data/default/es_MX`
- **Purpose:** Spanish (Mexico) keyboard default.
- **Key config:** `[ExtraLayout] 0=latam`.
- **Dependencies/Integration:** XKB `latam`.
- **Risks/Study notes:** Broad compatibility; may not match all country-specific key legends.

### `sources/input/fcitx5/data/default/fr_BE`
- **Purpose:** French (Belgium) keyboard default.
- **Key config:** `[ExtraLayout] 0=be`.
- **Dependencies/Integration:** XKB `be`.
- **Risks/Study notes:** Belgian layout can vary (AZERTY variants); confirm expected subvariant.

### `sources/input/fcitx5/data/default/fr_CH`
- **Purpose:** French (Switzerland) keyboard default.
- **Key config:** `[ExtraLayout] 0=ch-fr`.
- **Dependencies/Integration:** XKB Swiss French variant.
- **Risks/Study notes:** Variant-specific id must be supported by distro’s XKB data.

### `sources/input/fcitx5/data/default/fr_FR`
- **Purpose:** French (France) keyboard default.
- **Key config:** `[ExtraLayout] 0=fr-oss`.
- **Dependencies/Integration:** XKB French OSS variant.
- **Risks/Study notes:** Not classic `fr`; verify policy choice (OSS vs legacy AZERTY).

### `sources/input/fcitx5/data/default/gl_ES`
- **Purpose:** Galician (Spain) keyboard default.
- **Key config:** `[ExtraLayout] 0=es`.
- **Dependencies/Integration:** XKB Spanish layout.
- **Risks/Study notes:** Reuses Spanish baseline; likely intentional.

### `sources/input/fcitx5/data/default/gu_IN`
- **Purpose:** Gujarati IM default.
- **Key config:** `[DefaultInputMethod] 0=m17n_gu_inscript`.
- **Dependencies/Integration:** fcitx5 m17n + Gujarati Inscript table.
- **Risks/Study notes:** Fails open if m17n component missing.

### `sources/input/fcitx5/data/default/he_IL`
- **Purpose:** Hebrew (Israel) keyboard default.
- **Key config:** `[ExtraLayout] 0=il`.
- **Dependencies/Integration:** XKB `il`.
- **Risks/Study notes:** Keyboard-only path; no transliteration IM configured.

### `sources/input/fcitx5/data/default/hi_IN`
- **Purpose:** Hindi IM default.
- **Key config:** `[DefaultInputMethod] 0=m17n_hi_inscript`.
- **Dependencies/Integration:** m17n backend + Hindi Inscript.
- **Risks/Study notes:** Packaging dependency on m17n plugin set.

### `sources/input/fcitx5/data/default/id_ID`
- **Purpose:** Indonesian locale keyboard default.
- **Key config:** `[ExtraLayout] 0=us`.
- **Dependencies/Integration:** XKB `us`.
- **Risks/Study notes:** US layout as locale default may be policy-based rather than language-native.

### `sources/input/fcitx5/data/default/it_IT`
- **Purpose:** Italian keyboard default.
- **Key config:** `[ExtraLayout] 0=it`.
- **Dependencies/Integration:** XKB `it`.
- **Risks/Study notes:** Standard mapping.

### `sources/input/fcitx5/data/default/ja_JP`
- **Purpose:** Japanese IM priority list.
- **Key config:** `[DefaultInputMethod] 0=kkc, 1=mozc, 2=anthy`.
- **Dependencies/Integration:** Requires corresponding IM modules; order implies preferred fallback chain.
- **Risks/Study notes:** Engine availability differs by distro; verify first-installed engine behavior.

### `sources/input/fcitx5/data/default/kn_IN`
- **Purpose:** Kannada IM default.
- **Key config:** `[DefaultInputMethod] 0=m17n_kn_kgp`.
- **Dependencies/Integration:** m17n backend + `kn_kgp` schema.
- **Risks/Study notes:** Uses KGP scheme (not Inscript); confirm intentional default.

### `sources/input/fcitx5/data/default/ko_KR`
- **Purpose:** Korean IM default.
- **Key config:** `[DefaultInputMethod] 0=hangul`.
- **Dependencies/Integration:** fcitx5 hangul addon required.
- **Risks/Study notes:** If hangul module absent, locale startup typing experience degrades.

### `sources/input/fcitx5/data/default/mai_IN`
- **Purpose:** Maithili IM default.
- **Key config:** `[DefaultInputMethod] 0=m17n_mai_inscript`.
- **Dependencies/Integration:** m17n + Maithili Inscript table.
- **Risks/Study notes:** Less-common table; packaging completeness should be checked.

### `sources/input/fcitx5/data/default/ml_IN`
- **Purpose:** Malayalam IM default.
- **Key config:** `[DefaultInputMethod] 0=m17n_ml_inscript`.
- **Dependencies/Integration:** m17n + Malayalam Inscript.
- **Risks/Study notes:** Standard Indic m17n pattern.

### `sources/input/fcitx5/data/default/mr_IN`
- **Purpose:** Marathi IM default.
- **Key config:** `[DefaultInputMethod] 0=m17n_mr_inscript`.
- **Dependencies/Integration:** m17n + Marathi Inscript.
- **Risks/Study notes:** Standard Indic m17n dependency path.

### `sources/input/fcitx5/data/default/nl_NL`
- **Purpose:** Dutch locale keyboard default.
- **Key config:** `[ExtraLayout] 0=us-altgr-intl`.
- **Dependencies/Integration:** XKB US International AltGr variant.
- **Risks/Study notes:** Non-native physical layout choice; likely for diacritics convenience, needs policy confirmation.

### `sources/input/fcitx5/data/default/or_IN`
- **Purpose:** Odia IM default.
- **Key config:** `[DefaultInputMethod] 0=m17n_or_inscript`.
- **Dependencies/Integration:** m17n + Odia Inscript.
- **Risks/Study notes:** Usual m17n package dependency.

### `sources/input/fcitx5/data/default/pa_IN`
- **Purpose:** Punjabi IM default.
- **Key config:** `[DefaultInputMethod] 0=m17n_pa_inscript`.
- **Dependencies/Integration:** m17n + Punjabi Inscript.
- **Risks/Study notes:** Confirm script target (Gurmukhi vs alternatives) aligns with locale expectations.

### `sources/input/fcitx5/data/default/pl_PL`
- **Purpose:** Polish keyboard default.
- **Key config:** `[ExtraLayout] 0=pl`.
- **Dependencies/Integration:** XKB `pl`.
- **Risks/Study notes:** Straightforward keyboard seed.

### `sources/input/fcitx5/data/default/pt_BR`
- **Purpose:** Brazilian Portuguese keyboard default.
- **Key config:** `[ExtraLayout] 0=br`.
- **Dependencies/Integration:** XKB `br`.
- **Risks/Study notes:** Standard regional mapping.

### `sources/input/fcitx5/data/default/pt_PT`
- **Purpose:** Portuguese (Portugal) keyboard default.
- **Key config:** `[ExtraLayout] 0=pt`.
- **Dependencies/Integration:** XKB `pt`.
- **Risks/Study notes:** Standard regional mapping.

### `sources/input/fcitx5/data/default/ru_RU`
- **Purpose:** Russian keyboard default.
- **Key config:** `[ExtraLayout] 0=ru`.
- **Dependencies/Integration:** XKB `ru`.
- **Risks/Study notes:** Keyboard-only default path.

### `sources/input/fcitx5/data/default/sd_IN`
- **Purpose:** Sindhi IM default.
- **Key config:** `[DefaultInputMethod] 0=m17n_sd_inscript`.
- **Dependencies/Integration:** m17n + Sindhi Inscript.
- **Risks/Study notes:** Table availability may vary in minimal installs.

### `sources/input/fcitx5/data/default/sk_SK`
- **Purpose:** Slovak keyboard default.
- **Key config:** `[ExtraLayout] 0=sk`.
- **Dependencies/Integration:** XKB `sk`.
- **Risks/Study notes:** Standard mapping.

### `sources/input/fcitx5/data/default/ta_IN`
- **Purpose:** Tamil IM default.
- **Key config:** `[DefaultInputMethod] 0=m17n_ta_tamil99`.
- **Dependencies/Integration:** m17n + Tamil99 scheme.
- **Risks/Study notes:** Explicitly prefers Tamil99 over Inscript; likely policy decision.

### `sources/input/fcitx5/data/default/te_IN`
- **Purpose:** Telugu IM default.
- **Key config:** `[DefaultInputMethod] 0=m17n_ts_inscript`.
- **Dependencies/Integration:** m17n table id expected by fcitx5.
- **Risks/Study notes:** `ts` for Telugu appears unusual (`te` expected in many naming schemes); verify correctness.

### `sources/input/fcitx5/data/default/ur_IN`
- **Purpose:** Urdu IM default.
- **Key config:** `[DefaultInputMethod] 0=m17n_ur_phonetic`.
- **Dependencies/Integration:** m17n + Urdu phonetic mapping.
- **Risks/Study notes:** Phonetic preference may differ from users expecting keyboard-layout-based Urdu input.

### `sources/input/fcitx5/data/default/zh_CN`
- **Purpose:** Simplified Chinese IM default chain.
- **Key config:** `[DefaultInputMethod] 0=pinyin, 1=rime`.
- **Dependencies/Integration:** pinyin and rime addons; order gives pinyin first.
- **Risks/Study notes:** If first engine missing, behavior should fall through; confirm fallback handling.

### `sources/input/fcitx5/data/default/zh_HK`
- **Purpose:** Hong Kong Chinese IM default chain.
- **Key config:** `[DefaultInputMethod] 0=cangjie, 1=rime`.
- **Dependencies/Integration:** cangjie and rime addons.
- **Risks/Study notes:** Region-appropriate first choice; validate plugin packaging defaults.

### `sources/input/fcitx5/data/default/zh_TW`
- **Purpose:** Traditional Chinese (Taiwan) IM default.
- **Key config:** `[DefaultInputMethod] 0=chewing`.
- **Dependencies/Integration:** fcitx5 chewing addon.
- **Risks/Study notes:** Single-engine default; no in-file fallback if chewing is absent.

