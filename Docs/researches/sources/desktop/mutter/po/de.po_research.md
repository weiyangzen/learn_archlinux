# Research: sources/desktop/mutter/po/de.po

Source group: `group-011586-deb5d193bea9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: [sources/desktop/mutter/po/de.po](/home/sansha/Github/learn_archlinux/sources/desktop/mutter/po/de.po)

- **Purpose**
  - German gettext catalog for Mutter and Mutter Development Kit (MDK) UI/CLI text.
  - Translates user-facing strings from keybinding metadata, GSettings schema descriptions, runtime notifications, errors, and MDK dialogs/menus.

- **Important symbols/configuration**
  - PO header metadata defines catalog identity and behavior: `Project-Id-Version`, bug URL, revision dates, translator/team, charset, and `Plural-Forms: nplurals=2; plural=(n != 1);`.
  - Core translation units are `msgid` → `msgstr`; some include `msgctxt` (disambiguation) and `#, c-format` (runtime format placeholders like `%s`, `%d`).
  - Source references (`#: ...`) map each string to origin files (e.g., `data/*.xml`, `data/*.gschema.xml.in`, `src/*`, `mdk/*`).
  - Obsolete entries (`#~`) preserve retired strings for history/migration context.

- **Dependencies**
  - Gettext toolchain and runtime localization loading (`.po` compiled to `.mo`).
  - Mutter source/schema/keybinding definition files that provide canonical English `msgid`s.
  - Build/i18n extraction workflow (string updates driven by template/POT regeneration).

- **Integration role**
  - Provides German text shown in:
  - Workspace/window navigation and shortcuts.
  - Mutter settings descriptions (including Wayland/Xwayland security and experimental toggles).
  - Runtime messages (monitor naming, compositor/display errors, status notifications).
  - MDK UI labels/actions.

- **Risks**
  - `c-format` placeholder mismatches can cause runtime formatting issues.
  - Technical/security-sensitive settings text (Xwayland grabs, extensions, endianness) must stay semantically precise; mistranslation can mislead configuration decisions.
  - Terminology drift/inconsistency across “display/monitor/screen/workspace” can reduce UX clarity.
  - Stale obsolete (`#~`) entries can hide divergence if maintainers assume they are still active.

- **Study notes**
  - High-value review targets: all `c-format` entries, `msgctxt` entries, and long schema descriptions with nuanced behavior/restart requirements.
  - Treat strings mentioning feature keywords (e.g., experimental options) as contract text; preserve literals exactly.
  - When updating, compare against current POT to ensure removed vs active strings are correctly tracked and no legacy translation is accidentally revived.

