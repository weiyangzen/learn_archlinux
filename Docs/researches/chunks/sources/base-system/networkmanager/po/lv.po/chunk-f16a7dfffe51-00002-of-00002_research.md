## CHUNK Notes — `sources/base-system/networkmanager/po/lv.po` (chunk 2/2)

### Purpose
This chunk is a **Latvian gettext catalog segment** for NetworkManager UI/CLI text.  
It localizes:
- `settings-docs.h.in` property descriptions (Ethernet/Wi‑Fi/WireGuard/WPAN/etc.).
- `nm-online`, `nmcli`, and `nmtui` help text, prompts, status strings, and errors.

### Important symbols/configuration surfaced in this chunk
- **Network setting property docs** (as translatable prose): MAC handling (`cloned-mac-address`, `assigned-mac-address` semantics), MTU, WoL flags, Wi‑Fi security modes (`wpa-psk`, `sae`, `owe`, PMF/FILS), WireGuard routing/fwmark behavior, hostname policy priorities, device matching constraints.
- **CLI contract text** for `nmcli` subcommands:
  - `connection` (`show/up/down/add/modify/edit/delete/import/export/migrate/...`)
  - `device` (`status/show/connect/reapply/modify/disconnect/delete/wifi/lldp/checkpoint`)
  - `general/networking/radio/monitor`
- **Interactive editor command vocabulary**: `goto`, `set`, `add`, `remove`, `verify`, `save`, `activate`, `quit`.
- **State/error labels** used in output parsing contexts (`activated`, `deactivated`, `Error: ...`, connectivity states).

### Dependencies
- GNU gettext PO pipeline (`msgid`/`msgstr`, fuzzy markers, plural forms).
- Upstream source string emitters in:
  - `src/libnmc-setting/settings-docs.h.in`
  - `src/nm-online/*.c`
  - `src/nmcli/*.c`
  - `src/nmtui/*.c`
- Runtime locale selection in NetworkManager tooling.

### Integration role
This file sits at the **presentation boundary**:
- No networking logic is implemented here.
- It directly affects user-facing behavior in Latvian locale for CLI/TUI docs, prompts, diagnostics, and security-setting explanations.
- It supports consistency across `nmcli`, `nmtui`, and docs-derived property descriptions.

### Risks
- Many entries in this chunk are still `msgstr ""` or `#, fuzzy`, implying **incomplete/stale localization**.
- Several older fuzzy translations appear semantically off relative to newer msgids, risking misleading output.
- Translation of CLI text can impact users/scripts relying on localized output; upstream even warns some messages are parse-sensitive.
- Security-sensitive docs (WEP/WPA/PMF/FILS/WireGuard routing) being untranslated can reduce operator comprehension.

### Study notes
- Prioritize reviewing untranslated/fuzzy entries tied to:
  1. Security/authentication,
  2. Route/default-route/WireGuard behavior,
  3. `nmcli` command usage/help blocks.
- Cross-check this PO against current template (`.pot`) to detect msgid drift.
- Validate plural forms and formatting tokens (`%s`, `%d`, positional `%1$s`) to avoid runtime formatting issues.
