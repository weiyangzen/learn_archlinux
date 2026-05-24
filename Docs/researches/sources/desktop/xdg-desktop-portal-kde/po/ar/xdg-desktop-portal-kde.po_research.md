# Research: sources/desktop/xdg-desktop-portal-kde/po/ar/xdg-desktop-portal-kde.po

Source group: `group-017679-f71b6516ccf2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/xdg-desktop-portal-kde/po/ar/xdg-desktop-portal-kde.po`

- **Purpose:** Arabic localization catalog (`.po`) for `xdg-desktop-portal-kde` UI and permission dialogs (screen sharing, remote desktop, file picker, USB, wallpaper, shortcuts, background activity, input capture, etc.).
- **Important symbols/configuration:**  
  - PO header metadata: project/version tracking, translator, language team, charset, generator (`Lokalize`), and revision timestamps.  
  - `Plural-Forms` is explicitly set for Arabic (`nplurals=6`), which is critical for correct plural rendering.  
  - Entries use `msgctxt` heavily to disambiguate same `msgid` text across UI contexts.  
  - Mixed format flags (`kde-format`, `kde-kuit-format`) indicate KDE/KUIT markup handling expectations.
- **Dependencies:**  
  - Consumed by KDE i18n/gettext tooling at build/runtime.  
  - Tied to source locations in C++/QML (`src/*.cpp`, `src/*.qml`) and KDE text/markup conventions (`<filename>`, `<application>`, `<shortcut>`, `<command>`, `<emphasis>`, `<nl/>`).
- **Integration role:**  
  - Provides end-user Arabic strings for security-sensitive portal consent flows.  
  - Acts as the language-layer contract between portal backend/frontend logic and visible prompts/buttons/tooltips/notifications.
- **Risks:**  
  - **Markup integrity risk:** translated strings must preserve placeholders/tags exactly (`%1`, `%2`, KUIT/XML-like tags); any mismatch can break rendering or runtime substitution.  
  - **Plural correctness risk:** Arabic six-form plurals are present; incorrect form mapping would produce grammatically wrong or misleading prompts in permission dialogs.  
  - **Consistency/UX risk:** terminology variation across related prompts (share/allow/deny/control) can confuse users in high-stakes permission decisions.  
  - **Staleness risk:** `#~` obsolete entries show churn; old strings can drift from active UX wording if not reviewed during updates.
- **Study notes:**  
  - Treat this file as a localization surface for privacy/security dialogs first; prioritize reviewing permission-related wording clarity.  
  - During future diffs, focus on: changed `msgid`s from source updates, placeholder/tag preservation, and plural block completeness (`msgstr[0..5]`).  
  - Obsolete/fuzzy history at bottom is useful for migration context but is non-active translation data.

