### `sources/base-system/networkmanager/po/gu.po` (chunk `00002/00002`)

**Purpose**  
Gujarati (`gu`) gettext catalog for NetworkManager, covering long-form setting/property docs plus runtime CLI/TUI strings (especially `nmcli`, `nm-online`, and `nmtui`).

**Important symbols/configuration observed**  
- Gettext units: `msgid` (source EN), `msgstr` (Gujarati translation), source refs via `#:`.  
- Translation state markers: `#, fuzzy` (needs review), plus many empty `msgstr ""` (untranslated).  
- Format-sensitive entries: `c-format`, `%s/%d/%u/%lld`, escaped newlines `\n`, and interactive prompts.  
- Pluralization forms present: `msgid_plural` with `msgstr[0]`/`msgstr[1]`.  
- Context/scoping markers present: `msgctxt`, and obsolete historical entries prefixed `#~`.

**Dependencies**  
- GNU gettext toolchain and PO compilation flow.  
- Upstream string extraction from NetworkManager sources (`src/libnmc-setting/settings-docs.h.in`, `src/nmcli/*.c`, `src/nmtui/*.c`, etc.).  
- Runtime consumers: `nmcli`, `nm-online`, `nmtui`, libnmc docs/help output.

**Integration role**  
This file localizes user-facing network configuration semantics and command UX. In this chunk, it includes critical docs for DHCP/DNS/routing/tunnels/VPN/Wi-Fi/WireGuard plus command usage and error text used directly in terminal workflows.

**Risks**  
- High untranslated surface area in this chunk (`msgstr ""`) means English fallback/incomplete Gujarati UX.  
- `fuzzy` entries may be semantically wrong for technical terms.  
- Placeholder or newline mishandling can break formatting or runtime output clarity.  
- Command/help strings include literals users must type; inaccurate translation can mislead command usage.  
- Security/network terms (WPA/WPA3, PMF, FILS, DUID/IAID, policy routing) are precision-sensitive.

**Study notes**  
- Large block maps to `NMSetting*` property documentation; this is effectively localized API/operator documentation embedded in CLI/UI.  
- Numerous “Since …” / “Deprecated …” notes indicate version-coupled text that should be audited with upstream updates.  
- This chunk shifts from property docs into operational UX text for `nmcli`/`nmtui`; review priority should focus on:  
`c-format` correctness, command syntax fidelity, and fuzzy/untranslated critical error/help paths.
