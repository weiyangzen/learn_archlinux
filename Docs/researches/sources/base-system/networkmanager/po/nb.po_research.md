# Research: sources/base-system/networkmanager/po/nb.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/networkmanager/po/nb.po`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/networkmanager/po/nb.po/chunk-147e4649b3b5-00001-of-00002_research.md` |
| 2 | 262144-380443 | `Docs/researches/chunks/sources/base-system/networkmanager/po/nb.po/chunk-147e4649b3b5-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-147e4649b3b5-00001-of-00002`

## `sources/base-system/networkmanager/po/nb.po` (Chunk 1 of 2)

### Purpose
- GNU gettext PO catalog for **Norwegian Bokmål (`nb`)** translations in NetworkManager.
- Maps English `msgid` strings (from daemon, libraries, `nmcli`, `nmtui`, policy, and settings docs) to localized `msgstr`.
- This chunk is largely a **message inventory** with many untranslated entries (`msgstr ""`), plus some legacy translated/fuzzy items.

### Important symbols and configuration
- Header metadata:
  - `Language: nb`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
  - `POT-Creation-Date: 2022-08-15`
  - `PO-Revision-Date: 2017-04-21` (translation likely stale vs template date)
- Contextual translation keys:
  - `msgctxt` used for disambiguation (e.g., `"connection id fallback"`, `"long device name"`).
- Format-sensitive entries:
  - `#, c-format` strings with `%s/%d/%u/%lld/...` placeholders must stay spec-compatible.
- Quality markers:
  - `#, fuzzy` indicates uncertain/outdated translations requiring review.
- Source references (`#:`):
  - Point to many modules (`src/core/*`, `src/libnm-core-impl/*`, `src/libnmc-setting/*`, `settings-docs.h.in`, etc.), showing broad UI/error-surface coverage.

### Dependencies
- Depends on gettext localization flow (`xgettext`/`msgmerge`/`msgfmt`) and NetworkManager i18n integration.
- Functionally tied to strings emitted by:
  - D-Bus/polkit policy prompts
  - Connection validation and parsing errors
  - Device type/state/reason text in CLI/TUI
  - Extensive settings/property documentation text.

### Integration role
- Provides user-facing localization across daemon logs/errors, CLI/TUI prompts, VPN/crypto messages, and connection-setting help text.
- Acts as a cross-cutting UX layer for nearly all major subsystems (Wi-Fi, Ethernet, VPN, WireGuard, OVS, bridge/bond/team, IP config, 802.1X, DHCP, crypto).

### Risks
- High untranslated volume means frequent fallback to English in Norwegian locale.
- `fuzzy` entries may be semantically wrong if source text changed.
- Placeholder mismatch risk in `c-format` strings can cause runtime formatting issues or broken output.
- Old `PO-Revision-Date` vs newer POT suggests drift and incomplete sync.

### Study notes
- This chunk shows several dominant message families:
  - Policy authorization text
  - Device/connection type labels
  - Validation/error diagnostics for settings
  - Long-form property documentation (`settings-docs.h.in`).
- Next review step for chunk 2:
  - Check continuation/completion of long docs entries and confirm whether translation coverage improves later in file.
  - Prioritize auditing `fuzzy` and `c-format` lines first for correctness and safety.

### Chunk 2: `chunk-147e4649b3b5-00002-of-00002`

## `sources/base-system/networkmanager/po/nb.po` (chunk `00002-of-00002`)
Partial tail of the Norwegian Bokmål gettext catalog for NetworkManager. This chunk is dominated by untranslated `msgid` entries (`msgstr ""`) for CLI/TUI text and setting descriptions.

### Purpose
- Localizes user-facing strings for NetworkManager components, especially:
  - `libnmc-setting` property documentation (WireGuard, Wi‑Fi/Wi‑Fi security, WPAN, hostname policy, OVS, veth).
  - `nm-online`, `nmcli` command help/errors/status output.
  - `nmtui` labels, menus, dialogs, and connection editor fields.

### Important symbols / structures
- Gettext primitives: `msgid`, `msgstr`, `msgctxt`, `msgid_plural` + `msgstr[0/1]`.
- Metadata flags:
  - `#, c-format` indicates printf-style placeholders must be preserved.
  - `#, fuzzy` marks uncertain/outdated translations.
- Source mapping via `#:` points to originating C files (e.g., `src/nmcli/connections.c`, `src/nmtui/*.c`), useful for tracing runtime usage.
- Large embedded command grammars for `nmcli connection`, `nmcli device`, `nmcli general`, etc., including option semantics and examples.

### Dependencies
- GNU gettext/msgfmt toolchain for extraction/merge/compile.
- Upstream string producers across NetworkManager modules:
  - `libnmc-setting`, `nmcli`, `nm-online`, `nmtui`, `libnmt-newt`.
- Runtime formatting correctness depends on libc `printf` behavior due to many `%s/%d/%u/%lld` patterns.

### Integration role
- Acts as the localization layer for both scripting-facing CLI output and human-interactive TUI/CLI help.
- Includes highly detailed settings docs; translation quality directly affects operator correctness when configuring routing, WireGuard defaults, Wi‑Fi security modes, and connection lifecycle commands.

### Risks observed in this chunk
- Many empty `msgstr` entries: users will see English fallback, reducing locale completeness.
- `fuzzy` entries may be semantically stale after upstream wording changes.
- High placeholder density (`c-format`) creates risk of format mismatch if translated incorrectly.
- Very long procedural help texts are easy to desynchronize from current command behavior.

### Study notes
- Prioritize reviewing:
  1. `c-format` + `fuzzy` messages first (highest breakage risk).
  2. `nmcli` usage/error blocks (most operational impact).
  3. Security/routing docs (WireGuard auto-default-route, Wi‑Fi key mgmt/PMF/FILS) where mistranslation can cause misconfiguration.
