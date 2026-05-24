## `sources/base-system/networkmanager/po/th.po` (chunk `262144-406546`)

### Purpose
This chunk is part of NetworkManager’s Thai gettext catalog (`.po`), mapping English UI/help strings (`msgid`) to Thai translations (`msgstr`) for CLI/TUI and settings documentation text.

### Important symbols/configuration in this chunk
- `msgid` / `msgstr`: source string vs Thai translation.
- `#, fuzzy`: translation marked uncertain/outdated and needs review.
- `#, c-format`: string includes format placeholders (`%s`, `%d`, `%u`, etc.) and must preserve formatting semantics.
- `msgid_plural` / `msgstr[0]`: plural translation structure.
- `#~`: obsolete/deprecated translation entries kept for history.
- `#:` references show origin files, notably:
  - `src/libnmc-setting/settings-docs.h.in` (property descriptions)
  - `src/nmcli/*.c` (CLI help, status, errors)
  - `src/nmtui/*.c` (text UI labels/prompts/messages)

### Integration role
- Serves as the localization layer for multiple NetworkManager surfaces:
  - connection/property docs (wired/wifi/wireguard/vxlan/wpan, etc.)
  - `nmcli` command usage/help/error output
  - `nmtui` menus/forms/dialog labels
- Loaded via gettext at runtime when Thai locale is active.

### Dependencies
- GNU gettext toolchain (`xgettext/msgmerge/msgfmt`) and locale runtime loading.
- String extraction from upstream C sources and doc templates.
- Tight coupling to exact placeholder and command syntax in `nmcli`/`nmtui` messages.

### Risks observed in this chunk
- Many `msgstr ""` entries: untranslated strings will fall back to English, causing mixed-language UX.
- Multiple `fuzzy` entries: potentially stale translations after source text changes.
- Format-string safety risk in translated `c-format` messages if placeholders are altered.
- CLI help text is long and command-sensitive; mistranslation can mislead users operationally.
- Typo inherited from source (`"writting"`, `"exernal-ids"`) appears in translatable text and may propagate.

### Study notes
- Prioritize verification of:
  - `c-format` strings
  - security/networking option descriptions (WireGuard, Wi-Fi security, routing)
  - `nmcli` usage blocks users copy/paste.
- Run format/consistency checks with gettext tooling (`msgfmt --check-format`) during localization QA.
- Review `fuzzy` and obsolete (`#~`) entries to keep Thai catalog aligned with current source behavior.
