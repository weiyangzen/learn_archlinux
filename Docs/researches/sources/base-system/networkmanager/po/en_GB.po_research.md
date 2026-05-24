# Research: sources/base-system/networkmanager/po/en_GB.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/networkmanager/po/en_GB.po`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/networkmanager/po/en_GB.po/chunk-925c4308fc74-00001-of-00002_research.md` |
| 2 | 262144-417426 | `Docs/researches/chunks/sources/base-system/networkmanager/po/en_GB.po/chunk-925c4308fc74-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-925c4308fc74-00001-of-00002`

## `sources/base-system/networkmanager/po/en_GB.po` (Chunk 1/2)

**Purpose**
- GNU gettext catalog for NetworkManager’s `en_GB` locale.
- Maps source `msgid` strings to locale-specific `msgstr` used across daemon, libraries, `nmcli`, and `nmtui`.

**Important symbols/config**
- PO header fields: `Project-Id-Version`, `POT-Creation-Date: 2022-08-15`, `PO-Revision-Date: 2017-04-21`, `Language: en_GB`, `Plural-Forms: nplurals=2; plural=(n != 1);`.
- Core PO constructs present: `msgid`, `msgstr`, `msgctxt`, `#, c-format`, `#, fuzzy`, source refs via `#:` lines.
- Many entries are identical to upstream English; some are untranslated (`msgstr ""`) or marked fuzzy.
- Contains high-volume validation/error strings from `libnm-core-impl/*`, device-type labels, policykit messages, and long settings docs text from `settings-docs.h.in`.

**Dependencies**
- gettext/msgfmt toolchain and NetworkManager i18n extraction pipeline.
- Tight coupling to referenced C sources and generated docs headers (`settings-docs.h.in`).
- Runtime dependency on locale selection (`LANG`, `LC_MESSAGES`) for lookup.

**Integration role**
- User-facing diagnostics/help for CLI/TUI and API-facing validation messages.
- Improves UK-English wording (e.g., “initialise”, “daemonise”) where translated.
- Acts as fallback-compatible catalog for English users while still allowing locale-specific phrasing.

**Risks**
- Header dates suggest stale locale maintenance (template newer than translation revision).
- `#, fuzzy` and empty `msgstr` can surface outdated or upstream-default text.
- `c-format` entries are fragile: placeholder mismatch can cause runtime formatting issues.
- Large generated-doc sections are translation-heavy and easy to drift from current behavior/docs.

**Study notes**
- Track fuzzy/empty entries first; they indicate likely correctness gaps.
- Prioritize policy/auth/error strings since they are most visible during failures.
- This chunk ends mid-entry in `settings-docs.h.in`; complete semantics require chunk 2.

### Chunk 2: `chunk-925c4308fc74-00002-of-00002`

## Chunk Notes: `sources/base-system/networkmanager/po/en_GB.po` (bytes 262144–417426)

### Purpose
This chunk is a GNU gettext PO catalog segment for `en_GB` localization in NetworkManager, mostly covering:
- `libnmc-setting` property descriptions (team/tun/vlan/vpn/vrf/vxlan/wireguard/wifi/wired/etc.)
- `nm-online`, `nmcli`, and `nmtui` user-facing CLI/TUI messages
- command help/usage text, prompts, warnings, and errors

It is a partial view (starts mid-entry, ends with obsolete `#~` entries).

### Important Symbols / Configuration
- `msgid` / `msgstr`: source string and localized string
- `#: file:line`: source mapping back to C/H files
- `#, fuzzy`: translation may be outdated/needs review
- `#, c-format`: printf-style placeholder contract must be preserved
- `msgctxt`: disambiguation context
- `msgid_plural` + `msgstr[n]`: pluralized strings
- `#~`: obsolete/deprecated translation entries retained for history

### Dependencies
- Depends on NetworkManager source string extraction from:
  - `src/libnmc-setting/settings-docs.h.in`
  - `src/nm-online/*.c`
  - `src/nmcli/*.c`
  - `src/nmtui/*.c`
- Depends on gettext tooling and runtime locale selection (`en_GB`)
- Formatting safety depends on C format placeholders matching source exactly

### Integration Role
- Provides localized runtime text for NM CLI/TUI behavior and settings documentation shown to users.
- Encodes a feature map of network stack capabilities (VLAN/VXLAN/WireGuard/Wi-Fi security modes, checkpointing, connection editor flows).
- Influences UX consistency for UK English users; untranslated/fuzzy entries fall back to `msgid`.

### Risks
- High fuzzy/untranslated density can cause mixed-language/inconsistent UX.
- `c-format` strings are error-prone if placeholder count/order/types diverge.
- Large multi-line usage/help blocks are easy to desync from current CLI behavior.
- Some strings are script-sensitive (project comments explicitly warn about stable text for parsers), so translation changes can affect automation if locale isn’t forced to `C`.
- Obsolete `#~` entries can confuse manual maintenance if mistakenly revived.

### Study Notes
- Review priority: `#, fuzzy` + `#, c-format` entries first.
- Validate placeholder parity (`%s`, `%d`, positional `%1$s`, `%3$u`) with source refs.
- Focus semantic accuracy on newer features surfaced here (`--order`, `checkpoint`, WireGuard, connectivity states).
- Keep terminology consistent across nmcli/nmtui (“connection profile”, “device”, “activate/deactivate”, security mode names).
