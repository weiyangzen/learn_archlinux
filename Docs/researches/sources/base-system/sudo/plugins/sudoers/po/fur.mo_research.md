# Research: sources/base-system/sudo/plugins/sudoers/po/fur.mo

Source group: `group-008340-389d6a6132a3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/sudo/plugins/sudoers/po/fr.po`

- **Purpose**: French gettext catalog for `sudoers`/related sudo components (policy, logging, auth, iolog, logsrvd, visudo, sudoreplay, etc.). It maps English `msgid` strings to French `msgstr` for user-facing and diagnostic output.
- **Important symbols/configuration**:
  - PO header metadata: `Project-Id-Version: sudoers 1.9.18b1`, `PO-Revision-Date: 2025-10-08`, `Language: fr`.
  - `Plural-Forms: nplurals=2; plural=(n >= 2);`.
  - Extensive source references (`#:`) tie each string to C/Yacc/Lex source locations.
  - Contains active entries plus many obsolete `#~` historical strings.
- **Dependencies**:
  - GNU gettext toolchain (`xgettext/msgmerge/msgfmt`) for extraction/merge/compile.
  - Runtime locale loading via sudo/libintl message domain infrastructure.
  - Tight coupling to upstream source message keys and format placeholders.
- **Integration role**:
  - Source translation asset in the sudoers localization pipeline.
  - Used to produce `fr.mo` (not shown here) consumed at runtime when locale is French.
- **Risks**:
  - **Placeholder safety** (`%s`, `%d`, `%zu`, `%m`, `%p`) must stay structurally compatible with `msgid`; mismatch can break formatting or output.
  - High churn surface: many subsystems and errors mapped here, so upstream string changes can quickly create fuzzy/stale translations.
  - Obsolete entries can confuse review if not distinguished from active strings.
- **Study notes**:
  - Good file to understand sudoers feature surface area by error/help text taxonomy.
  - Source refs reveal which modules emit which classes of messages (auth, TLS/log server, parser, policy).

---

## FILE: `sources/base-system/sudo/plugins/sudoers/po/fur.mo`

- **Purpose**: Compiled Friulian gettext catalog (`.mo`) for sudoers runtime localization.
- **Important symbols/configuration**:
  - Binary MO structure (magic/header + string tables), not human-editable.
  - Embedded metadata indicates `Project-Id-Version: sudoers-1.9.16b1`, `Language: fur`, `PO-Revision-Date: 2024-10-03`, `Plural-Forms: nplurals=2; plural=(n != 1);`.
  - Contains paired English/Friulian message strings for runtime lookup.
- **Dependencies**:
  - Produced by `msgfmt` from a corresponding `fur.po`.
  - Loaded by gettext/libintl at runtime based on locale.
- **Integration role**:
  - Deployable translation artifact used directly by sudo/sudoers binaries.
  - Complements source `.po` files by providing fast runtime lookup.
- **Risks**:
  - Binary artifact is hard to review/diff; source-of-truth should remain `.po`.
  - Version skew risk vs newer source catalogs (metadata here references 1.9.16b1 while `fr.po` is 1.9.18b1).
  - If `.po` changes without recompiling `.mo`, shipped translations can be stale.
- **Study notes**:
  - For meaningful review, inspect/regenerate the corresponding `fur.po` and compare placeholder parity there.
  - Treat this file as build output in research workflows; focus semantic analysis on PO sources.

