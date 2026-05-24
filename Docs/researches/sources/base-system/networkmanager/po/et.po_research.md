# Research: sources/base-system/networkmanager/po/et.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/networkmanager/po/et.po`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/networkmanager/po/et.po/chunk-0f71017aac2a-00001-of-00002_research.md` |
| 2 | 262144-385503 | `Docs/researches/chunks/sources/base-system/networkmanager/po/et.po/chunk-0f71017aac2a-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-0f71017aac2a-00001-of-00002`

## `sources/base-system/networkmanager/po/et.po` (chunk `00001/00002`)
### Purpose
Estonian (`et`) gettext catalog for NetworkManager UI/CLI/daemon messages. It localizes policy prompts, connection/device type labels, validation and error messages, crypto/cert handling text, and large `nmcli` settings documentation strings.

### Important symbols and configuration
- File type: GNU PO with `msgid`/`msgstr` pairs and source references (`#:`).
- Header metadata shows:
  - `Language: et`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
  - `POT-Creation-Date: 2022-08-15`
  - `PO-Revision-Date: 2017-04-21` (stale vs POT date)
- Uses gettext context and formatting controls:
  - `msgctxt` (e.g., `"connection id fallback"`, `"long device name"`)
  - `#, c-format` for `%s`, `%d`, `%u`, etc.
  - `#, fuzzy` for uncertain translations.
- Many entries in this chunk have empty `msgstr ""` (untranslated).

### Dependencies and linkage
- Depends on gettext/i18n toolchain (`xgettext`, `msgmerge`, runtime `libintl` lookup).
- Pulled from many NetworkManager components via source refs:
  - Core daemon (`src/core/*`)
  - Client libs (`src/libnm-client-impl/*`, `src/libnm-core-impl/*`)
  - CLI/TUI (`src/nmcli/*`, `src/nmtui/*`)
  - PolicyKit strings (`data/org.freedesktop.NetworkManager.policy.in.in`)
- Includes strings from generated docs (`src/libnmc-setting/settings-docs.h.in`), so this PO also affects long help/property descriptions.

### Integration role
This file is a cross-cutting localization layer: one catalog covers runtime diagnostics, configuration validation, authentication prompts, and command help across daemon + libraries + nmcli/nmtui. Missing entries fall back to English at runtime.

### Risks observed in this chunk
- Translation completeness risk: large number of empty `msgstr` entries.
- Quality risk: multiple `fuzzy` entries appear semantically wrong (same unrelated Estonian crypto-failure text reused for non-crypto messages).
- Format safety risk: many `c-format` strings require exact placeholder preservation; mistranslation can cause runtime formatting issues.
- Freshness risk: PO revision date is much older than POT date, suggesting drift against newer NetworkManager messages/features (e.g., WireGuard, MACsec, MPTCP-era text).

### Study notes
- Prioritize auditing `fuzzy` and empty entries first; they are highest impact for user-facing quality.
- Validate placeholder integrity in translated `c-format` strings (`msgfmt --check-format` during build).
- Because this is chunk 1/2, final coverage/quality assessment needs chunk 2 to confirm completion ratio and any duplicated/inconsistent terminology.

### Chunk 2: `chunk-0f71017aac2a-00002-of-00002`

## `sources/base-system/networkmanager/po/et.po` (chunk `0f71017aac2a-00002-of-00002`)

**Purpose**
- Estonian (`et`) gettext catalog entries for NetworkManager CLI/TUI and settings documentation text.
- This chunk is mostly long-form property descriptions from `settings-docs.h.in` plus user-facing runtime/help/error strings from `nm-online`, `nmcli`, and `nmtui`.

**Important symbols/configuration surfaced in this chunk**
- PO mechanics: `msgid` (source English), `msgstr` (Estonian translation), `#, fuzzy` flags, and obsolete entries (`#~`).
- Referenced settings domains in docs text:
  - Wired: speed/duplex, Wake-on-LAN flags/password, s390 device options.
  - WireGuard: `fwmark`, `ip4-auto-default-route`, `ip6-auto-default-route`, peer routes, private key handling.
  - Wi-Fi/Wi-Fi security: band/channel/BSSID/hidden SSID, MAC randomization/cloning, PMF/FILS, WEP/WPA/SAE/OWE, WPS.
  - WPAN/802.15.4, bond queue-id, hostname priority/selection behavior, OVS `external-ids`, veth peer.
- Extensive command help text for:
  - `nmcli connection ...`
  - `nmcli device ...` (wifi/lldp/checkpoint/etc.)
  - `nmcli general/networking/radio/monitor`
  - nmtui labels and dialogs.

**Dependencies**
- GNU gettext toolchain and PO parsing rules.
- Upstream string producers in NetworkManager source (`src/nmcli/*.c`, `src/nmtui/*.c`, `src/libnmc-setting/settings-docs.h.in`, etc.).
- Runtime locale selection in NM/nmcli/nmtui for loading this catalog.

**Integration role**
- Provides localized UX for command usage, prompts, errors, and setting descriptions.
- Critical for interactive flows (`nmcli connection edit`, `nmtui` dialogs) where clarity of translated prompts affects operability.

**Risks observed**
- Many entries in this chunk have empty `msgstr ""` (untranslated), causing fallback to English.
- Multiple `fuzzy` entries indicate potentially stale/inexact translations after source string changes.
- Very long technical strings increase drift risk (option names, enums, default semantics) if not synchronized with upstream.
- Obsolete `#~` strings remain in file; harmless at runtime but can add maintenance noise.

**Study notes**
- Prioritize translating high-impact operator text first: error messages, destructive confirmations, interactive prompts.
- Revalidate all `fuzzy` entries against current `msgid` semantics, especially networking/security options.
- Keep command keywords/options untranslated where required by translator comments (important for copy-paste usability).
- For QA, run locale-specific smoke tests on:
  - `nmcli connection/device/general --help`
  - `nmcli connection edit` interactive menus
  - `nmtui` connection create/edit/activate paths.
