# Research: sources/base-system/networkmanager/po/bg.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/networkmanager/po/bg.po`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/networkmanager/po/bg.po/chunk-7ed711f8bb38-00001-of-00002_research.md` |
| 2 | 262144-507333 | `Docs/researches/chunks/sources/base-system/networkmanager/po/bg.po/chunk-7ed711f8bb38-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-7ed711f8bb38-00001-of-00002`

## `sources/base-system/networkmanager/po/bg.po` (chunk 1/2)

**Purpose**
- Bulgarian (`bg`) GNU gettext catalog for NetworkManager UI/CLI/log/policy text.
- Maps English `msgid` strings to Bulgarian `msgstr` across core daemon, libnm, nmcli, nmtui, crypto, VPN/plugin, and policykit prompts.

**Important symbols and configuration**
- PO header metadata is present and important for tooling/runtime:
  - `Project-Id-Version: NetworkManager`
  - `POT-Creation-Date: 2026-01-22`
  - `PO-Revision-Date: 2025-12-28`
  - `Language: bg`
  - `Content-Type: text/plain; charset=UTF-8`
  - `Plural-Forms: nplurals=2; plural=n != 1;`
- Translation mechanics seen in this chunk:
  - `msgid` / `msgstr` pairs
  - `msgctxt` (context-specific strings, e.g. connection-id fallback)
  - `#, c-format` (format placeholders must be preserved)
  - `#, fuzzy` (needs review)
- Source references (`#:`) tie each string to exact C/source locations, enabling traceability.

**Dependencies**
- GNU gettext workflow (`xgettext/msgmerge/msgfmt`) and NetworkManager build localization pipeline.
- Runtime consumers include NetworkManager daemon, `libnm*`, `nmcli`, `nmtui`, and polkit-facing messages.
- Correctness depends on stable placeholder parity (`%s`, `%u`, `%d`, etc.) and UTF-8 validity.

**Integration role**
- Provides end-user Bulgarian text for:
  - authorization/policy actions,
  - connection type labels,
  - validation/error reporting,
  - secret prompts and VPN/authentication flows.
- Broadly affects UX and operator diagnosability in CLI/TUI and service logs/errors.

**Risks observed in this chunk**
- Several untranslated entries (`msgstr ""`) remain.
- Many `fuzzy` entries indicate potentially outdated or low-confidence translations.
- Semantics drift risk in sensitive errors/policy prompts (misleading troubleshooting guidance).
- Format-string risk if placeholder/order diverges in translated `c-format` messages.
- Large cross-module surface means inconsistent terminology (e.g., connection/port/controller terms) can confuse users.

**Study notes**
- Prioritize QA on:
  - all `fuzzy` and empty `msgstr` entries,
  - `c-format` entries with multiple placeholders,
  - security/auth/polkit/VPN and networking validation messages.
- Validate with `msgfmt --check --check-format`.
- Because this is chunk 1/2, finalize conclusions only after checking remaining file portion for additional untranslated/fuzzy clusters and consistency patterns.

### Chunk 2: `chunk-7ed711f8bb38-00002-of-00002`

## CHUNK Notes — `sources/base-system/networkmanager/po/bg.po` (chunk-7ed711f8bb38-00002-of-00002)

### Purpose
This chunk is Bulgarian (`bg`) localization data for NetworkManager components, using GNU gettext PO format. It maps English source strings (`msgid`) to Bulgarian translations (`msgstr`) for CLI/TUI/help text and setting descriptions.

### Important symbols / configuration observed
- `msgid` / `msgstr`: core translation pairs.
- Source references (`#:`) show where strings come from, mainly:
  - `src/libnmc-setting/settings-docs.h.in` (property documentation for many network settings)
  - `src/nmcli/*.c` (CLI usage, errors, status text)
  - `src/nmtui/*.c` (text UI labels/messages)
  - `src/nm-online/nm-online.c`
- Flags:
  - `#, fuzzy` marks translations needing review.
- Plural handling:
  - `msgid_plural` with `msgstr[0]`, `msgstr[1]` appears in places; some entries are empty in this chunk.
- Content coverage in this chunk is broad: IP/DHCP/DNS, Wi-Fi security, WireGuard, VLAN/VXLAN, SR-IOV, tunnel/macsec/team/bond settings, plus nmcli command help and runtime errors.

### Dependencies
- GNU gettext toolchain (`po` -> compiled catalogs) and runtime locale selection.
- Tight coupling to upstream string keys from `nmcli`, `nmtui`, `libnmc-setting`, `nm-online`.
- Any source-string change in code impacts these entries (matching by exact `msgid`).

### Integration role
This file is the user-facing localization layer for Bulgarian in NetworkManager tooling. It affects:
- Command help/documentation clarity in `nmcli`.
- Error/status comprehension for diagnostics.
- Discoverability of advanced network profile options in localized workflows.

### Risks / quality concerns (from this chunk only)
- Many `msgstr ""` entries: untranslated strings will fall back to English, producing mixed-language UX.
- Multiple `fuzzy` entries: potentially outdated or semantically incorrect translations.
- Highly technical terms (routing, DHCP options, security flags) are error-prone; mistranslation can mislead configuration decisions.
- Very long settings-doc strings are hard to keep synchronized with evolving behavior, increasing drift risk.

### Study notes
- Prioritize review of `fuzzy` and empty `msgstr` entries tied to:
  - security/authentication,
  - routing/default-route behavior,
  - DHCP/DNS options,
  - destructive/activation error messages.
- Validate plural forms and interactive prompts (`nmcli connection edit`, delete/confirm flows) for correctness and consistency.
- For future audits, diff this PO against current POT/template to find stale or obsolete entries quickly.
