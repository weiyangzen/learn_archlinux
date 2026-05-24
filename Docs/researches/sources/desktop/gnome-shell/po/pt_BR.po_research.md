# Research: sources/desktop/gnome-shell/po/pt_BR.po

Source group: `group-010287-23602ff7d975`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gnome-shell/po/pt_BR.po`

- **Purpose**
  - Brazilian Portuguese gettext catalog for GNOME Shell (`pt_BR`), covering core shell UI, GDM/login flow, quick settings, screenshots/screencasts, accessibility, networking, power/session dialogs, plus subprojects (`extensions-app`, `extensions-tool`, `gvc`).

- **Important symbols/configuration**
  - PO header metadata: `Project-Id-Version`, `POT-Creation-Date`, `PO-Revision-Date`, `Language: pt_BR`, `Plural-Forms: nplurals=2; plural=(n > 1);`.
  - Uses `msgctxt` for disambiguation (e.g., `search-result`, `window-menu`, `title`, `button`).
  - Uses plural entries (`msgid_plural` + `msgstr[0/1]`), format strings (`%s`, `%d`, `%H:%M`, `%OB`), and markup-bearing strings (`<i>`, `<a href=...>`).
  - Contains active entries plus many obsolete `#~` historical translations.

- **Dependencies**
  - GNU gettext toolchain and GNOME i18n loading.
  - Tight coupling to source references in `js/*`, `src/*`, `data/*.xml`, `*.gschema.xml.in`, and subprojects under `subprojects/extensions-*` and `subprojects/gvc`.
  - Depends on translator comments for context-sensitive terms (e.g., screenshot folder names, calendar/date format hints).

- **Integration role**
  - Runtime localization for GNOME Shell components and extension tooling in `pt_BR`.
  - Also localizes keyword-based search actions (semicolon-separated synonym lists), so translation affects discoverability of shell actions.

- **Risks**
  - Placeholder/format mismatch risk (`%s`, `%d`, date tokens) could cause runtime formatting issues.
  - Accelerator and markup integrity risk (`_Label`, `<i>`, links) if altered incorrectly.
  - Search keyword strings are behavior-relevant; poor synonym choices reduce command/action search quality.
  - Large catalog spanning multiple modules increases regression surface during POT sync.

- **Study notes**
  - Treat as a high-churn file: verify with `msgfmt --check` and placeholder/markup checks after rebases.
  - Prioritize review of security/session/power/authentication strings and extension-management flows, since they are high-impact UX paths.
  - Obsolete `#~` block is historical context only; active behavior is from non-obsolete entries.

---

## FILE: `sources/desktop/gnome-shell/po/ro.po`

- **Purpose**
  - Romanian gettext catalog for GNOME Shell (`ro`) with broad coverage of shell UI, login/auth, networking, accessibility, screenshots, date/time, power/session dialogs, plus extensions app/tool and gvc strings.

- **Important symbols/configuration**
  - Header includes `Language: ro`, `PO-Revision-Date: 2026-05-21`, and Romanian plural rule (`nplurals=3` with `msgstr[0..2]`).
  - Heavy use of `msgctxt`, plural entries, and formatted tokens (`%s`, `%d`, `%H:%M`, `%OB`, `%l:%M %p`).
  - Includes search keyword lists and UI strings with markup.

- **Dependencies**
  - GNU gettext parser/validator and GNOME localization runtime.
  - Mapped directly to GNOME Shell JS/C/data files and extension subprojects via `#:` references.
  - Relies on locale-aware date/time formatting semantics from GLib/strftime-compatible tokens.

- **Integration role**
  - Primary Romanian localization pack for shell and extension workflows.
  - Influences not only visible text but also search matching and confirmation/error messaging behavior.

- **Risks**
  - **Header anomaly:** `Plural-Forms` appears duplicated/malformed (extra continuation line `20)) ? 1: 2);`), which can trigger tooling warnings or ambiguous parsing.
  - Placeholder/order mismatch risk in formatted strings and plurals.
  - Search keyword translation quality directly affects command search recall.
  - Terminology consistency risk across very large cross-module catalog (system UI + tooling).

- **Study notes**
  - First validate catalog health (`msgfmt --check`) to confirm header/plural parsing.
  - Review pluralized high-frequency notifications (`breakManager`, `timeLimitsManager`, `endSessionDialog`) for grammatical correctness.
  - Track consistency between shell UI and extensions subproject terminology to avoid mixed vocabulary.

