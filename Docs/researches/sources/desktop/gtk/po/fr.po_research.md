# Research: sources/desktop/gtk/po/fr.po

Source group: `group-010653-4b495253c64a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gtk/po/fr.po`

**Purpose**
- French gettext catalog for GTK, covering UI strings, runtime errors, accessibility labels, printing dialogs, inspector tools, and CLI utility messages.
- Provides locale-specific UX text for many subsystems (`gdk`, `gsk`, `gtk`, `tools/*`) without changing source logic.

**Important symbols / configuration**
- PO header metadata is critical:
  - `Project-Id-Version: gtk master`
  - `POT-Creation-Date: 2026-03-09`
  - `PO-Revision-Date: 2026-03-11`
  - `Language: fr`
  - `Plural-Forms: nplurals=2; plural=(n > 1);`
- Core gettext constructs used heavily:
  - `msgid` / `msgstr`
  - `msgctxt` (disambiguation, e.g. keyboard/accessibility/printing contexts)
  - `msgid_plural` + `msgstr[0|1]`
  - `#, c-format` (format-string safety constraints)
  - `#~` obsolete translations retained for history.

**Dependencies**
- Depends on gettext/libintl workflow (`xgettext`/`msgfmt`-style catalogs).
- Depends on source string stability in GTK C/UI files; references (`#:`) tie entries back to code locations.
- Runtime integration depends on locale loading via GTK/GLib i18n mechanisms.

**Integration role**
- Acts as the French localization layer for both end-user widgets/dialogs and developer-facing tooling output.
- Centralizes translation across multiple backends/platform paths (X11/Wayland/Win32/macOS/Android), ensuring consistent French terminology for shared concepts (clipboard, OpenGL/Vulkan, file chooser, print stack, inspector).

**Risks**
- Format placeholders must stay exact (`%s`, `%d`, `%u`, `%p`, positional `%2$d`): mismatch can cause runtime format errors.
- Accelerator markers (`_`, mnemonics) can conflict or become ambiguous in French UI if duplicated.
- Context-sensitive terms may drift semantically if `msgctxt` is ignored during updates.
- Some visible quality/typo risks in current strings (e.g., spelling/wording inconsistencies) can reduce UX quality even if technically valid.
- Large catalog breadth increases regression risk during upstream string churn (new/changed/removed `msgid`s).

**Study notes**
- Prioritize review of `c-format` and plural entries first (highest break risk).
- Validate with gettext lint/compile checks and mnemonic collision checks.
- Track obsolete (`#~`) entries during syncs to keep maintenance noise low.
- For terminology consistency, audit repeated domains: printing, accessibility roles, GPU/backend errors, and file chooser actions.

