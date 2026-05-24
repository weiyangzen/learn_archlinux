## `sources/base-system/networkmanager/po/et.po` (chunk `00001/00002`)
### Purpose
Estonian (`et`) gettext catalog for NetworkManager UI/CLI/daemon messages. It localizes policy prompts, connection/device type labels, validation and error messages, crypto/cert handling text, and large `nmcli` settings documentation strings.

### Important symbols and configuration
- File type: GNU PO with `msgid`/`msgstr` pairs and source references (`#:`).
- Header metadata shows:
  - `Language: et`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
  - `POT-Creation-Date: 2022-08-15`
  - `PO-Revision-Date: 2017-04-21` (stale vs POT date)
- Uses gettext context and formatting controls:
  - `msgctxt` (e.g., `"connection id fallback"`, `"long device name"`)
  - `#, c-format` for `%s`, `%d`, `%u`, etc.
  - `#, fuzzy` for uncertain translations.
- Many entries in this chunk have empty `msgstr ""` (untranslated).

### Dependencies and linkage
- Depends on gettext/i18n toolchain (`xgettext`, `msgmerge`, runtime `libintl` lookup).
- Pulled from many NetworkManager components via source refs:
  - Core daemon (`src/core/*`)
  - Client libs (`src/libnm-client-impl/*`, `src/libnm-core-impl/*`)
  - CLI/TUI (`src/nmcli/*`, `src/nmtui/*`)
  - PolicyKit strings (`data/org.freedesktop.NetworkManager.policy.in.in`)
- Includes strings from generated docs (`src/libnmc-setting/settings-docs.h.in`), so this PO also affects long help/property descriptions.

### Integration role
This file is a cross-cutting localization layer: one catalog covers runtime diagnostics, configuration validation, authentication prompts, and command help across daemon + libraries + nmcli/nmtui. Missing entries fall back to English at runtime.

### Risks observed in this chunk
- Translation completeness risk: large number of empty `msgstr` entries.
- Quality risk: multiple `fuzzy` entries appear semantically wrong (same unrelated Estonian crypto-failure text reused for non-crypto messages).
- Format safety risk: many `c-format` strings require exact placeholder preservation; mistranslation can cause runtime formatting issues.
- Freshness risk: PO revision date is much older than POT date, suggesting drift against newer NetworkManager messages/features (e.g., WireGuard, MACsec, MPTCP-era text).

### Study notes
- Prioritize auditing `fuzzy` and empty entries first; they are highest impact for user-facing quality.
- Validate placeholder integrity in translated `c-format` strings (`msgfmt --check-format` during build).
- Because this is chunk 1/2, final coverage/quality assessment needs chunk 2 to confirm completion ratio and any duplicated/inconsistent terminology.
