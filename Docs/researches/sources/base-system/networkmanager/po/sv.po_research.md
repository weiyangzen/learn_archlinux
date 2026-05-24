# Research: sources/base-system/networkmanager/po/sv.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/networkmanager/po/sv.po`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/networkmanager/po/sv.po/chunk-7843513e61f7-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/base-system/networkmanager/po/sv.po/chunk-7843513e61f7-00002-of-00003_research.md` |
| 3 | 524288-674341 | `Docs/researches/chunks/sources/base-system/networkmanager/po/sv.po/chunk-7843513e61f7-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-7843513e61f7-00001-of-00003`

## CHUNK: `sources/base-system/networkmanager/po/sv.po` (bytes 0-262144)

### Purpose
- Swedish (`sv`) gettext catalog for NetworkManager UI/CLI/log/polkit/error text.
- Localizes messages used across daemon (`src/core`), libraries (`libnm-*`), tools (`nmcli`, `nmtui`), and docs-like property descriptions (`settings-docs.h.in`).

### Important symbols/configuration
- PO header fields define translation behavior and freshness:
  - `Language: sv`, `Plural-Forms: nplurals=2; plural=(n != 1);`
  - `POT-Creation-Date: 2026-04-08`, `PO-Revision-Date: 2026-04-09`
  - `X-Project-Style: gnome`
- Core gettext constructs present:
  - `msgid` / `msgstr` pairs
  - `msgctxt` for disambiguation (e.g., connection-id fallback, long device name)
  - `#, c-format` markers for format-string safety
- Scope is broad: policy prompts, device/connection type names, validation errors, parser errors, VPN/crypto errors, nmcli prompts/help text.

### Dependencies
- Generated/maintained against upstream template (`.pot`) and source extraction from many C files.
- Runtime dependency on gettext/libintl loading locale catalogs.
- Semantic dependency on source string stability: changed `msgid` in code invalidates existing translations until updated.

### Integration role
- User-facing localization layer for almost every NetworkManager interaction:
  - Authorization/polkit prompts
  - Connection activation failures and diagnostics
  - nmcli/nmtui interactive labels and help
  - Low-level validation and parser error text surfaced to users/admins
- File references (`#:`) map each translatable string to originating source paths, helping trace behavior back to code.

### Risks
- Format-string mismatch risk in `c-format` entries can cause runtime formatting issues.
- Translation drift risk is high due very large surface and frequent upstream string churn.
- Terminology consistency risk across subsystems (e.g., mixed wording for same concept) can reduce operator clarity.
- Some entries suggest possible localization quality issues (awkward or potentially mismatched phrasing), worth QA pass before release.

### Study notes
- This chunk is dominated by validation/error-path strings; good source for mapping NetworkManager’s configuration invariants by subsystem.
- Next chunk review should check:
  - Remaining PO entries for consistency and untranslated/fuzzy markers.
  - Repeated security/network terms (WPA/EAP/DNS/VPN) for uniform Swedish terminology.
  - Any `%`-placeholder and plural-sensitive strings for strict correctness.

### Chunk 2: `chunk-7843513e61f7-00002-of-00003`

## Chunk Notes: `sources/base-system/networkmanager/po/sv.po` (bytes 262144–524288)

### Purpose
This chunk is Swedish (`sv`) localization data for NetworkManager, mainly:
1. Long-form setting documentation strings sourced from `src/libnmc-setting/settings-docs.h.in` (property help text exposed via nmcli/libnm tooling).
2. User-facing runtime/UI strings for `nmtui`, `nm-online`, and `nmcli` (errors, usage text, status labels, prompts).

It is translation content, not executable logic.

### Important symbols/configuration in this chunk
- Gettext structures: `msgid` (source English), `msgstr` (Swedish translation), source refs via `#:`.
- Format-sensitive markers: `#, c-format` with placeholders like `%s` that must remain structurally valid.
- High-density property namespace coverage from settings docs, including:
  - `802-1x.*` (EAP/TLS/phase2 cert/auth flags)
  - `ipv4.*`, `ipv6.*` (DHCP, DNS, routes, CLAT, RA, privacy, policy routing)
  - Device/tunnel settings (`wireguard.*`, `vxlan`, `geneve`, `ip-tunnel`, `vlan`, `sriov`, `ovs`, `macsec`, `team`, `bond`, `wifi` security/WPS/PMF/FILS)
- Version-conditioned behavior in text (e.g., “Since 1.24”, “Since 1.52”, “Since 1.34”), which must track upstream semantics.

### Dependencies and integration role
- Depends on gettext/i18n pipeline and NetworkManager source references.
- String content is tightly coupled to:
  - NetworkManager setting schema and defaults
  - nmcli command UX/help output
  - nmtui/nm-online status/error presentation
- This file acts as the Swedish surface for operational networking behavior and admin-facing guidance.

### Risks observed
- **Semantic drift risk**: very long technical strings are sensitive to upstream changes in defaults/behavior.
- **Terminology consistency risk**: mixed renderings of core terms (e.g., “Nätverkshanteraren” variants; “gateway/rutt/routing” consistency).
- **Literal-token risk**: property names/flags (`ipv4.dhcp-client-id`, `--system-ca-path`, enum literals) must remain exact.
- **Placeholder risk**: `%s`, quoting, and list syntax must stay intact.
- **Potential translation typo indicators**: a few strings appear to contain likely slips (example pattern: `phase2-ca-cart` vs `phase2-ca-cert` in Swedish text), worth targeted QA.

### Study notes
- This chunk is dominated by one large docs block (`settings-docs.h.in` refs ~52–520), effectively a localized reference manual embedded in PO.
- Tail of chunk transitions into actionable CLI text (`nm-online`, `nmcli agent`, connection states/prompts), which is higher UX-impact and should be prioritized for correctness/readability checks.
- For future review, validate:
  1. technical literals unchanged,
  2. `c-format` safety,
  3. version-note alignment with current upstream docs.

### Chunk 3: `chunk-7843513e61f7-00003-of-00003`

## `sources/base-system/networkmanager/po/sv.po` (chunk 3/3)

**Purpose**
- Swedish (`sv`) gettext catalog for NetworkManager CLI/TUI surfaces, mainly `nmcli` and `nmtui`.
- This chunk is heavily focused on help/usage text, interactive editor prompts, status labels, and runtime error/warning messages.

**Important symbols/configuration in this chunk**
- `msgid`/`msgstr` pairs map English source strings to Swedish UI text.
- Extensive `#, c-format` entries: placeholders like `%s`, `%d`, `%u`, `%zd`, `%lld` must remain structurally correct.
- `msgid_plural`/`msgstr[0]/msgstr[1]` present for pluralized output.
- Translator guardrails are embedded in comments, e.g. “do not translate command names/keywords before `::`”.
- Command grammar coverage is broad: `nmcli connection`, `device`, `general`, `networking`, `radio`, `monitor`, plus interactive editor commands (`goto`, `set`, `add`, `remove`, `verify`, `save`, `quit`).

**Dependencies**
- GNU gettext PO workflow (`xgettext`/`msgfmt` class tooling) and locale runtime selection (`LANG`/`LC_MESSAGES`).
- Source string producers across many C modules referenced here: `src/nmcli/{connections,devices,general,nmcli,settings,utils}.c` and `src/nmtui/*`.

**Integration role**
- Central localization layer for end-user UX text shown by NetworkManager’s command-line and text UI.
- Couples directly to parser/help behavior in nmcli: usage strings, option names, and diagnostics mirror command semantics.
- Includes messages tied to automation-sensitive outputs (explicit upstream warning comments about script parsing stability).

**Risks**
- Placeholder mismatch or plural-form mistakes can cause formatting/runtime errors.
- Translating tokens that should remain literal (`id`, `uuid`, `path`, command verbs/options) can confuse users or break command discoverability.
- Changes to output phrasing may impact scripts parsing localized output in non-`C` locales.
- Quality drift risk is visible in minor terminology inconsistencies/typos; these can reduce operator trust during incident handling.

**Study notes**
- Treat this file as a UX contract surface, not just text: many strings encode operational behavior and CLI grammar.
- When reviewing/updating translations, verify:
  1. Placeholder parity (`%` specifiers) with `msgid`.
  2. Command keywords and option tokens preserved where required.
  3. Plural entries and punctuation consistency in interactive prompts.
  4. High-frequency error paths (`activation`, `timeout`, `device not found`, `invalid argument`) for clarity.
