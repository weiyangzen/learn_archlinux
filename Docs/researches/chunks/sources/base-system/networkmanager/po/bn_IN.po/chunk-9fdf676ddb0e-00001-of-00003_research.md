## `sources/base-system/networkmanager/po/bn_IN.po` (chunk `00001/00003`)

**Purpose**
- Bengali (India) gettext catalog for NetworkManager user-facing text.
- Localizes daemon, `nmcli`, `nmtui`, policykit prompts, validation errors, and setting documentation strings.

**Important symbols/configuration**
- Standard PO header metadata is present:
  - `Project-Id-Version: NetworkManager`
  - `POT-Creation-Date: 2022-08-15`
  - `PO-Revision-Date: 2017-04-21` (notably older than POT)
  - `Language: bn_IN`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
  - UTF-8 charset and Zanata generator markers.
- Extensive `#:` source references map each `msgid` to concrete C/source locations.
- Many entries are marked `#, fuzzy`; several `msgstr` are empty (untranslated).

**Dependencies**
- GNU gettext PO/MO toolchain (`msgid`, `msgstr`, context, plurals, format checks).
- NetworkManager source modules referenced throughout (`src/core`, `libnm-core`, `libnmc-*`, `nmcli`, `nmtui`, policy files).

**Integration role**
- Feeds runtime localization catalogs used by NetworkManager components.
- Acts as the bn_IN interface/error surface for networking operations, auth flows, and configuration guidance.

**Risks**
- Translation staleness: PO revision (2017) vs POT timestamp (2022) suggests lag.
- Quality gaps: fuzzy and untranslated entries can produce mixed Bengali/English UX.
- Format-string safety risk in translated `c-format` entries (e.g., `%d` vs `%u` style mismatches) if not validated.
- This chunk ends mid-file/mid-entry, so full-file consistency cannot be concluded yet.

**Study notes**
- Prioritize auditing `fuzzy` + empty `msgstr` entries first.
- Run strict gettext validation (`msgfmt --check-format`) for placeholder safety.
- Compare against current template to identify newly added/changed message IDs since last full translation pass.
