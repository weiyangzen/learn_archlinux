# Research: sources/multimedia/sof/src/include/sof/audio/cadence/xa_apicmd_standards.h

Source group: `group-025872-c0178d3be2e5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `xa_apicmd_standards.h`
**Purpose**
Defines the generic command/command-type/config-parameter ID space for Cadence XA codec APIs, acting as the control protocol between framework code and codec implementations.

**Important symbols / configuration**
- `enum xa_api_cmd_generic`: lifecycle and I/O control commands (`INIT`, `EXECUTE`, memtab discovery/setup, input/output byte accounting, table pointers).
- `enum xa_cmd_type_generic`: sub-operations for selected commands (e.g., init phases, execute done-query/runtime-init, lib string selectors).
- `enum xa_config_param_generic`: generic stream-position config keys.

**Dependencies**
- No direct includes; assumes shared integer typedefs and callback signature conventions from XA headers/users.

**Integration role**
- Used as `i_cmd` / `i_idx` values in `xa_codec_func_t` calls (from `xa_type_def.h`), so host wrappers, adapters, and codecs must agree on these numeric IDs.

**Risks**
- Numeric ABI contract: changing values/order breaks interoperability.
- `i_idx` reuse across command families means callers must pair `i_cmd` and `i_idx` correctly.
- Sparse/legacy-style constants can invite misuse without validation.

**Study notes**
- Trace a typical sequence: `GET_API_SIZE` → `INIT` phases → memtab queries/setters → `EXECUTE`.
- Confirm how SOF wrappers map these IDs to component state transitions and buffer management.

---

## `xa_error_standards.h`
**Purpose**
Defines a packed XA error-code scheme (severity/class/codec/subcode) and generic fatal API error constants.

**Important symbols / configuration**
- `XA_NO_ERROR`, `XA_FATAL_ERROR`.
- Bit-pack/unpack macros:
  - `XA_ERROR_CODE(severity, class, codec, index)`
  - `XA_ERROR_SEVERITY`, `XA_ERROR_CLASS`, `XA_ERROR_CODEC`, `XA_ERROR_SUBCODE`
- `enum xa_error_severity`, `enum xa_error_class`.
- `XA_CODEC_GENERIC` and generic fatal API errors (`MEM_ALLOC`, `MEM_ALIGN`, invalid cmd/type).

**Dependencies**
- Comment references `xa_type_def.h`; no include in-file, so include order matters in consumers.
- Uses fixed bit layout assumptions for `int` width/sign behavior.

**Integration role**
- Shared error ABI across codec modules and framework: producers encode; callers decode for policy/logging/recovery.

**Risks**
- `xa_severity_fatal = 0xffffffff` with shifts relies on signed integer behavior; portability concerns on nonstandard compilers/widths.
- Only 6 bits of subcode and 5 bits of codec: limited namespace, potential collisions in large ecosystems.
- Mis-decoding if host treats codes as unsigned differently than codec side.

**Study notes**
- Verify how SOF converts XA errors to its internal errno/log levels.
- Check whether downstream codecs define class-specific nonfatal/fatal codes consistently.

---

## `xa_memory_standards.h`
**Purpose**
Declares standard memory taxonomy for XA components: type, priority, and placement bitmasks used during memory negotiation/allocation.

**Important symbols / configuration**
- Alignment sentinel: `XA_MEM_NO_ALIGN`.
- Memory types: `PERSIST`, `SCRATCH`, `INPUT`, `OUTPUT`, `TABLE`, pre-frame types, `AUTO_VAR`.
- Priorities: `ANYWHERE` through `CRITICAL`.
- Placement masks: `FAST_RAM_*`, `INT_RAM_*`, `EXT_RAM_*` plus `DONTCARE` hi/lo.
- PC fallback placement: `XA_PC_RAM_H/L`.

**Dependencies**
- Standalone macros; consumed by memtab-related API commands in `xa_apicmd_standards.h`.

**Integration role**
- Guides allocator decisions when host handles `GET_MEM_INFO_*` and `SET_MEM_PTR` flows for codecs.

**Risks**
- Comments mention 64-bit placement, but constants shown are low-part style masks; host must interpret hi/lo consistently.
- Platform-specific memory topology mismatch can degrade performance or fail allocation.
- `AUTO_VAR` (`0x80`) sits outside contiguous low range; code assuming dense enums can break.

**Study notes**
- Inspect memtab struct definitions elsewhere to see how these fields are stored/transmitted.
- Validate whether SOF platform ports actually honor priority/placement or collapse to generic heaps.

---

## `xa_type_def.h`
**Purpose**
Provides foundational XA typedefs, opaque codec handle type, error type alias, and the core codec function signature.

**Important symbols / configuration**
- Scalar/pointer aliases (`WORD8/16/24/32/40/64`, unsigned variants, floats, `VOID`, flags/loop indices).
- `PLATFORM_INLINE`.
- Opaque handle: `xa_codec_handle_t`.
- Error type: `XA_ERRORCODE`.
- Dispatch signature:
  - `xa_codec_func_t(xa_codec_handle_t, WORD32 i_cmd, WORD32 i_idx, pVOID pv_value)`.

**Dependencies**
- No includes; assumes C compiler primitive type sizes match intended XA ABI.
- Other XA standard headers depend on these aliases semantically.

**Integration role**
- Defines the ABI boundary all XA codec entry points implement.
- Typedefs unify data-model expectations across codec, wrapper, and DSP framework code.

**Risks**
- Several legacy width assumptions are non-portable (`WORD24` as `long`, `WORD40` as `long long` though comments imply 3/5-byte semantics).
- Typo/inconsistency: `pFlOAT64` naming and comment `UFLOAT64` suggest legacy copy issues.
- `VOID` comment says 4 bytes, which is conceptually misleading and may confuse audits.

**Study notes**
- Treat these as ABI labels, not strict storage guarantees from comments.
- For portability analysis, compare actual `sizeof(...)` on target toolchains and ensure serialized/binary interfaces avoid these ambiguous types.

