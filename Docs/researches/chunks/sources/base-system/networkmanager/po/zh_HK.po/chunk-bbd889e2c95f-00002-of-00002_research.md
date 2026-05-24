## `sources/base-system/networkmanager/po/zh_HK.po` (chunk `00002/00002`)

**Purpose**
- Traditional Chinese (Hong Kong) gettext catalog for NetworkManager user-facing text.
- This chunk covers late-file entries for `libnmc-setting` property documentation plus extensive `nmcli`, `nmtui`, and `nm-online` CLI/TUI/help/error strings.

**Important symbols/configuration in this chunk**
- `msgid`/`msgstr` pairs: many `msgstr` are still empty (untranslated).
- `#, fuzzy`: many carried-over translations are marked uncertain and need review.
- `msgid_plural` with `msgstr[0]`: plural handling exists but appears incomplete in places.
- `msgctxt`: context-specific translations (for ambiguous labels like Wi-Fi/security/index values).
- Source references (`#:`) map each string to C sources like:
  - `src/libnmc-setting/settings-docs.h.in`
  - `src/nmcli/*.c`
  - `src/nmtui/*.c`
  - `src/nm-online/nm-online.c`

**Key content covered (partial-file view)**
- Detailed property docs for wired/wireless/WireGuard/security settings (MAC randomization, duplex/speed, WoL flags, PMF/FILS, WEP/WPA/SAE/OWE, routing behavior).
- `nmcli` command usage/help for `connection`, `device`, `general`, `networking`, `radio`, `agent`.
- Runtime status/error text for activation, migration/import/export, checkpointing, Wi-Fi scanning/hotspot, and editor workflows.

**Dependencies**
- GNU gettext toolchain (`msgfmt`, merge/update flows).
- Runtime consumers across NetworkManager binaries/libraries (`nmcli`, `nmtui`, `nm-online`, libnmc setting docs).
- String IDs are coupled to upstream C source and option names; semantic drift in source invalidates translations.

**Integration role**
- Drives localized UX across terminal workflows, including operational and troubleshooting paths.
- Also localizes embedded setting descriptions shown by tools that expose `nm-settings` properties.

**Risks**
- High untranslated volume means mixed-language output in zh_HK environments.
- `fuzzy` entries can be semantically wrong (especially security/routing/help text), increasing operator error risk.
- Terminology consistency risk across similar concepts (`connection`, `profile`, `device`, `active`, `default`).
- Some strings are script-sensitive CLI output; accidental meaning changes can confuse users relying on stable phrasing.

**Study notes**
- Prioritize translating/reviewing:
  - Error and warning paths (`Error: ...`, activation/import/export failures).
  - Security-sensitive prompts/options (WPA/WEP/PMF/FILS/WoL/WireGuard keys/routes).
  - `nmcli` usage/help blocks to keep command discovery usable in zh_HK.
- Resolve `fuzzy` first where existing translation appears unrelated to source meaning.
- Keep technical tokens, option names, and constants untouched (`--order`, `ifname`, `NM_SETTING_*`, etc.).
