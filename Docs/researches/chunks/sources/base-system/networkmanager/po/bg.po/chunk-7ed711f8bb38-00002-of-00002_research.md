## CHUNK Notes — `sources/base-system/networkmanager/po/bg.po` (chunk-7ed711f8bb38-00002-of-00002)

### Purpose
This chunk is Bulgarian (`bg`) localization data for NetworkManager components, using GNU gettext PO format. It maps English source strings (`msgid`) to Bulgarian translations (`msgstr`) for CLI/TUI/help text and setting descriptions.

### Important symbols / configuration observed
- `msgid` / `msgstr`: core translation pairs.
- Source references (`#:`) show where strings come from, mainly:
  - `src/libnmc-setting/settings-docs.h.in` (property documentation for many network settings)
  - `src/nmcli/*.c` (CLI usage, errors, status text)
  - `src/nmtui/*.c` (text UI labels/messages)
  - `src/nm-online/nm-online.c`
- Flags:
  - `#, fuzzy` marks translations needing review.
- Plural handling:
  - `msgid_plural` with `msgstr[0]`, `msgstr[1]` appears in places; some entries are empty in this chunk.
- Content coverage in this chunk is broad: IP/DHCP/DNS, Wi-Fi security, WireGuard, VLAN/VXLAN, SR-IOV, tunnel/macsec/team/bond settings, plus nmcli command help and runtime errors.

### Dependencies
- GNU gettext toolchain (`po` -> compiled catalogs) and runtime locale selection.
- Tight coupling to upstream string keys from `nmcli`, `nmtui`, `libnmc-setting`, `nm-online`.
- Any source-string change in code impacts these entries (matching by exact `msgid`).

### Integration role
This file is the user-facing localization layer for Bulgarian in NetworkManager tooling. It affects:
- Command help/documentation clarity in `nmcli`.
- Error/status comprehension for diagnostics.
- Discoverability of advanced network profile options in localized workflows.

### Risks / quality concerns (from this chunk only)
- Many `msgstr ""` entries: untranslated strings will fall back to English, producing mixed-language UX.
- Multiple `fuzzy` entries: potentially outdated or semantically incorrect translations.
- Highly technical terms (routing, DHCP options, security flags) are error-prone; mistranslation can mislead configuration decisions.
- Very long settings-doc strings are hard to keep synchronized with evolving behavior, increasing drift risk.

### Study notes
- Prioritize review of `fuzzy` and empty `msgstr` entries tied to:
  - security/authentication,
  - routing/default-route behavior,
  - DHCP/DNS options,
  - destructive/activation error messages.
- Validate plural forms and interactive prompts (`nmcli connection edit`, delete/confirm flows) for correctness and consistency.
- For future audits, diff this PO against current POT/template to find stale or obsolete entries quickly.
