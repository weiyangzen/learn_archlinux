# Research: sources/desktop/gnome-control-center/po/be.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/desktop/gnome-control-center/po/be.po`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/desktop/gnome-control-center/po/be.po/chunk-f97ff111c349-00001-of-00002_research.md` |
| 2 | 262144-475689 | `Docs/researches/chunks/sources/desktop/gnome-control-center/po/be.po/chunk-f97ff111c349-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-f97ff111c349-00001-of-00002`

## `sources/desktop/gnome-control-center/po/be.po` (CHUNK `0-262144` of `2`)

### Purpose
- Belarusian (`be`) gettext catalog for GNOME Control Center UI text.
- Maps English source strings (`msgid`) to Belarusian translations (`msgstr`) across many panels (Apps, Network, Privacy, Power, Printers, etc.).
- Also carries translator metadata and pluralization rules used at runtime.

### Important symbols / configuration
- Header metadata:
  - `Project-Id-Version: gnome-control-center main`
  - `POT-Creation-Date: 2026-05-11`
  - `PO-Revision-Date: 2026-05-14`
  - `Language: be`
  - `Plural-Forms: nplurals=3; ...`
- Localization mechanics present:
  - `msgctxt` for disambiguation (same English text, different meaning).
  - `msgid_plural` with indexed `msgstr[0..2]` (Belarusian 3-form plural system).
  - `#, c-format` entries with `%s`, `%d`, `%u`, `%1$s` style placeholders.
- Source linkage:
  - `#:` comments point to `.blp`, `.ui`, `.c`, `.xml.in`, `.desktop.in` origin files, enabling traceability from UI/code to translations.
- Quality signal found:
  - At least one `#, fuzzy` block around “DNS Search Domains” indicates potentially unreviewed translation.

### Dependencies
- GNU gettext toolchain (`msgfmt`, `xgettext`, merge/update workflow).
- GNOME runtime i18n loading of `.mo` compiled output.
- Upstream source string stability in referenced GNOME Control Center modules.

### Integration role
- Central Belarusian language layer for Settings app UX.
- Spans both panel labels and operational/error states (network failures, firmware/security checks, device status, dialogs, confirmations).
- Includes localized search keywords for `.desktop` entries, affecting discoverability in shell search.

### Risks
- `fuzzy` entries can ship stale/incorrect text if not reviewed.
- Placeholder mismatch risk in formatted strings (`%`/positional args) can cause runtime format errors or broken text.
- Terminology consistency risk across high-volume domains (network/security/privacy); inconsistent wording can confuse users.
- Mnemonic/accelerator markers (`_`) can conflict or be lost, reducing keyboard accessibility.
- Security-sensitive messaging (privacy/device security) depends on precise translation; ambiguity can mislead user decisions.

### Study notes
- In chunk 2, verify continuation of header consistency and unresolved fuzzy/untranslated items.
- Run placeholder and plural validation (`msgfmt --check`) and accelerator conflict checks.
- Spot-check high-risk panels first: Privacy/Security, Network auth/VPN, Firmware security, and destructive actions (“Remove”, “Delete”, “Forget”).

### Chunk 2: `chunk-f97ff111c349-00002-of-00002`

## `sources/desktop/gnome-control-center/po/be.po` (chunk 2/2)

**Purpose**
- Belarusian (`be`) gettext catalog for GNOME Control Center UI strings.
- This chunk covers later sections: `system/*` (datetime, region, remote desktop, users), `universal-access`, `wacom`, `wellbeing`, `wwan`, `shell`, and `subprojects/gvc`, plus many obsolete entries (`#~`).

**Important symbols/configuration**
- Core i18n units: `msgid`/`msgstr`, translator comments, source refs (`#:`).
- Context-sensitive keys via `msgctxt` (for disambiguation like timezone, password mode, measurement format, weekday abbreviations).
- Plurals via `msgid_plural` + `msgstr[0..2]` (Belarusian 3-form plural handling appears throughout).
- Format-sensitive entries marked `#, c-format` with placeholders (`%s`, `%u`, `%d`, positional `%1$u`).
- UI accelerators encoded with `_` in labels (`_Language`, `_Secure Shell`, etc.).
- Desktop-search keyword constraints are explicit: semicolon-delimited lists must preserve semicolons.
- Obsolete history is retained via `#~` blocks (useful for migration/audit, not active at runtime).

**Dependencies and coupling**
- Bound to gettext toolchain and GNOME build/runtime localization loading.
- Coupled to source strings in `.blp`, `.c`, `.desktop.in`, `.policy.in`, `.gschema.xml`, and subproject code (`gvc-mixer-control.c`).
- Strong coupling to GNOME panel taxonomy; source-location comments indicate which component owns each string.

**Integration role**
- Provides user-visible Belarusian UX across many settings domains:
  - Date/time/region formatting and search discoverability.
  - Remote desktop/SSH/system-user management/security prompts.
  - Accessibility behaviors and labels.
  - Wacom tablet/stylus mapping workflows.
  - Wellbeing/screen-time stats and chart descriptions.
  - WWAN SIM/network mode/error handling.
  - Core shell app metadata, menus, CLI help text.
- Also localizes system error diagnostics surfaced from backend services (realmd, fingerprint daemon, modem/SIM flows).

**Risks observed in this chunk**
- Placeholder integrity risk in `c-format` strings (must keep specifiers/order exact).
- Accelerator collisions risk from `_` markers after translation.
- Search-term regressions risk if semicolon format is broken.
- Plural-form correctness risk if indices or grammar drift.
- HTML entity text (`&amp;`) must stay syntactically valid.
- One high-signal anomaly: `panels/wacom/cc-wacom-tool.c` entry `", serial 0x%<PRIX64>"` has empty `msgstr`, which may suppress serial suffix in localized UI.
- Large obsolete block can hide stale/removed semantics and confuse maintenance if reused blindly.

**Study notes**
- This chunk is a good map of feature breadth and evolution in GNOME Settings (active strings + long deprecation trail).
- For audit/QA, prioritize:
  - `c-format` validation,
  - accelerator conflict checks,
  - plural-rule linting,
  - desktop keyword list syntax,
  - diffing active vs obsolete strings to detect outdated terminology reuse.
