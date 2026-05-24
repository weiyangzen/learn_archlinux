# Research: sources/base-system/networkmanager/po/or.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/networkmanager/po/or.po`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/networkmanager/po/or.po/chunk-125bf3d889b9-00001-of-00002_research.md` |
| 2 | 262144-519276 | `Docs/researches/chunks/sources/base-system/networkmanager/po/or.po/chunk-125bf3d889b9-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-125bf3d889b9-00001-of-00002`

## `sources/base-system/networkmanager/po/or.po` (CHUNK `00001-of-00002`)

### Purpose
- Oriya (`or`) gettext catalog for NetworkManager UI/CLI/policy/error text.
- Localizes messages from many components: daemon core, `libnm*`, `nmcli`, `nmtui`, crypto backends, VPN/plugin loaders, and settings documentation help text.

### Important symbols/configuration
- PO header metadata:
  - `Language: or`, `Plural-Forms: nplurals=2; plural=(n!=1);`
  - `POT-Creation-Date: 2022-08-15`
  - `PO-Revision-Date: 2017-04-21` (translation appears older than template)
- Key gettext mechanics in use:
  - `msgid`/`msgstr` pairs, with many `#, fuzzy` markers.
  - `msgctxt` for disambiguation (e.g., `"connection id fallback"`, `"long device name"`).
  - `#, c-format` for printf-style placeholders (`%s`, `%u`, `%d`, etc.).
  - Source references (`#:`) tie each string to exact C source locations.
- Visible untranslated entries (`msgstr ""`) and many fuzzy mappings indicate partial/stale localization.

### Dependencies
- Depends on GNU gettext toolchain (`xgettext`, `msgfmt`, runtime locale loading).
- Consumes strings extracted from NetworkManager source tree and policy templates.
- Runtime usage depends on locale environment and NetworkManager/nmcli/nmtui linking against gettext catalogs.

### Integration role
- User-facing text layer for:
  - Polkit authorization prompts (`org.freedesktop.NetworkManager.policy` actions).
  - Connection/device type labels and state reasons.
  - Validation and parse errors across settings (`nm-setting-*`, keyfile, IP rules/routes, WireGuard, OVS, MACsec, SR-IOV, etc.).
  - Secret prompts and authentication dialogs in CLI/TUI.
  - Generated docs/help strings for setting properties.
- Critical to operational UX: this file is where low-level network/crypto/validation errors become readable to Oriya users.

### Risks
- Staleness risk: 2017 revision vs 2022 POT implies many newer features may be untranslated or inaccurately translated.
- `fuzzy` risk: semantically wrong strings (especially for security/network errors) can mislead troubleshooting.
- Format-string risk: translated `c-format` entries must preserve placeholder count/order/type; mismatches can cause runtime formatting issues.
- Consistency risk: same concept appears across many modules; mixed translated/untranslated text degrades clarity.

### Study notes
- This chunk is effectively a cross-module “message index” for NetworkManager behavior.
- Useful research slicing by source-path group:
  - `data/org.freedesktop.NetworkManager.policy.in.in` (authorization surface),
  - `src/libnm-core-impl/nm-setting-*` (schema/validation rules),
  - `src/libnmc-base/*` and `src/libnmc-setting/*` (nmcli/nmtui UX),
  - `src/libnm-crypto/*` (cert/key parsing and crypto failures).
- Because this is chunk `1/2`, final coverage/completeness should be validated against the second chunk before drawing full-file conclusions.

### Chunk 2: `chunk-125bf3d889b9-00002-of-00002`

## CHUNK Notes — `sources/base-system/networkmanager/po/or.po` (chunk-125bf3d889b9-00002-of-00002)

### Purpose
This chunk is part of the **Odia (`or`) gettext catalog** for NetworkManager. It maps English `msgid` strings to Odia `msgstr` for CLI/TUI output and help text.

### Important symbols and configuration surfaced in this chunk
- **NetworkManager IP setting docs** embedded as translatable text (from `src/libnmc-setting/settings-docs.h.in`), including:
  - DHCP identity/hostname fields, IAID/DUID behavior, DNS priority/search semantics.
  - IPv4/IPv6 route/table/policy options, privacy modes, MTU/timeouts.
  - Tunnel, VLAN, VPN, WireGuard, Wi-Fi security, SR-IOV, OVS, team/bond/bridge properties.
- **CLI command grammars** for `nmcli`:
  - `nmcli connection ...`, `device ...`, `general ...`, `radio ...`, `agent ...`.
  - Argument forms, usage blocks, and error/help diagnostics.
- **TUI labels/messages** for `nmtui` pages and widgets:
  - Connection editor labels, button text, mode/security names, status prompts.
- **Format-sensitive tokens** present in strings:
  - Placeholders like `%s`, `%d`, `%u`, `%lld`.
  - Command literals and options (`--help`, `--order`, `ifname`, `bssid`, etc.).
- Many entries are still **untranslated (`msgstr ""`)** or marked **`#, fuzzy`**.

### Dependencies
- Gettext/i18n toolchain (`.po` -> compiled locale catalogs).
- Upstream source references in comments (`#: src/...`) tie each string to `nmcli`, `nm-online`, `nmtui`, and `libnmc-setting` components.

### Integration role
- Provides localized runtime text for NetworkManager command-line and text UI in Odia locales.
- Serves as the localization layer only; no executable logic is implemented here.

### Risks
- `fuzzy` entries and empty `msgstr` can cause mixed-language UX or outdated translation behavior.
- Placeholder mismatches (`%s/%d`) would be high-risk at runtime (format errors or broken output).
- Long technical setting descriptions are easy to mistranslate, which can mislead users on network/security configuration.
- Command/help text drift from upstream can cause inaccurate operational guidance.

### Study notes
- Treat this as a **documentation/UI-surface map** of NetworkManager features.
- Prioritize review of:
  - `settings-docs.h.in`-derived property descriptions (high semantic density).
  - `nmcli` usage and error strings (operator-facing correctness).
  - `fuzzy` and empty translations for completion and consistency.
