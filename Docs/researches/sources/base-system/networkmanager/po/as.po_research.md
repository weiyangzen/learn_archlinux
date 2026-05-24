# Research: sources/base-system/networkmanager/po/as.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/networkmanager/po/as.po`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/networkmanager/po/as.po/chunk-8dea3655381d-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/base-system/networkmanager/po/as.po/chunk-8dea3655381d-00002-of-00003_research.md` |
| 3 | 524288-533433 | `Docs/researches/chunks/sources/base-system/networkmanager/po/as.po/chunk-8dea3655381d-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-8dea3655381d-00001-of-00003`

### `sources/base-system/networkmanager/po/as.po` (chunk `00001/00003`)

**Purpose**
- Assamese (`Language: as`) gettext catalog for NetworkManager UI/CLI/policy/error/help strings.
- Maps upstream `msgid` (English) to `msgstr` (Assamese) across daemon, `libnm*`, `nmcli`, `nmtui`, policykit prompts, and settings docs.

**Important symbols / structure**
- PO header metadata: `POT-Creation-Date: 2022-08-15`, but `PO-Revision-Date: 2017-04-21` (likely stale vs source template).
- Core PO constructs heavily used:
  - `msgid` / `msgstr`
  - `msgctxt` (e.g., `"connection id fallback"`, `"long device name"`)
  - flags: `#, fuzzy`, `#, c-format`
  - plural config: `Plural-Forms: nplurals=2; plural=n != 1;`
- Source references (`#:`) point to many modules, showing broad coverage (core device validation, VPN/plugin loading, crypto errors, nmcli/nmtui prompts, settings docs).

**Dependencies**
- GNU gettext pipeline (`xgettext/msgmerge/msgfmt`) and runtime locale loading.
- Tight coupling to exact format placeholders and contexts emitted by C sources (`%s`, `%d`, `%u`, `%ld`, etc.).
- Depends on policy strings from `data/org.freedesktop.NetworkManager.policy.in.in` and documentation strings from generated `settings-docs.h.in`.

**Integration role**
- User-facing localization layer for:
  - authorization/polkit messages,
  - connection validation and failure diagnostics,
  - CLI and TUI field labels/prompts,
  - settings guidance text (including long configuration help).
- Impacts usability, operator debugging, and correctness of localized diagnostics.

**Risks observed in this chunk**
- Many entries are marked `fuzzy` or have empty `msgstr` (incomplete/outdated translations).
- Header date gap suggests translation drift from newer source strings.
- `c-format` entries need strict placeholder parity; any mismatch can break formatting or produce wrong output.
- Some translated strings appear semantically reused from unrelated older entries (common symptom around fuzzy merges).

**Study notes**
- In later chunks, verify:
  - unresolved `fuzzy` count and untranslated `msgstr ""` entries,
  - placeholder parity (`%` tokens/order/types) for all `c-format` messages,
  - consistency of key terminology (device types, security/auth terms, policy actions).
- If this repo run includes quality checks, prioritize `msgfmt --check-format` and a fuzzy/untranslated report before downstream packaging.

### Chunk 2: `chunk-8dea3655381d-00002-of-00003`

## `sources/base-system/networkmanager/po/as.po` (chunk 2/3)

**Purpose**
- Assamese (`as`) gettext catalog for NetworkManager components.
- Maps English `msgid` strings to Assamese `msgstr` for CLI/TUI output and help.
- This chunk is heavy on:
  - `NMSetting` property descriptions (from `src/libnmc-setting/settings-docs.h.in`).
  - `nmcli`, `nm-online`, and `nmtui` command/help/error/status text.

**Important symbols/configuration surfaced in this chunk**
- Extensive IP/DHCP/DNS configuration semantics embedded in translatable docs:
  - `ipv4/ipv6` methods, `may-fail`, `required-timeout`, `route-metric`, `route-table`, `routing-rules`.
  - DHCP identity knobs: `dhcp-client-id`, `dhcp-iaid`, `dhcp-duid`, hostname/FQDN flags.
  - DNS behavior: `dns-priority`, split DNS/search domains, `ignore-auto-dns`, `ignore-auto-routes`.
- Device/feature families present in doc strings:
  - Tunnels, MACsec, MACVLAN, OVS, PPP/PPPoE, SR-IOV, TC, team/bond/bridge, VLAN, VPN, VRF, VXLAN, WireGuard, Wi-Fi/Wi-Fi security, WPAN.
- Runtime/user-facing command surfaces:
  - `nmcli connection/device/general/radio/networking/agent` usage and error flows.
  - `nmtui` labels/forms/buttons and activation/editing messages.
- Localization state indicators:
  - Many `msgstr ""` (untranslated in this range).
  - Many `#, fuzzy` entries (needs review; may be outdated/inexact).

**Dependencies**
- Gettext/i18n pipeline (`.po` source consumed into compiled catalogs, typically `.mo`).
- String extraction ties directly to referenced C sources (`src/nmcli/*`, `src/nmtui/*`, `src/libnmc-setting/*`, `src/nm-online/*`).
- Behavior descriptions depend on upstream NetworkManager option semantics (the PO file itself does not implement behavior).

**Integration role**
- Drives localized UX for Assamese users across:
  - `nmcli` help text, prompts, warnings/errors.
  - `nmtui` menu/forms/actions.
  - Property descriptions shown via tools that expose `NMSetting` docs.
- Acts as documentation transport layer: technical option meaning is mirrored into localized text.

**Risks**
- `fuzzy` and empty translations can cause mixed-language UX and potential operator confusion.
- High-density technical strings (routing/DHCP/Wi-Fi security) are error-prone to mistranslate, impacting safe configuration.
- CLI help text drift risk: if upstream command syntax changes, stale translations may mislead.
- Minor quality issues visible in source text (e.g., typo-like `exernal-ids` in `msgid`) can propagate to localized output.

**Study notes**
- For verification priority, focus first on:
  - Security-critical strings (WPA/WPA3, PMF/FILS, VPN/WireGuard key handling).
  - Routing/DNS policy text (`dns-priority`, `route-table`, split DNS).
  - Command usage blocks for `nmcli connection` and `nmcli device` (large user-facing surface).
- Track and resolve `fuzzy` entries before pure untranslated ones; fuzzy entries are more likely semantically wrong than plainly missing.

### Chunk 3: `chunk-8dea3655381d-00003-of-00003`

### File: [sources/base-system/networkmanager/po/as.po](/home/sansha/Github/learn_archlinux/sources/base-system/networkmanager/po/as.po) (chunk `8dea3655381d-00003-of-00003`)

**Purpose**
- Assamese (`as`) gettext catalog content for NetworkManager-facing strings.
- This chunk is dominated by **obsolete entries** (`#~`) and several **fuzzy translations** (`#, fuzzy`), indicating historical/uncertain translations rather than current canonical active strings.

**Important symbols/configuration**
- Gettext primitives: `msgid` (source English), `msgstr` (Assamese translation).
- Obsolete marker: `#~` (kept for reference, typically not used at runtime).
- Fuzzy marker: `#, fuzzy` (needs translator review before trusted use).
- Many C-style format placeholders appear: `%s`, `%d`, `%u`, `%i`, `%zd`, plus embedded `\n`. Placeholder parity is critical.

**Dependencies**
- GNU gettext/i18n tooling and locale loading at runtime.
- Upstream NetworkManager/nmcli message keys must match `msgid` exactly for lookup.

**Integration role**
- Localizes user-visible errors/status for networking flows: IP/route validation, interface/property checks, crypto/key parsing, hotspot activation, config parsing/logging.

**Risks**
- Placeholder mismatch can break formatting or misreport errors.
- Fuzzy/obsolete entries can lag behind source behavior and mislead maintainers.
- Security/diagnostic strings (keys, cipher, MD5, config errors) require precise translation to avoid operator confusion.

**Study notes**
- Treat this chunk primarily as translation history/maintenance surface.
- For behavior analysis, correlate with active (non-`#~`) entries elsewhere in `as.po` and source `msgid` producers.
