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
