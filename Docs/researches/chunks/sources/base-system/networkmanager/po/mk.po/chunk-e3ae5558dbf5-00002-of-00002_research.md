## `sources/base-system/networkmanager/po/mk.po` (chunk `00002/00002`)

**Purpose**  
This chunk is a GNU gettext PO localization segment for NetworkManager’s Macedonian (`mk`) locale. It localizes user-facing text from `libnmc-setting`, `nm-online`, `nmcli`, and `nmtui`.

**Important symbols/configuration surfaced in this chunk**  
- Large property-description strings from `settings-docs.h.in`, especially Wi-Fi/WireGuard/security behavior (`AllowedIPs` routing, `private-key`, AP isolation, MAC randomization, PMF, FILS, WEP/WPA/SAE/OWE modes, WPS flags).  
- Many enum-like constants embedded in docs: `NM_TERNARY_*`, `NM_SETTING_*`, `NM_WEP_KEY_TYPE_*`.  
- Extensive `nmcli` help/usage text for `connection`, `device`, `general`, `radio`, `networking`, `agent`, `monitor`.  
- Interactive editor/TUI command help (`goto`, `set`, `add`, `remove`, `verify`, `save`, `activate`, `quit`).  
- Pluralized entries (`msgid_plural` with `msgstr[0..2]`) and context-qualified entries (`msgctxt`), which are important for correct grammar/UI disambiguation.  
- Multiple `#, fuzzy` markers indicating translations needing review.

**Dependencies**  
- Gettext PO workflow (`msgid`/`msgstr`, plural forms, context).  
- String extraction references into many source modules (`src/nmcli/*.c`, `src/nmtui/*.c`, `src/libnmc-setting/settings-docs.h.in`, `src/nm-online/*.c`).  
- Runtime consumers are CLI/TUI paths where localized strings are displayed.

**Integration role**  
This file is the locale layer bridging core NetworkManager logic to Macedonian UX. It directly affects command discoverability, error comprehension, and correctness of security/network configuration guidance in CLI/TUI.

**Risks observed in this chunk**  
- Many empty `msgstr ""` entries imply fallback to English at runtime.  
- `fuzzy` entries may be stale or semantically incorrect.  
- Security-sensitive text (WEP/WPA/WPS/PMF/FILS/keys/password prompts) is high-impact if mistranslated.  
- Mixed translated/untranslated output can reduce operator trust and increase misconfiguration risk.

**Study notes**  
- Prioritize review of fuzzy + empty entries tied to `nmcli connection/device` errors and Wi-Fi security docs.  
- Check plural/context entries for Macedonian grammar consistency.  
- Validate terminology consistency for “connection/profile/device/setting/property” across `nmcli` and `nmtui` strings.
