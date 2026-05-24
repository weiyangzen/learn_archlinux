# Research: sources/desktop/plasma-workspace/po/zh_TW/session-shortcuts-kded.po

Source group: `group-013104-cc60e6d19e11`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/desktop/plasma-workspace/po/zh_TW/plasmawindowed.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/zh_TW/plasmawindowed.po)

- **Purpose:** Traditional Chinese (`zh_TW`) localization catalog for the `plasmawindowed` component in `plasma-workspace` (windowed plasmoid launcher/runtime UI strings).
- **Important symbols/configuration:**  
  - PO header metadata: `Project-Id-Version`, `POT-Creation-Date`, `PO-Revision-Date`, `Language`, `Plural-Forms: nplurals=1; plural=0;`.  
  - Source references show where strings are used: `main.cpp`, `plasmawindowedcorona.cpp`, `plasmawindowedview.cpp`.  
  - Key UI/CLI strings include app name, debugger option, keep-alive-in-tray behavior, shell plugin forcing, applet/argument descriptions, and close action (`"Close %1"` placeholder usage).
- **Dependencies:** GNU gettext PO pipeline + KDE i18n tooling (`kde-format`, Lokalize workflow), and upstream C++ source string IDs must remain stable.
- **Integration role:** Loaded at runtime/build-time localization stage to render translated labels/help text for windowed Plasma applet execution and related options.
- **Risks:**  
  - `PO-Revision-Date` (2023) lags `POT-Creation-Date` (2026), suggesting possible untranslated/new/fuzzy strings outside this excerpt.  
  - Placeholder-sensitive strings (`%1`) can break UX if formatting mismatches upstream expectations.
- **Study notes:** Compare against current POT for drift; verify whether recent CLI/options in `main.cpp` gained new strings not yet reflected in this locale.

### [sources/desktop/plasma-workspace/po/zh_TW/session-shortcuts-kded.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/zh_TW/session-shortcuts-kded.po)

- **Purpose:** `zh_TW` translations for session-management shortcut actions exposed by a KDED-related module (`session-shortcuts-kded`).
- **Important symbols/configuration:**  
  - Action-oriented entries (`msgctxt "@action"` present for at least one item) for logout screen, logout/shutdown/reboot, and no-confirmation variants.  
  - Header includes `POT-Creation-Date: 2025-11-17` and `PO-Revision-Date: 2024-07-23`.
- **Dependencies:** KDE action/shortcut infrastructure, gettext PO catalogs, and source definitions in `main.cpp` where action text is registered.
- **Integration role:** Provides localized command/action names likely surfaced in shortcut settings, session dialogs, or action dispatch UI.
- **Risks:**  
  - Potential catalog staleness if new actions were added after 2024 revision.  
  - Confirmation-bypass actions are high-impact; mistranslation could cause user misunderstanding of destructive session operations.
- **Study notes:** Check contextual consistency between normal and “Without Confirmation” variants to ensure explicit risk communication in UI.

### [sources/desktop/plasma-workspace/po/zh_TW/soliduiserver.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/zh_TW/soliduiserver.po)

- **Purpose:** Traditional Chinese translation for `soliduiserver` prompt text, specifically password-required device/resource access messaging.
- **Important symbols/configuration:**  
  - Single visible runtime string from `soliduiserver.cpp:63`: `'%1' needs a password...` with `%1` substitution token.  
  - Very old translation metadata (`PO-Revision-Date: 2008`) versus newer template date (`POT-Creation-Date: 2025-11-17`).
- **Dependencies:** Solid UI server component, KDE i18n/gettext loading, and runtime placeholder interpolation.
- **Integration role:** User-facing authentication prompt localization when accessing protected devices/resources via Solid stack.
- **Risks:**  
  - Significant maintenance lag strongly indicates outdated terminology/style and possible missing newer messages.  
  - Placeholder handling must remain correct; any mismatch degrades prompt clarity at a security-sensitive interaction point.
- **Study notes:** Prioritize refresh review of this locale file due to age gap; validate tone and terminology against current Plasma zh_TW conventions.

