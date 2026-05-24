# Research: sources/base-system/networkmanager/po/eu.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/networkmanager/po/eu.po`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/networkmanager/po/eu.po/chunk-57c16e6c079b-00001-of-00002_research.md` |
| 2 | 262144-406080 | `Docs/researches/chunks/sources/base-system/networkmanager/po/eu.po/chunk-57c16e6c079b-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-57c16e6c079b-00001-of-00002`

### `sources/base-system/networkmanager/po/eu.po` (chunk 1/2, bytes 0-262144)

**Purpose**
- Basque (`Language: eu`) gettext catalog for NetworkManager UI/CLI/daemon messages.
- Localizes policy prompts, connection/device type labels, validation failures, crypto/cert/key errors, and extensive settings documentation text.

**Important symbols/configuration**
- PO header metadata: `Project-Id-Version`, `POT-Creation-Date: 2022-08-15`, `PO-Revision-Date: 2017-04-21`, `Plural-Forms: nplurals=2; plural=(n != 1);`.
- Translation units use `msgid`/`msgstr`; many entries are empty or `#, fuzzy` (needs review).
- Context and formatting markers are significant:
- `msgctxt` disambiguates same source text in different contexts.
- `#, c-format` indicates `%s/%d/...` placeholders must be preserved exactly.
- Source references (`#:`) map strings back to many modules (`src/core/*`, `src/libnm-core-*`, `src/nmcli/*`, `src/nmtui/*`).

**Dependencies**
- Gettext toolchain (`xgettext/msgmerge/msgfmt`) and NetworkManager i18n build/install pipeline.
- Tight coupling to upstream POT templates and to string-emitting code across daemon, libnm, nmcli, nmtui, policykit actions.
- Requires translator handling of technical syntax embedded in docs/help text (JSON, URLs, property names, format strings).

**Integration role**
- Runtime localization layer for operator-facing text: errors, prompts, setting descriptions, and policy authorization messages.
- A single PO aggregates messaging from many subsystems (Wi-Fi, VPN, WireGuard, OVS, DHCP, crypto, routing, etc.), so translation quality affects most user touchpoints.

**Risks**
- Staleness risk is visible: POT date (2022) is much newer than PO revision (2017), likely causing untranslated/outdated strings.
- High count of empty/fuzzy entries can degrade UX (fallback to English) and may blur troubleshooting meaning.
- Placeholder/markup mistranslation risk (`c-format`, quotes, `%` tokens, key names) can break output quality or produce misleading diagnostics.
- This is only chunk 1/2; completeness and consistency checks must include the remaining chunk.

**Study notes**
- Prioritize review of:
- Policy/permission strings (`org.freedesktop.NetworkManager.policy`) for admin clarity.
- Validation/error-heavy areas (`nm-setting-*`, `nm-keyfile`, `nm-utils`, crypto backends) where precision matters.
- Long `settings-docs.h.in` explanatory blocks, which are numerous and easy to leave untranslated.
- Suggested audit approach: count `fuzzy` + empty `msgstr`, then validate formatted entries (`c-format`) and terminology consistency for network/security terms.

### Chunk 2: `chunk-57c16e6c079b-00002-of-00002`

### File: `sources/base-system/networkmanager/po/eu.po` (chunk `262144-406080`)

**Purpose**
- Basque (`eu`) gettext catalog for NetworkManager user-facing text.
- This chunk is mostly `msgid`/`msgstr` pairs for:
  - Property documentation (`settings-docs.h.in` refs).
  - CLI/TUI help, prompts, statuses, warnings, and errors from `nmcli`, `nm-online`, and `nmtui`.

**Important symbols / configuration surfaced in this chunk**
- High-volume setting docs for advanced networking features:
  - VPN timeout/user handling.
  - VRF routing table.
  - VXLAN knobs (`destination-port`, `id`, `local/remote`, FDB behavior, ARP proxy, TTL/TOS, source-port min/max).
  - Ethernet MAC cloning/randomization semantics (`preserve`, `permanent`, `random`, `stable`, masks).
  - WireGuard behavior (`fwmark`, auto default route logic, peer routes, private key flags, MTU).
  - Wi-Fi and Wi-Fi security settings (band/channel/BSSID, hidden SSID, PMF, FILS, WPA/WEP/LEAP, WPS).
  - WPAN (802.15.4), OVS external IDs, veth peer name.
- CLI command grammars embedded as translatable text:
  - `nmcli connection ...`, `nmcli device ...`, `nmcli general ...`, `nmcli radio ...`, `nmcli networking ...`.
- Contains fuzzy entries (`#, fuzzy`) and obsolete entries (`#~`), indicating partially stale translation state.

**Dependencies**
- Depends on gettext/i18n flow: strings extracted from C sources and templates (`src/nmcli/*.c`, `src/nmtui/*.c`, `settings-docs.h.in`), then compiled via `msgfmt`.
- Runtime consumers: NetworkManager CLI/TUI binaries using locale selection and gettext lookup.

**Integration role**
- This file is the localization layer between core NetworkManager code and Basque-speaking users.
- It directly affects:
  - Help discoverability (command usage text).
  - Operational clarity during failures (activation/import/export errors, argument validation).
  - Security comprehension (WEP insecurity warnings, key handling prompts).

**Risks / quality concerns visible in chunk**
- Many `msgstr ""` entries: untranslated strings likely fall back to English, reducing UX consistency.
- `fuzzy` translations may be semantically outdated after upstream msgid changes.
- Large, technical messages are easy to mistranslate (routing/WireGuard/MAC randomization behavior), risking user misconfiguration.
- Legacy/deprecated topics (WiMAX, old key names) remain present; translators may preserve obsolete wording inconsistently.

**Study notes**
- Prioritize review of security- and routing-critical strings first (WireGuard, MAC randomization, Wi-Fi security).
- Validate fuzzy and empty entries with `msgfmt --check` and translation QA tooling.
- Pay special attention to long procedural help blocks in `nmcli` where argument wording must remain exact for user correctness.
