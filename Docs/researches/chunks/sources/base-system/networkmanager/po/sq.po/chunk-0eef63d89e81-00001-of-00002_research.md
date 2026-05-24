## `sources/base-system/networkmanager/po/sq.po` (chunk `chunk-0eef63d89e81-00001-of-00002`)

- **Purpose**
  - Albanian (`sq`) gettext translation catalog for NetworkManager UI/CLI/runtime messages.
  - Localizes policy prompts, connection/device labels, validation errors, crypto/parser failures, and long `nmcli` setting documentation text.

- **Important symbols/configuration**
  - PO header metadata: `Project-Id-Version: NetworkManager`, `POT-Creation-Date: 2022-08-15`, `PO-Revision-Date: 2017-04-21`, `Language: sq`, `Plural-Forms: nplurals=2; plural=(n != 1)`.
  - Gettext markers used heavily:
    - `msgid` / `msgstr` translation pairs.
    - `msgctxt` for disambiguation (e.g., connection fallback/device name contexts).
    - `#, c-format` for `%s/%d/%u` placeholders.
    - `#, fuzzy` indicating uncertain/outdated translations.
  - Source references (`#:`) tie each string to concrete C files across `src/core`, `libnm-*`, `nmcli`, `nmtui`, and generated `settings-docs.h.in`.

- **Dependencies**
  - GNU gettext toolchain (`msgfmt`, `xgettext`, PO→MO compilation).
  - Runtime consumers are NetworkManager components and clients that call translated strings from these source paths.

- **Integration role**
  - Central localization layer for user-visible messaging across daemon behavior, device/connection validation, VPN/WireGuard flows, and interactive CLI help.

- **Risks observed in this chunk**
  - Many `msgstr ""` entries are untranslated.
  - Numerous `fuzzy` entries may be semantically wrong after upstream string drift.
  - `c-format` entries are high-risk for placeholder mismatch.
  - Translation revision date is much older than POT date, suggesting staleness.
  - Chunk ends mid-sentence (partial file view), so completeness cannot be assessed yet.

- **Study notes**
  - Prioritize fixing empty/fuzzy strings in auth/security/error paths first.
  - Validate placeholder parity and format safety with `msgfmt --check`.
  - Keep terminology consistent for core networking nouns across nmcli/nmtui text.
  - Reconcile against latest POT to catch renamed/removed upstream messages.
