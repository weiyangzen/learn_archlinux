# Research: sources/base-system/bash/examples/loadables/ocut.c

## Purpose
Older `cut`/`lcut` implementation retained as alternate sample; similar feature set but different array output semantics.

## Important Symbols/Config
- Shares parsing model (`cutpos`, `cutop`, `getlist`) with older assignment behavior.
- In `lcut` array mode, selected fields are bound as separate array elements rather than a single reconstructed line string.
- `cutline` normalizes to execution status, not per-line assignment count.

## Dependencies
- Same core dependencies as `cut.c`: stream helpers, multibyte utilities, Bash array APIs.

## Integration Role
Historical/compatibility reference that helps explain evolution to current `cut.c` behavior.

## Risks
- Semantics differ from `cut.c`, creating confusion if both are compiled/loaded.
- Duplicate maintenance burden for near-identical logic.

## Study Notes
Compare directly with `cut.c` to understand changed assignment contracts.
