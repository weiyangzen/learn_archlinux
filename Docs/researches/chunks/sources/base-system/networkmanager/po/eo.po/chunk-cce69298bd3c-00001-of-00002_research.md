## `sources/base-system/networkmanager/po/eo.po` (chunk `0-262144` of `2`)

### Purpose
Esperanto (`eo`) gettext catalog for NetworkManager.  
This chunk maps English `msgid` strings to Esperanto `msgstr` for daemon logs, nmcli/nmtui UX text, policy prompts, validation errors, and generated settings documentation.

### Important symbols/configuration
- PO header metadata:
  - `Language: eo`
  - `POT-Creation-Date: 2022-08-15`
  - `PO-Revision-Date: 2020-01-12` (older than POT)
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
- Translation entry structure:
  - `msgid` / `msgstr`
  - `msgctxt` for disambiguation (for example connection-id fallback)
  - flags like `#, fuzzy` (needs review)
  - many empty `msgstr ""` entries (untranslated in this chunk)
- Source references (`#:`) span many modules:
  - core daemon, device backends, keyfile parser, VPN/crypto, libnm validation, nmcli/nmtui, settings docs.

### Dependencies
- GNU gettext toolchain (`po` -> compiled catalog).
- String extraction from upstream C sources and generated docs (`settings-docs.h.in`).
- Runtime consumers: NetworkManager daemon, libnm, nmcli, nmtui, policykit-facing text.

### Integration role
This file is the Esperanto localization layer for user-visible and admin-visible messages.  
At runtime, untranslated/fuzzy entries generally fall back to English or potentially outdated wording, so this file directly affects CLI/TUI readability and troubleshooting clarity for Esperanto users.

### Risks observed in this chunk
- **Staleness risk**: PO revision predates POT, so newer strings appear untranslated.
- **Quality risk**: numerous `fuzzy` entries and blanks can produce mixed-language UX.
- **Diagnostic clarity risk**: many entries are low-level validation/errors; weak translation quality can hinder support/debugging.
- **Consistency risk**: terminology appears mixed in places across subsystems (VPN/Wi‑Fi/device naming).

### Study notes
- Treat this as a localization-heavy cross-cut slice of NetworkManager behavior: each `msgid` points to a concrete validation or state path in code.
- For follow-up research, prioritize:
  1. `fuzzy` and empty `msgstr` entries.
  2. High-impact operational messages (auth failures, IP config, VPN/plugin load errors).
  3. Generated settings-doc strings, since they shape nmcli help and interactive prompts.
