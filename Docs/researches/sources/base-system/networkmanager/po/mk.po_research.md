# Research: sources/base-system/networkmanager/po/mk.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/networkmanager/po/mk.po`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/networkmanager/po/mk.po/chunk-e3ae5558dbf5-00001-of-00002_research.md` |
| 2 | 262144-378257 | `Docs/researches/chunks/sources/base-system/networkmanager/po/mk.po/chunk-e3ae5558dbf5-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-e3ae5558dbf5-00001-of-00002`

### `sources/base-system/networkmanager/po/mk.po` (chunk `00001/00002`)

**Purpose**
- Macedonian (`mk`) gettext catalog for NetworkManager UI/CLI/errors/help text.
- Maps `msgid` (English source strings) to `msgstr` (Macedonian translations) across core daemon, `libnm*`, `nmcli`, `nmtui`, policykit prompts, and settings documentation text.

**Important symbols/configuration in this chunk**
- PO header metadata:
  - `Project-Id-Version: NetworkManager`
  - `POT-Creation-Date: 2022-08-15`
  - `PO-Revision-Date: 2016-04-16`
  - `Language: mk`
  - `Plural-Forms: nplurals=3; plural= n==1 || n%10==1 ? 0 : 1`
  - `X-Generator: Zanata 3.9.6`
- Localization mechanics present:
  - `msgctxt` (e.g., `"connection id fallback"`, `"long device name"`) for disambiguation.
  - `#, c-format` markers indicating runtime format placeholders must be preserved.
  - `#, fuzzy` appears on some entries, indicating uncertain/outdated translation state.
- Content coverage in this chunk includes:
  - Policy authorization messages (`org.freedesktop.NetworkManager.policy`).
  - Connection/device type labels (Ethernet, Wi‑Fi, VLAN, WireGuard, etc.).
  - Validation and error strings from many subsystems (IP config, VPN, crypto, OVS, team, bridge, tunnel).
  - Very long user-facing setting docs from `settings-docs.h.in`.

**Dependencies**
- Depends on gettext toolchain and runtime locale loading.
- Tied to many source files via `#:` references (core C files, nmcli/nmtui/libnm modules).
- Formatting correctness depends on placeholder compatibility with C `printf`-style call sites.

**Integration role**
- Central localization artifact used when `LANG=mk*`; affects daemon errors, CLI output, TUI prompts, and help/docs text consistently across modules.
- Acts as a cross-cutting UX layer rather than business logic.

**Risks observed in this chunk**
- Many `msgstr ""` entries are untranslated, so Macedonian users will see English fallback broadly.
- Old `PO-Revision-Date` vs newer POT date suggests possible drift from current source strings.
- `fuzzy` entries can produce inaccurate wording if not reviewed.
- High risk of runtime format issues if `%s/%d/%u` placeholders are mistranslated in later edits.
- Chunk ends mid-file (truncated), so completeness/consistency cannot be assessed yet.

**Study notes**
- In chunk `00002/00002`, verify:
  - Remaining entries and whether plural forms (`msgid_plural`) appear.
  - Placeholder parity checks (`msgid` vs `msgstr`) for `c-format` lines.
  - Count and prioritize untranslated/fuzzy high-visibility strings (nmcli errors, policy prompts, secrets/auth dialogs).

### Chunk 2: `chunk-e3ae5558dbf5-00002-of-00002`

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
