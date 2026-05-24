# Research: sources/base-system/networkmanager/po/ko.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/networkmanager/po/ko.po`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/networkmanager/po/ko.po/chunk-2e73acacc887-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/base-system/networkmanager/po/ko.po/chunk-2e73acacc887-00002-of-00003_research.md` |
| 3 | 524288-611302 | `Docs/researches/chunks/sources/base-system/networkmanager/po/ko.po/chunk-2e73acacc887-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-2e73acacc887-00001-of-00003`

## `sources/base-system/networkmanager/po/ko.po` (chunk `00001/00003`)  

### Purpose
This file is the Korean (`ko`) GNU gettext catalog for NetworkManager UI/CLI/log/policy strings.  
This chunk shows the catalog header plus a large block of translated runtime messages and nmcli/nmtui setting help text.

### Important symbols and configuration
- `msgid` / `msgstr`: source English string to Korean translation mapping.
- `msgctxt`: disambiguation context (for example connection-id fallback format).
- `#:` source references: links each string to exact C/header source locations across NetworkManager modules.
- `#, fuzzy`: translation marked approximate/outdated and needing review.
- Header metadata:
  - `Project-Id-Version: NetworkManager`
  - `POT-Creation-Date: 2022-08-15`
  - `PO-Revision-Date: 2020-08-23`
  - `Language: ko`
  - `Plural-Forms: nplurals=1; plural=0;`
- Translator guidance comments (Korean) define preferred terminology consistency (bridge, tunnel, team, etc.).

### Dependencies
- GNU gettext toolchain (`xgettext`, `msgmerge`, `msgfmt`) and locale loading at runtime.
- NetworkManager source tree modules referenced in this chunk:
  - Core daemon/policy/device handling.
  - `libnm-core`, `libnm-client`, `libnmc-*`, `nmcli`, `nmtui`, crypto backends.
- Build/install locale packaging so compiled MO files are shipped and discoverable.

### Integration role
- User-visible text layer for almost all operator touchpoints:
  - PolicyKit authorization prompts.
  - Device/connection type labels.
  - Validation and parser errors.
  - Secret prompts/auth flows.
  - nmcli interactive help and settings documentation.
- If a key is untranslated/fuzzy, runtime typically falls back to English, affecting UX consistency.

### Risks observed in this chunk
- Significant `fuzzy` markers indicate potentially stale/incorrect wording after upstream msgid changes.
- Multiple empty `msgstr ""` entries appear in this chunk (newer strings likely not yet translated), causing English fallback.
- Old `PO-Revision-Date` vs newer POT date suggests translation lag.
- Some wording inconsistencies/typos are visible (can confuse operators in failure/debug scenarios).
- Chunk is partial (`00001/00003`) and ends mid-entry, so full-file quality cannot be concluded yet.

### Study notes
- Prioritize review of:
  - `fuzzy` entries.
  - Empty `msgstr` entries.
  - Security/network-critical validation messages (UUID, key/cert, routing, WireGuard, 802.1x).
- Compare against adjacent chunks for completion and consistency before judging catalog health.
- For terminology QA, use the translator guidance at file top as the canonical style baseline.

### Chunk 2: `chunk-2e73acacc887-00002-of-00003`

## `sources/base-system/networkmanager/po/ko.po` (chunk `2e73acacc887-00002-of-00003`)

**Purpose**
- Korean (`ko`) gettext catalog for NetworkManager user-facing text.
- This chunk is mostly long-form property documentation strings (from `settings-docs.h.in`) plus CLI/TUI/runtime messages (from `nmcli`, `nm-online`, `nmtui`).

**Important symbols/configuration surfaced in this chunk**
- Standard gettext entries: `msgid` (source English), `msgstr` (Korean translation), source refs like `#: src/libnmc-setting/settings-docs.h.in:...`.
- Numerous `NMSetting*` properties and enums are documented in localized form, including:
- IP/DHCP/DNS (`ipv4.*`, `ipv6.*`, IAID/DUID, `dns-priority`, `ignore-auto-dns`, route-table/policy routing).
- L2/L3 device settings (bridge/STP/VLAN, bonding/team, SR-IOV, TC, tunnels, VXLAN, VRF, MACsec, WireGuard).
- Wi-Fi and Wi-Fi security (BSSID lock, hidden SSID, PMF/FILS, key-mgmt modes, WEP/WPA/SAE/OWE).
- Secret-bearing fields and secret flags (`*-password`, `*-key`, `Flags indicating how to handle ...`).
- Markers indicating translation quality/state: several `#, fuzzy` entries and multiple empty `msgstr ""` (untranslated).

**Dependencies**
- Gettext localization pipeline (`po` catalog consumption at build/runtime).
- Source string providers across modules:
- `src/libnmc-setting/settings-docs.h.in` for property descriptions.
- `src/nmcli/*.c`, `src/nm-online/*.c`, `src/libnmt-newt/*.c`, `src/nmtui/*.c` for command help, prompts, and errors.
- Indirectly tied to external stack terminology (kernel networking, `wpa_supplicant`, `dhclient`, WireGuard, OVS/teamd).

**Integration role**
- Drives localized UX for:
- `nmcli` interactive/editor/help output and error text.
- `nm-online` status/errors.
- Setting/property descriptions shown to users/admins configuring connections.
- Acts as a contract layer between evolving code semantics and end-user comprehension in Korean.

**Risks**
- `fuzzy` and empty translations indicate potential drift from current upstream semantics (especially around newer options/defaults).
- Security/behavior-sensitive strings (DHCP IDs, DNS priority/split DNS, MAC randomization, WireGuard routing automation) can mislead if translation lags subtle logic changes.
- Very long technical strings increase risk of truncation, grammar ambiguity, or mistranslation of defaults/deprecation notes.
- Mixed-era content (deprecated fields alongside new fields) can confuse operators if not kept synchronized.

**Study notes**
- This chunk transitions from setting-doc descriptions to operational CLI/TUI strings; both should be reviewed separately for QA.
- Prioritize audit of `fuzzy` and blank `msgstr` entries first; they are highest signal for correctness gaps.
- For full-file assessment, cross-check chunk 1/3 and 3/3 for PO header metadata (`Plural-Forms`, translator comments, project/version context) and consistency of terminology across all networking domains.

### Chunk 3: `chunk-2e73acacc887-00003-of-00003`

## CHUNK Research Notes — `sources/base-system/networkmanager/po/ko.po` (chunk `...00003-of-00003`)

### Purpose
This chunk is a Korean gettext PO segment for NetworkManager CLI/TUI user-facing text. It localizes:
- `nmcli` connection/device/general command help, prompts, errors, and status lines.
- `nmtui` labels, dialogs, connection editor fields, and protocol-specific UI strings.

### Important Symbols / Configuration Signals
- Standard gettext markers: `msgid`/`msgstr`, source refs (`#: src/...`), and translator state flags (`#, fuzzy`).
- Format-sensitive entries: many `#, c-format` strings with placeholders (`%s`, `%d`, `%u`, `%lld`) that must stay structurally aligned.
- Context/plural usage appears:
  - `msgctxt` (e.g., `"nmcli-overview"`, `"Wi-Fi"`, `"seconds"`).
  - `msgid_plural` for count-dependent strings.
- One visible untranslated entry: `nmcli device checkpoint` usage block has empty `msgstr`.
- Large obsolete catalog present (`#~ ...`), indicating retained historical translations not currently active.

### Dependencies
- Depends on gettext tooling/runtime and exact source-string matching from:
  - `src/nmcli/*.c`, `src/nmtui/*.c`.
- Functionally tied to NetworkManager command grammar and option names (must remain exact for usability/help correctness).

### Integration Role
- This file is the Korean localization layer used when `ko` locale is active.
- It directly impacts operator experience for command discovery, troubleshooting, and interactive prompts (including sensitive workflows like Wi-Fi credentials, VPN, checkpoint/reload operations).

### Risks
- `fuzzy` entries may be outdated or semantically wrong if merged without review.
- Placeholder corruption risk in `c-format` strings can cause runtime formatting issues.
- Help-text drift risk: source command behavior may evolve while translation lags (notably newer areas like checkpoint/WireGuard/reload).
- Terminology inconsistency is visible in places, which can mislead users in operational commands.

### Study Notes
- Prioritize review of all `fuzzy` and empty `msgstr` entries in this region.
- Validate `%` placeholder parity against current `msgid`.
- Recheck newly introduced command help blocks (`device checkpoint`, `general reload`, WireGuard-related TUI labels) for completeness and accuracy.
