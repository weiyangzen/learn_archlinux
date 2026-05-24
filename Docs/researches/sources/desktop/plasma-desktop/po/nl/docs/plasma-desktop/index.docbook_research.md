# Research: sources/desktop/plasma-desktop/po/nl/docs/plasma-desktop/index.docbook

Source group: `group-012181-21bac6c9e0e0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-desktop/po/nl/docs/plasma-desktop/index.docbook`

**Purpose**
- Dutch (`nl`) DocBook user manual for Plasma Desktop.
- Describes end-user concepts and workflows: panel, launcher, task manager, system tray, device notifier, desktop widgets, folder view, KRunner, activities, shortcuts.
- Acts as localized documentation, not executable code.

**Important symbols/configuration**
- DocBook setup: `<!DOCTYPE book ... "dtd/kdedbx45.dtd">` with KDE DocBook variant.
- Key entities: `&plasma;`, `&kde;`, `&systemsettings;`, `&krunner;`, `&kwin;`, `&FDLNotice;`, `&documentation.index;` and translator/license entities.
- Localization gate: `<!ENTITY % Dutch "INCLUDE">`; book root uses `lang="&language;"`.
- Structural IDs drive internal linking: e.g. `panel-launcher`, `panel-taskbar`, `panel-system-tray`, `desktop`, `krunner`, `shortcuts`.
- Rich screenshot mapping uses `<areaspec>/<area linkends=...>` to connect image hotspots to section anchors.

**Dependencies**
- KDE documentation toolchain and DTD/entity catalogs (`kdedbx45.dtd`, shared entity sets).
- Referenced image assets in same doc tree (e.g. `plasma-desktop-annotated.png`, `taskbar-settings.png`, `krunner.png`).
- KDE help modules via `help:/kcontrol/...` URLs for device actions/automount docs.

**Integration role**
- Part of `plasma-desktop` localized docs under `po/nl/docs`; likely built into KDE Help Center/manual packages.
- Must stay structurally aligned with upstream/base language doc so IDs, link targets, and screenshots remain valid across builds.
- Serves as user-facing reference for UI behavior and shortcut semantics.

**Risks / maintenance concerns**
- Content drift: release marker is `Plasma 5.20` (`2021-07-23`), likely outdated for later Plasma versions.
- Stale terminology/features noted by inline `FIXME` comments and commented-out image map/list entries.
- Potential internal consistency issues: duplicate/conflicting shortcut entries (e.g. `Meta+Tab` listed for different actions).
- Build fragility if any `fileref` images or entity definitions are missing/renamed.

**Study notes**
- For architecture research, this file is best treated as a UI capability map and vocabulary source (widgets/containers/activities), not implementation detail.
- High-value cross-check points: section IDs, shortcut table, and `linkend`/image hotspot integrity against the source-language master.
- Useful for i18n QA: check untranslated fragments, dated feature references, and terminology consistency (`taakbalk` vs `taakbeheerder`, etc.).

