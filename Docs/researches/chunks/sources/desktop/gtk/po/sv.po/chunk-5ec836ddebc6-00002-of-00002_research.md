## `sources/desktop/gtk/po/sv.po` (chunk `5ec836ddebc6-00002-of-00002`)

### Purpose
This chunk is part of GTK’s Swedish (`sv`) gettext catalog, mapping English UI/error strings (`msgid`) to Swedish translations (`msgstr`).

### Important symbols / configuration
- Gettext PO structure is visible: `msgid` + `msgstr`.
- Most entries in this chunk are marked `#~`, meaning **obsolete/deprecated translations** retained for history/merge context.
- Contains format-bearing strings with placeholders (e.g. `%s`, `%d`) that must stay structurally identical in translation.
- Contains mnemonic/accelerator notation (`_Customize` -> translated with `_` marker in Swedish).
- Includes typographic conventions used in locale text (Swedish wording, Unicode quotes, ellipsis).

### Dependencies
- GNU gettext toolchain (`msgfmt`, merge/update tooling) for validation and compilation.
- GTK i18n runtime loading locale catalogs at runtime.
- Upstream source strings from GTK components (inspector/debug UI, builder/parser diagnostics, file/font chooser text).

### Integration role
- Provides localized text surfaced in desktop UI and diagnostic messages.
- Even though these are mostly obsolete entries, they influence translator workflow and future fuzzy/merge matching when source strings reappear or evolve.

### Risks
- Placeholder drift risk (`%s`, `%d`) if translations are edited incorrectly.
- Mnemonic conflicts or broken accelerators due to underscore placement.
- Obsolete strings can hide stale terminology if reactivated without review.
- Chunk starts mid-line (`sgstr ...`), so this view alone cannot confirm local syntactic integrity around the boundary.

### Study notes
- This segment is dominated by legacy strings for GTK inspector/debug and parser error messaging.
- If auditing quality, prioritize:
  1. Placeholder parity checks.
  2. Mnemonic consistency.
  3. Whether obsolete entries should remain or be pruned in maintenance workflow.
