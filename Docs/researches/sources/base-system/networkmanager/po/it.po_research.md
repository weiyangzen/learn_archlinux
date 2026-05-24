# Research: sources/base-system/networkmanager/po/it.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/networkmanager/po/it.po`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/networkmanager/po/it.po/chunk-8c0c07003445-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/base-system/networkmanager/po/it.po/chunk-8c0c07003445-00002-of-00003_research.md` |
| 3 | 524288-595713 | `Docs/researches/chunks/sources/base-system/networkmanager/po/it.po/chunk-8c0c07003445-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-8c0c07003445-00001-of-00003`

## `sources/base-system/networkmanager/po/it.po` (chunk 1/3)

- **Purpose**: Italian gettext catalog for NetworkManager. It localizes daemon, libnm, nmcli/nmtui, policykit prompts, validation errors, and user-facing setting documentation.
- **Important symbols/configuration**:
  - PO header metadata: `Project-Id-Version`, `POT-Creation-Date: 2022-08-15`, `PO-Revision-Date: 2019-03-21`, `Language: it`, `Plural-Forms: nplurals=2; plural=(n!=1);`.
  - Uses `msgid`/`msgstr`, `msgctxt` (for disambiguation like connection ID fallback), `#, c-format` (format-string safety), and many `#, fuzzy` markers.
  - Includes strings from many modules (`src/core/*`, `src/libnm-*`, `src/nmcli/*`, `src/nmtui/*`) plus generated docs text (`settings-docs.h.in`).
- **Dependencies**:
  - GNU gettext pipeline (`xgettext`/`msgmerge`/`msgfmt`) and locale runtime loading (`it` `.mo` output).
  - Tight coupling to upstream `msgid` text and source references; changes in C code/docs require PO updates.
  - Formatting/token compatibility with printf placeholders (`%s`, `%u`, `%d`, etc.) and quoted syntax snippets.
- **Integration role**:
  - Central Italian localization layer across CLI, TUI, daemon logging/errors, security/auth prompts, and network setting help text.
  - Impacts UX clarity for diagnostics and interactive configuration flows.
- **Risks observed in this chunk**:
  - Staleness risk: PO revision date (2019) lags POT date (2022), suggesting untranslated or outdated entries.
  - Multiple `fuzzy` entries and some empty `msgstr` indicate partial/inexact translations.
  - High placeholder density increases breakage risk if translators alter format specifiers/order incorrectly.
  - Long technical docs paragraphs are translation-drift prone and hard to keep consistent with current behavior.
- **Study notes**:
  - Prioritize review of `fuzzy` and empty `msgstr` entries first.
  - Validate all `c-format` entries with `msgfmt --check-format`.
  - Check semantic updates around newer features seen here (WireGuard, VRF, MPTCP, OVS, DNS-over-TLS/LLMNR/mDNS docs) for correctness in Italian wording.
  - Since this is chunk 1/3, final quality assessment needs the remaining chunks before concluding catalog completeness.

### Chunk 2: `chunk-8c0c07003445-00002-of-00003`

## `sources/base-system/networkmanager/po/it.po` (chunk `262144-524288`, partial)

### Purpose
Italian gettext catalog for NetworkManager user-facing text, especially:
- `src/libnmc-setting/settings-docs.h.in` property descriptions (bridge, IP, DHCP, DNS, tunnel, WireGuard, Wi-Fi, SR-IOV, VPN, etc.).
- CLI/TUI strings from `nm-online`, `nmcli`, and `nmtui` (usage text, prompts, status, errors).

This chunk is mostly documentation/help text localization rather than executable logic.

### Important symbols/configuration
- Core i18n structure: `msgid` (English source) -> `msgstr` (Italian translation).
- Quality markers:
  - `#, fuzzy` indicates uncertain/stale translations.
  - Many `msgstr ""` entries are untranslated.
- Source references (`#:`) map each translatable string to specific C files/headers, useful for tracing feature ownership.
- Heavily represented setting namespaces from `settings-docs.h.in`:
  - `ipv4.*`, `ipv6.*`, DHCP hostname/FQDN/IAID/DUID fields
  - bridge/STP/VLAN/multicast controls
  - tunnel/macsec/macvlan/vxlan/wireguard
  - Wi-Fi security (`wpa-psk`, `sae`, PMF/FILS, WEP legacy fields)

### Dependencies
- GNU gettext/PO tooling and NetworkManager i18n build pipeline.
- Upstream string extraction from C sources and docs headers.
- Runtime consumers: `nmcli`, `nm-online`, `nmtui` UI/output paths.

### Integration role
This file is the localization layer between NetworkManager core features and Italian-speaking users/admins. It directly affects:
- Operational clarity of `nmcli` commands/options.
- Correct interpretation of advanced network/security settings.
- Troubleshooting via localized errors/warnings.

### Risks observed in this chunk
- **Coverage gaps**: many untranslated `msgstr ""` entries for complex settings.
- **Potentially stale/fuzzy text**: several `#, fuzzy` markers on security/network-critical descriptions.
- **Terminology drift/typos**: visible inconsistencies in translated help/usage phrasing (and occasional source typos mirrored from `msgid`), which can mislead users on command syntax/behavior.
- **High-impact domain**: inaccuracies here can cause misconfiguration (routing, DNS leak behavior, DHCP identity, Wi-Fi security modes, WireGuard default-route behavior).

### Study notes
- Prioritize reviewing fuzzy/untranslated strings for:
  - DHCP/DNS policy (`dns-priority`, `dns-search`, IAID/DUID/client-id)
  - WireGuard auto default-route semantics
  - Wi-Fi security mode descriptions (`owe`, `sae`, enterprise variants)
  - `nmcli connection`/`device` usage blocks (many long command help texts)
- Verify terminology consistency for command names (`nmcli`), network concepts, and security flags.
- Cross-check with referenced source files to ensure translations match current option semantics.

### Chunk 3: `chunk-8c0c07003445-00003-of-00003`

### `sources/base-system/networkmanager/po/it.po` (chunk 3/3)

**Purpose**
- Italian gettext catalog entries for NetworkManager user-facing text, mainly `nmcli` and `nmtui`.
- This chunk is the tail portion: device operations, general/networking/radio commands, TUI editor labels, and many obsolete (`#~`) legacy strings.

**Important symbols/configuration**
- Standard PO primitives: `msgid`/`msgstr`, source refs (`#:`), `#, c-format`, `msgctxt`, plural forms (`msgid_plural` + `msgstr[n]`), `#, fuzzy`, obsolete entries (`#~`).
- High-impact command/help coverage includes:
  - `src/nmcli/devices.c`: device/Wi-Fi/checkpoint/LLDP flows and errors.
  - `src/nmcli/general.c`: `general`, `networking`, `radio`, `monitor` usage and status text.
  - `src/nmcli/nmcli.c`: top-level CLI usage/options/errors.
  - `src/nmtui/*`: connection editor UI labels/options for Ethernet/Wi‑Fi/VLAN/Bond/Bridge/WireGuard/etc.
- Format placeholders must stay exact (`%s`, `%d`, `%lld`) due to `c-format` checks.

**Dependencies**
- Runtime dependency on gettext/libintl message lookup for the `it` locale.
- Tight coupling to upstream source message keys in `nmcli`/`nmtui`; string changes in C files require PO sync/review.
- Translator workflow metadata (`fuzzy`, obsolete history) influences what gets shipped and shown.

**Integration role**
- Provides Italian UX for both command-line (`nmcli`) and text UI (`nmtui`) paths.
- Covers help text, prompts, warnings/errors, and network/security setting labels; directly affects operability for Italian users.

**Risks**
- Multiple `fuzzy` entries and some empty/unfinished translations (`msgstr ""`) may ship partially untranslated UI/help.
- Placeholder-safety risk if `%` tokens diverge from `msgid` in future edits.
- Quality regressions visible in this chunk:
  - Apparently wrong command text in translation (`mmcli gen` where source is `nmcli`).
  - Apparent typo in option translation (`--wwat` vs `--wait`).
  - Newer features (reload flags, WPA3/OWE, WireGuard fields) show uneven completion.
- Large obsolete block (`#~`) indicates churn; stale strings can hide translation debt.

**Study notes**
- Prioritize review of `fuzzy` and empty `msgstr` in active (non-`#~`) entries.
- Run gettext validation (`msgfmt --check --check-format`) to catch format/plural issues early.
- Cross-check help/option strings against current `nmcli` UX to fix semantic mistranslations (especially command/flag names).
