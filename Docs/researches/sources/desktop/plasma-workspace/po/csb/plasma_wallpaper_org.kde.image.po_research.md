# Research: sources/desktop/plasma-workspace/po/csb/plasma_wallpaper_org.kde.image.po

Source group: `group-012746-547e42f519dd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/po/csb/plasma_wallpaper_org.kde.image.po`

- **Purpose**
  - Kashubian (`csb`) localization catalog for Plasma wallpaper/image features (wallpaper picker, slideshow UI, wallpaper actions, CLI tool messages).

- **Important symbols/configuration**
  - PO metadata shows very old translator revision (`PO-Revision-Date: 2009-12-13`) vs newer template extraction (`POT-Creation-Date: 2026-02-06`), indicating likely drift.
  - `Plural-Forms: nplurals=3; ...` is defined and used by pluralized time strings (`%1 hour/minute/second`).
  - Extensive use of `msgctxt` (`@title:window`, `@action:button`, etc.) to disambiguate UI wording.
  - Many entries are marked `#, fuzzy` and many `msgstr` are empty, so translation completeness is low.
  - Contains obsolete entries prefixed with `#~` (historical strings no longer active).

- **Dependencies**
  - KDE/Qt i18n pipeline (`kde-format`, `kde-kuit-format`, gettext PO tooling).
  - Source references span QML and C++ in Plasma wallpaper components:
    - `imagepackage/.../*.qml`, `slideshowpackage/.../*.qml`
    - `plasma-apply-wallpaperimage.cpp`
    - `plugin/imagebackend.cpp`
    - `wallpaperfileitemactionplugin/wallpaperfileitemaction.cpp`

- **Integration role**
  - Provides localized strings across wallpaper configuration UI, slideshow controls, dynamic light/dark/day-night behavior options, file dialogs, and error/success messaging for wallpaper application paths (desktop/lockscreen/both).

- **Risks**
  - Fuzzy/empty translations likely cause mixed-language UX (fallback to source language).
  - Old translation base may mismatch newer UI semantics (especially newly added dynamic wallpaper and background blur/color options).
  - Placeholder-sensitive strings (`%1`, quoted-format warnings, fill-mode errors) need strict correctness; mistranslation can break clarity or parameter readability.

- **Study notes**
  - Prioritize resolving `fuzzy` and blank `msgstr` entries tied to currently active UI flows.
  - Validate plural forms/rendering for Kashubian with runtime checks.
  - Review strings with technical parameters (`%1`, fill modes, file/path errors) for accuracy and consistency with current Plasma behavior.

---

## `sources/desktop/plasma-workspace/po/csb/soliduiserver.po`

- **Purpose**
  - Kashubian localization for `soliduiserver` user prompts related to device access/authentication.

- **Important symbols/configuration**
  - Active catalog content is minimal: one live string in `soliduiserver.cpp:63` for password-required device access (`'%1' needs a password...`).
  - Metadata also shows stale translation revision (`2008-12-13`) vs much newer template date (`2025-11-17`).
  - Defines Kashubian 3-form plural rule, though current active entries do not use pluralization.
  - Numerous obsolete (`#~`) legacy autorun/autoopen/device-detected prompts remain as historical context only.

- **Dependencies**
  - KDE gettext-based localization and `kde-format`.
  - Runtime dependency is `soliduiserver.cpp` consuming this catalog for user-facing device auth prompt.

- **Integration role**
  - Supplies localized security/access prompt text when removable/external device content requires a password.

- **Risks**
  - Long maintenance gap suggests potential untranslated additions in newer templates outside this snippet.
  - Security-sensitive wording quality matters; poor translation could mislead users during credential prompts.
  - Obsolete strings can create maintenance noise if contributors confuse inactive vs active messages.

- **Study notes**
  - Confirm current `soliduiserver` POT coverage and whether additional active strings need Kashubian translation.
  - Keep security/authentication phrasing explicit and consistent with modern KDE terminology.
  - Periodically prune or ignore obsolete entries during active translation review to reduce churn.

