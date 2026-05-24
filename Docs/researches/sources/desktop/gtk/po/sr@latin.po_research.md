# Research: sources/desktop/gtk/po/sr@latin.po

Source group: `group-010701-af2469271931`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gtk/po/sr@latin.po`

**Purpose**
- Serbian (Latin-script) gettext catalog for GTK/GDK/GSK and related tools; maps English `msgid` strings to localized `msgstr` output.
- Covers runtime UI text, error messages, accessibility labels, print dialogs, file chooser text, inspector UI, and command-line tool messages.

**Important symbols/configuration**
- Standard PO header metadata is present (`Project-Id-Version`, `POT-Creation-Date`, `PO-Revision-Date`, translator/team fields, generator).
- `Plural-Forms` is explicitly defined with `nplurals=4`, critical for Serbian plural selection.
- Extensive `msgctxt` usage (`keyboard label`, `accessibility`, `paper size`, `print option`, etc.) disambiguates identical source strings.
- Many `#, c-format` entries require strict placeholder preservation (`%s`, `%d`, `%u`, `%p`, `%zu`, positional `%1$s/%2$s`).
- Obsolete history is retained via `#~` entries at the end (non-active translations kept for reference).

**Dependencies**
- Depends on gettext PO/MO tooling and GTK’s i18n loading path.
- Tied to source string keys from many modules (`gdk/*`, `gtk/*`, `gsk/*`, `modules/printbackends/*`, `tools/*`).
- Depends on locale selection behavior at runtime (matching Serbian/Latin locale variants).

**Integration role**
- This file is the Serbian-Latin localization layer for a large cross-module GTK surface.
- High impact on UX consistency: shortcuts/accelerators, accessibility role names, system dialogs, and diagnostics.
- Also localizes developer-facing GTK tools (builder/image/path/rendernode/updateiconcache CLIs), not just end-user app widgets.

**Risks**
- Placeholder mismatch risk in `c-format` strings can cause runtime formatting errors.
- Plural-form correctness is critical; wrong index mapping breaks grammar in many count-based messages.
- Terminology drift/typos are visible in some entries (technical names and transliterations), which can reduce clarity.
- Accelerator markers (`_`) and special control strings (calendar/unit directives) must remain semantically valid or behavior may degrade.
- Very broad file scope increases regression risk when bulk editing.

**Study notes**
- Prioritize QA on `c-format` + pluralized (`msgid_plural`) entries first.
- Review context-sensitive areas (`msgctxt`) where the same English word appears in different UI roles.
- Separate active entries from `#~` obsolete entries during analysis to avoid false positives.
- For consistency audits, sample key domains: OpenGL/Vulkan errors, file chooser flows, print backend options, and inspector terminology.

