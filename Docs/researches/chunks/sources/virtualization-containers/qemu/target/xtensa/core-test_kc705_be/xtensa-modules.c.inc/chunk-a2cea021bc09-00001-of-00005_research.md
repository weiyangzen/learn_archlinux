## CHUNK Notes: `sources/virtualization-containers/qemu/target/xtensa/core-test_kc705_be/xtensa-modules.c.inc` (bytes 0–262144)

### Purpose
- Configuration-specific Xtensa ISA metadata and bitfield logic for the `core-test_kc705_be` core.
- Defines architectural register/state inventories plus a very large set of instruction field extract/set helpers.
- Acts as low-level decode/encode plumbing for Xtensa instruction formats (`inst`, `inst16a`, `inst16b`, `ae_slot0`, `ae_slot1`).

### Important symbols/configuration seen in this chunk
- `sysregs[]` (`xtensa_sysreg_internal`): named special/user registers with numeric IDs and bank flag.
- `NUM_SYSREGS 78`, `MAX_SPECIAL_REG 245`, `MAX_USER_REG 247`.
- `states[]` (`xtensa_state_internal`): processor state descriptors with widths and flags.
- `NUM_STATES 89`.
- `enum xtensa_state_id`: stable IDs matching `states[]` order.
- Many `Field_*_get` / `Field_*_set` functions:
  - Generic fields (`t`, `s`, `r`, `op0/op1/op2`, immediates, offsets, etc.).
  - AE/TIE-specific fields (`ae_*`, many `ftsf*` synthetic fields).
  - Slot-specific variants for different encoding spaces.
- `Implicit_Field_*_get` helpers returning constants (`ar0/ar4/...`, `mr0...`, etc.).
- `enum xtensa_field_id` starts in this chunk and is very large; chunk ends mid-enum.

### Dependencies
- Headers: `xtensa-isa.h`, `xtensa-isa-internal.h`.
- Types/macros used from those headers:
  - `xtensa_insnbuf`, `uint32`
  - `xtensa_sysreg_internal`, `xtensa_state_internal`
  - state flags like `XTENSA_STATE_IS_SHARED_OR`, `XTENSA_STATE_IS_EXPORTED`
  - `ATTRIBUTE_UNUSED`.

### Integration role
- This `.inc` file is intended to be included by Xtensa ISA runtime/decoder code, not standalone.
- Provides core-specific tables and bit manipulation primitives that higher-level decode/encode machinery can bind through field/state IDs.
- Name/location strongly indicate generated per-core artifacts for QEMU Xtensa target variants.

### Risks / maintenance concerns
- Extremely repetitive bit packing code; manual edits are error-prone.
- Likely generated source: hand changes risk being overwritten by regeneration.
- Correctness depends on exact bit positions/masks and slot variants; small mistakes can silently misdecode instructions.
- Register aliases (same numeric register ID with different bank flag) require careful handling by consumers.

### Study notes
- Treat this file as data+mechanical helpers, not hand-authored logic.
- For understanding behavior, track:
  - `enum xtensa_field_id` ↔ field accessor mapping tables (likely later in file/other chunks).
  - `enum xtensa_state_id` ↔ `states[]` ordering invariants.
- When debugging decode issues, verify mask/shift symmetry between each `*_get` and `*_set` pair first.
