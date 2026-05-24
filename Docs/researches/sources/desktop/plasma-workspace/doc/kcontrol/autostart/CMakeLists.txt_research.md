# Research: sources/desktop/plasma-workspace/doc/kcontrol/autostart/CMakeLists.txt

Source group: `group-012522-487250d84f3c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## sources/desktop/plasma-workspace/doc/kcontrol/autostart/CMakeLists.txt

**Purpose**
- Hooks the Autostart KCM handbook into Plasma Workspace’s docs install pipeline.

**Important symbols / configuration**
- `kdoctools_create_handbook(index.docbook INSTALL_DESTINATION ${KDE_INSTALL_DOCBUNDLEDIR}/en SUBDIR kcontrol/autostart)`
- `INSTALL_DESTINATION` uses KDE’s bundled-doc root variable.
- `SUBDIR kcontrol/autostart` defines the help lookup path segment.

**Dependencies**
- KDE CMake tooling (`kdoctools`) and its macro definitions.
- Build-time variable `${KDE_INSTALL_DOCBUNDLEDIR}` from KDE install config.
- Source DocBook file `index.docbook`.

**Integration role**
- Binds this module’s DocBook source into `help:/kcontrol/autostart` style documentation routing (via installed handbook structure).
- Acts as the only build-system entrypoint for this doc unit.

**Risks**
- If `kdoctools` is missing or macro behavior changes, docs may silently fail to install.
- Hardcoded `en` destination implies English base doc; translation handling is external and must remain consistent.

**Study notes**
- This file is minimal by design; most behavior is delegated to KDE doc tooling.
- For troubleshooting missing help pages, verify this target runs and that installed path matches expected KHelpCenter lookup.

---

## sources/desktop/plasma-workspace/doc/kcontrol/autostart/index.docbook

**Purpose**
- End-user handbook for Plasma’s Autostart Manager KCM: what it manages, where files live, and how UI actions map to filesystem changes.

**Important symbols / configuration**
- Doc metadata: `<article id="autostart">`, date `2021-04-05`, release `plasma 5.20`.
- Key paths documented:
  - `$HOME/.config/autostart/`
  - `$HOME/.config/plasma-workspace/env`
  - `$HOME/.config/plasma-workspace/shutdown`
- Semantic key for login scripts: `X-KDE-AutostartScript=true`.
- Disable mechanism for distro-provided entries: `Hidden=true` in overridden `.desktop` file.

**Dependencies**
- DocBook KDE DTD (`kdedbx45.dtd`) and entity set (`&plasma;`, `&systemsettings;`, etc.).
- Cross-doc links to related modules: `kcmsmserver` (Desktop Session), `kded` (Background Services).
- Assumes behavior of Autostart KCM and Plasma startup/shutdown script runners.

**Integration role**
- Serves as user-facing contract for Autostart KCM behavior (immediate apply, add/remove semantics, script type handling).
- Documents migration from KDE4 paths to Plasma 5+ paths, reducing upgrade friction.
- Clarifies precedence model: user-local autostart overrides system-provided autostart entries by filename.

**Risks**
- Potential drift: documented paths/UX may become stale if KCM or Plasma startup internals change.
- Mentions configurable autostart folder via System Settings; if UI location changes, instructions degrade.
- Shutdown/login timing details are user-visible and can cause confusion if execution order changes in code.

**Study notes**
- Useful for inferring expected KCM side effects without reading source code: copy/symlink behavior, editable vs non-editable properties.
- The doc distinguishes three startup phases (pre-start env, login scripts/programs, logout scripts), which is important for debugging user reports about “script not running at the right time.”

