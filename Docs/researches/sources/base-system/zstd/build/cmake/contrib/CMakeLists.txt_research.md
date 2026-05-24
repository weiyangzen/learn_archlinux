# Research: sources/base-system/zstd/build/cmake/contrib/CMakeLists.txt

Source group: `group-009537-415994925cbe`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/zstd/build/cmake/contrib/CMakeLists.txt`

### Purpose
Defines the CMake project for zstd “contrib” components and wires their builds into the overall CMake tree.

### Important symbols / configuration
- `project(contrib)`: names this CMake subproject.
- `add_subdirectory(pzstd)`: includes/builds the `pzstd` contrib module.
- `add_subdirectory(gen_html)`: includes/builds the `gen_html` contrib module.
- Header comments indicate dual licensing context (BSD-style + GPLv2) for this source tree.

### Dependencies
- Requires the subdirectories `pzstd` and `gen_html` to exist and contain valid `CMakeLists.txt`.
- Depends on parent zstd CMake invocation to include this contrib directory when desired.

### Integration role
Acts as a thin aggregation layer: it does not define targets itself, but delegates to child contrib modules so they participate in the build graph.

### Risks
- Missing/renamed subdirectories would break configure time.
- If contrib modules are optional in some environments, unconditional `add_subdirectory(...)` could cause portability/build issues unless guarded at a higher level.
- License-sensitive downstream packaging may need to track contrib outputs separately due to dual-license notice.

### Study notes
- Next step is to inspect `contrib/pzstd/CMakeLists.txt` and `contrib/gen_html/CMakeLists.txt` for actual targets, options, and install behavior.
- Check parent CMake files to see whether this contrib folder is always included or controlled by a build option.

