# Research: sources/desktop/gtk/po/bg.po

Source group: `group-010633-afdca1d3f90c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/desktop/gtk/po/bg.po](/home/sansha/Github/learn_archlinux/sources/desktop/gtk/po/bg.po)

**Purpose**  
Bulgarian gettext catalog for GTK/GDK/GSK/UI/tooling strings. It localizes runtime errors, dialog labels, accessibility roles/actions, printing UI, inspector UI, and CLI tool messages.

**Important symbols/configuration**  
- Standard PO header is present (`Project-Id-Version`, bug URL, `POT-Creation-Date`, `PO-Revision-Date`, translator/team metadata, UTF-8).  
- Plural logic is explicitly set: `Plural-Forms: nplurals=2; plural=(n != 1);` (critical for Bulgarian count handling).  
- Extensive use of `msgctxt` to disambiguate same English strings across domains (`keyboard label`, `accessibility`, `print option`, etc.).  
- Many `#, c-format` entries require exact placeholder preservation (`%s`, `%d`, `%u`, `%p`, `%lx`, positional `%1$s/%2$s`).  
- Pluralized entries use `msgid_plural` + `msgstr[0]/msgstr[1]`.  
- GTK mnemonic markers (`_`) and markup-bearing strings (`<a href=...>`) are translated in-place and must remain syntactically valid.

**Dependencies**  
- Gettext tooling and GTK i18n pipeline (`xgettext/msgfmt`-style workflow).  
- Directly tied to source references from `gdk/`, `gtk/`, `gsk/`, `tools/`, and `.ui` XML resources.  
- Runtime behavior depends on locale selection and compiled catalog loading.

**Integration role**  
- Acts as the Bulgarian language layer across nearly all user-facing GTK surfaces: file chooser, print dialogs, accessibility speech labels, graphics backend errors (GL/EGL/Vulkan), clipboard/DnD, inspector/devtools, and CLI utilities.  
- Central for UX consistency in Bulgarian across platforms (X11/Wayland/macOS/Win32).

**Risks**  
- Placeholder/format drift can cause runtime formatting failures or broken messages.  
- Mnemonic underscore collisions can hurt keyboard accessibility.  
- Markup/escaping mistakes can break rendering in label widgets.  
- Very broad scope means regressions here affect many subsystems at once.  
- Header dates suggest potential sync lag risk (`POT-Creation-Date` newer than `PO-Revision-Date`), so untranslated/new strings may exist outside this excerpt.

**Study notes**  
- Validate with `msgfmt --check --check-format` and plural checks.  
- Spot-audit high-risk entries: positional formats, HTML-like markup, accelerator labels, and `msgctxt`-sensitive duplicates.  
- Prioritize consistency review for technical terms repeated across GDK/GTK/print/inspector domains.

