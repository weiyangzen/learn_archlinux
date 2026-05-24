# Research: sources/desktop/kwin/src/plugins/dimscreen/package/metadata.json

Source group: `group-011302-e4d539aea6ef`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/src/plugins/dimscreen/package/metadata.json`

- **Purpose:** KPackage plugin manifest for a KWin effect (`KPackageStructure: "KWin/Effect"`) that dims the full screen during privileged (root/admin) authentication prompts.
- **Important symbols/configuration:**
- `KPlugin.Id: "dimscreen"` is the stable plugin identifier used for discovery/loading.
- `KPlugin.Category: "Focus"` classifies effect grouping in KWin UI/settings.
- `KPlugin.EnabledByDefault: true` means the effect is active unless explicitly disabled.
- `KPlugin.Name` / `Description` define user-facing metadata; both include extensive i18n locale variants.
- `X-Plasma-API: "javascript"` indicates this effect is implemented against Plasma JS plugin API.
- `X-KDE-Ordering: 60` sets relative ordering among effects.
- `KPlugin.Icon`, `License`, `Authors` provide UI/legal/ownership metadata.
- **Dependencies:** Relies on KDE Frameworks plugin infrastructure (KPackage + KPlugin metadata parsing), KWin effect loader, and Plasma JavaScript effect runtime.
- **Integration role:** This file is the registration contract between the effect implementation and KWin/Plasma plugin manager; without correct keys/values, the effect may not appear, load, or be categorized correctly.
- **Risks:**
- Metadata drift (e.g., `Id`, API type, structure key) can silently break loading.
- `EnabledByDefault: true` can produce unexpected UX/security-perception changes if behavior regresses.
- Large i18n surface raises consistency risk (translation mismatches or stale strings).
- **Study notes:** For full behavior analysis, pair this manifest with the actual JS effect source and any KWin effect lifecycle hooks; this file alone declares capability/identity, not runtime logic.

