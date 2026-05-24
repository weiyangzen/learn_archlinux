# Research: sources/desktop/plasma-desktop/doc/kcontrol/splashscreen/get-new-theme.png

Source group: `group-011808-dd0b754edb6c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## Research Notes — group-011808-dd0b754edb6c

### FILE: `sources/desktop/plasma-desktop/doc/kcontrol/splashscreen/CMakeLists.txt`
- **Purpose:** Installs the Splash Screen handbook from `index.docbook` into KDE’s bundled docs tree.
- **Important symbols/config:**
  - `kdoctools_create_handbook(...)`
  - `INSTALL_DESTINATION ${KDE_INSTALL_DOCBUNDLEDIR}/en`
  - `SUBDIR kcontrol/splashscreen`
- **Dependencies:** KDE doc toolchain (`kdoctools` macro availability), CMake KDE install-dir variables.
- **Integration role:** Connects this doc folder to the build/install pipeline so Help/System Settings docs get packaged.
- **Risks:** Hardcoded `/en` destination implies source-language install path assumptions; if tooling/macros change, docs may silently stop installing.
- **Study notes:** Verify current `kdoctools_create_handbook` behavior in Plasma 6-era build scripts and whether language handling is centralized elsewhere.

### FILE: `sources/desktop/plasma-desktop/doc/kcontrol/splashscreen/get-new-theme.png`
- **Purpose:** Screenshot asset for the “Installing a new theme” part of the handbook.
- **Important symbols/config:** PNG binary; referenced by DocBook as `fileref="get-new-theme.png"`.
- **Dependencies:** DocBook packaging/install includes this static asset alongside `index.docbook`.
- **Integration role:** Provides UI context for “Get New Splash Screens…” workflow.
- **Risks:** Screenshot can become stale vs actual UI; missing/renamed file would break image rendering in generated docs.
- **Study notes:** Visual content cannot be reliably reviewed from raw binary dump alone; validate appearance via rendered handbook or image preview tool.

### FILE: `sources/desktop/plasma-desktop/doc/kcontrol/splashscreen/index.docbook`
- **Purpose:** Main user-facing handbook page for configuring Plasma splash screens.
- **Important symbols/config:**
  - DocBook 4.5 KDE variant DTD: `dtd/kdedbx45.dtd`
  - `<article id="splashscreen" lang="&language;">`
  - Metadata: `<date>2021-04-08</date>`, `<releaseinfo>Plasma 5.20</releaseinfo>`
  - Screenshot refs: `splash-main.png`, `get-new-theme.png`
  - External source: `https://store.kde.org`
  - Entity usage: `&systemsettings;`, author mail entity.
- **Dependencies:** KDE DocBook entity set, DTD, doc generation tooling, bundled screenshots.
- **Integration role:** Content source consumed by `kdoctools_create_handbook`; appears as the Splash Screen help page in KDE docs.
- **Risks:**
  - **Staleness risk:** Release metadata and workflow text may lag current Plasma behavior.
  - **External dependency risk:** Store URL/workflow or button labels may drift.
  - **Localization/entity risk:** Missing entity definitions in upstream doc infra can break builds.
- **Study notes:** Compare wording/buttons against current System Settings UI; consider updating release metadata and any changed interaction flow.

### FILE: `sources/desktop/plasma-desktop/doc/kcontrol/splashscreen/splash-main.png`
- **Purpose:** Primary screenshot asset for the splash screen manager overview.
- **Important symbols/config:** PNG binary; referenced by DocBook as `fileref="splash-main.png"`.
- **Dependencies:** Included by doc generation/install process with the handbook.
- **Integration role:** Visual anchor for the introductory section (“splash screen manager module”).
- **Risks:** UI drift and screenshot obsolescence; file absence would degrade generated docs.
- **Study notes:** As with the other PNG, raw bytes confirm file type but not trustworthy visual QA; validate via rendered docs/image inspection.

