## `sources/base-system/networkmanager/po/gl.po` (chunk `00002-of-00002`)

### Purpose
Galician (`gl`) gettext catalog for NetworkManager user-facing text. This chunk is mostly:
- Long property documentation strings from `src/libnmc-setting/settings-docs.h.in` (SR-IOV, TC, team, tun/tap, VLAN, VPN, VXLAN, WireGuard, Wi-Fi, 802.15.4, hostname policy, OVS/veth).
- CLI/TUI strings for `nm-online`, `nmcli` (`connection`, `device`, `general`, `radio`, etc.), and `nmtui` dialogs, prompts, errors, and help text.

### Important Symbols / Configuration
- Gettext entry structure: `msgid` (source English), `msgstr` (Galician translation).
- Source mapping comments: `#:` point to exact C/header locations.
- Quality/state markers: `#, fuzzy` indicates uncertain/outdated translations.
- Obsolete historical entries: `#~ msgid` / `#~ msgstr`.
- Plural handling appears (`msgid_plural` + indexed `msgstr[...]`) for count-sensitive messages.

### Dependencies
- GNU gettext/libintl pipeline (`.po` -> compiled `.mo` at build/install time).
- NetworkManager components emitting these strings (`nmcli`, `nmtui`, `nm-online`, libnmc setting docs).
- Runtime locale selection (`LANG`, `LC_MESSAGES`) for activation.

### Integration Role
This file is the localization layer between NetworkManager core code and Galician-speaking users:
- Command help and interactive editor guidance.
- Operational errors/warnings/status transitions.
- Property descriptions shown in CLI editors/docs, including advanced networking features.

### Risks
- Many entries in this chunk are untranslated (`msgstr ""`) for new/complex help text, causing mixed-language UX.
- Multiple `fuzzy` entries can be semantically wrong or stale after source string changes.
- Large technical paragraphs (routing/WireGuard/Wi-Fi security) are high-impact; inaccurate translation can mislead configuration decisions.
- Some inconsistencies/typos in translated output indicate potential QA gaps.

### Study Notes
- This chunk is a good map of NetworkManager feature surface area from a user-text perspective.
- The `settings-docs.h.in` block effectively enumerates supported connection properties and defaults.
- `nmcli` usage/help blocks here can be used to trace command grammar and expected argument validation paths in source code.

