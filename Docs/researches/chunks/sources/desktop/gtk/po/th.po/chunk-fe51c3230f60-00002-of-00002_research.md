## CHUNK Notes: [sources/desktop/gtk/po/th.po](/home/sansha/Github/learn_archlinux/sources/desktop/gtk/po/th.po) (bytes `262144-329602`)

### Purpose
This chunk is the tail portion of the Thai GTK translation catalog (`.po`). It maps English UI/CLI strings (`msgid`) to Thai (`msgstr`), especially for icon-cache tooling and a large archive of older/retired GTK strings.

### Important symbols and configuration
- `#: tools/updateiconcache.c:<line>` links messages to source call sites; current live strings here are mostly `updateiconcache` CLI/status/errors.
- `#, c-format` marks format-string messages with placeholders like `%s`, `%d`; translation must preserve placeholder structure/order safety.
- `msgctxt` disambiguates identical English text by context (for example action names, stock labels, media/navigation labels).
- `#, fuzzy` flags uncertain translations needing reviewer confirmation.
- `#~` marks obsolete/removed entries retained for translation history; most of this chunk is obsolete backlog.
- Multi-line `msgid/msgstr` blocks include option/help text (for example `--ignore-theme-index`) and newline-sensitive output.

### Dependencies
- GNU gettext PO tooling and GTK i18n build pipeline consume this file.
- Runtime integration depends on message IDs in GTK/GDK/tools source matching catalog keys exactly.
- `updateiconcache` option/help strings tie to command-line parser definitions in GTK tools sources.

### Integration role
- Provides Thai localization for user-facing diagnostics/help in GTK desktop stack components.
- Serves as both active translation source and historical memory (obsolete entries) for future translation reuse.
- Helps keep CLI UX and GUI terminology consistent across GTK modules via shared translated phrases and contexts.

### Risks
- `c-format` mismatch risk: placeholder count/order/type errors can break output or crash in strict format checking.
- Stale `#~` mass can hide what is truly active, increasing maintenance and review noise.
- `fuzzy` entries may ship low-confidence wording if not resolved.
- Context collisions: same English token with different `msgctxt` can be mistranslated if translators ignore context.
- Typography/encoding edge cases (Thai spacing, punctuation, smart quotes, newline preservation) can alter CLI readability.

### Study notes
- For active-impact review, prioritize non-`#~` entries first, especially `updateiconcache` messages in this chunk.
- Audit all `c-format` entries with automated `msgfmt --check-format`.
- Track `fuzzy` and unresolved strings as explicit QA debt.
- If curating this file, consider periodic pruning or separation strategy for obsolete entries to improve signal-to-noise.
