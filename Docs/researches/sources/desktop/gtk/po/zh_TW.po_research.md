# Research: sources/desktop/gtk/po/zh_TW.po

Source group: `group-010713-311e729925f1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gtk/po/zh_TW.po`

- **Purpose**
  - Traditional Chinese (`zh_TW`) gettext catalog for GTK/GDK/GSK runtime, dialogs, accessibility text, inspector UI, print stack, and GTK developer tools.
  - Maps `msgid` source strings to localized `msgstr` output, including context-aware entries (`msgctxt`) and plural forms.

- **Important symbols/configuration**
  - Header metadata:
    - `Project-Id-Version: gtk+ 4.6`
    - `POT-Creation-Date: 2025-12-13`
    - `PO-Revision-Date: 2025-12-15`
    - `Language: zh_TW`, UTF-8
    - `Plural-Forms: nplurals=1; plural=0;`
    - `X-Project-Style: gnome`
  - Uses:
    - `msgctxt` heavily (e.g., `"keyboard label"`, `"accessibility"`, `"printer option"`), critical to avoid collisions.
    - `c-format` / reordered placeholders (e.g., `%2$d`, `%1$s`) that must preserve format safety.
    - Obsolete history entries (`#~`) retained for translator reference, not active runtime strings.

- **Dependencies**
  - GNU gettext toolchain (`msgfmt`, `msgmerge`, PO parsing rules).
  - GTK source extraction workflow (references to `gdk/*`, `gtk/*`, `tools/*`).
  - Runtime locale selection and message domain loading in GTK-enabled environments.

- **Integration role**
  - Feeds localized UI/errors for core GTK apps and GTK tools (file chooser, print dialogs, inspector, render/image/path CLI tools).
  - Acts as a cross-module localization layer for platform backends (X11/Wayland/Win32/macOS/Android) and printing backends (CUPS/CPDB/file).

- **Risks**
  - **Format-string correctness risk**: many `%` placeholders and positional parameters; any mismatch can crash or corrupt messages.
  - **Semantic drift risk**: very large catalog spans low-level errors + end-user UI; inconsistent tone/terminology likely.
  - **Known suspicious translation examples**:
    - `gtklockbutton.c` “Dialog is locked.” appears translated as “對話視窗已解除鎖定。” (looks contradictory).
    - Mixed terminology style for clipboard/drag-and-drop/GL terms could reduce UX consistency.
  - **Accelerator/key label risk**: underscore mnemonics and key names (`Ctrl`, `KP_*`, `_Open`) must remain usable and conflict-free.
  - **Typographic consistency risk**: mixed punctuation/width (`x` vs `×`, Chinese/ASCII colon/parentheses) across technical strings.

- **Study notes**
  - Catalog is broad enough to treat as multiple domains:
    - Runtime failures (GL/EGL/Vulkan/clipboard/image loader),
    - General widgets/dialogs,
    - Accessibility roles/actions,
    - GTK Inspector internals,
    - Printing and paper-size vocab,
    - CLI tool usage/help text.
  - For future audits, prioritize:
    1. `c-format` validation (`msgfmt --check-format`).
    2. Terminology consistency glossary (printing, accessibility, graphics).
    3. Mnemonic collision review in major dialogs.
    4. High-impact semantic QA on security/confirmation/error strings.

