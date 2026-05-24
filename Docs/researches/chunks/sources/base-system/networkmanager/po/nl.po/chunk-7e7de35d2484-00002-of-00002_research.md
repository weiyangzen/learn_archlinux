## `sources/base-system/networkmanager/po/nl.po` (chunk `00002/00002`)

### Purpose
Dutch (`nl`) gettext catalog segment for NetworkManager, covering:
- Setting/property documentation strings from `src/libnmc-setting/settings-docs.h.in`
- CLI/TUI user-facing text from `nm-online`, `nmcli`, and `nmtui`

This chunk is mostly networking feature docs and command/help/error output localization.

### Important symbols/configuration
- `msgid` / `msgstr`: source string vs Dutch translation.
- `#:` source references: tie each string to exact C source/header locations.
- `#, c-format`: strings with printf placeholders (`%s`, `%d`, `%u`, `%lld`) requiring exact specifier fidelity.
- `#, fuzzy`: translation flagged as potentially outdated/inexact.
- Plural blocks (`msgid_plural`, `msgstr[0]`, `msgstr[1]`) appear and must preserve plural semantics.
- Many entries in this chunk have empty `msgstr` (untranslated), especially newer command docs/help.

### Dependencies
- GNU gettext tooling and locale loading at runtime.
- NetworkManager components consuming these strings:
  - `libnmc-setting` docs for connection properties (VLAN, team, tun/tap, VPN, WireGuard, Wi-Fi, etc.)
  - `nmcli` command parser/help, errors, interactive editor prompts
  - `nmtui` labels, dialogs, connection editor text
  - `nm-online` status/options text

### Integration role
- Provides localized UX across CLI and TUI flows.
- Encodes feature discoverability: many long help/usage strings in `nmcli connection/device/general` sections.
- Localizes low-level property descriptions that users see via `describe`/manual-like interfaces.

### Risks
- Empty `msgstr` entries cause fallback to English, producing mixed-language UX.
- `fuzzy` entries may be semantically stale relative to current `msgid`.
- Placeholder or newline mismatch in `c-format` strings can break formatting/runtime output.
- Security/ops-critical wording (Wi-Fi auth, key handling, routing, WireGuard defaults) may become misleading if partially translated.

### Study notes
- This chunk strongly reflects newer NetworkManager surface area: WireGuard, checkpointing, migration/import/export, expanded `nmcli` subcommands, and modern Wi-Fi security terms.
- Good validation targets for future review:
  - all `c-format` + `fuzzy` entries
  - long `Usage:` blocks for command drift
  - untranslated help/error messages impacting operator workflows.
