# Research: sources/desktop/xdg-desktop-portal-kde/po/sr@ijekavianlatin/xdg-desktop-portal-kde.po

Source group: `group-017725-5f313709f5eb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### File: [sources/desktop/xdg-desktop-portal-kde/po/sr@ijekavianlatin/xdg-desktop-portal-kde.po](/home/sansha/Github/learn_archlinux/sources/desktop/xdg-desktop-portal-kde/po/sr@ijekavianlatin/xdg-desktop-portal-kde.po)

**Purpose**
Serbian (Ijekavian Latin, `sr@ijekavianlatin`) gettext catalog for `xdg-desktop-portal-kde` UI text, covering permission dialogs and portal flows (file chooser, app chooser, screencast, remote desktop, input capture, wallpaper, USB, shortcuts).

**Important symbols/configuration**
- PO metadata defines locale behavior:
  - `Language: sr@ijekavianlatin`
  - `Plural-Forms: nplurals=4; ...`
  - `POT-Creation-Date: 2026-05-14`, but `PO-Revision-Date: 2017-06-04` (stale translation baseline).
- Uses contextual disambiguation via `msgctxt` (critical for short labels like “Open”, “Share”, “Allow”).
- Formatting flags: `kde-format`, `kde-kuit-format` indicate KDE placeholder/markup semantics (`<filename>`, `<application>`, `<shortcut>`, Markdown bullet hints).
- Many pluralized entries use `msgid_plural` + `msgstr[0..3]` per Serbian plural rules.
- Several entries marked `#, fuzzy`, indicating uncertain/outdated translations.

**Dependencies**
- GNU gettext PO workflow (`msgid`/`msgstr`, plural forms, fuzzy handling).
- KDE localization stack (KDE format/kuit markup parsing).
- String extraction is tied to C++/QML sources referenced in comments (e.g., `src/screencast.cpp`, `src/ScreenChooserDialog.qml`).

**Integration role**
- Provides localized consent and safety UX for portal-mediated privileged operations.
- Directly affects user comprehension in high-sensitivity prompts (remote control, screen sharing, input capture, USB access).
- Missing translations typically fall back to source language, producing mixed-language dialogs.

**Risks**
- High untranslated volume (`msgstr ""`), especially for newer features, causing inconsistent UX.
- Very old PO revision date vs recent POT date suggests drift and incomplete coverage.
- `fuzzy` carryovers include semantically mismatched reused strings (e.g., “Request device access” reused in unrelated contexts), risking misleading permission prompts.
- Plural entries left empty can degrade grammatical correctness in dynamic-count dialogs.

**Study notes**
- Prioritize translating security/permission-critical strings first (remote desktop, screencast, input capture, USB).
- Resolve all `fuzzy` entries before release.
- Validate with `msgfmt --check` and KDE runtime checks for placeholder/markup safety.
- Cross-compare with other Serbian catalogs (`sr`, `sr@latin`) to accelerate consistent terminology.

