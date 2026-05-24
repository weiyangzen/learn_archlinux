# Research: sources/graphics/mesa/src/gallium/drivers/nouveau/nvc0/qmda0c0.c

Source group: `group-021090-e60676e9e5b3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/gallium/drivers/nouveau/nvc0/qmda0c0.c`

**Purpose**
- Implements `NVA0C0QmdDump_V00_06(uint32_t *qmd)`, a field-by-field dumper for QMD layout `NVA0C0/QMDV00_06`.
- Used for decode/inspection of compute queue metadata, not for scheduling logic itself.

**Important symbols / configuration**
- Local macro aliases:
  - `NVA0C0_QMDV00_06_VAL` -> value print/extract
  - `NVA0C0_QMDV00_06_DEF` -> enum/bitfield decode
  - `NVA0C0_QMDV00_06_IDX` -> indexed field decode
- Dumps major execution controls: cache invalidation flags, membar types, CTA raster/thread dimensions, shared memory size, register count, local memory sizes, barrier count, SASS/QMD version.
- Semaphore/release signaling coverage: `SEMAPHORE_RELEASE_ENABLE{0,1}`, `RELEASE{0,1}_*` (address, reduction op/format/enable, payload).
- Constant buffer handling uses two loops over 8 entries (`VALID`, addr, invalidate, size).
- Many `QMD_RESERVED_*`/`QMD_SPARE_*` fields are still printed (good for raw reverse-debug visibility).

**Dependencies**
- `qmd.h` (generic NVQMD helper macros/API).
- `cla0c0qmd.h` (chip/version-specific field definitions and enums).
- Requires valid pointer to a correctly-sized QMD word array.

**Integration role**
- Debug/introspection utility in nouveau nvc0 Gallium compute path.
- Bridges raw QMD memory and human-readable logs when validating command submission or diagnosing firmware/hardware behavior.

**Risks**
- Strong coupling to exact QMD version (`V00_06`): wrong struct version yields misleading dumps.
- Reserved/spare fields may change semantics on later chips; output can be misinterpreted if reused outside intended class.
- No local validation/null checks; caller must guarantee buffer validity.

**Study notes**
- Treat this as a canonical “schema walk” for A0C0-era QMD.
- Compare with later `c0c0`/`c3c0` dumpers to track feature evolution (queueing, SM config, program address model).

---

## `sources/graphics/mesa/src/gallium/drivers/nouveau/nvc0/qmdc0c0.c`

**Purpose**
- Implements `NVC0C0QmdDump_V02_01(uint32_t *qmd)` for QMD version `NVC0C0/QMDV02_01`.
- Decodes a richer queue-oriented QMD format than `V00_06`.

**Important symbols / configuration**
- Macro layer mirrors other dumpers: `*_VAL`, `*_DEF`, `*_IDX`.
- New queue/scheduler-centric fields include:
  - Ring/circular queue pointers/sizes (`OUTER_*`, `INNER_*`, `CIRCULAR_QUEUE_*`)
  - Dependency scheduling (`DEPENDENT_QMD_*`, `DEPENDENT_QMD_POINTER`)
  - CTA sequencing/coalescing knobs (`SEQUENTIALLY_RUN_CTAS`, `COALESCE_WAITING_PERIOD`)
  - SM masking (`SM_DISABLE_MASK_{LOWER,UPPER}`)
- Keeps standard compute controls: cache invalidates, membars, CTA dimensions, constant buffers (8 entries), release semaphore payloads, register/local memory metadata.
- Includes hardware-only state dumps (`HW_ONLY_*`) for deep diagnostics.

**Dependencies**
- `qmd.h`
- `clc0c0qmd.h` (field map for `V02_01`)

**Integration role**
- Main decode path for this hardware class’s compute QMDs during tracing/debug.
- Useful in confirming how scheduler/dependency and queue plumbing are encoded at submission time.

**Risks**
- Hardware-only fields can look meaningful but are often runtime-owned; avoid using dumps as software-controlled truth there.
- Field naming similarity across versions can hide subtle encoding differences (e.g., shifted sizes).
- Same caller-side safety assumptions as other dumpers (no bounds/NULL checks).

**Study notes**
- `CONSTANT_BUFFER_SIZE_SHIFTED4` indicates encoded-size representation differs from older dumper (`SIZE` vs shifted).
- Good anchor file to understand transition from simple grid-launch metadata to queue-linked QMD workflows.

---

## `sources/graphics/mesa/src/gallium/drivers/nouveau/nvc0/qmdc3c0.c`

**Purpose**
- Implements `NVC3C0QmdDump_V02_02(uint32_t *qmd)`, next-generation QMD decoder closely related to `V02_01` with added SM/shared-memory controls.

**Important symbols / configuration**
- Same NVQMD macro pattern for extraction/enum decoding/indexed fields.
- Retains queue/dependency/synchronization structure from `c0c0` dumper.
- Notable `V02_02` additions/changes visible in dump list:
  - Shared memory config bounds/target: `MIN_SM_CONFIG_SHARED_MEM_SIZE`, `MAX_SM_CONFIG_SHARED_MEM_SIZE`, `TARGET_SM_CONFIG_SHARED_MEM_SIZE`
  - `REGISTER_COUNT_V`, `FREE_CTA_SLOTS_EMPTY_SM`
  - Explicit `PROGRAM_ADDRESS_{LOWER,UPPER}` fields (in addition to `PROGRAM_OFFSET`)
- Preserves 8-entry constant buffer loops and release reduction configuration.

**Dependencies**
- `qmd.h`
- `clc3c0qmd.h` (versioned field schema for `V02_02`)

**Integration role**
- Debug decoder for newer chip class QMD layout, enabling side-by-side validation against `c0c0` behavior while accommodating new occupancy/shared-mem tuning controls.

**Risks**
- Near-duplicate structure with `qmdc0c0.c` can invite copy/paste maintenance drift when specs evolve.
- Mixed use of offset and absolute program address fields may confuse debugging unless caller knows which path is active.
- As with others, correctness depends entirely on matching QMD binary layout version.

**Study notes**
- Best studied as a delta against `qmdc0c0.c`: same skeleton, incremental architecture features.
- Presence of min/max/target shared-mem config fields suggests tighter occupancy/resource negotiation in this generation.

