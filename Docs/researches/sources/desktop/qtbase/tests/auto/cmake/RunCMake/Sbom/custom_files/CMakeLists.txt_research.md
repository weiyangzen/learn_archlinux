# Research: sources/desktop/qtbase/tests/auto/cmake/RunCMake/Sbom/custom_files/CMakeLists.txt

Source group: `group-014909-0fc4195192f7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/cmake/RunCMake/Sbom/custom_files/CMakeLists.txt`

**Purpose**
- Defines a CMake test scenario for Qt’s internal SBOM pipeline, specifically for non-target file registration.
- Exercises two SBOM groups: `RESOURCES` and `CUSTOM`, with explicit install paths and config-specific install path variants.

**Important symbols / configuration**
- File lists:
  - `resource_files` → `sources/res1.txt`
  - `resources_source_files` → `sources/res1_source.txt`
  - `custom_files` → `sources/custom1.txt`
  - `custom_source_files` → `sources/custom1_source.txt`
- Install roots:
  - `resource_install_path = "resources"`
  - `custom_install_path = "custom"`
- SBOM registration:
  - `_qt_internal_add_sbom(ResourceFiles TYPE RESOURCES)`
  - `_qt_internal_sbom_add_files(ResourceFiles ... FILE_TYPE "RESOURCE" ... )`
  - `_qt_internal_add_sbom(CustomFiles TYPE CUSTOM)`
  - `_qt_internal_sbom_add_files(CustomFiles ... FILE_TYPE "CUSTOM" ... )`
- Runtime install rules:
  - `install(FILES ${resource_files} DESTINATION "resources")`
  - `install(FILES ${custom_files} DESTINATION "custom")`

**Dependencies**
- Relies on Qt internal CMake helpers:
  - `_qt_internal_add_sbom`
  - `_qt_internal_sbom_add_files`
- Relies on standard CMake `install(FILES ...)`.
- Assumes `sources/*.txt` test assets exist.

**Integration role**
- Acts as a fixture in `RunCMake/Sbom` tests to verify SBOM metadata capture for plain installed files (not compiled artifacts), including:
  - logical SBOM type (`TYPE`)
  - declared file classification (`FILE_TYPE`)
  - base + debug/release install path metadata.

**Risks / edge cases**
- Likely variable mismatch: `SOURCE_FILES "${resource_source_files}"` references `resource_source_files`, but the variable set is `resources_source_files` (plural).  
  - This may intentionally test missing source-file metadata handling, or may be a fragile typo depending on expected test outcome.
- `*_source_files` are registered in SBOM but not installed, so traceability depends fully on SBOM helper behavior.

**Study notes**
- Distinguish `TYPE` (`RESOURCES`/`CUSTOM`) from `FILE_TYPE` (`RESOURCE`/`CUSTOM`): both are passed and may be validated separately.
- Config-specific keys (`INSTALL_PATH_DEBUG`, `INSTALL_PATH_RELEASE`) are present even though `install()` itself is not config-split here, suggesting SBOM metadata can be richer than install rules alone.

