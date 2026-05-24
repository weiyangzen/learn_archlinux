# Research: sources/base-system/lvm2/lib/properties/prop_common.c

Source group: `group-003826-dc1cdc9a8a3f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/lvm2/lib/properties/prop_common.c`
- **Purpose:** Implements shared runtime logic for property lookup, validation, get/set dispatch, and default “not implemented” handlers.
- **Important symbols/configuration:**  
  - `prop_not_implemented_get` / `prop_not_implemented_set`: standardized `ENOSYS` fallback callbacks.  
  - `prop_get_property(...)`: scans property table by `id`, checks `type` bitmask compatibility, copies descriptor into caller `prop`, then runs `get`.  
  - `prop_set_property(...)`: same lookup flow, additionally enforces `is_settable`, copies incoming value into table entry (`p->value`), then runs `set`.
- **Dependencies:**  
  - `struct lvm_property_type` contract from `prop_common.h`.  
  - `log_errno(...)`, `EINVAL`, `ENOSYS`, `strcmp` from LVM/common libc headers.
- **Integration role:** Central helper used by higher-level LVM components that expose object properties through descriptor arrays terminated by empty `id`.
- **Risks/edge cases:**  
  - Linear lookup (`while (p->id[0])`) is O(n) per access.  
  - `prop_set_property` mutates the descriptor entry (`p->value`) before callback; shared/static tables could be sensitive under concurrency/reentrancy.  
  - Correctness depends on table sentinel (`id[0] == '\0'`) and consistent `type` flags.
- **Study notes:** Track where property tables are defined and whether they are per-call/per-thread or shared static data; that determines if `p->value` mutation is safe.

### FILE: `sources/base-system/lvm2/lib/properties/prop_common.h`
- **Purpose:** Defines the generic property descriptor ABI and macro framework for generating get/set helpers and table entries.
- **Important symbols/configuration:**  
  - `struct lvm_property_type`: includes type mask, string id, mutability/type flags, value union, and `get`/`set` function pointers.  
  - Getter/setter helper macros: `GET_NUM_PROPERTY_FN`, `SET_NUM_PROPERTY_FN`, `SET_NUM_PROPERTY`, `GET_SNUM_PROPERTY_FN`, `GET_STR_PROPERTY_FN`.  
  - Field-type constants: `STR`, `NUM`, `BIN`, `SIZ`, `PCT`, `TIM`, `SNUM`, `STR_LIST`.  
  - `FIELD(...)` macro: builds a descriptor initializer, infers boolean flags from `field_type`, binds `_id_get`/`_id_set`.
- **Dependencies:**  
  - `<stdint.h>` for integer widths.  
  - Consumers must provide matching `_id_get`/`_id_set` symbols expected by `FIELD`.
- **Integration role:** Shared schema for property/reporting metadata across LVM code; comments indicate linkage to reporting field definitions and `-o` selectable field IDs.
- **Risks/edge cases:**  
  - Macro-heavy API can hide type mismatches until compile time and can be hard to debug.  
  - `FIELD` always references `_id_set` even if non-modifiable; build depends on availability of that symbol strategy in surrounding code.  
  - Flag correctness (`is_string`, `is_integer`, `is_signed`) is derived from `field_type`; wrong `field_type` causes silent semantic mismatch.
- **Study notes:** Verify how non-settable fields satisfy `_id_set` linkage, and audit property table endings/sentinels plus `type` mask conventions to avoid runtime `EINVAL`.

