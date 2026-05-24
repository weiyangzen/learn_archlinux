# Research: sources/desktop/kwin/po/hne/kwin.po

Source group: `group-011029-743caff4e58d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/po/hne/kwin.po`

### Purpose
KWin localization catalog for language code `hne` (Chhattisgarhi), containing UI strings, error messages, action labels, and config text used across KWin core, Wayland/X11 backends, plugins, and helper tools.

### Important symbols / configuration
- PO header metadata:
  - `Project-Id-Version: kwin`
  - `Language: hne`
  - `POT-Creation-Date: 2026-05-22`
  - Very old `PO-Revision-Date: 2009-01-28` indicates stale translation maintenance.
  - `Plural-Forms: nplurals=2; plural=(n!=1);`
- Standard gettext/KDE fields:
  - `msgid` (source string), `msgstr` (translation), `msgctxt` (disambiguation context), source refs (`file:line`), `kde-format`.
- Contains many `fuzzy` flags and many empty `msgstr ""` entries (untranslated).
- Includes obsolete entries (`#~`), which are historical/removed source strings retained for translator context.

### Dependencies
- Consumed by KDE i18n/gettext pipeline (`ki18n`, Lokalize workflow implied by `X-Generator`).
- Tied to KWin source symbols from many modules (e.g., `debug_console.cpp`, `main_wayland.cpp`, plugins, `rulesettings.kcfg`), so source string churn directly impacts this file.
- Relies on runtime locale selection (`hne`) and compiled MO catalogs during packaging/build.

### Integration role
- User-facing text layer for:
  - Core compositor/window-manager actions.
  - Wayland/X11 startup and diagnostic messages.
  - Debug console input event labels.
  - Effect/plugin configuration UIs.
  - Safety/security prompts (terminate app, input capture, screenshot exclusions).
- Cross-cuts almost all KWin subsystems; translation quality here directly affects usability and admin/debug workflows.

### Risks
- Major freshness gap: source template is 2026, translation revision is 2009.
- High untranslated volume means likely fallback to English in many UI paths.
- `fuzzy` translations may be semantically wrong (some visible mismatches like directional words reused for unrelated terms).
- Locale identity inconsistency risk: comment says Hindi, but `Language` is `hne`; may confuse maintainers/tooling expectations.
- Critical prompts (terminate app, permissions, display config errors) untranslated can degrade incident handling for native users.

### Study notes
- Prioritize auditing by severity:
  1. Security/permission dialogs (`eis`, kill/terminate prompts).
  2. Error handling (`iccprofile`, output management, screencast failures).
  3. Window management actions and shortcuts.
- Use `msgctxt` heavily during review to avoid false-friend translations.
- Treat `#~` entries as migration history only; do not reintroduce without source validation.
- Compare with newer maintained locale catalogs to accelerate bulk refresh and terminology consistency.

