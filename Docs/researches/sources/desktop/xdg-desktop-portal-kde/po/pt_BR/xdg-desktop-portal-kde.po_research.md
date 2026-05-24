# Research: sources/desktop/xdg-desktop-portal-kde/po/pt_BR/xdg-desktop-portal-kde.po

Source group: `group-017717-548aa1657f48`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/xdg-desktop-portal-kde/po/pt_BR/xdg-desktop-portal-kde.po`

### Purpose
Brazilian Portuguese (`pt_BR`) localization catalog for `xdg-desktop-portal-kde`.  
It maps source UI strings (`msgid`) from C++/QML portal components to translated text (`msgstr`) used in permission dialogs and portal UX flows.

### Important symbols / configuration
- PO header metadata:
  - `Project-Id-Version: xdg-desktop-portal-kde`
  - `POT-Creation-Date: 2026-05-14`
  - `PO-Revision-Date: 2026-05-14`
  - `Language: pt_BR`
  - `Plural-Forms: nplurals=2; plural=(n > 1);`
  - `X-Generator: Lokalize 26.04.1`
- Translation structure:
  - `msgctxt` used heavily to disambiguate identical strings by UI role.
  - `kde-format` and `kde-kuit-format` markers indicate KDE formatting/KUIT markup handling.
  - Pluralized entries use `msgid_plural` with `msgstr[0]` / `msgstr[1]`.
- Contains active entries plus many obsolete entries (`#~`) retained for history/reference.

### Dependencies
- GNU gettext PO tooling and KDE localization pipeline.
- Runtime consumers are source files referenced in comments (`src/*.cpp`, `src/*.qml`), including portals for:
  - app chooser, file picker, global shortcuts
  - input capture, USB, screenshot
  - screencast/remote desktop/Wayland integration
  - wallpaper and user info sharing dialogs
- Correct rendering depends on placeholders/markup compatibility:
  - `%1`, `%2`
  - `<filename>`, `<application>`, `<shortcut>`, `<interface>`, `<command>`, `<nl/>`, `<emphasis>`

### Integration role
This file is the user-facing language layer for sensitive permission prompts and session-state notifications in KDE’s portal backend.  
It directly affects clarity of security/consent flows (allow/deny/forbid/restore) in sandboxed app interactions.

### Risks
- Placeholder or markup mismatch can break formatting or produce misleading prompts.
- Security-sensitive wording drift (e.g., remote control, screen share, input capture) can alter user decisions.
- Plural rule correctness is critical for natural phrasing and avoiding broken UI strings.
- Obsolete (`#~`) entries may hide translation debt if upstream strings were recently refactored.
- Minor consistency issues in punctuation/imperative style could reduce UX coherence across dialogs.

### Study notes
- Prioritize auditing entries tied to privileged actions:
  - remote desktop, screen sharing, input capture, background activity, USB access.
- Validate all `%n` placeholders and KUIT tags against source templates before release.
- Compare current active entries against nearby obsolete ones to detect semantic regressions from UI redesigns.
- Check for consistency of “Allow restoring on future sessions” phrasing across dialog families (Input/Remote/Screen chooser).

