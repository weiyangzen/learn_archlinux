# Research: sources/base-system/attr/man/man3/attr_multi.3

## Purpose
Manual page for batched attribute operations via `attr_multi`/`attr_multif`, allowing multiple get/set/remove sub-operations in a single call.

## Important Symbols/Config
- Prototypes:
  - `int attr_multi(const char *path, attr_multiop_t *oplist, int count, int flags);`
  - `int attr_multif(int fd, attr_multiop_t *oplist, int count, int flags);`
- Header: `#include <attr/attributes.h>`
- Core structure: `attr_multiop_t`
  - `am_opcode` (`ATTR_OP_GET`, `ATTR_OP_SET`, `ATTR_OP_REMOVE`)
  - `am_error` per-suboperation errno output
  - `am_attrname`, `am_attrvalue`, `am_length`, `am_flags`
- Sub-op flag behavior:
  - `ATTR_ROOT` for namespace selection
  - `ATTR_CREATE`/`ATTR_REPLACE` semantics for `ATTR_OP_SET` (mutually exclusive)
- Top-level `flags` parameter:
  - Only controls symlink traversal (`ATTR_DONTFOLLOW`) for path variant
  - Other bits in top-level flags are invalid
- Diagnostics split:
  - Function return/`errno`: call-level status
  - `am_error`: individual sub-op result

## Dependencies
- Same extended-attribute substrate as single-op APIs.
- Caller must construct/own valid `oplist` buffers and correctly interpret dual-level errors.

## Integration Role
Optimization and control primitive for workflows that need multiple attribute mutations/queries with reduced syscall overhead and centralized result collection.

## Risks
- Easy to misread success: `attr_multi` may succeed while individual sub-ops fail (`am_error` non-zero).
- Confusion between top-level `flags` and per-op `am_flags` can cause invalid argument failures or wrong behavior.
- Mixed-op batches may complicate rollback/consistency strategy in higher-level code.

## Study Notes
- Error model is the key complexity; robust consumers must always iterate all entries and inspect `am_error`.
- For simple one-off changes, single-op APIs may be clearer despite extra calls.
