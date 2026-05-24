# Research: sources/desktop/plasma-workspace/libklookandfeel/LibKLookAndFeelConfig.cmake.in

Source group: `group-012645-8fbad968146b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/libklookandfeel/CMakeLists.txt`
- **Purpose:** Builds and installs `klookandfeel` shared library and exported CMake package (`PW::KLookAndFeel`).
- **Important symbols/configuration:** `HAVE_X11 -> HAVE_XCURSOR`; optional `HAVE_BREEZE_DECO`; generates `config-klookandfeel.h`; exports headers + `klookandfeel_export.h`; installs `LibKLookAndFeelConfig*.cmake`.
- **Dependencies:** Qt6 (`Core`, `Gui`, private/DBus/Widgets), KF6 (`ConfigCore`, `Package`, `Service`, `ColorScheme`, `GuiAddons`, `I18n`, `IconThemes`, `KIOGui`, `WindowSystem`), X11 (`Xcursor`, `Xfixes`) when enabled, internal `krdb`.
- **Integration role:** Packaging boundary for consumers that link `PW::KLookAndFeel` and include installed headers.
- **Risks:** Uses private Qt module (`Qt::GuiPrivate`) and optional feature gates; ABI/portability sensitivity across Qt/X11 setups.
- **Study notes:** Includes sources from sibling KCM directories, so library has cross-module coupling to color/cursor helper code.

## `sources/desktop/plasma-workspace/libklookandfeel/LibKLookAndFeelConfig.cmake.in`
- **Purpose:** Consumer-side CMake config template.
- **Important symbols/configuration:** `@PACKAGE_INIT@`; `find_dependency(Qt6Core/Qt6Gui "@QT_MIN_VERSION@")`; includes exported targets file.
- **Dependencies:** CMake package config helpers + Qt6.
- **Integration role:** Enables downstream `find_package(LibKLookAndFeel)` and imported targets.
- **Risks:** Only declares Qt deps explicitly here; other transitive deps rely on target metadata.
- **Study notes:** Minimal and standard KDE package config pattern.

## `sources/desktop/plasma-workspace/libklookandfeel/config-klookandfeel.h.cmake`
- **Purpose:** Compile-time feature header template.
- **Important symbols/configuration:** `HAVE_XFIXES`, `HAVE_XCURSOR`, `HAVE_BREEZE_DECO`, and `BREEZE_KDECORATION_PLUGIN_ID`.
- **Dependencies:** Values injected by CMake configure step.
- **Integration role:** Controls conditional behavior in manager implementation (notably decoration defaults).
- **Risks:** Macro availability must stay aligned with build-system probes; drift causes dead code paths or wrong defaults.
- **Study notes:** X11 macro definitions are split across this file and `config-X11.h` usage in code.

## `sources/desktop/plasma-workspace/libklookandfeel/klookandfeel.cpp`
- **Purpose:** Utility logic for resolving color-scheme file path and deriving dark/light variant.
- **Important symbols/configuration:** `resolveColorSchemeFilePath()`, `KLookAndFeel::colorSchemeFilePath()`, `KLookAndFeel::colorSchemeVariant()`, `Variant::{Unknown,Dark,Light}`.
- **Dependencies:** `KPackage::Package`, `KSharedConfig/KConfigGroup`, `QStandardPaths`, `QDir`, `QRegularExpression`, `QColor`.
- **Integration role:** Read-only helper used to interpret package theme metadata and installed `.colors` assets.
- **Risks:** Heuristic filename matching (no metadata) may pick unintended file; `colorScheme.at(0)` assumes non-empty normalized string.
- **Study notes:** Same normalization logic appears again in manager (`colorSchemeFile`), indicating duplication worth consolidating.

## `sources/desktop/plasma-workspace/libklookandfeel/klookandfeel.h`
- **Purpose:** Public API declaration for color scheme helper utilities.
- **Important symbols/configuration:** `KLookAndFeel` gadget, `Variant` enum exposed via `Q_ENUM`, two static query methods.
- **Dependencies:** Qt meta-object (`Q_GADGET`), `KPackage::Package`.
- **Integration role:** Lightweight public interface for consumers without requiring manager object lifecycle.
- **Risks:** Small surface; main risk is behavioral dependency on heuristic resolution in `.cpp`.
- **Study notes:** No QObject inheritance; intended as stateless utility type.

## `sources/desktop/plasma-workspace/libklookandfeel/klookandfeelmanager.cpp`
- **Purpose:** Core apply/remove engine for global theme (look-and-feel) settings across KDE/Plasma configs and runtime signals.
- **Important symbols/configuration:** `Mode::{Apply,Defaults}` behavior; `packageContents()` feature detection; `save()` and `remove()` orchestration; many `set*` mutators; `writeNewDefaults()` writes `kdedefaults` and optionally reverts live config; optional X11 cursor hot-apply (`applyCursorThemeX11`); DBus notifications (`PlasmaShell`, `KWin`, `KDEPlatformTheme`).
- **Dependencies:** KDE config stack (`KConfig`, `KSharedConfig`), KPackage loader, KIO launcher job, KIconLoader, DBus, Qt style factory, X11/Xcursor/Xfixes conditionally, internal `colorsapplicator`, `kcms-common_p`, `krdb`.
- **Integration role:** Bridge between package contents and system state updates; central side-effect point for theme application/removal.
- **Risks:** High side-effect complexity (many configs + DBus); duplicated color-scheme resolver; removal paths can delete user assets recursively; X11-specific cursor path recursion/depth safeguards but still environment-sensitive.
- **Study notes:** `m_mode` cleanly separates “set defaults only” vs “apply now”; runtime lock state fetched asynchronously from PlasmaShell.

## `sources/desktop/plasma-workspace/libklookandfeel/klookandfeelmanager.h`
- **Purpose:** Public class contract for look-and-feel management.
- **Important symbols/configuration:** `ContentFlags` bitmask taxonomy (`AppearanceSettings`, `LayoutSettings`, `KWinSettings`, `AllSettings`), `save/remove/packageContents`, per-setting mutators, change signals.
- **Dependencies:** `QObject`, KDE config and package/service headers.
- **Integration role:** API used by KCM/tools to inspect package capabilities and apply selected subsets.
- **Risks:** Declares `setSmallFont` but implementation file shows `setSmallestReadableFont` and no visible `setSmallFont` body in provided source; potential API/implementation mismatch.
- **Study notes:** Bit layout leaves deliberate gaps and grouped masks for selective apply/remove workflows.

## `sources/desktop/plasma-workspace/libklookandfeel/klookandfeelmanifest.cpp`
- **Purpose:** Snapshot current system theme settings and serialize a new Look-and-Feel package to disk.
- **Important symbols/configuration:** `snapshot()` reads multiple config files + DBus `dumpCurrentLayoutJS`; `write()` pipeline: metadata, previews, defaults, layout; metadata schema uses `KPackageStructure=Plasma/LookAndFeel`.
- **Dependencies:** Qt JSON/IO/image APIs, DBus, KDE config APIs.
- **Integration role:** Content producer counterpart to manager: creates package artifacts that manager later consumes.
- **Risks:** Key-name inconsistency risk (`snapshot` reads `TabBox/DesktopLayout`; `writeDefaults` writes `kwinrc/DesktopSwitcher/LayoutName`); typo in warning text (`previw`); file write failures only logged.
- **Study notes:** Preview generation stores both full JPEG and 512px PNG thumbnail, indicating expected package preview conventions.

## `sources/desktop/plasma-workspace/libklookandfeel/klookandfeelmanifest.h`
- **Purpose:** Data model + serialization interface for Look-and-Feel manifest/package creation.
- **Important symbols/configuration:** Full getter/setter set for theme components, `snapshot()`, `write()`, private `writeMetaData/writeDefaults/writeLayout/writePreview`.
- **Dependencies:** Qt strings/dirs, KPackage include (not heavily used in header logic).
- **Integration role:** Public authoring API for exporting current or custom theme bundle.
- **Risks:** Many mutable string fields with minimal validation; correctness depends on caller-populated values.
- **Study notes:** Clear separation between capture (`snapshot`) and emit (`write`) supports editor/export tooling flows.

