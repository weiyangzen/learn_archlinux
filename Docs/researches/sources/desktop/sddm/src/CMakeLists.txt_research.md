# Research: sources/desktop/sddm/src/CMakeLists.txt

Source group: `group-017534-3da73cbe319a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/sddm/src/CMakeLists.txt`

**Purpose**
- Top-level `src` build orchestration entry for this part of SDDM.
- Generates a configured header, then delegates build setup to core subcomponents.

**Important symbols / configuration**
- `configure_file("common/Constants.h.in" "common/Constants.h" IMMEDIATE @ONLY)`
  - Produces `common/Constants.h` from template `common/Constants.h.in`.
  - `@ONLY` means only `@VAR@`-style substitutions are processed (not `${VAR}`).
  - `IMMEDIATE` indicates configure-time generation behavior.
- `add_subdirectory(daemon)`
- `add_subdirectory(greeter)`
- `add_subdirectory(helper)`

**Dependencies**
- Requires `common/Constants.h.in` to exist and contain expected configure-time placeholders.
- Assumes each listed subdirectory has its own valid `CMakeLists.txt`.

**Integration role**
- Acts as the boundary between shared config generation (`Constants.h`) and component-specific build logic.
- Establishes build order context so daemon/greeter/helper can consume shared generated constants.

**Risks**
- Missing or malformed template variables in `Constants.h.in` can silently produce incorrect constants.
- If subdirectories expect generated header include paths but parent scope does not export/include correctly elsewhere, downstream compile failures may appear in child targets.
- Future component additions may be missed if not added here.

**Study notes**
- Next useful inspection points:
  1. `common/Constants.h.in` to see what build-time values are injected.
  2. `src/daemon/CMakeLists.txt`, `src/greeter/CMakeLists.txt`, `src/helper/CMakeLists.txt` for target linkage and include propagation.
  3. Parent CMake scope to confirm variables used by `configure_file` are defined before this file is processed.

