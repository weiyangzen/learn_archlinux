## `sources/base-system/networkmanager/po/en_CA.po` (Chunk `00001/00002`)

### Purpose
- GNU gettext PO catalog for NetworkManager’s `en_CA` locale.
- Provides localized UI/CLI/polkit strings, validation errors, and setting documentation text.
- In this chunk, most `msgstr` entries are empty or marked `fuzzy`, so runtime likely falls back to `msgid` (English) for many strings.

### Important symbols/configuration
- Header metadata:
  - `Project-Id-Version: NetworkManager`
  - `POT-Creation-Date: 2022-08-15`
  - `PO-Revision-Date: 2005-09-06` (very old relative to POT)
  - `Language: en_CA`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
- Translation mechanics seen here:
  - `msgid` / `msgstr` pairs
  - `msgctxt` for disambiguation (e.g., connection id fallback, long device name)
  - `#, c-format` indicates printf-style placeholders must be preserved
  - `#, fuzzy` indicates uncertain/outdated translation
- Scope of strings in this chunk includes:
  - Polkit actions (`org.freedesktop.NetworkManager.policy`)
  - Device/connection type labels (Ethernet, VPN, VLAN, WireGuard, etc.)
  - Validation and parse errors from core/libnm code
  - Large nmcli/settings documentation help text (`settings-docs.h.in`)

### Dependencies and integration role
- Depends on gettext/msgfmt tooling and NetworkManager i18n extraction pipeline.
- References source paths (`#:` comments) across NM core, libnm, nmcli, nmtui, crypto modules.
- Integrated at build/package time into locale message catalogs used by NM CLI/TUI and policy prompts.

### Risks / quality concerns
- High staleness signal: very old `PO-Revision-Date` vs much newer POT date.
- Many empty/fuzzy entries can cause inconsistent UX for `en_CA` (mixed localized vs default strings).
- `c-format` entries are sensitive: bad placeholders in translations could break formatting at runtime.
- This is a partial chunk; file tail is truncated mid-documentation sentence, so completeness checks must wait for chunk 2.

### Study notes
- Prioritize review of:
  - `#, fuzzy` entries that still carry legacy phrases unrelated to current `msgid`.
  - `c-format` and `%`-bearing strings for placeholder parity.
  - Security/polkit prompts and error strings where wording clarity matters.
- For maintenance, compare against upstream POT and regenerate/update with standard gettext workflow before editing manually.
