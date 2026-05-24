# Research: sources/desktop/kscreen/po/bs/kcm_kscreen.po

Source group: `group-010826-51fce87df2e7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kscreen/po/bs/kcm_kscreen.po`

- **Purpose**
  - Bosnian (`Language: bs`) gettext catalog for KScreen KCM UI text.
  - Provides localized strings for display configuration flows (outputs, scaling, HDR/EDR, brightness, orientation, priorities, error/revert dialogs).

- **Important symbols / configuration**
  - PO header metadata:
    - `POT-Creation-Date: 2026-05-08`
    - `PO-Revision-Date: 2015-01-23` (translation is much older than template)
    - `Plural-Forms: nplurals=3; ...` (Bosnian plural logic; required for correct plural rendering).
  - Standard gettext fields:
    - `msgid` source string, `msgstr` Bosnian translation.
    - `msgctxt` disambiguation for same English text in different UI contexts.
    - `#, fuzzy` marks uncertain/outdated translations.
    - `#~` marks obsolete/removed historical entries.
  - Source references (`kcm.cpp`, `output_model.cpp`, `ui/*.qml`) indicate where strings are consumed.

- **Dependencies**
  - KDE i18n/l10n stack (gettext PO parsing + KDE formatting markers like `kde-format`, `kde-kuit-format`).
  - Runtime display module code in C++/QML that looks up these keys.
  - Correct handling of placeholders (`%1`, `%2`, `%3:%4`) and plural forms by translation framework.

- **Integration role**
  - Acts as the Bosnian locale layer for the KScreen settings module.
  - Covers both core config logic messages (`Implementation error`, apply/revert failures) and advanced display feature UX (adaptive sync, RGB range, HDR calibration, ICC profiles, DDC/CI brightness control).
  - Obsolete strings show migration from older UI/wording to current QML-driven flows.

- **Risks**
  - Large number of empty `msgstr` entries means likely English fallback in Bosnian UI.
  - Multiple `fuzzy` entries may be semantically stale or incorrect for updated source text.
  - Very old `PO-Revision-Date` vs recent POT date suggests significant drift.
  - Placeholder-heavy strings (`%1`, plural entries) risk runtime formatting issues if mistranslated.
  - Technical labels/tooltips (HDR/EDR/ICC/color pipeline) are accuracy-sensitive; poor translation can mislead configuration decisions.

- **Study notes**
  - Prioritize auditing untranslated/fuzzy strings tied to safety/recovery flows (`Keep/Revert`, apply failures) and color/HDR settings.
  - Validate Bosnian plural entries for countdown/revert text (`%1 second(s)`).
  - Review obsolete (`#~`) history to understand terminology changes and avoid reusing deprecated phrasing.
  - Useful as a signal file for localization debt: modern feature surface exists, but Bosnian coverage appears incomplete.

