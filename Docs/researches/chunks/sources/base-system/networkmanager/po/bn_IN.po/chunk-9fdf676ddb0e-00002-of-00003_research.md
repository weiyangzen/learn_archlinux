## CHUNK Notes: `sources/base-system/networkmanager/po/bn_IN.po` (chunk-9fdf676ddb0e-00002-of-00003)

### Purpose
This chunk is part of the Bengali (`bn_IN`) gettext catalog for NetworkManager. It localizes:
- End-user CLI/TUI text (`nmcli`, `nmtui`, `nm-online`) such as usage/help, prompts, errors, and state labels.
- Setting/property documentation strings imported from `src/libnmc-setting/settings-docs.h.in` (large networking option descriptions).

### Important symbols / configuration surface
- Standard gettext units: `msgid`, `msgstr`, source refs (`#:`), `#, fuzzy`, `#, c-format`, and plural entries.
- Many `msgid` strings describe NM setting keys and enum flags, e.g. `NM_SETTING_*`, `NM_DHCP_*`, `NM_TERNARY_*`, tunnel/Wi-Fi/WireGuard options.
- `c-format` strings include `%s`, `%d`, `%u`, `%zd`, `%lld` placeholders that must remain structurally valid in translation.

### Dependencies
- GNU gettext workflow (`xgettext/msgmerge/msgfmt`) and runtime localization (`libintl`).
- Upstream string producers in NetworkManager modules:
  - `libnmc-setting` docs
  - `nmcli/*` command handlers
  - `nmtui/*` UI labels and dialogs
- Accurate behavior depends on placeholder compatibility and plural-form correctness in PO metadata (not shown in this chunk).

### Integration role
When locale is `bn_IN`, this file supplies translated UI/CLI text and property descriptions across NetworkManager tools. It is user-facing documentation and operational messaging, not logic code.

### Risks observed in this chunk
- High volume of untranslated entries (`msgstr ""`) for advanced settings docs.
- Multiple `fuzzy` entries likely need review before release.
- Technical mistranslations can mislead networking/security configuration (DHCP, DNS, routing, WireGuard, Wi‑Fi security).
- Format-string mismatch risk in `c-format` entries can break runtime output.
- Terminology drift risk as upstream options evolve (many modern properties, deprecations, and plugin-specific behaviors).

### Study notes
- Prioritize QA on:
  - `c-format` and pluralized strings.
  - Security/authentication text (WEP/WPA/LEAP/PMF/FILS, VPN secrets).
  - Routing/DNS policy descriptions where nuance matters.
- Run `msgfmt --check` and targeted CLI smoke tests under `LANG=bn_IN` for `nmcli`/`nmtui`.
- Treat enum/property identifiers as immutable tokens; only explanatory prose should be translated.
