# Research: sources/desktop/qtbase/src/plugins/platforms/eglfs/deviceintegration/CMakeLists.txt

Source group: `group-014564-8a5e37957133`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/eglfs/deviceintegration/CMakeLists.txt`

### Purpose
Top-level build switchboard for EGLFS device-integration plugins in Qt Base.  
It conditionally includes platform/backend-specific subdirectories based on Qt feature flags.

### Important Symbols / Configuration
- `QT_FEATURE_eglfs_x11` → `eglfs_x11`
- `QT_FEATURE_eglfs_egldevice OR QT_FEATURE_eglfs_gbm` → `eglfs_kms_support`
- `QT_FEATURE_eglfs_gbm` → `eglfs_kms`
- `QT_FEATURE_eglfs_egldevice` → `eglfs_kms_egldevice`
- `QT_FEATURE_eglfs_mali` → `eglfs_mali`
- `QT_FEATURE_eglfs_viv` → `eglfs_viv`
- `QT_FEATURE_eglfs_viv_wl` → `eglfs_viv_wl`
- `QT_FEATURE_eglfs_openwfd` → `eglfs_openwfd`
- `QT_FEATURE_opengl` → `eglfs_emu`
- Disabled (commented with `TODO: QTBUG-112769`):
  - `eglfs_kms_vsp2` (`QT_FEATURE_eglfs_vsp2`)
  - `eglfs_brcm` (`QT_FEATURE_eglfs_brcm`)
  - `eglfs_rcar` (`QT_FEATURE_eglfs_rcar`)

### Dependencies
- Depends on Qt’s feature-detection/config system (`QT_FEATURE_*`) being set before this file is evaluated.
- Depends on existence and correctness of each referenced subdirectory/module.
- `eglfs_emu` additionally depends on `QT_FEATURE_opengl`.

### Integration Role
Acts as the composition layer for EGLFS device backends during configure/build time:
- Selects which backend plugins are compiled into the platform plugin set.
- Encodes compatibility/availability policy via feature gates.
- Centralizes per-device backend inclusion without hardwiring all backends.

### Risks
- Feature flag misconfiguration can silently omit required backend plugins.
- Commented-out backends indicate known incomplete/disabled paths; enabling related features won’t currently build those integrations.
- OR condition for `eglfs_kms_support` means shared KMS support builds under multiple backend modes; changes there can affect both GBM and EGLDevice paths.

### Study Notes
- Cross-check where each `QT_FEATURE_eglfs_*` is defined (Qt configure/CMake feature files) to understand activation conditions.
- Follow into `eglfs_kms_support`, `eglfs_kms`, and `eglfs_kms_egldevice` for how shared vs specific KMS logic is split.
- Track `QTBUG-112769` status before assuming vsp2/brcm/rcar support availability.

