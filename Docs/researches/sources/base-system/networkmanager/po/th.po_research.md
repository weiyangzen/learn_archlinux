# Research: sources/base-system/networkmanager/po/th.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/networkmanager/po/th.po`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/networkmanager/po/th.po/chunk-420f9fbd904c-00001-of-00002_research.md` |
| 2 | 262144-406546 | `Docs/researches/chunks/sources/base-system/networkmanager/po/th.po/chunk-420f9fbd904c-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-420f9fbd904c-00001-of-00002`

## `sources/base-system/networkmanager/po/th.po` (CHUNK `chunk-420f9fbd904c-00001-of-00002`)

### Purpose
Thai gettext catalog for NetworkManager user-facing strings (daemon, nmcli, nmtui, policy prompts, validation/errors). This chunk is a large mid-file slice, not the complete file.

### Important symbols / configuration
- PO header metadata:
  - `Project-Id-Version: NetworkManager`
  - `POT-Creation-Date: 2022-08-15`
  - `PO-Revision-Date: 2017-04-21` (translation appears older than template)
  - `Language: th`
  - `Plural-Forms: nplurals=1; plural=0;`
- gettext constructs heavily used:
  - `msgid` / `msgstr`
  - `msgctxt` (context-specific translations)
  - flags like `#, fuzzy` and `#, c-format`
- Many entries have empty `msgstr ""` (untranslated) and many fuzzy mappings.
- Source references (`#:`) span most NM subsystems (`src/core`, `libnm-core`, `libnmc`, `nmcli`, `nmtui`, crypto, VPN, OVS, WireGuard, etc.).

### Dependencies
- gettext toolchain (`xgettext/msgmerge/msgfmt`) and runtime localization via libintl.
- String format safety depends on C format placeholders in `c-format` entries.
- Bound to upstream source string keys: changes in code `msgid`s require PO updates.

### Integration role
- Provides Thai localization layer for:
  - authorization/polkit prompts,
  - connection/device type labels,
  - validation and runtime error messages,
  - nmcli/nmtui interactive text and docs-style property help.
- If missing/invalid, NetworkManager falls back to untranslated English strings.

### Risks
- **Staleness risk:** `PO-Revision-Date` predates many newer strings (e.g., WireGuard/MPTCP-era text), so Thai UX is likely incomplete.
- **Quality risk:** fuzzy entries may be semantically wrong for networking/security prompts.
- **Runtime format risk:** mistranslating/removing `%s/%d/%u` placeholders in `c-format` entries can cause formatting errors.
- **Operational clarity risk:** untranslated security/authentication errors can reduce diagnosability for Thai users.

### Study notes
- This chunk is partial and ends mid-entry (truncated), so final conclusions require chunk 2.
- High-value follow-up checks:
  - `msgfmt --check --statistics po/th.po`
  - count `fuzzy` and empty `msgstr` entries
  - review `c-format` entries for placeholder parity with `msgid`
  - prioritize policy/auth/security/VPN error strings for manual translation QA.

### Chunk 2: `chunk-420f9fbd904c-00002-of-00002`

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
