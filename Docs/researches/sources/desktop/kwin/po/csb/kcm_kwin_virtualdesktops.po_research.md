# Research: sources/desktop/kwin/po/csb/kcm_kwin_virtualdesktops.po

Source group: `group-010976-9742c019f3c9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/kwin/po/csb/kcm_kwin_virtualdesktops.po`
- **Purpose:** Kashubian (`csb`) localization catalog for the KWin Virtual Desktops settings module (`kcm_kwin_virtualdesktops`), covering labels/messages from `desktopsmodel.cpp` and `ui/main.qml`.
- **Important symbols/config:**
  - Standard PO header with `Plural-Forms: nplurals=3` (critical for Kashubian plural handling).
  - Many entries are `msgstr ""` (untranslated), and at least one is marked `#, fuzzy`.
  - Contains context-rich keys (`msgctxt` like `@action:button`, `@info:tooltip`) that distinguish same English text used in different UI contexts.
  - Uses `%1` placeholders and plural entries (`msgid_plural`) that must stay structurally aligned.
- **Dependencies:**
  - GNU gettext PO tooling and KDE i18n pipeline (`kde-format` markers).
  - Upstream source strings from C++/QML files referenced via `#:` comments.
- **Integration role:**
  - Loaded when locale is `csb` to localize the virtual desktop KCM UI and related compositor error messages.
  - Affects user-facing configuration text for desktop layout, navigation behavior, switching effects, and warnings about external changes.
- **Risks:**
  - Header is very old (`PO-Revision-Date: 2009`) while template creation is recent (`2026-04-14`), indicating likely drift.
  - Untranslated strings create mixed-language UI.
  - `fuzzy` translations may be semantically stale after source-string changes.
  - Placeholder or plural-form mistakes can break runtime formatting quality.
- **Study notes:**
  - Prioritize filling empty `msgstr` entries and resolving `fuzzy` flags.
  - Validate `%1` usage and plural indexes `[0..2]`.
  - Check consistency of action wording (“Add Desktop”, “Rename”, tooltips) across related KWin catalogs.

### `sources/desktop/kwin/po/csb/kwin.po`
- **Purpose:** Main Kashubian localization catalog for KWin core, helpers, debug console, Wayland/X11 backend messages, plugins/effects, window actions, rules UI, and shortcut/action labels.
- **Important symbols/config:**
  - Header indicates current template extraction (`POT-Creation-Date: 2026-05-22`) but old translation revision (`2009-12-15`).
  - Heavy use of `msgctxt` for disambiguation (mouse buttons, actions, KRunner keywords, UI roles, KConfig labels).
  - Includes `kde-kuit-format` rich-text strings (`<para>`, `<application>`, emphasis tags) and many `%1/%2/%3` placeholders.
  - Contains active entries, fuzzy entries, and obsolete historical strings (`#~`) showing long-term evolution.
- **Dependencies:**
  - KDE translation system + gettext.
  - String sources span many KWin components (`main_wayland.cpp`, `useractions.cpp`, plugins, QML, `.ui`, `.kcfg` schemas).
  - Runtime integration with KWin, KCM UIs, and helper utilities.
- **Integration role:**
  - Central localization layer for KWin’s operational UX: window menu actions, error dialogs, backend warnings, effect/plugin configuration pages, and diagnostics.
  - Also localizes rule-setting metadata, which impacts policy/rule editors.
- **Risks:**
  - Large untranslated surface leads to mixed English/Kashubian UX.
  - Fuzzy/legacy carryover can mislabel critical controls (window management, termination prompts, security prompts for remote input control).
  - Markup/placeholder corruption risk is high due to many formatted strings.
  - Keyword/action translation choices may impact discoverability (e.g., KRunner command terms, shortcut labels).
- **Study notes:**
  - Audit in passes: core safety dialogs (`killer`, fullscreen/border warnings), window action verbs, then plugin/config pages.
  - Preserve markup and placeholders exactly; verify accelerator markers (`&`) and ellipsis style.
  - Use obsolete `#~` messages only as translation memory, not as authoritative current text.

