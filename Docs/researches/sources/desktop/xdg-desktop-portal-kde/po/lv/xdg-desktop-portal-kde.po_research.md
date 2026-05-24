# Research: sources/desktop/xdg-desktop-portal-kde/po/lv/xdg-desktop-portal-kde.po

Source group: `group-017709-04e64ef2ec9f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/xdg-desktop-portal-kde/po/lv/xdg-desktop-portal-kde.po`

**Purpose**
- Latvian (`Language: lv`) localization catalog for `xdg-desktop-portal-kde`.
- Provides translated UI/permission/security prompts for portal flows: app chooser, file picker, global shortcuts, input capture, screen cast/share, remote desktop, USB access, wallpaper, screenshots, and user info sharing.

**Important Symbols / Configuration**
- Standard GNU gettext PO header metadata:
  - `Project-Id-Version: xdg-desktop-portal-kde`
  - `POT-Creation-Date: 2026-05-14`
  - `PO-Revision-Date: 2026-03-09`
  - `Plural-Forms: nplurals=3; ...` (Latvian plural logic)
- Uses `msgctxt` heavily for disambiguation (`@title:window`, `@info`, `@action:button`, etc.), important for KDE UI semantics.
- Includes pluralized entries (`msgid_plural` + `msgstr[0..2]`) for counts (files, shortcuts, seconds, streams, devices).
- Contains legacy/obsolete translations marked `#~` (kept for history, not active at runtime).
- Contains fuzzy entries (`#, fuzzy`) indicating incomplete/needs-review translations.

**Dependencies**
- Consumed by gettext/KDE i18n tooling at build/runtime.
- Tied to source references in C++/QML (`src/*.cpp`, `src/*.qml`) where these strings are emitted.
- Formatting dependencies in strings:
  - KUIT/markup tags (`<filename>`, `<application>`, `<interface>`, `<shortcut>`, `<command>`, `<emphasis>`, `<nl/>`)
  - Placeholder tokens (`%1`, `%2`) must be preserved and ordered correctly.

**Integration Role**
- User-facing trust/safety layer for portal permission dialogs; localization quality directly affects consent clarity.
- Covers critical security prompts (remote control, input capture, screen sharing), so precise wording is operationally important.
- Reflects evolving upstream UI text (new entries, changed contexts, and removed obsolete ones).

**Risks / Quality Findings**
- Fuzzy entries present for input-capture setup messages; one translation is empty:
  - `src/inputcapture.cpp:225` has `msgstr ""` (missing Latvian translation).
- Typo-like context string appears in source reference (`@title:nofication, set up as in established`), potentially indicating upstream context inconsistency.
- Several Latvian strings appear grammatically awkward or possibly incorrect (e.g., some verb forms/case agreement), which may reduce clarity in permission dialogs.
- Markdown-related translator note says `'-' is Markdown, do not translate`, but localized output uses em-dash style bullets (`—`) in some entries; this may affect intended formatting consistency.
- Minor punctuation/spacing inconsistencies (e.g., extra space before `?` in one screen-share prompt) could surface in UI polish.

**Study Notes**
- Prioritize review of:
  - All `#, fuzzy` entries.
  - Empty `msgstr` entries.
  - Security/consent-critical prompts in remote desktop/input capture/screen sharing flows.
- Validate placeholder and markup integrity (`%n`, XML-like tags) with automated checks (`msgfmt --check`/KDE l10n QA) before release.
- Compare against current POT for drift since `PO-Revision-Date` predates `POT-Creation-Date`, implying untranslated upstream updates likely remain.

