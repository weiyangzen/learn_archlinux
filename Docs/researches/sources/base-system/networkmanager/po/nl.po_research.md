# Research: sources/base-system/networkmanager/po/nl.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/networkmanager/po/nl.po`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/networkmanager/po/nl.po/chunk-7e7de35d2484-00001-of-00002_research.md` |
| 2 | 262144-460243 | `Docs/researches/chunks/sources/base-system/networkmanager/po/nl.po/chunk-7e7de35d2484-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-7e7de35d2484-00001-of-00002`

## `sources/base-system/networkmanager/po/nl.po` (chunk `00001/00002`)  

### Purpose
Dutch (`nl`) gettext catalog for NetworkManager. It maps English `msgid` strings to Dutch `msgstr` for daemon logs, nmcli/nmtui UI text, policy prompts, validation errors, and generated setting documentation.

### Important symbols/configuration
- PO header metadata:
  - `Project-Id-Version: NetworkManager`
  - `POT-Creation-Date: 2022-08-15`
  - `PO-Revision-Date: 2022-03-27`
  - `Language: nl`
  - `Plural-Forms: nplurals=2; plural=n != 1;`
- Standard gettext constructs present:
  - `msgid` / `msgstr`
  - `msgctxt` (context-specific translation keys)
  - `#, c-format` (printf-style placeholder safety)
  - `#, fuzzy` (needs translator review)
- Source references (`#:`) span many subsystems (`src/core`, `libnm-core`, `libnmc-*`, `nmcli`, `nmtui`, crypto, VPN, OVS, WireGuard, IP config, etc.).

### Dependencies
- GNU gettext toolchain and PO workflow (`xgettext/msgmerge/msgfmt` style ecosystem).
- NetworkManager build/runtime localization loading for locale `nl`.
- Upstream source string stability: line references and keys come from generated POT extraction.

### Integration role
- Provides localized UX and diagnostics across:
  - Privilege/policy actions (polkit-facing text),
  - Connection/device state and failure reasons,
  - Validation and parser errors for network settings,
  - Interactive nmcli/nmtui prompts and help text,
  - Generated property docs (`settings-docs.h.in` entries).
- This file is purely data-driven localization; no runtime control flow logic.

### Risks observed in this chunk
- Many `#, fuzzy` entries and many empty `msgstr ""` entries indicate partial/stale translation coverage.
- Terminology consistency risk (e.g., `Wi-Fi` vs `WiFi`, OVS naming variants, interface/type naming style).
- Placeholder correctness risk in `c-format` entries if formatting tokens drift from source.
- Security/diagnostic clarity risk: untranslated or fuzzy strings in auth/crypto/VPN error paths reduce operator usability.
- Chunk is truncated mid-entry (ends inside `settings-docs.h.in` content), so full-file completeness cannot be judged yet.

### Study notes
- Treat as localization quality surface, not behavior source.
- Prioritize review of:
  - `fuzzy` items,
  - empty translations in policy/security/error messages,
  - long generated docs where English fallback may dominate.
- For future diff review, focus on header date drift and newly added msgids from modern features (WireGuard, SR-IOV, OVS, MPTCP, DNS-over-TLS, etc.) to detect untranslated additions quickly.

### Chunk 2: `chunk-7e7de35d2484-00002-of-00002`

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
