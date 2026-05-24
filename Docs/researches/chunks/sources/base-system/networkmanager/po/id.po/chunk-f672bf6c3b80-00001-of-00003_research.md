## `sources/base-system/networkmanager/po/id.po` (chunk 1/3)

### Purpose
Indonesian (`id`) gettext catalog for NetworkManager. This chunk localizes user-visible strings for:
- Polkit permission prompts
- Device/connection type labels
- Validation and parser errors (IP, VPN, WireGuard, Wi-Fi security, OVS, bonding, etc.)
- Crypto/certificate failures
- `nmcli`/`nmtui` prompts and settings help text

### Important symbols/configuration
- PO header metadata:
  - `Language: id`
  - `Plural-Forms: nplurals=2; plural=n!=1;`
  - `POT-Creation-Date: 2022-08-15`
  - `PO-Revision-Date: 2019-12-31` (translation appears older than template)
- Uses standard gettext fields:
  - `msgid` / `msgstr`
  - `msgctxt` (e.g., `"connection id fallback"`, `"long device name"`)
  - flags: `c-format`, `fuzzy`
- `#:` source references map each string to originating C/policy/docs files, showing broad coverage across daemon, libnm, CLI/TUI, and settings docs.

### Dependencies
- Gettext/msgfmt pipeline (PO -> MO compilation)
- NetworkManager source string extraction (`xgettext`-style flow)
- Runtime consumers across:
  - `NetworkManager` daemon messages
  - `libnm*` validation/error surfaces
  - `nmcli`, `nmtui`, policykit-facing text

### Integration role
This file is the Indonesian localization layer for core networking UX and diagnostics. It directly impacts:
- Admin/operator troubleshooting clarity
- Correct display of security and permission warnings
- Interactive CLI/TUI configuration guidance

### Risks in this chunk
- Multiple `fuzzy` entries indicate potentially outdated or semantically stale translations.
- High placeholder density (`%s`, `%u`, `%d`, `%lld`, etc.): any mismatch can break formatting or produce confusing output.
- Terminology drift across domains (e.g., PAN/NAP, bridge/bond/team, “setting/setelan”, “gateway/rute”) may reduce consistency.
- Header date gap (`POT` newer than `PO revision`) suggests untranslated or partially updated newer strings.
- Chunk ends mid-entry (partial file view), so completeness cannot be assessed yet.

### Study notes
- Prioritize audit of all `fuzzy` and empty/English-fallback strings in later chunks.
- Verify placeholder fidelity for every `c-format` entry.
- Normalize key networking terminology for consistency across daemon/lib/CLI contexts.
- After full-file review, run `msgfmt --check` and compare against current POT to quantify missing/obsolete strings.
