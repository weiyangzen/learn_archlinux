# Research: sources/multimedia/sof/src/audio/rtnr/rtklib/mt8195/CMakeLists.txt

Source group: `group-025791-77432617a315`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/sof/src/audio/rtnr/rtklib/mt8195/CMakeLists.txt`

### Purpose
Defines four static-library targets expected by the SOF build for MediaTek MT8195 RTK RTNR integration.

### Important Symbols / Configuration
- `sof_add_static_library(SOF_RTK_MA_API libSOF_RTK_MA_API.a)`
- `sof_add_static_library(Suite_MaLtFP libSuite_MaLtFP.a)`
- `sof_add_static_library(Preset libPreset.a)`
- `sof_add_static_library(utils libutils.a)`

Notes:
- Uses `sof_add_static_library` (SOF-specific CMake helper, not standard CMake command).
- Each target maps to a prebuilt `.a` archive filename.

### Dependencies
- Build-system dependency on `sof_add_static_library` macro/function being defined elsewhere in SOF CMake infrastructure.
- Binary artifact dependency on the four `.a` archives being present in expected paths.

### Integration Role
Acts as a thin bridge between vendor-provided/prebuilt RTK libraries and SOF firmware build linkage for MT8195 RTNR path.

### Risks
- Missing archives will likely fail configuration/build/link.
- No versioning or checksum pinning visible here; binary drift or mismatch risk.
- No source fallback; opaque third-party library behavior/debugging limits.
- Target names are generic (`Preset`, `utils`) and may risk naming collisions if scope/isolation is weak elsewhere.

### Study Notes
- Trace `sof_add_static_library` definition to confirm whether it imports prebuilt archives vs builds from sources.
- Confirm where these `.a` files are sourced (manual copy, vendor package, CI artifact).
- Check downstream link order and consumers to understand runtime effect of each archive.

---

## `sources/multimedia/sof/src/audio/rtnr/rtklib/mt8195/README.txt`

### Purpose
Minimal placement instruction for required RTK static libraries.

### Important Symbols / Configuration
Explicit required files:
- `libSOF_RTK_MA_API.a`
- `libSuite_MaLtFP.a`
- `libPreset.a`
- `libutils.a`

### Dependencies
Depends on external availability of these binaries; README implies manual/vendor drop-in workflow.

### Integration Role
Operational guidance companion to `CMakeLists.txt`; documents the expected local artifact set for successful build integration.

### Risks
- Manual “put files here” step is easy to miss in clean environments.
- No source/provenance/version guidance in file; reproducibility and supply-chain auditing are weak.
- No troubleshooting instructions for missing/incorrect binaries.

### Study Notes
- Look for higher-level docs/scripts that automate fetching or validating these libs.
- Add checksum/version metadata in future docs for reproducible builds.

