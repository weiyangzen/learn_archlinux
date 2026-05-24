## `sources/base-system/networkmanager/po/mr.po` (chunk 1/2)

### Purpose
Marathi (`mr`) localization catalog for NetworkManager, using GNU gettext `.po` format.  
It translates user-facing strings across daemon, core libs, `nmcli`, `nmtui`, policy prompts, crypto errors, and setting-validation messages.

### Important symbols and configuration
- PO metadata header:
  - `Project-Id-Version: NetworkManager`
  - `POT-Creation-Date: 2022-08-15`
  - `PO-Revision-Date: 2017-04-21` (notably older than POT date)
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
  - `Language: mr`
- Core gettext fields used heavily:
  - `msgid` / `msgstr`
  - `msgctxt` (context-specific translations, e.g. connection-id fallback)
  - Flags like `#, fuzzy` and `#, c-format`
- Source references (`#:`) map each string to exact NetworkManager modules (policy, device types, VPN, WireGuard, OVS, IP config, crypto, etc.), making this file a broad index of user-visible error/validation surfaces.

### Dependencies
- Gettext toolchain/runtime (`libintl`) for message lookup.
- NetworkManager build/i18n pipeline that extracts strings into POT and merges into this PO.
- Runtime components consuming these strings:
  - core daemon and settings validators
  - `libnm*` libraries
  - `nmcli` / `nmtui`
  - policy/auth dialogs

### Integration role
This file provides Marathi text for almost every layer of NetworkManager UX:
- authorization/polkit actions
- connection/device type labels
- low-level validation and parse errors
- interactive prompts and help text
- crypto/certificate/password failure diagnostics

If translations are missing, fuzzy, or stale, users fall back to English or get degraded clarity in troubleshooting flows.

### Risks observed in this chunk
- **Staleness risk:** revision date (2017) vs POT date (2022) suggests drift from current source strings.
- **Coverage gaps:** many `msgstr ""` entries and many `fuzzy` flags imply incomplete/low-confidence translations.
- **Format-string risk:** some translated `c-format` entries differ in specifier shape (`%d` vs `%u`, etc.); these require strict placeholder parity checks.
- **Consistency risk:** technical terms (e.g., VPN/WireGuard/OVS/security modes) are mixed between transliteration and English; could reduce usability.
- **Chunk boundary risk:** this chunk ends mid-string in generated settings docs, so full-context review requires chunk 2.

### Study notes
- Prioritize QA on:
  - `#, c-format` entries
  - `fuzzy` entries
  - empty `msgstr` for security/network-failure paths
- Useful follow-up checks for full file:
  - placeholder consistency (`msgfmt --check-format`)
  - untranslated/fuzzy inventory
  - terminology normalization for recurring networking/security terms.
