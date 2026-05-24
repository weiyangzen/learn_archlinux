# Research: sources/virtualization-containers/qemu/tests/tcg/mips64el/Makefile.target

Source group: `group-036962-e0677c7fe1e2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/tests/tcg/mips64el/Makefile.target`

### Purpose
Defines the TCG test-target make fragment for **MIPS64 little-endian** and delegates almost all behavior to the shared `mips64` test makefile.

### Important symbols / configuration
- `include $(SRC_PATH)/tests/tcg/mips64/Makefile.target`
  - Reuses the `mips64` target definitions.
  - Relies on `SRC_PATH` being set by the parent build system (`tests/tcg/Makefile.target` include chain).
- Header comments indicate scope and intent:
  - “MIPS64 little-endian - included from tests/tcg/Makefile.target”
  - SPDX: `GPL-2.0-or-later`

### Dependencies
- Direct dependency:
  - `$(SRC_PATH)/tests/tcg/mips64/Makefile.target`
- Indirect dependency:
  - Parent include context from `tests/tcg/Makefile.target` that must define `SRC_PATH` and invoke this target file.

### Integration role
Acts as a thin architecture-variant adapter in QEMU’s TCG test build layout:
- Provides a dedicated per-target path (`mips64el`) for build-system target selection.
- Avoids duplication by inheriting common `mips64` test rules/config.

### Risks
- If little-endian-specific behavior is needed, this file currently provides no override hooks itself (only pure include).
- Build break risk if `SRC_PATH` is unset/mis-set or if shared `mips64` makefile path changes.

### Study notes
- For endian-specific test differences, inspect:
  - `tests/tcg/mips64/Makefile.target` (shared logic)
  - Parent dispatcher in `tests/tcg/Makefile.target` (target selection and variable setup).

