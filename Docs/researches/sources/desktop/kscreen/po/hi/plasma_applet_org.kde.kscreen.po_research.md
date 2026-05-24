# Research: sources/desktop/kscreen/po/hi/plasma_applet_org.kde.kscreen.po

Source group: `group-010843-d850ad9ce4b9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kscreen/po/hi/kcm_kscreen.po`

- **Purpose:** Hindi localization for the KScreen display configuration module (KCM), covering backend errors, per-output controls, and QML UI text for display setup.
- **Important symbols/configuration:**
  - Standard PO header fields: `Project-Id-Version`, `POT-Creation-Date`, `PO-Revision-Date`, `Language: hi`, `Plural-Forms: nplurals=2; plural=(n!=1);`.
  - Uses `#, kde-format` and `#, kde-kuit-format` markers (KDE formatting/KUIT rich text expectations).
  - Includes `msgctxt` for disambiguation (e.g., resolution format, tooltips, button intent).
  - Contains pluralized entries (`msgid_plural`) and many `%1/%2/...` placeholders.
  - Several entries are `#, fuzzy` or untranslated (`msgstr ""`), including newer UI labels/actions.
- **Dependencies:** GNU gettext PO workflow, KDE i18n extraction pipeline, and source strings from `kcm.cpp`, `output_model.cpp`, and multiple `ui/*.qml` files.
- **Integration role:** Supplies runtime Hindi strings for Plasma’s Display Settings UI; directly affects user-facing controls for scaling, HDR/EDR, color profiles, refresh rate, brightness, arrangement, and error prompts.
- **Risks:**
  - Empty translations will fall back to source language.
  - `fuzzy` entries may be semantically stale after source text changes.
  - Placeholder/typography-sensitive strings (`%1`, quotes, no-break spaces, `×`) can break clarity if translated inconsistently.
  - Technical terms (HDR/EDR/DDC/CI/ICC) need consistent glossary handling.
- **Study notes:**
  - Prioritize reviewing `fuzzy` + empty `msgstr` entries first.
  - Validate placeholder parity and punctuation for all `%`-formatted strings.
  - Check high-impact warning/tooltip strings for accuracy, since they guide hardware-affecting settings.

## `sources/desktop/kscreen/po/hi/kscreen_common.po`

- **Purpose:** Hindi localization for shared/common KScreen strings, mainly OSD actions for switching display modes.
- **Important symbols/configuration:**
  - Same gettext/KDE metadata structure as other files.
  - Key action strings from `osdaction.cpp` (`Only use external screen`, `Mirror screens`, extend left/right, etc.).
  - Some entries marked `fuzzy`; some untranslated (`msgstr ""`).
- **Dependencies:** gettext + KDE localization system; source references in `osdaction.cpp` and `utils.cpp`.
- **Integration role:** Provides localized labels for quick display-mode choices shown in OSD/workflow components reused across KScreen surfaces.
- **Risks:**
  - Ambiguous or stale fuzzy translations may invert user intent for display switching.
  - Inconsistent terminology between “built-in/laptop/internal” can confuse users during hotplug workflows.
- **Study notes:**
  - Harmonize phrasing with KCM and applet files (same concepts, same Hindi terms).
  - Confirm all OSD action labels are translated and distinct enough to avoid misselection.

## `sources/desktop/kscreen/po/hi/plasma_applet_org.kde.kscreen.po`

- **Purpose:** Hindi localization for the Plasma KScreen applet (panel widget), especially presentation mode and layout shortcuts.
- **Important symbols/configuration:**
  - Standard PO header + plural rules for Hindi.
  - Strings mapped to `main.qml`, `PresentationModeItem.qml`, `ScreenLayoutSelection.qml`.
  - Includes contextual pluralization for “%2 and %1 other application(s) are enforcing presentation mode.”
- **Dependencies:** gettext/KDE i18n and Plasma QML applet sources.
- **Integration role:** Controls applet text shown in the panel popup and notifications, including presentation-mode status/reasons and entry points to display settings.
- **Risks:**
  - Presentation-mode enforcement messages depend on correct placeholder ordering and plural handling.
  - If terminology differs from KCM/common files, users may perceive duplicate features as unrelated.
- **Study notes:**
  - Verify plural grammar/naturalness in Hindi for enforcement messages.
  - Keep “presentation mode” terminology consistent with power-management wording across Plasma modules.

