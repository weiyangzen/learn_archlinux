# Research: `sources/base-system/bash/unwind_prot.c`

## Purpose
Implements Bash’s internal unwind-protect stack: a lightweight cleanup/rollback mechanism for restoring state and running deferred cleanup functions when control exits a region non-locally.

## Important symbols and config
- Core data model:
  - `UNWIND_ELT` stack node union with `cleanup` function pointer, generic arg, and inline saved-variable payload.
  - `SAVED_VAR` captures pointer, size, and byte-copy of original value.
- Stack operations:
  - Frame markers: `begin_unwind_frame`, `discard_unwind_frame`, `run_unwind_frame` (tag-based boundaries).
  - Entry ops: `add_unwind_protect`, `remove_unwind_protect`, `run_unwind_protects`, `clear_unwind_protect_list`.
  - Queries: `have_unwind_protects`, `unwind_protect_tag_on_stack`.
- Variable restoration path:
  - `unwind_protect_mem` stores raw bytes and restores via `restore_variable`.
- Allocation strategy:
  - Uses object cache (`ocache`) for fixed-size elements (`uwcache`, `UWCACHESIZE=128`).
  - Uses direct `xmalloc` for oversized variable-snapshot nodes.

## Dependencies
- Depends on shell utility layers: `ocache`, `general` (copy/string helpers), error logging, signal/quit context where unwinding is used.
- API consumed by parser/executor/builtins needing scoped state rollback.

## Integration role
- Provides exception-like cleanup semantics in C around longjmp-heavy control flow.
- Central for safe restoration of mutable globals and temporary context during parser/executor transitions.

## Risks and edge cases
- Tag mismatches produce warnings (`frame not found`) and can leak semantic state if frames are not paired correctly.
- `unwind_protect_mem` performs raw byte copies; unsafe for resources requiring deep-copy/destructor semantics unless caller uses explicit cleanup callbacks.
- Mixed allocators (cache vs heap for large snapshots) require strict free-path correctness.

## Study notes
- Prefer explicit cleanup callbacks for complex ownership; reserve `unwind_protect_mem` for POD-like variables.
- When tracing a state leak, verify frame push/pop symmetry before inspecting individual cleanup functions.
