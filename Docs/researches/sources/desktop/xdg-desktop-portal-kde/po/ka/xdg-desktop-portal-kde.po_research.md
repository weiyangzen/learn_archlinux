# Research: sources/desktop/xdg-desktop-portal-kde/po/ka/xdg-desktop-portal-kde.po

Source group: `group-017706-114e8d1812df`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/xdg-desktop-portal-kde/po/ka/xdg-desktop-portal-kde.po`

- **Purpose**
  - Georgian (`ka`) localization catalog for `xdg-desktop-portal-kde`.
  - Provides translated UI/notification/prompt strings for portal permission flows (screen sharing, remote desktop, input capture, file chooser, screenshots, USB, wallpaper, user info, global shortcuts, background activity).

- **Important symbols / configuration**
  - PO header metadata:
    - `Project-Id-Version: xdg-desktop-portal-kde`
    - `POT-Creation-Date: 2026-05-14`
    - `PO-Revision-Date: 2026-05-14`
    - `Language: ka`
    - `Plural-Forms: nplurals=2; plural=(n != 1);`
    - `X-Generator: Poedit 3.9`
  - Uses `msgctxt` heavily for disambiguation (button roles, titles, tooltips, unknown-app variants).
  - Includes `msgid_plural` entries and indexed `msgstr[0]/[1]`.
  - Includes KDE markup-aware strings (`kde-kuit-format`) with tags like `<application>`, `<filename>`, `<shortcut>`, `<interface>`, `<command>`, and `<nl/>`.

- **Dependencies**
  - Runtime i18n stack for gettext PO loading.
  - KDE localization conventions (`kde-format`, `kde-kuit-format`) and correct preservation of inline markup/placeholders (`%1`, `%2`).
  - Source references map to C++/QML files under `src/` (e.g., `screencast.cpp`, `RemoteDesktopDialog.qml`, `AppChooserDialog.qml`).

- **Integration role**
  - Acts as locale resource consumed by the portal frontend dialogs and notifications.
  - Critical to user consent/security UX clarity: permissions and privilege prompts must remain semantically precise.
  - Supports both singular/plural and known/unknown application messaging paths.

- **Risks**
  - Placeholder/tag corruption risk (`%1/%2`, XML-like KUIT tags, Markdown bullets in some `@info` strings) can break rendering or meaning.
  - Security-consent wording drift risk: mistranslations can weaken user understanding of sensitive capabilities.
  - Plural-rule correctness should be validated against expected Georgian grammar rules for this project/toolchain.
  - Source-string churn (new/changed msgids) can leave untranslated/fuzzy entries if sync is not maintained.

- **Study notes**
  - Audit entries with formatting constraints first: KUIT-tagged, pluralized, and Markdown-preserving strings (`"-"` notes explicitly marked non-translatable).
  - Verify consistency of action labels across dialogs (`Allow`, `Deny`, `Share`, `Open`, `Cancel`) because they drive high-stakes user decisions.
  - Cross-check strings tied to Wayland/X11 capability warnings and remote-control privileges, since these are user-safety critical.

