# Research: sources/base-system/networkmanager/po/ja.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/networkmanager/po/ja.po`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/networkmanager/po/ja.po/chunk-ddc71d60da04-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/base-system/networkmanager/po/ja.po/chunk-ddc71d60da04-00002-of-00003_research.md` |
| 3 | 524288-650033 | `Docs/researches/chunks/sources/base-system/networkmanager/po/ja.po/chunk-ddc71d60da04-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-ddc71d60da04-00001-of-00003`

## `sources/base-system/networkmanager/po/ja.po` (chunk 1/3)

- **Purpose**
  - Japanese (`ja`) gettext catalog for NetworkManager user-facing text: daemon/CLI errors, policy prompts, validation failures, connection/device names, and settings help text.
  - This chunk covers a very large cross-module surface (core daemon, `libnm-core`, `libnm-client`, `nmcli`, `nmtui`, VPN/crypto helpers, policykit actions, generated settings docs).

- **Important symbols/configuration in this chunk**
  - PO header metadata:
    - `Project-Id-Version: NetworkManager`
    - `POT-Creation-Date: 2022-08-15`
    - `PO-Revision-Date: 2019-08-15`
    - `Language: ja`, `Content-Type: UTF-8`, `Plural-Forms: nplurals=1; plural=0;`
  - Translation mechanics visible:
    - `msgid`/`msgstr`, `msgctxt`, `#, c-format`, `#, fuzzy`.
    - Source references (`#:`) map each string to exact C/source locations.
  - Security/authorization text exists for Polkit actions (`org.freedesktop.NetworkManager.policy`), so translation quality affects permission prompts.
  - Many strict validator/error strings (IP, MAC, UUID, VLAN/VXLAN, WireGuard, 802.1X, OVS, bond/team, etc.) used directly in diagnostics.

- **Dependencies and coupling**
  - Depends on GNU gettext toolchain (`xgettext/msgmerge/msgfmt`) and locale loading at runtime.
  - Tightly coupled to string literals in many NetworkManager components; source path references indicate broad dependency spread across daemon, client libs, CLI/TUI, and crypto backends.

- **Integration role**
  - Loaded when locale is Japanese to localize:
    - daemon logs and fatal/validation errors,
    - `nmcli`/`nmtui` interactive prompts and docs,
    - policykit auth descriptions,
    - plugin and VPN/crypto failure messages.
  - Acts as an integration layer between low-level validation code and user-visible operator experience.

- **Risks observed in this chunk**
  - **Staleness risk:** `PO-Revision-Date` (2019) is older than POT creation date (2022), suggesting lag versus upstream strings.
  - **Quality drift risk:** multiple `#, fuzzy` entries and some untranslated/empty `msgstr` entries (e.g., several newer settings-docs strings) can cause mixed-language UX.
  - **Semantic mismatch risk:** changed terminology in source (e.g., PAN/NAP wording) may not be fully updated in JA strings, potentially misleading users.
  - **Format-string safety risk:** many `c-format` strings with `%s/%d/%u`; translation must preserve placeholders exactly to avoid runtime format issues.
  - **Chunk-boundary limitation:** this excerpt ends mid-entry (`settings-docs.h.in`), so full-file completeness/consistency cannot be concluded from chunk 1 alone.

- **Study notes**
  - Prioritize auditing `fuzzy` and empty `msgstr` entries first; they are highest impact for correctness and consistency.
  - Pay special attention to policy/authentication, networking validation, and VPN/crypto messages (high operational impact).
  - For later passes, check placeholder fidelity and punctuation/terminology consistency across related device/setting families (Wi-Fi, OVS, WireGuard, IP config).

### Chunk 2: `chunk-ddc71d60da04-00002-of-00003`

### `sources/base-system/networkmanager/po/ja.po` (chunk `00002/00003`)
**Purpose**
- Japanese localization catalog for NetworkManager components, mostly:
  - `src/libnmc-setting/settings-docs.h.in` property descriptions
  - `nm-online`, `nmcli`, and `nmtui` UI/help/error strings

**Important symbols / configuration surfaced in this chunk**
- Gettext structures: `msgid`, `msgstr`, source refs (`#:`), `#, fuzzy`, `c-format`, plural blocks (`msgid_plural`, `msgstr[0]`).
- Large concentration of setting-doc text for:
  - 802.1X/EAP cert/key handling (`phase2-*`, `private-key*`, PKCS#12/PKCS#11, CA validation)
  - IP/DHCP/DNS behavior (`dhcp-client-id`, IAID/DUID, DNS priority/search/options, route-table/policy routing)
  - Device/link types (bridge, bond, team, VLAN, VXLAN, WireGuard, Wi‑Fi security, SR-IOV, tunnel modes)
- CLI help/UX strings for `nmcli connection/agent` subcommands and state/error output.

**Dependencies**
- Upstream English strings in referenced C/header sources (`settings-docs.h.in`, `nmcli/*.c`, `nm-online.c`, etc.).
- GNU gettext tooling and PO merge/update workflow (`msgmerge`-style fuzzy marking).
- Runtime consumers: `nmcli`, `nmtui`, `nm-online`, libnmc docs/help text.

**Integration role**
- This file is the JA language layer for operational UX and admin-facing semantics.
- It directly affects how users interpret security/networking behavior and command usage in CLI/TUI.

**Risks in this chunk**
- Multiple untranslated entries (`msgstr ""`) remain in critical settings docs/help text.
- Many `#, fuzzy` entries indicate stale/uncertain translations after source-string changes.
- Security-sensitive wording risk: mistranslation can weaken operator decisions (e.g., CA validation/MITM warnings, default-route/WireGuard behavior).
- Evidence of semantic drift in some entries (example patterns in this chunk):
  - default-value wording mismatches (e.g., `preserve` vs translated `permanent` in some MAC-clone descriptions),
  - small but impactful literal typos in technical values (e.g., malformed `0.0.0.0/0` rendering in one WireGuard sentence),
  - fuzzy entry with clearly mismatched prior translation context (`Error writting connection` block).

**Study notes**
- Treat this as a **partial view**: chunk starts/ends mid-entry, so full consistency/plural completeness must be verified in adjacent chunks.
- Highest-value follow-up review targets:
  1. all `#, fuzzy` entries in this range,
  2. all empty `msgstr`,
  3. security/default-behavior strings (TLS/CA, DHCP IDs, DNS priority/split DNS, WireGuard routing, Wi‑Fi key mgmt).

### Chunk 3: `chunk-ddc71d60da04-00003-of-00003`

## CHUNK: `sources/base-system/networkmanager/po/ja.po` (`chunk-ddc71d60da04-00003-of-00003`)

### Purpose
Japanese (`ja`) gettext catalog entries for NetworkManager user-facing text, mainly for `nmcli` and `nmtui`.  
This chunk is the tail segment and contains command help, prompts, status strings, warnings/errors, and many Wi‑Fi/device/general networking messages.

### Important symbols / configuration
- `msgid` / `msgstr`: source English and Japanese translation pairs.
- Source refs (`#: src/nmcli/...`, `src/nmtui/...`): map each string to C call sites.
- Flags:
  - `#, c-format`: requires strict placeholder compatibility (`%s`, `%d`, `%u`, `%lld`).
  - `#, fuzzy`: translation likely needs review/update.
- Plural/context handling:
  - `msgid_plural`, `msgstr[n]`.
  - `msgctxt` for disambiguation (e.g., Wi‑Fi/security labels).
- Translator constraints embedded in comments:
  - “do not translate command names/keywords before `::`”
  - some output is intentionally stable for script parsing (`LANG=C` note).

### Dependencies
- GNU gettext toolchain and PO parsing rules.
- NetworkManager CLI/TUI modules referenced in this chunk:
  - `src/nmcli/{connections,devices,general,nmcli,settings,utils}.c`
  - `src/nmtui/...`
- Runtime locale selection in NetworkManager/nmcli determines whether these strings are shown.

### Integration role
Acts as localization glue between C source string literals and Japanese UX in:
- interactive connection editor menus (`goto/set/remove/verify/save/...`)
- device/wifi/lldp/checkpoint command usage text
- global `nmcli` option/help output
- `nmtui` labels/forms/errors for connection and device management.

### Risks observed in this chunk
- Multiple `fuzzy` entries indicate possible stale or semantically drifted translations.
- `c-format` placeholder integrity is critical; any mismatch can break runtime formatting.
- Command-keyword translations must preserve non-translatable tokens (`save`, `help`, `print`, etc.) or UX/scripts may break.
- One entry has empty Japanese translation (`msgstr ""`) for `nmcli device checkpoint` usage text.
- A few strings appear potentially inconsistent/typo-prone (example: extra `n` in `"使い方: n nmcli device reapply..."`), worth validation.

### Study notes
- Run PO validation focused on this file/chunk:
  - `msgfmt --check --check-format po/ja.po`
- Review all `fuzzy` and empty `msgstr` entries before release.
- Spot-check translator comments where command grammar/script stability is explicitly sensitive.
- Compare with upstream POT/template to confirm newer symbols (checkpoint/migrate/wireguard-related text) are fully and correctly localized.
