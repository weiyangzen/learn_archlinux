# Research: sources/desktop/plasma-workspace/po/sv/docs/kcontrol/autostart/index.docbook

Source group: `group-013033-39ae323e43e2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/po/sv/docs/kcontrol/autostart/index.docbook`

### Purpose
Swedish DocBook documentation for Plasma System Settings module **Autostart**. It explains how users manage programs/scripts executed at login, pre-start, logout, and shutdown, including migration and override behavior.

### Important symbols and configuration
- Doc metadata:
  - `article id="autostart"`, Swedish language entity include, date `2021-04-05`, release `Plasma 5.20`.
- Autostart paths described:
  - `$HOME/.config/autostart/`
  - `$HOME/.config/plasma-workspace/env`
  - `$HOME/.config/plasma-workspace/shutdown`
- Autostart script marker in `.desktop` files:
  - `X-KDE-AutostartScript=true`
- Disabling distro-provided autostart entries:
  - Copy matching `.desktop` into user autostart dir and set `Hidden=true`.
- `.desktop` keys referenced in UI behavior:
  - `Icon`, `Name`, `Exec`.

### Dependencies
- KDE DocBook toolchain/entities:
  - `dtd/kdedbx45.dtd`
  - entities like `&plasma;`, `&kde;`, `&kalarm;`, `&konversation;`, `&kopete;`.
- Linked KDE help modules:
  - `help:/kcontrol/kcmsmserver` (session behavior)
  - `help:/kcontrol/kded` (background services).
- Functional dependency on Plasma autostart conventions and XDG-style user config directories.

### Integration role
- Acts as end-user help text for KCM Autostart in Plasma Workspace.
- Encodes expected UI semantics (columns, hover actions, add/remove flows), so it must stay aligned with real module behavior.
- Serves as localized (sv) documentation layer rather than executable logic.

### Risks / drift points
- Version drift risk: text is tied to Plasma 5.20 and may not match newer UI/workflow.
- Path/behavior assumptions (copy vs symlink, timing of script execution) can become stale if backend implementation changes.
- Translation quality issue spotted: minor typo/grammar artifacts (e.g., “beteended”), which can reduce clarity.
- Immediate-apply warning is strong; if product behavior changes to delayed apply, docs become misleading.

### Study notes
- Clear distinction of 3 execution phases is critical:
  - pre-start env scripts (`env`)
  - login/autostart entries (`autostart`)
  - logout/shutdown scripts (`shutdown`).
- Override model is filename-based precedence from user config over system package entries.
- Migration section documents KDE4-to-Plasma path mapping; useful for legacy behavior archaeology.

