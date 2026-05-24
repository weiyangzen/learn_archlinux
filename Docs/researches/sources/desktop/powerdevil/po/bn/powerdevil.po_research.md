# Research: sources/desktop/powerdevil/po/bn/powerdevil.po

Source group: `group-013237-55a366034090`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/powerdevil/po/bn/powerdevil.po`

**Purpose**
- Bengali (`bn`) gettext catalog for KDE PowerDevil UI/notifications/shortcuts.
- Maps English source strings (`msgid`) to Bengali translations (`msgstr`) used at runtime in localized KDE sessions.

**Important symbols/configuration**
- Header metadata:
  - `POT-Creation-Date: 2026-04-28` (template is current-ish),
  - `PO-Revision-Date: 2010-06-01` (translation file itself is very old),
  - `Language: bn`,
  - `Plural-Forms: nplurals=2; plural=n != 1;`.
- Contextual keys via `msgctxt` are heavily used (e.g., shortcut menu labels, credits, button actions), which prevents ambiguous translations.
- Many entries are marked `#, fuzzy` or have empty `msgstr ""` (untranslated).
- Large `#~` obsolete block preserves removed/legacy strings from older PowerDevil eras (KDE4-era wording/config UI).

**Dependencies**
- GNU gettext PO tooling and KDE localization pipeline (`kde-format` markers).
- Upstream source string references point to PowerDevil C++ files (e.g., `powerdevilcore.cpp`, `powerdevilapp.cpp`, bundled action controllers), so message IDs must track source changes.
- Runtime integration depends on KDE i18n loading the compiled MO/catalog for locale `bn`.

**Integration role**
- User-facing power management UX layer: battery warnings, suspend/hibernate prompts, AC/battery state notifications, and global shortcut labels.
- Impacts clarity/safety of power-related actions for Bengali users, especially critical battery countdown actions.

**Risks**
- Staleness risk: 2010 translation revision vs 2026 template means likely incomplete and semantically outdated coverage.
- Safety/UX risk: untranslated/fuzzy strings in critical flows (shutdown/sleep/hibernate warnings) can degrade comprehension.
- Metadata quality issues suggest maintenance drift:
  - `Project-Id-Version: potwerdevil` (typo),
  - `Language-Team: American English` in a Bengali file.
- Obsolete `#~` volume increases maintenance noise and review burden.

**Study notes**
- Prioritize auditing active (non-`#~`) entries with `fuzzy`/empty `msgstr`, especially critical battery and shutdown actions.
- Validate plural rule choice for Bengali in current KDE/gettext guidance before mass updates.
- Separate maintenance cleanup (header fixes, obsolete pruning strategy) from translation correctness work to keep diffs reviewable.

