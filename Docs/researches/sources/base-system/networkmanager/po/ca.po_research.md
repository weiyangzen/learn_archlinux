# Research: sources/base-system/networkmanager/po/ca.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/networkmanager/po/ca.po`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/networkmanager/po/ca.po/chunk-b2c4368c3b97-00001-of-00002_research.md` |
| 2 | 262144-516679 | `Docs/researches/chunks/sources/base-system/networkmanager/po/ca.po/chunk-b2c4368c3b97-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-b2c4368c3b97-00001-of-00002`

## `sources/base-system/networkmanager/po/ca.po` (CHUNK `chunk-b2c4368c3b97-00001-of-00002`)

### Purpose
Catalan (`ca`) gettext catalog for NetworkManager UI/CLI/runtime strings. It localizes:
- Polkit action labels/descriptions
- Core daemon and config errors
- `libnm` validation errors
- `nmcli`/`nmtui` prompts and status text
- Generated settings documentation help text

### Important Symbols / Configuration
- PO header metadata:
  - `Language: ca`, `Plural-Forms: nplurals=2; plural=n != 1;`
  - `POT-Creation-Date: 2023-06-16`
  - `PO-Revision-Date: 2025-09-28`
- Translation control markers:
  - `#, fuzzy` indicates uncertain/outdated translations needing review.
  - `#, c-format` marks format-string-sensitive entries (`%s`, `%d`, etc.).
  - `msgctxt` used for context-disambiguated strings (e.g., connection fallback name).
- Source mapping via `#:` spans many modules (`src/core`, `libnm-core`, `libnmc`, `nmcli`, `nmtui`, policy files).

### Dependencies
- GNU gettext toolchain (`msgfmt`, merge/update flow from POT templates).
- NetworkManager source strings across many components; this PO is tightly coupled to upstream `msgid` changes.
- Build/install localization pipeline (compiled `.mo` consumption at runtime).

### Integration Role
Acts as the Catalan localization layer for most user-facing diagnostics and prompts. Because it includes strings from policy, daemon, libraries, and CLIs, its quality directly affects:
- Admin troubleshooting (`nmcli`/logs)
- Security/policy comprehension (polkit prompts)
- Setup/edit UX (`nmtui`/interactive fields)

### Risks Observed in This Chunk
- High count of `fuzzy` entries suggests incomplete refresh after upstream string changes.
- Some `msgstr` are empty (untranslated), which will fall back to English.
- Potential semantic drift/terminology mismatch in changed terms (e.g., PAN/NAP-related strings).
- Format-string safety risk in `c-format` entries if placeholders diverge.
- Possible translation correctness issues in technical terms (protocol names, IPv4/IPv6 wording) that could mislead users.

### Study Notes
- Prioritize review of all `fuzzy` + empty `msgstr` entries.
- Run `msgfmt --check` to catch placeholder/type mismatches.
- Diff against current POT to identify newly changed upstream strings.
- Create/align a Catalan networking glossary (VPN, tunnel, key management, policy wording) for consistency across `nmcli`, `nmtui`, and daemon errors.

### Chunk 2: `chunk-b2c4368c3b97-00002-of-00002`

### `sources/base-system/networkmanager/po/ca.po` (CHUNK `chunk-b2c4368c3b97-00002-of-00002`)

**Purpose**
- Catalan (`ca`) gettext catalog for NetworkManager user-facing text.
- This chunk covers:
  - Long property descriptions from `src/libnmc-setting/settings-docs.h.in` (used by settings docs/help).
  - CLI/TUI/runtime strings from `nm-online`, `nmcli`, and `nmtui` sources (usage text, prompts, state labels, warnings/errors).

**Important symbols/configuration surfaced**
- Gettext primitives: `msgid`, `msgstr`, `msgid_plural`, source refs (`#:`), and flags like `#, fuzzy`.
- High-impact property docs include:
  - DNS behavior (`dns-priority`, `dns-search`, split DNS, routing domains `~`, wildcard `~.`).
  - IPv4/IPv6 routing and defaults (`never-default`, route table/metric, policy routing).
  - Security/identity settings (802.1X fields, Wi‑Fi security modes, MAC randomization, WireGuard keys/options).
  - Device/tunnel/virtualization settings (OVS, VXLAN, VLAN, MACsec, SR-IOV, TUN/TAP, IP tunnels).
- CLI contract text:
  - `nmcli connection/device/general/...` usage grammars and option semantics.
  - Interactive editor commands (`goto`, `set`, `add`, `remove`, `verify`, `save`, `activate`).

**Dependencies**
- GNU gettext toolchain (`po` workflow, msgfmt/msgmerge behavior implied by fuzzy/obsolete entries).
- Tight coupling to exact upstream source strings and placeholders from:
  - `src/libnmc-setting/*`
  - `src/nmcli/*`
  - `src/nmtui/*`
  - `src/nm-online/*`

**Integration role**
- Provides Catalan localization for both documentation-like property descriptions and operational UX.
- Affects:
  - `nmcli --help`/interactive flows.
  - `nmtui` menus/forms.
  - Runtime diagnostics and error reporting text.

**Risks**
- Many entries are empty or `fuzzy`; users may see English fallback or stale/incorrect Catalan.
- Format-string safety risk (`%s`, `%d`, `%u`, `%zd`, escaped quotes/backslashes) if translation diverges from source specifiers.
- Terminology drift in security/networking terms can mislead configuration decisions (e.g., routing, MAC spoofing, Wi‑Fi auth).
- Very long technical paragraphs increase risk of truncation/semantic loss during updates.

**Study notes**
- Prioritize review of `fuzzy` and empty `msgstr` entries first.
- Validate placeholder parity automatically (`msgfmt --check-format`).
- Re-check critical command-help blocks and security/routing descriptions after upstream string changes.
- Treat this chunk as a partial tail section (starts mid-sentence), so cross-check adjacent chunk for complete context.
