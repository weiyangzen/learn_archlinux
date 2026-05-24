# Research: sources/input/librime/data/minimal/luna_pinyin.schema.yaml

Source group: `group-022692-f198435e48f8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/input/librime/data/minimal/cangjie5.schema.yaml`

- **Purpose:** Defines the `cangjie5` input schema (倉頡五代) in this minimal Rime dataset, including engine pipeline, code rendering, and reverse lookup behavior.
- **Important symbols/config:** `schema.schema_id: cangjie5`; switches for `ascii_mode`, `full_shape`, `simplification`, `extended_charset`, `ascii_punct`; translator uses `dictionary: cangjie5`, `max_phrase_length: 5`, `enable_sentence/encoder` on, commit-history encoding on.
- **Input behavior specifics:** Speller alphabet is reversed (`zyx...a`) with delimiters `" ;'"`; preedit/comment use `xlit` mapping from Latin letters to Cangjie radicals; disables user dict for patterns `^z.*$` and `^yyy.*$`.
- **Dependencies:** Explicit schema dependency on `luna_pinyin`; reverse lookup section also uses `dictionary: luna_pinyin` and trigger pattern `` `[a-z]*'?$ ``.
- **Integration role:** Works as one selectable schema and also as a lookup dictionary source for other schemas (notably Luna Pinyin cross-lookup paths in this same minimal set).
- **Risks/notes:** `version` is test-tagged (`1.2.test`); mixed use of simplification switch here vs multi-option locale conversion in Luna schema can create user-facing inconsistency; regex-triggered special modes (`reverse_lookup`, disabled user-dict prefixes) are easy to regress if key patterns are edited.

## `sources/input/librime/data/minimal/default.yaml`

- **Purpose:** Global/default runtime profile for minimal Rime deployment: schema menu, switcher behavior, punctuation maps, key bindings, recognizer patterns, and ASCII composer switch keys.
- **Important symbols/config:** `config_version: 0.16.minimal`; `schema_list` includes `luna_pinyin` and `cangjie5`; switcher saves `full_shape`, `ascii_punct`, `simplification`, `extended_charset`.
- **UI/interaction settings:** `menu.page_size: 5`; switcher hotkeys include `Control+grave`, `Control+Shift+grave`, `F4`; options are folded/abbreviated with separator `／`.
- **Dependencies:** Acts as imported preset target (`import_preset: default`) for `punctuator`, `key_binder`, and `recognizer` in schema files.
- **Integration role:** Central shared baseline consumed by both schemas; defines cross-schema behavior for punctuation and editing/navigation key semantics.
- **Risks/notes:** This file can silently alter multiple schemas at once due to `import_preset`; punctuation differs from `symbols.yaml` in several entries, so precedence/load order matters; recognizer regexes for `email/url/uppercase` are broad and can affect segmentation unexpectedly.

## `sources/input/librime/data/minimal/luna_pinyin.schema.yaml`

- **Purpose:** Defines the `luna_pinyin` schema (朙月拼音) as a primary phonetic input method with affix modes and Cangjie interoperability.
- **Important symbols/config:** `schema_id: luna_pinyin`, `version: 0.15.test`; switches include `ascii_mode`, `full_shape`, `ascii_punct`, plus multi-option conversion set `[zh_trad, zh_simp, zh_hk, zh_tw]`.
- **Engine/linguistic pipeline:** Uses script/table translators and multiple segmentors (`affix_segmentor@alphabet/@cangjie/@pinyin`); filters include `reverse_lookup_filter@cangjie_lookup`, `simplifier@zh_simp`, `simplifier@zh_tw`, `uniquifier`.
- **Dependencies:** Uses `dictionary: luna_pinyin` and `dictionary: cangjie5`; imports default presets for punctuator/key_binder/recognizer; `zh_tw` depends on OpenCC config `t2tw.json`.
- **Integration role:** Serves as default general Chinese input schema and a hub for inline submodes: `:...;` (alphabet), `C:...;` (Cangjie), `P:...;` (Pinyin), plus backtick-triggered reverse lookup.
- **Risks/notes:** Conversion options are richer than `cangjie5`’s single `simplification` switch, so option semantics are not uniform across schemas; many regex-driven affix triggers and speller algebra rules increase typo-tolerance but also complexity for debugging candidate generation.

## `sources/input/librime/data/minimal/symbols.yaml`

- **Purpose:** Large symbol/punctuation catalog used by the punctuator system, including full/half shape mappings and slash-prefixed symbol groups.
- **Important symbols/config:** `config_version: 0.8.1`; defines `punctuator.full_shape`, `punctuator.half_shape`, and extensive `punctuator.symbols` tables keyed by triggers like `/fh`, `/sx`, `/jm`, `/py`, etc.
- **Dependencies:** Not schema-specific; functions as shared symbol source for any schema/preset that references symbol/punctuator defaults.
- **Integration role:** Supplies broad IME symbol insertion capabilities (math, currency, scripts, zodiac, radicals, kana, Hangul, punctuation variants) and standard punctuation commit/pair behavior.
- **Risks/notes:** Extremely large static table raises maintenance risk (typos, duplicate/inconsistent variants, hard-to-review diffs); some entries differ from `default.yaml` punctuation choices, so practical output depends on which config path is active; Unicode breadth may expose font/rendering inconsistencies across clients.

