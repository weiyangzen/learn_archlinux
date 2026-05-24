# Research: sources/desktop/plasma-workspace/po/ca/docs/kcontrol/notifications/index.docbook

Source group: `group-012736-14707d454b60`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/po/ca/docs/kcontrol/notifications/index.docbook`

### Purpose
Catalan DocBook user documentation for KDE Plasma’s Notifications KCM (`kcmnotify`). It explains end-user behavior and options for system notifications, Do Not Disturb, filtering, popup behavior, progress/badges, and per-application/per-service notification settings.

### Important symbols / configuration
- Document type and entities:
  - `<!DOCTYPE article ... kdedbx45.dtd>` (KDE DocBook variant).
  - `% Catalan "INCLUDE"` marks language-specific build inclusion.
- Article metadata:
  - `id="kcmnotify"`, `lang="&language;"`, date `16 d'abril de 2021`, release `Plasma 5.21`.
- Major section IDs (important for anchors/tooling):
  - `sys-notify`, `notification-settings`, `do-not-disturb`, `notification-filters`,
    `notification-behavior`, `progress-and-badges`, `application-progress`, `badges`,
    `application-settings`.
- UI option labels documented (Catalan-localized strings) include:
  - Do Not Disturb auto-enable triggers, critical notification visibility, global shortcut toggle.
  - Filter controls (critical/normal/low priority behavior).
  - Popup position/timeout (`1..120` seconds).
  - Task manager progress/badge display.
  - Per-app controls: popups, DND override, history, badges, per-event config.

### Dependencies
- KDE DocBook DTD: `dtd/kdedbx45.dtd`.
- KDE documentation entity set (author/translator entities like `&Mike.McBride;`, `&traductor.Antoni.Bella;`).
- Plasma/KCM UI terminology consistency; this file is a localized doc layer, not runtime logic.

### Integration role
- Part of Plasma Workspace localized docs under `po/ca`.
- Serves help/manual content for Notifications system settings, likely surfaced in KDE Help Center/KCM help integration.
- Acts as translation-maintained documentation synchronized with upstream feature set.

### Risks / maintenance concerns
- Version drift risk: content is tied to Plasma `5.21`; UI/options may have changed in later Plasma versions.
- Localization/UI mismatch risk: translated labels must track exact current UI strings to avoid user confusion.
- Entity/DTD fragility: broken entity refs or invalid DocBook structure can fail docs build pipelines.

### Study notes
- For source research, map each `sect* id` to corresponding KCM UI panels to validate current relevance.
- Compare against other locales or upstream English doc to detect outdated Catalan wording.
- Treat this as documentation artifact only; no executable behavior is defined here.

