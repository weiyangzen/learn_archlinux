# Research: sources/desktop/mutter/po/be.po

Source group: `group-011581-5f46ac346d26`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/desktop/mutter/po/az.po](/home/sansha/Github/learn_archlinux/sources/desktop/mutter/po/az.po)
**Purpose**
- Azerbaijani gettext catalog for legacy **Metacity** UI/CLI/error strings (window manager predecessor context, not modern Mutter terminology).

**Important symbols/configuration**
- Header shows very old metadata: `Project-Id-Version: metacity.HEAD.az`, `POT-Creation-Date: 2005-09-19`, `PO-Revision-Date: 2004-08-17`.
- `Plural-Forms: nplurals=2; plural=(n != 1);`.
- Contains many entries sourced from legacy modules like `theme-parser.c`, `prefs.c`, `session.c`, `screen.c`, `menu.c`, plus old `metacity.schemas`.
- Several entries are marked `#, fuzzy` or have empty `msgstr` values.

**Dependencies**
- Standard GNU gettext flow (`msgid`/`msgstr`, source references).
- Coupled to old Metacity source strings and old GConf-schema-facing text.

**Integration role**
- Localizes runtime diagnostics, keybinding labels, menu items, theme parsing errors, and schema descriptions.
- Also acts as a reverse index of major legacy subsystems (themes, sessions, X11 display/screen, keybindings, prefs).

**Risks**
- Strong staleness risk: translation revision predates POT date, with many likely out-of-sync strings.
- `fuzzy`/empty translations can degrade UX (fallback English or wrong phrasing).
- Inconsistent quality in some translated diagnostics suggests potential ambiguity for users and triage.

**Study notes**
- Good artifact for understanding historical Metacity feature surface (GConf-era keybindings/themes/session behavior).
- Useful comparison baseline versus modern Mutter catalogs to track architecture and terminology evolution.

## [sources/desktop/mutter/po/be.po](/home/sansha/Github/learn_archlinux/sources/desktop/mutter/po/be.po)
**Purpose**
- Belarusian gettext catalog for modern **Mutter** (GNOME compositor/window manager), including core runtime strings, schemas, keybindings, Wayland/Xwayland, and MDK UI text.

**Important symbols/configuration**
- Recent metadata: `POT-Creation-Date: 2025-06-20`, `PO-Revision-Date: 2025-06-22`, GNOME GitLab bug URL.
- `Plural-Forms: nplurals=3; ...` (Belarusian plural logic).
- Broad domain coverage from:
  - `data/50-mutter-*.xml` (shortcut/action names),
  - `data/org.gnome.mutter*.gschema.xml.in` (settings/help text),
  - `mdk/*.ui` and `mdk/*.c` (Mutter Development Kit),
  - `src/core`, `src/backends`, `src/wayland`, `src/x11`.
- Includes `msgctxt` entries and preserved placeholders/tokens (e.g., `%s`, `%d`, `@XWAYLAND_GRAB_DEFAULT_ACCESS_RULES@`).
- Contains `#~` obsolete strings for removed session-manager options.

**Dependencies**
- gettext toolchain plus GLib/GSettings schema string extraction, XML keybinding metadata extraction, UI extraction from GTK UI files, and C source extraction.
- Tight dependency on placeholder correctness and source-string churn in GNOME/Mutter.

**Integration role**
- Provides end-user localization for keyboard navigation, window operations, compositor options, security-sensitive Xwayland behavior, monitor/display labeling, and command-line options.
- Functions as localization layer across both X11 and Wayland code paths.

**Risks**
- Long schema help texts are high-maintenance and prone to drift as feature flags/options evolve.
- Placeholder/token integrity is critical; mistakes would break runtime formatting or docs clarity.
- Mixed active and obsolete entries can confuse maintenance if not regularly pruned/validated.

**Study notes**
- Strong “capabilities map” for current Mutter: dynamic workspaces, experimental features, Xwayland grab policy, VRR, monitor luminance settings, and input-capture controls.
- More representative of current architecture than older Metacity-era catalogs.

