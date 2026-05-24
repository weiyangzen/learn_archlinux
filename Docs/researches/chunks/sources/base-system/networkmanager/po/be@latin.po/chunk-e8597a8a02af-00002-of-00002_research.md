## `sources/base-system/networkmanager/po/be@latin.po` (CHUNK `262144-379118`, partial tail)

**Purpose**
- Belarusian (Latin script) gettext catalog content for NetworkManager user-facing text.
- This chunk is mostly extracted `msgid` entries from `nmcli`, `nmtui`, `nm-online`, and settings documentation strings, with `msgstr` largely empty in this slice.

**Important symbols / configuration visible in this chunk**
- Wi-Fi/security/property docs reference many NM enums and settings names in translatable help text, e.g. `NM_TERNARY_*`, `NM_SETTING_WIRELESS_*`, `NM_SETTING_MAC_RANDOMIZATION_*`, `wep-key-type`, `wpa-psk`, `sae`, `pmf`, `fils`.
- CLI contract text for `nmcli` subcommands is present in detail (`connection`, `device`, `general`, `networking`, `radio`, `agent`) including usage grammar and option semantics.
- Gettext features visible: `msgctxt`, plural forms (`msgid_plural` + `msgstr[n]`), `#, fuzzy` markers, and obsolete entries (`#~`).

**Dependencies**
- String sources are linked via `#:` references to C and header templates such as `src/libnmc-setting/settings-docs.h.in`, `src/nmcli/*.c`, `src/nmtui/*.c`.
- Depends on gettext/msgfmt pipeline and locale loading at runtime for `be@latin`.

**Integration role**
- Provides localization layer for NetworkManager CLI/TUI and settings descriptions.
- Directly affects operator UX: command discoverability, error interpretation, and security/network setting comprehension.

**Risks**
- Many untranslated `msgstr ""` entries in this chunk imply fallback to English, reducing locale completeness.
- `fuzzy` entries can ship stale/incorrect translations if not reviewed.
- Long formatted strings with `%s`, `%d`, `\n`, quoted tokens, and command syntax are high-risk for placeholder/order breakage.
- Obsolete (`#~`) messages can confuse maintenance if not periodically cleaned.
- Source typos (for example “writting”) may be intentionally preserved for msgid stability and should not be “fixed” in translation blindly.

**Study notes**
- Treat this as a partial view: starts mid-string and lacks file header/plural-rule context in this chunk.
- Prioritize review of high-impact strings first: activation failures, argument validation errors, and security/auth prompts.
- Validate placeholder fidelity and command-token exactness (`--flags`, `<ID>`, `nmcli` verbs) before linguistic polishing.
