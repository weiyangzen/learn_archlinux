# Research: sources/base-system/networkmanager/po/de.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/networkmanager/po/de.po`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/networkmanager/po/de.po/chunk-01b44d686f73-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/base-system/networkmanager/po/de.po/chunk-01b44d686f73-00002-of-00003_research.md` |
| 3 | 524288-639088 | `Docs/researches/chunks/sources/base-system/networkmanager/po/de.po/chunk-01b44d686f73-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-01b44d686f73-00001-of-00003`

### `sources/base-system/networkmanager/po/de.po` (chunk `00001/00003`)

**Purpose**
German gettext catalog for NetworkManager UI/CLI/policy/error text. This chunk covers a large cross-section of daemon, libnm, nmcli/nmtui, crypto, validation, and settings documentation strings.

**Important symbols/configuration**
- Standard PO metadata is present:
  - `POT-Creation-Date: 2024-10-30`
  - `PO-Revision-Date: 2024-10-26`
  - `Language: de`, `Plural-Forms: nplurals=2; plural=(n != 1);`
- Core PO constructs used heavily:
  - `msgid`/`msgstr`, `msgctxt`, `#, c-format`, `#, fuzzy`
  - Source mapping via `#:` to C sources and `.policy`/generated docs.
- Domain coverage in this chunk:
  - Polkit actions (`org.freedesktop.NetworkManager.policy`)
  - Device/connection type labels (Ethernet, VLAN, VPN, WireGuard, OVS, etc.)
  - Validation and parser errors (IP/DNS/routes, keys/certs, VPN, team/bond/tc)
  - nmcli/nmtui prompts and state/reason strings
  - Generated setting docs from `settings-docs.h.in`.

**Dependencies**
- GNU gettext toolchain and PO processing (`xgettext`/`msgfmt`) in NetworkManager build.
- Runtime localization in components using these msgids: daemon, `libnm-*`, `nmcli`, `nmtui`, policykit text.

**Integration role**
- This file is the German localization layer for messages emitted across many modules.
- It directly affects:
  - User-facing diagnostics and prompts
  - Security/policy action descriptions
  - Settings help text shown in CLI/TUI flows.

**Risks observed in this chunk**
- Multiple `#, fuzzy` entries indicate potentially stale/approximate translations.
- Some untranslated entries (`msgstr ""`) exist in the shown chunk.
- Terminology migration is visible (`master/slave` → `controller/port`); mixed/outdated translations can cause inconsistency.
- Translator comments already flag ambiguity in specific terms (example: Open vSwitch wording choices).

**Study notes**
- On later passes, prioritize:
  - Resolving fuzzy/untranslated strings.
  - Terminology consistency for `controller/port`, OVS, WireGuard, and newer networking terms.
  - `msgfmt --check --check-format` to catch format-specifier regressions in `c-format` strings.
- This is a partial view (chunk 1/3); final quality assessment needs full-file coverage across remaining chunks.

### Chunk 2: `chunk-01b44d686f73-00002-of-00003`

## `sources/base-system/networkmanager/po/de.po` (chunk `chunk-01b44d686f73-00002-of-00003`)

**Purpose**
- German gettext catalog for NetworkManager user-facing text.
- This chunk is dominated by documentation/help strings for connection settings and `nmcli`/`nm-online` CLI UX.

**Important Symbols / Configuration Surface**
- Standard PO entries: `msgid`, `msgstr`, source refs like `src/libnmc-setting/settings-docs.h.in:<line>`.
- Quality markers: many `#, fuzzy` entries and many empty `msgstr ""` (untranslated strings).
- Large coverage of setting namespaces and semantics:
- Bridge/STP/VLAN/multicast (`bridge.*`).
- IP config and DHCP (`ipv4.*`, `ipv6.*`, IAID/DUID, DNS priorities/options, route tables).
- Tunnel and virtual interfaces (`ip-tunnel`, `wireguard`, `vxlan`, `macsec`, `macvlan`, `ipvlan`, `veth`, `tun`).
- Wi-Fi and Wi-Fi security (`wifi.*`, PMF/FILS/WPS, WPA/WPA3, hidden SSID, MAC randomization).
- CLI command help/usage and runtime errors (`nmcli connection ...`, `nmcli device ...`, `nm-online`).

**Dependencies**
- Gettext toolchain and PO→MO compilation.
- Upstream source strings from `settings-docs.h.in` and multiple C files (`nmcli/*.c`, `nm-online.c`, `libnmt-newt`).
- Tight coupling to exact option names/placeholders/format specifiers used in code.

**Integration Role**
- Provides localized docs/prompts/errors for interactive and scripted admin workflows.
- Acts as the DE-facing layer for newly added/renamed settings (e.g., controller/port terminology in CLI help).

**Risks**
- `fuzzy` translations can be semantically stale after upstream wording/behavior changes.
- Empty `msgstr` causes fallback to English, creating mixed-language UX.
- High-risk mistranslation areas: security/auth flags, routing policy, DHCP behavior, and option defaults.
- Format-string safety risk if placeholders (`%s`, `%d`, `%u`, etc.) are altered.

**Study Notes**
- This chunk is a strong signal of feature breadth and evolution (many “Since 1.52”/default-behavior notes).
- Useful for tracing setting behavior without reading full C implementation, but should be cross-checked against current docs/code for authoritative semantics.
- Terminology transition is visible (`slave/master` to `port/controller`), indicating compatibility and UX migration points.

### Chunk 3: `chunk-01b44d686f73-00003-of-00003`

## CHUNK Notes: `sources/base-system/networkmanager/po/de.po` (chunk 3/3)

### Purpose
German (`de`) gettext catalog entries for NetworkManager CLI/TUI text, mainly:
- `nmcli device/general/networking/radio/monitor` help/usage and runtime errors
- `nmtui` labels/forms for connection editing, Wi‑Fi/security, routing, WireGuard, etc.

### Important symbols/configuration
- PO primitives: `msgid`, `msgstr`, `msgctxt`, `msgid_plural`, source refs (`#:`), flags like `#, fuzzy`, `#, c-format`.
- `#, fuzzy` indicates potentially outdated/unchecked translations.
- Empty `msgstr ""` indicates untranslated entries still present.
- `#~` obsolete entries are retained history, not active runtime strings.
- High-impact formatted strings include `%s`, `%d`, `%u`, `%lld`; translation must preserve format specifiers exactly.
- This chunk reflects newer command text such as:
  - `nmcli device wifi ... [--rescan yes|no|auto]`
  - `nmcli general reload [<flags>]` with flags (`conf`, `dns-rc`, `dns-full`).

### Dependencies
- GNU gettext PO workflow (`xgettext/msgmerge/msgfmt`) and locale loading at runtime.
- Bound to many C sources referenced in comments (e.g., `src/nmcli/devices.c`, `general.c`, `nmcli.c`, `src/nmtui/*`).
- Runtime usage depends on locale selection (e.g., `LANG=de_*`).

### Integration role
- User-facing localization layer for NetworkManager CLI/TUI behavior.
- Keeps command help, prompts, warnings/errors, and UI field labels aligned with underlying C logic.

### Risks
- Translation drift: some German strings still describe old behavior while `msgid` changed (notably Wi‑Fi connect/list semantics).
- Fuzzy/untranslated entries can degrade UX quality and consistency.
- Any `%` placeholder mismatch in translated `c-format` strings risks runtime formatting issues.
- Security/operational misunderstanding risk from inaccurate command help (e.g., checkpoint/reload semantics).

### Study notes
- Prioritize review of all `fuzzy` + empty `msgstr` entries in this region.
- Diff `msgid` vs `msgstr` for semantic regressions where command behavior evolved.
- Validate formatted entries with `msgfmt --check-format`.
- Treat `#~` block as historical context only; do not rely on it for current behavior.
