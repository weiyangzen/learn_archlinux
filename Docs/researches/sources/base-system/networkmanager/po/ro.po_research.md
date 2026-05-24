# Research: sources/base-system/networkmanager/po/ro.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/networkmanager/po/ro.po`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/networkmanager/po/ro.po/chunk-25a5bf337f2c-00001-of-00002_research.md` |
| 2 | 262144-424618 | `Docs/researches/chunks/sources/base-system/networkmanager/po/ro.po/chunk-25a5bf337f2c-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-25a5bf337f2c-00001-of-00002`

## `sources/base-system/networkmanager/po/ro.po` (CHUNK 1/2)

### Purpose
Romanian (`ro`) gettext catalog for NetworkManager user-facing text. It localizes messages emitted across daemon/core, `libnm*`, `nmcli`, `nmtui`, policy descriptions, crypto/parsing errors, and setting documentation text.

### Important symbols/configuration
- PO header metadata:
  - `Language: ro`, `Content-Type: text/plain; charset=UTF-8`
  - `Plural-Forms: nplurals=3; plural=n==1 ? 0 : (n==0 || (n%100 > 0 && n%100 < 20)) ? 1 : 2;`
  - `POT-Creation-Date: 2022-08-15`, `PO-Revision-Date: 2022-03-14`
- Structural markers used heavily:
  - `msgid` / `msgstr`, `msgctxt`, `#, c-format`, `#, fuzzy`, source refs (`#:`).
- Context-sensitive entries exist (for example connection fallback IDs and long device name composition), so `msgctxt` is semantically important.
- Many strings are validation/error text and CLI/docs help text; placeholder fidelity (`%s`, `%u`, `%d`, `%lld`, etc.) is critical.

### Dependencies
- Gettext toolchain and runtime locale loading (`msgfmt`, `bindtextdomain`, locale packs).
- Upstream message extraction from many modules (`src/core/*`, `src/libnm-core-impl/*`, `src/libnmc-setting/*`, `src/nmcli/*`, policy files, generated docs headers).
- Build/runtime integration with NetworkManager i18n catalogs under the `ro` locale.

### Integration role
Acts as a cross-cutting localization layer: the same catalog serves daemon errors, device/connection state reasons, policy prompts, and interactive CLI/TUI prompts. It directly affects Romanian UX and diagnosability for network/security configuration issues.

### Risks observed in this chunk
- Incomplete localization: multiple `msgstr ""` (untranslated) entries for newer/complex features (notably OVS, WireGuard, routing rules, proxy/ethtool validations, long settings docs).
- `#, fuzzy` entries indicate potentially stale translations after source string changes.
- Mixed terminology quality risks (network/security terms may be inconsistent).
- Format-string safety risk if placeholders diverge from `msgid` (needs automated checks).
- Chunk ends mid-entry (`settings-docs.h.in` text), so this is only a partial view.

### Study notes
- Run translation QA: `msgfmt --check --statistics ro.po` to catch format/plural/fuzzy issues.
- Prioritize untranslated/fuzzy strings in high-impact paths:
  - connection activation failures,
  - security/auth prompts,
  - `nmcli` setting help/validation.
- Review consistency of technical terms (e.g., “setting”, “route”, “key management”, “slave/master” terminology).
- Reconcile metadata timeline (`PO-Revision-Date` predates `POT-Creation-Date`) as a signal of pending sync.

### Chunk 2: `chunk-25a5bf337f2c-00002-of-00002`

## File: `sources/base-system/networkmanager/po/ro.po` (chunk `25a5bf337f2c-00002-of-00002`)

**Purpose**
- Romanian (`ro`) gettext catalog for NetworkManager user-facing strings.
- This chunk is mostly nmcli/nmtui CLI/TUI help text, errors, status labels, and setting descriptions (especially `settings-docs.h.in` property docs).

**Important symbols/configuration**
- `msgid` / `msgstr`: source English and Romanian translation.
- Source mapping via `#:` to C files and line numbers (for example `src/nmcli/connections.c`, `src/nmtui/...`).
- Format/translation control markers present here:
- `#, c-format` (must preserve `%s`, `%d`, `%u`, `%lld`, etc.).
- `msgctxt` (context-specific translations, e.g. Wi-Fi labels).
- `msgid_plural` + `msgstr[0..2]` (Romanian plural forms).
- `#, fuzzy` flags and many empty `msgstr ""` indicate unfinished or uncertain translations.
- `#~` obsolete entries at end are retained historical translations.

**Dependencies**
- Gettext tooling/runtime (`.po` consumption to `.mo`).
- Upstream NetworkManager strings from:
- `src/libnmc-setting/settings-docs.h.in` (property docs),
- `src/nmcli/*.c` (CLI usage/errors),
- `src/nmtui/*.c` (TUI labels/workflows).

**Integration role**
- Drives localized output for nmcli and nmtui in Romanian locales.
- Includes strings that users and scripts may parse; one embedded source comment explicitly warns about output stability.

**Risks observed in this chunk**
- Large untranslated surface (`msgstr ""`) for many help/error/property-doc strings.
- `fuzzy` entries may ship incorrect/low-confidence wording.
- Format-string mismatch risk if placeholders/order are altered in translation.
- Visible quality issues in some translated lines (for example malformed spacing/line-join around the main menu text), which can hurt readability or script expectations.
- Security/network setting docs are dense; mistranslation can cause configuration mistakes (Wi-Fi security, WireGuard routing, VLAN/SR-IOV, etc.).

**Study notes**
- This chunk is the “operator-facing behavior” layer: command syntax, prompts, and failure messages.
- It also captures advanced settings vocabulary (team/bond/bridge, VXLAN, WireGuard, Wi-Fi security modes, routing policy).
- Priority review targets: `c-format`, plural forms, `fuzzy` lines, and untranslated nmcli help blocks.
