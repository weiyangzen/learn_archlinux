# Research: sources/multimedia/sof/src/include/README.md

Source group: `group-025854-a55e6a602528`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/sof/src/include/README.md`

### Purpose
Documents SOF header organization and an ongoing refactor to decouple RTOS-specific headers from common/project-wide headers.

### Important symbols / configuration
- Legacy mandatory include paths:
  1. `src/include` (mixed common + RTOS APIs, drivers, libs, IPC, debug, audio)
  2. `$PLATFORM` (platform IP config/drivers)
  3. `$ARCH` (DSP architecture definitions)
- New RTOS-specific include roots:
  - `xtos/include`
  - `zephyr/include`
- Planned include migration example:
  - From `#include <sof/spinlock.h>`
  - To `#include <rtos/spinlock.h>`

### Dependencies and coupling
- Current coupling called out explicitly:
  - SOF logic is coupled with Xtensa `xtos`/HAL and SOF RTOS logic.
- Header layout reflects this coupling via mixed top-level includes.

### Integration role
- Acts as design guidance for include-path cleanup and boundary enforcement.
- Supports multi-RTOS development by separating RTOS-specific headers from common structures.
- Helps developers identify RTOS usage at include-site level and avoid cross-RTOS header leakage.

### Risks
- Transition period may cause include-path churn and broken includes.
- Ambiguity around what is “common” vs “RTOS-specific” can lead to misplaced headers.
- Incomplete migration could preserve hidden coupling and inconsistent conventions.

### Study notes
- This is architectural intent documentation, not implementation detail.
- Useful for reviewing include violations during refactors (e.g., `sof/*` vs `rtos/*` ownership).
- Track whether build systems and include search paths are updated consistently with this direction.

