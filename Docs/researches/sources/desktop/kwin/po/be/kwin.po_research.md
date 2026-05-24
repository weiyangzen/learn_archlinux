# Research: sources/desktop/kwin/po/be/kwin.po

Source group: `group-010955-b6e6b7470784`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/po/be/kwin.po`

**Purpose**
- Belarusian (`be`) gettext catalog for KWin UI/CLI/runtime messages.
- Localizes strings from core compositor, debug console, Wayland/X11 backends, effects/plugins, KCM UIs, and window/action flows.

**Important symbols/configuration**
- PO header metadata defines catalog identity and tooling (`Project-Id-Version`, `POT-Creation-Date`, `PO-Revision-Date`, Crowdin fields).
- `Plural-Forms` is critical: `nplurals=4` with Belarusian plural expression; affects all pluralized messages.
- `msgctxt` is heavily used to disambiguate identical source text (buttons, actions, placeholders, KRunner keywords, etc.).
- Format discipline markers: `#, kde-format` and `kde-kuit-format` indicate placeholder/tag-aware formatting requirements.
- Translation state markers:
  - `#, fuzzy` entries need review.
  - Empty `msgstr ""` means untranslated (falls back to source language).
  - `#~` obsolete entries are historical and ignored at runtime.

**Dependencies**
- Depends on KDE i18n pipeline (KI18n/gettext), extraction from C++/QML/UI `.ui`/`.kcfg` sources, and msgfmt compilation into binary catalogs.
- String references tie this file to many KWin modules (`debug_console`, `main_wayland`, `plugins/*`, `rulesettings.kcfg`, etc.).

**Integration role**
- Loaded by KWin at runtime for Belarusian locale to render menus, dialogs, warnings, effect settings, keyboard actions, and error messages.
- Also influences support/debug UX (e.g., crash/recovery prompts, screencast errors, output management validation messages).

**Risks**
- Placeholder/tag breakage risk: `%1`, XML-like KUIT tags, and context-specific wording must remain structurally valid.
- Security/permission prompts (e.g., remote input control) require precise translation to avoid user misinterpretation.
- Fuzzy/untranslated newer strings (notably ICC profile/output-management/EIS-related lines in this snapshot) may cause mixed-language UX.
- Terminology inconsistency across old/new entries can degrade discoverability in settings/search.

**Study notes**
- Highest-value review areas: newly added Wayland output-management errors, ICC color-profile validation errors, EIS remote-control prompts, and “hide from screenshots/recordings” policy strings.
- Validate plural behavior with Belarusian test counts (`1, 2-4, 5-9/0, teens`) in UI paths using `%n`.
- Compare repeated action labels across `useractions.cpp`, `overview`, and `windowview` for consistency of imperative verbs and shortcut semantics.

