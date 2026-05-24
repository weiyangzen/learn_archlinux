# Research: sources/base-system/networkmanager/po/sr.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/networkmanager/po/sr.po`
Chunk count: 4

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/networkmanager/po/sr.po/chunk-f601a707d64d-00001-of-00004_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/base-system/networkmanager/po/sr.po/chunk-f601a707d64d-00002-of-00004_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/base-system/networkmanager/po/sr.po/chunk-f601a707d64d-00003-of-00004_research.md` |
| 4 | 786432-800629 | `Docs/researches/chunks/sources/base-system/networkmanager/po/sr.po/chunk-f601a707d64d-00004-of-00004_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-f601a707d64d-00001-of-00004`

## `sources/base-system/networkmanager/po/sr.po` (chunk `f601a707d64d-00001-of-00004`)

### Purpose
This chunk is a Serbian (`Language: sr`) gettext PO catalog for NetworkManager UI/CLI/policy strings. It localizes user-facing text across daemon errors, validation messages, device/connection type names, and `nmcli`/`nmtui` prompts.

### Important symbols and configuration
- PO header metadata is present and important for tooling/runtime:
  - `POT-Creation-Date: 2026-03-12`
  - `PO-Revision-Date: 2026-03-20`
  - `Plural-Forms: nplurals=4; ...`
  - `Content-Type: text/plain; charset=UTF-8`
- Core gettext constructs used throughout:
  - `msgid` / `msgstr`
  - `msgctxt` (e.g., connection-id fallback context)
  - flags like `#, c-format` for printf-style placeholders.
- Source references (`#:`) map each string to specific upstream files (e.g., `src/core/...`, `src/libnm-core-impl/...`, `src/nmcli/...`, policy file paths), indicating broad coverage of NM subsystems.
- This partial chunk ends mid-entry, so it is not a complete file view.

### Dependencies
- Depends on gettext/msgfmt pipeline (PO -> MO).
- Depends on stability of source `msgid` strings in NetworkManager code and policy templates.
- Runtime dependency is locale selection (`sr`) by tools/components using gettext domains (daemon, libnm, nmcli, nmtui, plugins).

### Integration role
- Provides Serbian localization for:
  - PolicyKit action descriptions/errors.
  - Connection/device labels (Ethernet, Wi-Fi, VLAN, WireGuard, OVS, etc.).
  - Validation/parse errors for settings, keyfiles, IP routing rules, VPN/plugin/crypto flows.
  - Interactive secret prompts and help text in nmcli/nmtui.
- Effect: improves operator usability and debugging for Serbian users without changing behavior.

### Risks
- Placeholder integrity risk (`%s`, `%u`, `%lld`, ordered formats): any mismatch can break output or crash in strict format paths.
- Terminology consistency risk across many subsystems (e.g., “controller/port”, crypto terms, OVS/WireGuard vocabulary).
- Pluralization risk due complex Serbian plural rule (`nplurals=4`).
- Partial-chunk risk: cannot assess untranslated/fuzzy/obsolete entries outside this segment.

### Study notes
- When reviewing/editing, prioritize:
  - `c-format` placeholder parity checks.
  - Consistency of technical terms and script style (Cyrillic-heavy in this chunk).
  - Validation/error strings because they are high-impact for troubleshooting.
- For future diffs, track `POT-Creation-Date` and changed `msgid`s to identify localization drift quickly.

### Chunk 2: `chunk-f601a707d64d-00002-of-00004`

## CHUNK Notes — `sources/base-system/networkmanager/po/sr.po` (bytes `262144-524288`)

### Purpose
This chunk is Serbian (`sr`) localization data for NetworkManager setting documentation strings.  
It maps English `msgid` help text (from `src/libnmc-setting/settings-docs.h.in`) to Serbian `msgstr` for user-facing docs in tools like `nmcli`/libnmc-based UIs.

### Important symbols / configuration surfaced in this chunk
- PO structure: repeated `#: source-reference`, `msgid`, `msgstr`.
- Source coupling: almost all entries reference `src/libnmc-setting/settings-docs.h.in:<line>`.
- Major setting families covered in this slice:
  - `connection.*` (identity, UUID, stable-id, wait timeouts, LLDP/LLMNR/mDNS, MPTCP, MUD URL, metered, multi-connect)
  - `802-1x.*` (EAP methods, cert paths, phase2 auth, password/pin flags, system CA behavior)
  - `adsl.*`, `bluetooth.*`, `bond.*`, `bridge.*`, `bridge-port.*`
  - `cdma.*`, `gsm.*`, LTE initial EPS bearer options
  - `ipv4.*`, `ipv6.*` (DHCP IDs, DUID/IAID, DNS options/priority/search, routing table, may-fail, method, privacy, addr-gen)
  - tunnel settings (`ip-tunnel.*`), `ipvlan.*`, `macsec.*`, `macvlan.*`
  - `ovs-*`, `sriov.*`, `tc.*`, `team.*`, `tun.*`, PPP/PPPoE/proxy/serial settings.
- Enum/flag-heavy docs are common (`default=-1`, bitmasks like `0x1/0x2/...`, deprecated aliases).

### Dependencies
- Direct textual dependency on upstream docs template `settings-docs.h.in`.
- Runtime meaning depends on NetworkManager core behavior, DHCP plugins, DNS plugins (`systemd-resolved`, `dnsmasq`), supplicants (`wpa_supplicant`), and kernel/sysctl features referenced in text.
- Translation quality depends on consistency of technical tokens preserved verbatim (`NetworkManager.conf`, `ip-mptcp(8)`, RFC refs, property keys).

### Integration role
This file is not executable logic; it is documentation-localization infrastructure.  
Its correctness affects operator comprehension, safe configuration, and troubleshooting accuracy in Serbian locales.

### Risks observed
- High drift risk: many entries include versioned/deprecated semantics (e.g., “Deprecated 1.46/1.52”), plugin-specific caveats, and default fallbacks likely to change upstream.
- Security-sensitive wording must be exact (cert validation, MITM warnings, auth flags); mistranslation could lead to unsafe configs.
- Dense flag/value docs are error-prone in translation (negations, default inheritance, mutually exclusive properties).
- Chunk ends mid-entry (`src/libnmc-setting/settings-docs.h.in:391`), so this is incomplete context by design.

### Study notes
- For review passes, prioritize:
  1. Entries with security implications (`802-1x`, cert checks, password flags, DHCP identity options).
  2. Entries with `default`/fallback resolution logic and plugin-conditional behavior.
  3. Deprecated/alias properties where wording must clearly redirect to replacement keys.
- Maintain strict preservation of property names and literals in English while localizing explanatory prose.

### Chunk 3: `chunk-f601a707d64d-00003-of-00004`

## `sources/base-system/networkmanager/po/sr.po` (CHUNK `f601a707d64d-00003-of-00004`)

### Purpose
This chunk is Serbian (`sr`) localization data for NetworkManager, mainly:
- Property documentation text sourced from `src/libnmc-setting/settings-docs.h.in` (network profile schema/help).
- CLI/TUI runtime strings from `nm-online`, `nmcli`, and `nmtui` modules (usage, prompts, errors, status messages).

### Important symbols / configuration surfaced in this chunk
- **Network setting properties**: VLAN, VPN, VXLAN, WireGuard, Wi-Fi/Wi-Fi security, Ethernet, s390, GENEVE, WPAN/802.15.4, OVS, hostname policy, offload/tx queue tunables.
- **Behavioral defaults and enums** embedded in docstrings:
  - MAC policy values: `preserve`, `permanent`, `random`, `stable`, `stable-ssid`.
  - WireGuard route automation flags (`ip4-auto-default-route`, `ip6-auto-default-route`, `peer-routes`, `fwmark` behavior).
  - Wi-Fi security modes (`wpa-psk`, `sae`, `wpa-eap`, `pmf`, `fils`, WEP/LEAP details).
  - VLAN flags and backward-compatibility note around D-Bus default values.
- **D-Bus/property naming compatibility notes** (e.g., `assigned-mac-address` vs deprecated `cloned-mac-address`).
- **Command UX surface**:
  - `nmcli connection ...`, `nmcli device ...`, `nmcli general ...`, `nmcli radio ...`, interactive editor commands (`goto`, `set`, `describe`, `save`, etc.).
  - `nm-online` operational/error messages.

### Dependencies
- GNU gettext PO workflow (`msgid`/`msgstr`, plural forms, format placeholders).
- Direct coupling to source strings in:
  - `src/libnmc-setting/settings-docs.h.in`
  - `src/nmcli/*.c`
  - `src/nm-online/*.c`
  - `src/nmtui/*.c`
- Runtime depends on locale selection and exact msgid matching.

### Integration role
This file is the Serbian language layer for both:
- **Operator-facing docs/help** (property descriptions, command help).
- **Operational feedback** (errors, warnings, activation/deactivation states).
It is critical for localized usability of NetworkManager CLI/TUI flows and settings interpretation.

### Risks
- **Placeholder integrity risk**: `%s`, `%d`, `%u`, `%lld`, escaped quotes, and newline structure must remain exact.
- **Semantic drift risk**: very technical strings (routing, crypto, tunnel flags, D-Bus compatibility notes) are easy to mistranslate.
- **Command-syntax risk**: translator notes explicitly say not to translate command keywords in some blocks; violations can break user guidance.
- **Consistency risk**: long usage blocks across `nmcli` subcommands can diverge or become partially outdated vs upstream source.

### Study notes
- This chunk heavily covers **advanced networking semantics** (WireGuard/VXLAN/GENEVE/Wi-Fi security), not just UI labels.
- For QA, prioritize:
  1. format-specifier checks,
  2. command/help block fidelity,
  3. high-impact security/routing descriptions,
  4. plural-form correctness in Serbian.

### Chunk 4: `chunk-f601a707d64d-00004-of-00004`

## `sources/base-system/networkmanager/po/sr.po` (chunk `f601a707d64d-00004-of-00004`)

- **Purpose**: Serbian (`sr`) gettext catalog for NetworkManager, specifically UI strings used by `nmtui` modules in this chunk (IPv4/IPv6, Wi‑Fi, PPP, WireGuard, MACsec, connection activation/editing, hostname/radio controls, and CLI usage/errors).

- **Important symbols/configuration**:
  - `msgid` / `msgstr` pairs localize user-facing text.
  - Source references (`#: src/nmtui/...`) map each string to exact C source locations.
  - `msgctxt` disambiguates identical English terms in different contexts (for example Wi‑Fi mode/security, WEP key index, seconds unit).
  - `#, c-format` marks format-string entries requiring placeholder fidelity (for example `%s` in activation/deletion/contact errors).
  - Translator notes/comments appear for edge cases (for example dynamic-WEP “FIXME” unsupported text).

- **Dependencies**:
  - GNU gettext tooling and `.po` compilation flow (into runtime message catalogs).
  - NetworkManager `nmtui` code paths listed in references; runtime selection depends on locale settings and installed language packs.
  - Correct interpolation behavior from C `printf`-style formatting.

- **Integration role**:
  - Provides localized terminal UX for configuration and operational flows:
    - Connection lifecycle (`Activate`, `Deactivate`, create/delete/edit).
    - Network feature setup (Wi‑Fi security variants, PPP compression/encryption, WireGuard peer fields, MACsec validation, VLAN/team/veth).
    - Device/radio/scan status and error reporting.
  - Helps align low-level network features with user-comprehensible prompts in Serbian environments.

- **Risks observed in this chunk**:
  - Placeholder integrity risk in `c-format` entries if `%s` is altered/removed.
  - Terminology consistency risk across security/protocol terms (WEP/WPA/MPPE/OWE/EAP) affecting operator clarity.
  - Potential string-quality anomalies visible in chunk (for example WEP key index `4` translation format differs from `1/2/3`; some protocol wording may read awkwardly), which can reduce UX quality.
  - Unsupported-feature text (“No support for dynamic-wep yet...”) is user-visible and may require periodic review as feature support changes.

- **Study notes**:
  - Focus review on high-impact operational/error strings and all `c-format` lines first.
  - Cross-check context-tagged entries (`msgctxt`) for consistency with adjacent options.
  - Compare security/authentication vocabulary against other locales or upstream terminology guidelines to avoid mistranslation drift.
