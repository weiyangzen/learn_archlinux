# Research: sources/base-system/networkmanager/po/ru.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/networkmanager/po/ru.po`
Chunk count: 4

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/networkmanager/po/ru.po/chunk-5984921bb877-00001-of-00004_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/base-system/networkmanager/po/ru.po/chunk-5984921bb877-00002-of-00004_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/base-system/networkmanager/po/ru.po/chunk-5984921bb877-00003-of-00004_research.md` |
| 4 | 786432-841831 | `Docs/researches/chunks/sources/base-system/networkmanager/po/ru.po/chunk-5984921bb877-00004-of-00004_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-5984921bb877-00001-of-00004`

## CHUNK Notes: `sources/base-system/networkmanager/po/ru.po` (bytes 0–262144, part 1/4)

- **Purpose**
  - Russian localization catalog (`gettext` `.po`) for NetworkManager.
  - Maps canonical English `msgid` strings to Russian `msgstr` for daemon, CLI (`nmcli`), TUI (`nmtui`), policy prompts, and validation/error paths.

- **Important symbols/configuration**
  - PO header metadata is present and operationally important:
    - `POT-Creation-Date: 2025-08-14`
    - `PO-Revision-Date: 2025-09-05`
    - `Language: ru`
    - `Plural-Forms: nplurals=3; ...`
  - Core PO constructs used heavily:
    - `msgid` / `msgstr`
    - `msgctxt` (context disambiguation, e.g., fallback connection IDs)
    - `#, c-format` (format-string contract)
    - Source refs `#:` pointing to C source locations.
  - This chunk includes dense strings for:
    - Polkit actions (`org.freedesktop.NetworkManager.policy`)
    - Device/connection type names
    - Validation errors for IP, Wi-Fi, VPN, WireGuard, OVS, VLAN, bond/team, crypto, parsing, and secret handling.
    - nmcli/nmtui labels, prompts, and help text.

- **Dependencies**
  - Depends on gettext/i18n toolchain and stable upstream `msgid` keys.
  - Tight coupling to many source modules (`src/core/*`, `src/libnm-*`, `src/libnmc-*`, `src/nmcli/*`, `src/nmtui/*`).
  - Runtime consumers include daemon logs, CLI/TUI UX, policy/auth dialogs, plugin-loading and crypto error reporting.

- **Integration role**
  - Provides end-user Russian text across the full network stack lifecycle:
    - Configuration prompts
    - Connection state transitions
    - Validation and parse failures
    - Security/authentication and certificate/key failures.
  - Acts as a cross-cutting UX layer for both interactive and diagnostic output.

- **Risks**
  - `c-format` placeholder mismatch (`%s`, `%u`, `%d`, order/count) can break formatting or misreport diagnostics.
  - Context-sensitive strings without `msgctxt` risk ambiguous/unnatural translations.
  - High churn area: upstream msgid changes can silently degrade coverage if not merged promptly.
  - Technical term consistency risk (e.g., connection/device names across nmcli/nmtui/policy paths).
  - Escaping/newline handling in multiline help text must stay exact to avoid malformed output.

- **Study notes**
  - Treat this file as a **contract surface** between C validation logic and Russian UX.
  - Prioritize QA on:
    - `#, c-format` entries
    - Security/secret/certificate messages
    - Polkit authorization prompts
    - Long nmcli help blocks where line wrapping/escaping errors are common.
  - Since this is chunk 1/4, defer completeness judgments until later chunks are reviewed (possible additional headers, fuzzy markers, or untranslated entries outside current byte range).

### Chunk 2: `chunk-5984921bb877-00002-of-00004`

## CHUNK Notes: `sources/base-system/networkmanager/po/ru.po` (bytes 262144–524288)

### Purpose
This chunk is a Russian gettext catalog segment translating NetworkManager setting documentation strings (mostly from `src/libnmc-setting/settings-docs.h.in`). It provides user-facing explanations for connection/profile properties, defaults, allowed values, and deprecation notes.

### Important symbols and configuration surface
- Gettext structure: `#: source-ref`, `msgid` (English canonical text), `msgstr` (Russian translation).
- Large coverage of setting namespaces and keys:
  - `connection.*` (autoconnect behavior, stable-id, metered, wait times, controller/port aliases)
  - `802-1x.*` (EAP methods, cert/key paths, phase1/phase2 auth, secret flags)
  - `ipv4.*`, `ipv6.*` (DHCP IDs, DNS options/priorities, routes, policy routing, privacy, RA/DAD timeouts)
  - Device/stack-specific sections: bridge/STP/VLAN, bond, DCB, GSM/LTE, tunnels, MACsec, OVS/DPDK, PPP, mesh, InfiniBand.
- Repeated semantic patterns:
  - Enum-like values (`default`, `yes/no`, numeric enums like `-1/0/1/2`)
  - Bitmask flags (`0x1`, `0x2`, etc.)
  - Fallback chains (profile value → global `NetworkManager.conf` default → hardcoded fallback)
  - Deprecation aliases (notably “Deprecated 1.46/1.52” style strings).

### Dependencies
- Upstream docs source: `src/libnmc-setting/settings-docs.h.in` references embedded in comments.
- Localization pipeline: gettext tooling (`msgid/msgstr`) and PO consumption in build/install.
- Runtime ecosystems referenced by semantics: `wpa_supplicant`, DHCP plugins (`internal`, `dhclient`), `systemd-resolved`, kernel `sysctl` paths (`/proc/sys/...`), `pppd`, OVS/DPDK.

### Integration role
This file is the localization layer for NetworkManager property help text likely surfaced through CLI/UI/doc consumers (e.g., libnmc-based tooling). Correctness here directly affects operator understanding of networking/security behavior without changing runtime logic.

### Risks
- Translation drift versus upstream semantics (especially defaults, “ignored if…”, and deprecation meaning).
- Placeholder/token integrity risk (`${CONNECTION}`, `${DEVICE}`, `${MAC}`, etc.) and quoting/escaping fidelity.
- Security-impact wording must remain precise (cert validation, MITM warnings, auth fallback behavior).
- Enum/bitmask mistranslation risk (string labels + numeric mappings must stay aligned).
- Chunk boundary truncation is visible at end, so completeness cannot be judged from this slice alone.

### Study notes
- Prioritize review of high-impact areas: `802-1x`, DHCP identity options, DNS priority/split-DNS logic, policy routing, and deprecation alias text.
- Track consistency of technical terms across repeated keys (`default`, `fallback`, “global value”, “ignored”).
- Verify source references around lines `settings-docs.h.in:6..327` against adjacent chunks for continuity and no broken multi-line strings.

### Chunk 3: `chunk-5984921bb877-00003-of-00004`

## `sources/base-system/networkmanager/po/ru.po` (chunk `524288-786432`, partial file view)

**Purpose**
- Russian gettext catalog for NetworkManager.
- This chunk localizes:
  - `libnmc-setting` property documentation (PPP/PPPoE, proxy/PAC, SR-IOV, TC, team/teamd, tun/tap, VLAN, VPN, WireGuard, Wi-Fi/WPA/WEP, VXLAN, OVS, hostname policy, offload/queue sizing, veth).
  - End-user CLI/UI strings for `nm-online`, `nmcli` (`agent`, `connection`, `device`, `general`), and interactive editor prompts/help.

**Important symbols/configuration surfaced**
- Setting/property identifiers embedded in text: `require-mppe`, `assigned-mac-address`/`cloned-mac-address`, `ipv4.never-default`, `wireguard.peer-routes`, `vpn.timeout`, `net.core.default_qdisc`, `seen-bssids`, etc.
- Enumerations and mode flags are heavily documented in strings: `default/true/false/-1`, Wi-Fi security modes (`wpa-psk`, `sae`, `wpa-eap-suite-b-192`), WoL bitmasks, VLAN flags/protocols, teamd runner modes, WireGuard auto-route behavior.
- Command grammar for `nmcli` is encoded in help/usage strings (subcommands, options, examples), including interactive editor commands (`goto`, `set`, `remove`, `verify`, `save`, `activate`).

**Dependencies indicated by references/content**
- gettext PO flow with source refs like `src/libnmc-setting/settings-docs.h.in` and `src/nmcli/*.c`.
- Runtime/system integrations mentioned in user-visible docs: D-Bus, PolicyKit, teamd, kernel sysctls, WireGuard behavior (`wg-quick` comparison), VPN plugins, OVS (`ovs-vswitchd.conf.db`), DHCP/DNS.

**Integration role**
- Acts as the Russian UX/documentation layer for both scripted and interactive NetworkManager tooling.
- Ensures Russian users receive localized property semantics and precise CLI guidance for configuration workflows.

**Risks / quality concerns in this chunk**
- High placeholder sensitivity: many `%s/%d/%u`, quoted literals, and option names must remain exact.
- Localization drift risk: default values/behavior in long docs can become stale if upstream semantics change.
- Script-parsing risk: some output strings are explicitly warned upstream as parser-sensitive.
- Chunk shows boundary/encoding artifacts and occasional wording inconsistencies/typos; these can reduce clarity for complex networking/security settings.

**Study notes**
- Treat this chunk as two functional blocks:
  - Property semantics reference (`settings-docs.h.in` IDs ~328–509).
  - CLI contract/help surface (`nm-online`, `nmcli connection/device/general`).
- For deeper analysis later, verify:
  - Placeholder parity (`msgid` vs `msgstr`).
  - Command token integrity (`--flags`, property names, enum literals).
  - Critical security wording (WEP warnings, PMF/FILS/WPS behavior, MAC randomization semantics).

### Chunk 4: `chunk-5984921bb877-00004-of-00004`

## `sources/base-system/networkmanager/po/ru.po` (chunk `00004/00004`, bytes `786432-841831`)

**Purpose**
- Russian gettext catalog entries for NetworkManager user-facing text, focused here on `nmcli`/`nmtui` help, status, errors, and configuration labels.
- This chunk is largely CLI/TUI UX copy, not executable logic.

**Important symbols/configuration in this chunk**
- `msgid`/`msgstr` mappings for:
  - `nmcli general/networking/radio/monitor` usage and error flows.
  - `nmcli` global options (`--terse`, `--pretty`, `--fields`, `--wait`, etc.) and parser diagnostics.
  - `nmtui` editor/connect flows (activate/deactivate, add/edit/delete, hostname, radio toggles).
  - Advanced network/security UI strings: 802.1X, TLS versions, PEAP/TTLS, bond/bridge/team, VLAN, IP tunnel, WireGuard, MACsec, PPP.
- Context-aware entries via `msgctxt` (e.g., `"nmcli-overview"`, `"Wi-Fi"`, `"WEP key index"`, `"seconds"`).
- Pluralized translation via `msgid_plural` and `msgstr[0..2]` (custom routes), indicating Russian plural handling requirements.
- C format strings (`#, c-format`) with placeholders like `%s`, `%d`, `%lld` that must stay placeholder-compatible.

**Dependencies**
- GNU gettext toolchain and locale loading at runtime.
- NetworkManager source modules referenced in comments (`src/nmcli/*.c`, `src/nmtui/*.c`, `src/nmtui/*.h`) as extraction origins.
- External components referenced in text/UI behavior: `polkit`, `openconnect`, `wpa_supplicant`, DNS handling (`dnsmasq`, `/etc/resolv.conf`).

**Integration role**
- Provides Russian localization for command help, validation errors, and interactive UI labels across `nmcli` and `nmtui`.
- Supports operational usability for Russian-speaking admins, including high-impact config areas (radio state, connectivity, auth methods, routing).

**Risks**
- Format-string mismatch risk in translated `c-format` entries (placeholder type/order must match source exactly).
- Semantic drift risk in security/network terms (e.g., auth modes, encryption flags, “ignore auto DNS/routes”) leading to operator misconfiguration.
- Terminology consistency risk across similar concepts (`networking` vs. `connectivity`, “switch” vs. “mode”), affecting clarity.
- Potential typo/casing inconsistencies inherited from source identifiers (e.g., “Networkmanager” appears in one msgid) should not be “corrected” in translation if source-bound.

**Study notes**
- Verify final-file QA for:
  - `c-format` placeholder parity checks.
  - `msgctxt` disambiguation correctness.
  - Russian plural forms correctness for all pluralized entries.
- Cross-check this chunk against source updates in `nmcli`/`nmtui` to detect stale or missing strings, especially around newer features like WireGuard/MACsec/WPA3.
