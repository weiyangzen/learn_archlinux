# Research: sources/desktop/kwin/po/pa/kwin.po

Source group: `group-011105-33122763d16e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/po/pa/kwin.po`

**Purpose**
- Punjabi (`pa`) localization catalog for KWin UI and runtime messages.
- Maps source strings (`msgid`) from C++/QML/UI/KConfig files to Punjabi `msgstr` values.
- Includes both user-facing UI labels and operational/error text (Wayland, input, screencast, window rules, dialogs).

**Important symbols/configuration**
- PO header metadata:
  - `Project-Id-Version: kwin`
  - `POT-Creation-Date: 2026-05-22`
  - `PO-Revision-Date: 2024-01-03`
  - `Language: pa`
  - `Plural-Forms: nplurals=2; plural=n != 1;`
- Core PO constructs used heavily:
  - `msgctxt` for disambiguation (mouse button labels, action contexts, placeholders).
  - `#, fuzzy` markers indicating tentative/needs-review translations.
  - `#~` obsolete entries retained for history.
- Placeholder/format-sensitive strings present:
  - `%1` substitutions, KUIT/HTML-like markup, and technical tokens (e.g., `V120`, `Qt::Key`, `Xkb`).

**Dependencies**
- GNU gettext PO toolchain and KDE localization flow (KI18n/Lokalize-style workflow).
- Extracted from many KWin modules referenced in comments (`#: file:line`), including:
  - Wayland/X11 backends, debug console, helpers, effects/plugins, window actions, rules KCFG, output management, workspace.
- Runtime dependency is KWin loading locale catalogs for `pa`.

**Integration role**
- Provides localized text across:
  - Core WM actions (move/resize/fullscreen/tiling/screen-desktop switching).
  - Diagnostics and error reporting (ICC profiles, PipeWire/screencast, output config errors).
  - Effect/plugin configuration UIs (overview, blur, glide, translucency, mouse tools, etc.).
- Acts as a cross-cutting UX layer: one catalog spans classic desktop actions, modern Wayland features, and admin/debug surfaces.

**Risks**
- High untranslated volume (`msgstr ""`) in newer strings suggests incomplete localization coverage.
- `PO-Revision-Date` lags behind POT date, increasing drift risk for newly added features.
- Fuzzy entries may be semantically stale after upstream wording/context changes.
- Format integrity risk: placeholders/markup must remain exact; any break can cause malformed UI or runtime formatting issues.
- Terminology consistency risk across old/new domains (X11 vs Wayland, “Night Color” vs “Night Light”, quick tile vs custom quick tile).

**Study notes**
- Prioritize review of recently added/changed domains visible in this snapshot: EIS remote-control prompts, output management validation errors, overview/grid/tiles editor, screencast/pipewire failures, tablet tooling.
- Validate technical strings with strict context sensitivity (`msgctxt`) before mass translation edits.
- Check pluralized entries and Punjabi grammar against `Plural-Forms`.
- Obsolete (`#~`) section is useful for migration/history but should not be mistaken for active strings.

