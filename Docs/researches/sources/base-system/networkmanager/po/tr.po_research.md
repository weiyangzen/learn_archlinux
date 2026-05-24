# Research: sources/base-system/networkmanager/po/tr.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/networkmanager/po/tr.po`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/networkmanager/po/tr.po/chunk-18d8538dafb7-00001-of-00002_research.md` |
| 2 | 262144-523322 | `Docs/researches/chunks/sources/base-system/networkmanager/po/tr.po/chunk-18d8538dafb7-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-18d8538dafb7-00001-of-00002`

## `sources/base-system/networkmanager/po/tr.po` (Chunk `00001/00002`)

**Purpose**
- Turkish `gettext` catalog for NetworkManager user-facing text.
- Localizes policy prompts, CLI/TUI labels, runtime errors, validation messages, and long setting help text.

**Important symbols / configuration**
- PO header defines locale behavior and catalog provenance:
  - `Language: tr`
  - `Plural-Forms: nplurals=1; plural=0;` (critical Turkish plural rule)
  - `POT-Creation-Date: 2025-12-19`, `PO-Revision-Date: 2025-12-22`
- Standard PO primitives heavily used:
  - `msgid` / `msgstr`
  - `msgctxt` for disambiguation (example: `"connection id fallback"`, `"long device name"`)
  - `#, c-format` (format placeholders must stay compatible)
  - `#, fuzzy` (needs translator review)
- Source references (`#:`) map strings to many modules (`src/core/*`, `src/libnm-core-impl/*`, `src/nmcli/*`, `src/nmtui/*`, policy files).

**Dependencies**
- GNU gettext toolchain (`xgettext/msgmerge/msgfmt`) and PO consumers in NetworkManager.
- Tight coupling to message keys emitted from core daemon, libnm, nmcli, nmtui, VPN/plugin subsystems.
- Polkit policy message localization (`org.freedesktop.NetworkManager.policy.in`) included.

**Integration role**
- Central Turkish localization layer across:
  - Privileged action prompts (enable/disable networking, reload, DNS/hostname changes, checkpoints).
  - Device/connection type naming (Wi‑Fi, VLAN, VXLAN, WireGuard, OVS, etc.).
  - Validation and parser diagnostics (IP/DNS/UUID/routing/crypto/keyfile errors).
  - Interactive prompt strings in nmcli/nmtui and secret-agent flows.

**Risks observed in this chunk**
- Multiple `fuzzy` entries and some untranslated/empty-looking newer strings indicate possible stale translations.
- Terminology/typo inconsistencies (e.g., occasional spelling errors, mixed wording) can reduce UX clarity.
- Placeholder-safety risk in `c-format` strings if `%s/%u/%d` ordering or count diverges.
- Semantic drift risk for security/networking terms (WPA/EAP/DNS-over-TLS/MPTCP/OVS) due rapid upstream changes.
- Chunk ends mid-entry, so completeness cannot be concluded from this partial view.

**Study notes**
- Run catalog QA: `msgfmt --check --check-format tr.po`.
- Review and resolve `fuzzy` markers first, then consistency-pass for networking terms.
- Prioritize high-impact strings: polkit actions, auth/secret prompts, and validation errors used in troubleshooting.
- In chunk `00002/00002`, verify untranslated tails and finalize long `settings-docs.h.in` help-text coverage.

### Chunk 2: `chunk-18d8538dafb7-00002-of-00002`

## `sources/base-system/networkmanager/po/tr.po` (chunk `262144-523322`, `00002/00002`)

**Purpose**
- Turkish (`tr`) gettext catalog for NetworkManager user-facing text.
- This chunk is largely the latter half of the catalog: long property documentation strings (from `settings-docs.h.in`) plus runtime CLI/TUI messages for `nmcli`, `nmtui`, and `nm-online`.

**Important symbols/configuration in this chunk**
- Core PO fields: `msgid` (source English), `msgstr` (Turkish translation), source refs like `#: src/nmcli/connections.c:...`.
- Many entries are untranslated (`msgstr ""`), especially large settings documentation blocks.
- Several entries are marked `#, fuzzy`, indicating potentially outdated or low-confidence translations.
- Contains many format-sensitive strings with placeholders and escapes:
  - C format placeholders: `%s`, `%d`, `%u`, `%lld`, `%zd`
  - escaped newlines and multi-line help text
  - command literals/options (`--help`, `nmcli connection ...`, `id|uuid|path`, etc.)

**Dependencies**
- GNU gettext toolchain and runtime locale loading (`.po` -> `.mo`).
- Upstream string producers: NetworkManager sources (`src/libnmc-setting/...`, `src/nmcli/...`, `src/nmtui/...`).
- Tight coupling to exact source strings and placeholder semantics in C code.

**Integration role**
- Supplies localized output for:
  - Network settings/property descriptions shown by CLI/editor flows.
  - Command usage/help text for `nmcli`.
  - Interactive labels and prompts in `nmtui`.
  - Error/warning/status messages from network operations.
- Because this is a single catalog, quality here directly affects both scripted CLI discoverability and interactive UX in Turkish.

**Risks observed in this chunk**
- Large untranslated surface area (`msgstr ""`) means mixed-language UX (English docs amid Turkish UI).
- `fuzzy` translations risk semantic drift after upstream string changes.
- Placeholder integrity is critical; mistranslation around `%...` tokens can break formatting or clarity.
- Help/usage strings are long and structured; minor punctuation/order changes can confuse command syntax.
- A few existing translations read awkward or inconsistent terminology, which can reduce operator confidence.

**Study notes**
- Prioritize translation/review of high-impact blocks:
  - `nmcli connection/device/general` usage/help and common errors.
  - frequently surfaced activation/deactivation and Wi-Fi flows.
- Validate with tooling:
  - `msgfmt --check` for format/plural safety.
  - `msgattrib --only-fuzzy` to isolate fuzzy backlog.
  - grep for empty targets to quantify untranslated entries.
- When editing, preserve:
  - placeholders exactly,
  - option literals/command tokens,
  - newline structure in usage text.
