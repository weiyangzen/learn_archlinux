# Research: sources/desktop/gtk/po/it.po

Source group: `group-010668-4cf26328dda2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gtk/po/it.po`

- **Purpose**: Italian gettext catalog for GTK stack UI/runtime strings (GDK, GSK, GTK widgets, dialogs, inspector, print backends, CLI tools). It localizes user-facing text and many diagnostics.
- **Important symbols/configuration**:  
  - Standard PO structure: `msgid`/`msgstr`, `msgctxt`, `msgid_plural`, translator comments, source refs (`#:`).  
  - Header config includes `Language: it`, `Plural-Forms: nplurals=2; plural=(n != 1);`, and recent sync metadata (`POT-Creation-Date: 2025-07-20`, `PO-Revision-Date: 2025-07-26`).  
  - Flags like `#, c-format` and `#, fuzzy` are critical; many strings carry format placeholders (`%s`, `%d`, `%u`, `%p`) and accelerator markers (`_`).
- **Dependencies**: GNU gettext toolchain and GTK build/runtime i18n loading. String keys are coupled to source locations across `gdk/*`, `gtk/*`, `gsk/*`, `tools/*`, and UI XML files.
- **Integration role**: Central locale asset consumed by GTK at runtime for Italian language output, including accessibility labels, file/print dialogs, keyboard labels, inspector/debug tooling, and backend/tool error messages.
- **Risks**:  
  - Multiple `fuzzy` entries and empty `msgstr` indicate incomplete or potentially stale translations.  
  - Format-string mismatch risk in `c-format` entries can cause runtime warnings/errors if placeholders diverge.  
  - Accelerator collisions (`_`) and context-sensitive terminology inconsistencies may degrade UX.  
  - High churn areas (new inspector/tooling, rendering/color-state strings) are likely drift points after upstream updates.
- **Study notes**:  
  - Prioritize audit of `fuzzy` + blank translations first, especially newly added technical strings (CICP/color state, GL/Vulkan/tooling).  
  - Validate plural/context behavior (`msgctxt`, `msgid_plural`) with UI tests, not only static checks.  
  - Run gettext validation (`msgfmt --check`) and accelerator review passes before release syncs.

