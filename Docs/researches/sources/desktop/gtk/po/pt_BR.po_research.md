# Research: sources/desktop/gtk/po/pt_BR.po

Source group: `group-010693-a78d690eec9d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gtk/po/pt_BR.po`

**Purpose**
- Brazilian Portuguese (`pt_BR`) gettext catalog for GTK, translating runtime/user-facing strings from GDK/GTK/GSK/tools into Portuguese.
- Covers broad surface area: clipboard/DnD, rendering backends (EGL/GL/Vulkan), file chooser, printing stack, accessibility, inspector, typography/OpenType, and CLI tool messages.

**Important symbols/configuration**
- PO header metadata is well-defined: `Project-Id-Version: GTK`, `Language: pt_BR`, `POT-Creation-Date: 2026-01-21`, `PO-Revision-Date: 2026-01-22`.
- Plural logic: `Plural-Forms: nplurals=2; plural=(n > 1);` (critical for `msgid_plural` entries).
- Rich context usage with `msgctxt` (e.g., `keyboard label`, `accessibility`, `print option`, `OpenType layout`) to disambiguate same English token in different UI roles.
- Contains active translations plus obsolete history entries (`#~ ...`) retained for translator tracking.

**Dependencies**
- Runtime depends on gettext/libintl loading this catalog by domain/locale.
- Bound to GTK source message IDs and format strings (`%s`, `%d`, `%u`, `%p`, `%lx`, etc.); correctness depends on preserving placeholders/order.
- Integrates with many backend-specific components (X11/Wayland/Win32/macOS/Android/CUPS/portal paths), visible via source references.

**Integration role**
- This file is the pt_BR localization layer consumed when GTK apps run under Brazilian Portuguese locale.
- It standardizes UX terminology across GTK core widgets, dialogs, printing UI, accessibility labels, and dev tools, directly affecting all downstream GTK applications.

**Risks / quality concerns**
- A few entries appear untranslated (`msgstr ""`) in active section (e.g., `Paintable Size`, `Paintable Aspect Ratio`, `Paintable Flags`), causing fallback to English.
- Potential terminology inconsistencies across large catalog (e.g., technical choices like “transmutar”, “alternador”, mixed capitalization) may reduce UX consistency.
- High placeholder sensitivity: any mismatch in `%` specifiers or plural indexing (`%1$s`, `%2$d`) can break runtime formatting.
- Accelerator collisions are possible in dense UI (`_` mnemonics) and require locale-specific validation.
- Some translations of semantics may be questionable in context (e.g., “Reason not specified” translated as “Monitor não especificado”), suggesting potential meaning drift.

**Study notes**
- Prioritize QA on: untranslated entries, placeholder parity, plural forms, and mnemonic conflicts.
- Because this catalog spans many subsystems, regression checks should include representative GTK dialogs (file chooser, print, inspector, accessibility announcements).
- Treat `msgctxt` as mandatory semantic guardrail when reviewing/editing; same `msgid` can require different Portuguese terms by context.


