# Research: sources/desktop/qtbase/mkspecs/macx-clang/Info.plist.disable_highdpi

Source group: `group-013826-9eaf1556bdb3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/mkspecs/macx-clang/Info.plist.app`

- **Purpose**: Template `Info.plist` for macOS app bundles produced by Qt/qmake under `macx-clang`.
- **Important symbols/config**:
  - `CFBundleExecutable=${EXECUTABLE_NAME}`
  - `CFBundleIdentifier=${PRODUCT_BUNDLE_IDENTIFIER}`
  - `CFBundleIconFile=${ASSETCATALOG_COMPILER_APPICON_NAME}`
  - `LSMinimumSystemVersion=${MACOSX_DEPLOYMENT_TARGET}`
  - `CFBundleSignature=${QMAKE_PKGINFO_TYPEINFO}`
  - `NSPrincipalClass=NSApplication`
  - `NSSupportsAutomaticGraphicsSwitching=true`
  - `CFBundleAllowMixedLocalizations=true`
- **Dependencies**: Relies on qmake/Xcode-provided substitution variables and macOS bundle metadata conventions.
- **Integration role**: Defines runtime-visible app identity/capabilities in generated `.app` bundles for Qt macOS targets.
- **Risks**:
  - Missing/incorrect substitution vars can produce invalid bundle metadata.
  - Deployment target mismatch can block launch on intended macOS versions.
  - Icon variable unset can degrade app packaging/presentation.
- **Study notes**: This is generated-template style; edits are typically overridden by build tooling.

---

### `sources/desktop/qtbase/mkspecs/macx-clang/Info.plist.dSYM.in`

- **Purpose**: Input template for dSYM bundle `Info.plist` metadata.
- **Important symbols/config**:
  - `CFBundleIdentifier=com.apple.xcode.dsym.$${BUNDLEIDENTIFIER}`
  - `CFBundlePackageType=dSYM`
  - Optional version keys inside qmake condition:
    - `!!IF !isEmpty(VERSION)` then set `CFBundleShortVersionString` and `CFBundleVersion` from `$${VER_MAJ}`, `$${VER_MIN}`, `$${VER_PAT}`.
- **Dependencies**: qmake template/preprocessor syntax (`!!IF`, `$${...}`) and version variables from build config.
- **Integration role**: Ensures debug symbol bundles carry consistent identification/versioning for tooling (Xcode/debuggers/crash symbolication workflows).
- **Risks**:
  - If `VERSION` is empty, no version keys are emitted (may reduce traceability).
  - Escaped quotes indicate this is a processed input file; incorrect preprocessing could break plist validity.
- **Study notes**: Distinct from app/framework plists; only for debug symbol package metadata.

---

### `sources/desktop/qtbase/mkspecs/macx-clang/Info.plist.disable_highdpi`

- **Purpose**: Minimal plist snippet to disable HiDPI behavior.
- **Important symbols/config**:
  - `NSHighResolutionCapable=NO` (string form).
- **Dependencies**: macOS app bundle key interpretation for Retina/HiDPI capability.
- **Integration role**: Opt-out switch likely used for compatibility scenarios where high-resolution rendering causes issues.
- **Risks**:
  - Reduced visual quality on Retina displays.
  - Potential ambiguity since value is string `"NO"` rather than boolean `<false/>` (behavior may still work but is stylistically older).
- **Study notes**: Extremely narrow override file; likely selected conditionally by build config.

---

### `sources/desktop/qtbase/mkspecs/macx-clang/Info.plist.lib`

- **Purpose**: Template `Info.plist` for macOS framework/library bundles.
- **Important symbols/config**:
  - `CFBundlePackageType=FMWK`
  - `CFBundleExecutable=${EXECUTABLE_NAME}`
  - `CFBundleIdentifier=${PRODUCT_BUNDLE_IDENTIFIER}`
  - Versioning:
    - `CFBundleShortVersionString=${QMAKE_SHORT_VERSION}`
    - `CFBundleVersion=${QMAKE_FULL_VERSION}`
  - `CFBundleSignature=${QMAKE_PKGINFO_TYPEINFO}`
- **Dependencies**: qmake-generated version/id/signature variables; macOS framework metadata schema.
- **Integration role**: Supplies framework identity/version metadata consumed by loader/tooling and packaging.
- **Risks**:
  - Version variable inconsistencies can cause framework update/distribution confusion.
  - Bundle identifier collisions across frameworks can create runtime/package conflicts.
- **Study notes**: Comment explicitly warns against manual edits; expected to be generated/managed by qmake.

---

### `sources/desktop/qtbase/mkspecs/macx-clang/qmake.conf`

- **Purpose**: qmake mkspec configuration for Clang on macOS (`macx-clang`).
- **Important symbols/config**:
  - X11/XQuartz-related defaults:
    - `QMAKE_LIBS_X11 = -lX11 -lXext -lm`
    - `QMAKE_LIBDIR_X11 = /opt/X11/lib`
    - `QMAKE_INCDIR_X11 = /opt/X11/include`
  - Includes common spec fragments:
    - `../common/macx.conf`
    - `../common/gcc-base-mac.conf`
    - `../common/clang.conf`
    - `../common/clang-mac.conf`
  - `load(qt_config)`
  - Embedded guidance for enabling xcb QPA with `pkg-config`, and explicit note: Cocoa/X11 conflicts imply OpenGL not supported in that mode.
- **Dependencies**: qmake include/load system, Qt configure options, optional XQuartz/pkg-config environment.
- **Integration role**: Central spec entry wiring macOS+clang build flags and inherited toolchain/platform behavior.
- **Risks**:
  - Hardcoded `/opt/X11` paths may fail on nonstandard XQuartz installs.
  - Incorrect pkg-config setup can silently break xcb/X11 feature detection.
  - Misreading the OpenGL caveat can lead to unsupported build combinations.
- **Study notes**: This file is mostly composition plus targeted X11 guidance; most behavior comes from included common `.conf` files.

---

### `sources/desktop/qtbase/mkspecs/macx-clang/qplatformdefs.h`

- **Purpose**: Platform defs shim for `macx-clang`.
- **Important symbols/config**:
  - Single include: `#include "../common/mac/qplatformdefs.h"`.
- **Dependencies**: Shared mac platform definitions under `mkspecs/common/mac`.
- **Integration role**: Keeps clang-specific mkspec aligned with common macOS low-level platform macro/type definitions without duplication.
- **Risks**:
  - Changes in shared `common/mac/qplatformdefs.h` propagate here automatically; breakage would affect all dependent mkspecs.
- **Study notes**: Pure indirection file; no local overrides.

