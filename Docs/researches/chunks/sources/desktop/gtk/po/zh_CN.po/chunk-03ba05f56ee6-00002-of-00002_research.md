## `sources/desktop/gtk/po/zh_CN.po` (chunk `262144-270596`)

### Purpose
This chunk is a **Simplified Chinese gettext PO segment** for GTK desktop UI text, mostly covering printing, file chooser, workspace/window actions, and app-launch dialogs.

### Important Symbols / Configuration
- `#~` prefix: marks **obsolete/deprecated translation entries** (kept for history, normally ignored at build/runtime by `msgfmt`).
- `msgid` / `msgstr`: source string to translated string mapping.
- `msgctxt`: context disambiguation (e.g., `"paper size"`, `"volume percentage"`, `"progress bar label"`).
- Format placeholders and escapes:
- `%s`, `%d`, `%%` must stay structurally consistent between `msgid`/`msgstr`.
- Multiline strings (`"\n"`), quoted punctuation, and locale-specific typography are present.
- Mnemonic markers like `(_L)`, `(_C)`, etc. indicate keyboard accelerators and must remain unique per UI scope.

### Dependencies
- GNU gettext toolchain (`msgfmt`, `xgettext`, PO/POT workflow).
- GTK/GNOME i18n loading (locale resolution to `zh_CN` catalog).
- Runtime modules inferred from strings: print backend/status, file chooser/bookmarks/places, workspace/window manager actions, app association chooser.

### Integration Role
- Acts as locale data consumed by GTK-based components.
- Because entries here are obsolete (`#~`), this chunk is mainly **translation memory/reference**, not active UI text unless reintroduced upstream.

### Risks
- Placeholder drift risk if obsolete entries are copied back without format validation.
- Terminology inconsistency across old/new strings (e.g., “位置/地点/文件夹” style choices).
- Accelerator conflicts (`(_X)`) if old translations are restored without checking sibling labels.
- Potential punctuation/spacing inconsistencies in mixed Chinese-English technical strings.

### Study Notes
- Verify active translations elsewhere in the same file (non-`#~` entries) before drawing product-language conclusions.
- Run format validation on active catalog: `msgfmt --check-format --check-header`.
- If reusing old strings, compare against current POT to avoid reviving removed UX wording.
