# Research: sources/desktop/gnome-shell/po/oc.po

Source group: `group-010283-c91a036f0704`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gnome-shell/po/oc.po`

**Purpose**
- Occitan (`oc`) gettext catalog for GNOME Shell and related subprojects (core shell JS/C, schemas, extensions app/tool, gvc).
- Provides localized UI strings, notifications, dialog text, keybinding labels, CLI/help output, and metadata text.

**Important symbols/configuration**
- Header metadata shows active maintenance and recent sync:
  - `POT-Creation-Date: 2026-01-20`
  - `PO-Revision-Date: 2026-01-25`
  - `Plural-Forms: nplurals=2; plural=(n > 1);`
- Uses gettext features heavily:
  - `msgctxt` for disambiguation (e.g., search-result/button/title contexts).
  - `msgid_plural`/`msgstr[0|1]` for plural handling.
  - Format flags like `javascript-format`, `c-format`, `no-c-format`.

**Dependencies**
- Built and validated through GNU gettext tooling (`msgfmt`-style checks implied).
- Coupled to source keys from GNOME Shell XML schemas, JS modules, C sources, and subprojects (`extensions-app`, `extensions-tool`, `gvc`).

**Integration role**
- Runtime localization layer for most user-visible Shell flows: login/session, notifications, screenshot/recording UI, network/auth dialogs, power/session actions, accessibility, extension management.

**Risks**
- Very large catalog with mixed active and obsolete (`#~`) entries increases maintenance/merge risk.
- Placeholder/format safety is critical (`%s`, `%d`, `%H:%M`, etc.); any mismatch can break runtime formatting.
- A few strings look potentially semantically off and worth QA review (example patterns: command names translated as different actions, typo-like tokens in translated technical names).

**Study notes**
- Treat this as a high-coverage, current locale file.
- Focus review on:
  - format-placeholder parity,
  - terminology consistency for system actions,
  - strings tied to security/auth/power workflows where mistranslation impact is high.

---

## `sources/desktop/gnome-shell/po/or.po`

**Purpose**
- Oriya/Odia (`or`) gettext catalog for GNOME Shell, but from an older snapshot of the project.

**Important symbols/configuration**
- Header indicates old baseline:
  - `POT-Creation-Date: 2014-09-18`
  - `PO-Revision-Date: 2014-09-18`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
- Uses older source reference style (`.in.h`) and legacy modules/strings (e.g., message tray/telepathy-era content).

**Dependencies**
- Same gettext toolchain model, but tied to historical GNOME Shell source structure and message IDs from that period.

**Integration role**
- Historical localization coverage for an older GNOME Shell UI surface (system menu, network/auth, calendar, telepathy chat/call notifications, session dialogs).

**Risks**
- High drift risk versus modern GNOME Shell (many new strings/features likely missing; some old flows no longer exist).
- Legacy/obsolete block is extensive, increasing noise and translator burden.
- Potential translation quality issues are visible in places (for example, contradictory connected/disconnected wording), so semantic QA is needed before reuse.

**Study notes**
- Treat as legacy reference, not current production-quality locale state.
- If modernizing, prioritize:
  - rebasing against current POT,
  - removing/archiving obsolete entries,
  - systematic placeholder and terminology validation.

