# Research: sources/base-system/networkmanager/po/lt.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/networkmanager/po/lt.po`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/networkmanager/po/lt.po/chunk-ef61a74becaf-00001-of-00002_research.md` |
| 2 | 262144-438673 | `Docs/researches/chunks/sources/base-system/networkmanager/po/lt.po/chunk-ef61a74becaf-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-ef61a74becaf-00001-of-00002`

## CHUNK Notes — [sources/base-system/networkmanager/po/lt.po](/home/sansha/Github/learn_archlinux/sources/base-system/networkmanager/po/lt.po) (part 1/2)

**Purpose**
- Lithuanian (`lt`) gettext catalog for NetworkManager user-facing text: daemon errors, `nmcli`/`nmtui` prompts, policy text, validation failures, and settings documentation.
- Maps English `msgid` strings from many modules to localized `msgstr` output.

**Important symbols/configuration**
- PO header metadata is significant:
  - `POT-Creation-Date: 2022-08-15`
  - `PO-Revision-Date: 2017-04-21` (older than POT; likely stale)
  - `Language: lt`
  - `Plural-Forms: nplurals=3; ...`
  - `X-Generator: Zanata 3.9.6`
- `#, fuzzy` markers indicate uncertain/needs-review translations.
- `c-format` and `msgctxt` entries (for example connection ID fallbacks) must preserve placeholders exactly.
- Many entries in this chunk have empty `msgstr ""` (untranslated), especially newer features and long `settings-docs.h.in` documentation blocks.

**Dependencies**
- Gettext toolchain and format rules (`msgfmt`, `msgmerge`, runtime gettext lookup).
- Upstream message templates generated from many NetworkManager components (`core`, `libnm`, `libnmc`, `nmcli`, `nmtui`, crypto backends, policy files).

**Integration role**
- Source references (`#:` lines) tie each string to precise code/policy locations; this file is a cross-cutting UI/UX layer over the whole NetworkManager stack.
- At runtime, missing/fuzzy/stale entries typically fall back to English, so localization quality directly affects operational clarity for Lithuanian users.

**Risks**
- Staleness risk: old PO revision versus newer POT implies likely drift and untranslated new features (WireGuard, OVS, MPTCP, newer policy actions).
- Format-string risk: mismatched `%s/%u/%d` or ordering can break messages or produce incorrect output.
- Consistency risk: mixed translated/untranslated diagnostics can confuse troubleshooting flows.
- This chunk ends mid-docstring (`settings-docs.h.in`), so completeness must be checked against chunk 2.

**Study notes**
- Prioritize review of `fuzzy` and empty `msgstr` entries.
- Run format validation (`msgfmt --check-format`) before packaging.
- Audit high-impact paths first: policy actions, authentication errors, device/connection validation messages, and `nmcli` interactive prompts.

### Chunk 2: `chunk-ef61a74becaf-00002-of-00002`

## `sources/base-system/networkmanager/po/lt.po` (chunk `00002-of-00002`)

### Purpose
This chunk is the later portion of the Lithuanian (`lt`) gettext catalog for NetworkManager user-facing text. It localizes:
- setting/property descriptions (mostly from `src/libnmc-setting/settings-docs.h.in`)
- `nmcli` command help, prompts, status/error output
- `nmtui` labels, dialogs, and workflow text

### Important symbols/configuration in this chunk
- PO primitives: `msgid`, `msgstr`, `msgid_plural`, `msgctxt`, `#, fuzzy`, and obsolete `#~` entries.
- Many `msgstr ""` entries remain untranslated, especially long help/usage blocks.
- Large configuration-description block covers many NM settings families, including:
  - PPP/PPPoE, proxy PAC/script, serial
  - SR-IOV, TC qdisc/filter, team/team-port JSON
  - TUN/TAP, VLAN, VPN, VRF/VXLAN
  - WireGuard (`fwmark`, auto-default-route behavior, peer routes)
  - Wi-Fi/Wi-Fi security (PMF, FILS, WPS, key mgmt, hidden SSID, MAC randomization)
- `nmcli`/`nmtui` command surfaces represented:
  - `nmcli connection`, `device`, `general`, `networking`, `radio`, `agent`, `monitor`
  - interactive editor menus (`goto`, `set`, `add`, `remove`, `verify`, `save`, `activate`)
  - TUI pages (bond, bridge, Wi-Fi, IP tunnel, WireGuard, etc.)

### Dependencies and integration role
- Depends on gettext/i18n pipeline and source string extraction from NetworkManager C sources.
- Runtime integration is locale-driven: these strings are shown when `LANG=lt*` in `nmcli`/`nmtui`.
- Source references (`#:` lines) tie each translation to specific upstream code paths, helping maintenance during string churn.

### Risks
- `fuzzy` entries may be semantically stale after upstream text changes.
- Empty `msgstr` means fallback to English, creating mixed-language UX.
- Placeholder-heavy strings (`%s`, `%d`, `%u`, `%lld`, `%zd`) risk runtime formatting issues if mistranslated.
- CLI/help text has script-sensitivity notes in source comments; translation drift can affect parse expectations or operator workflows.
- Long technical setting descriptions are easy to mistranslate, especially defaults/deprecation semantics.

### Study notes
- Prioritize review of `fuzzy` and empty `msgstr` entries first.
- Validate placeholder parity (`msgid` vs `msgstr`) and plural rules.
- For complex setting docs, cross-check meaning with the referenced `settings-docs.h.in` lines before editing.
- Treat obsolete `#~` entries as historical context only; they are useful for migration/diff awareness but not active output.
