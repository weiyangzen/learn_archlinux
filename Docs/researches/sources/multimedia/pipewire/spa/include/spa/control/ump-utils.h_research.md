# Research: sources/multimedia/pipewire/spa/include/spa/control/ump-utils.h

Source group: `group-025549-a0403851dece`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/pipewire/spa/include/spa/control/control.h`

**Purpose**
- Defines SPA control message type IDs used across PipeWire SPA control paths.
- Establishes ABI-visible enum values for control payload interpretation.

**Important symbols / configuration**
- `enum spa_control_type`
- Key values:
  - `SPA_CONTROL_Properties` for `SPA_TYPE_OBJECT_Props`
  - `SPA_CONTROL_Midi` (explicitly deprecated in favor of `SPA_CONTROL_UMP`)
  - `SPA_CONTROL_OSC`
  - `SPA_CONTROL_UMP` (raw UMP words, native-endian)
- `_SPA_CONTROL_LAST` is marked non-ABI.

**Dependencies**
- `spa/utils/defs.h`
- `spa/pod/pod.h` (for payload typing expectations in comments)

**Integration role**
- Acts as the canonical control-type enum shared by producers/consumers and by type metadata tables (`type-info.h`).

**Risks**
- `SPA_CONTROL_UMP` native-endian storage can break portability if serialized/transferred without endianness handling.
- Deprecated `SPA_CONTROL_Midi` may remain in callers; mixed old/new paths can cause inconsistent behavior.

**Study notes**
- This file is intentionally minimal and ABI-sensitive; changes to enum ordering/values would be high-impact.


## `sources/multimedia/pipewire/spa/include/spa/control/type-info.h`

**Purpose**
- Maps control enum IDs to SPA runtime type-info records for introspection/serialization tooling.

**Important symbols / configuration**
- `SPA_TYPE_INFO_Control` and `SPA_TYPE_INFO_CONTROL_BASE` string prefixes.
- `spa_type_control[]` table:
  - Binds each `SPA_CONTROL_*` value to `SPA_TYPE_Int` and a namespaced string.
  - Null terminator entry `{ 0, 0, NULL, NULL }`.

**Dependencies**
- `spa/utils/type.h` (`struct spa_type_info`)
- `spa/control/control.h` (enum constants)

**Integration role**
- Bridges compile-time enum constants into SPA’s dynamic type system so components can resolve symbolic control names.

**Risks**
- Enum/table drift risk: adding/changing values in `control.h` without updating this table can create introspection mismatches.

**Study notes**
- No behavior logic here; correctness depends on strict synchronization with `spa_control_type` definitions.


## `sources/multimedia/pipewire/spa/include/spa/control/ump-utils.h`

**Purpose**
- Provides inline/API utility functions for UMP framing and bidirectional conversion between UMP and MIDI 1.0 byte streams.

**Important symbols / configuration**
- API decoration:
  - `SPA_API_CONTROL_UMP_UTILS` resolves to `SPA_API_IMPL` or `static inline` (header-only by default).
- `spa_ump_message_size(uint8_t message_type)`
  - Lookup table for word counts by 4-bit UMP message type.
- `spa_ump_to_midi(...)`
  - Consumes one UMP message (or partial remainder), emits MIDI bytes.
  - Handles types `0x1`, `0x2`, `0x3`, `0x4`; ignores utility/other data in default paths.
  - Uses `state` for multi-step MIDI2 program/bank conversion and SysEx continuity behavior.
- `spa_ump_from_midi(...)`
  - Consumes MIDI bytes, emits UMP words (returned as byte count).
  - Supports SysEx packetization with state machine (`state` values used for start/continue/done).
  - Uses `group` as UMP group nibble (`group << 24`).

**Dependencies**
- Standard `errno.h` for `-ENOSPC`, `-EIO`.
- SPA macros from `spa/utils/defs.h`: `SPA_CLAMP`, `SPA_FALLTHROUGH`, `SPA_PTROFF`.

**Integration role**
- Core glue for MIDI interoperability in control paths where modern UMP transport must coexist with MIDI byte-oriented interfaces.

**Risks**
- Caller contract is strict:
  - Must preserve and pass `state` across calls for SysEx and MIDI2 program/bank sequencing.
  - Must handle partial consumption (`*midi_size`, `*ump_size` are decremented even on incomplete data paths).
- Endianness assumptions: UMP words treated in native layout (consistent with `SPA_CONTROL_UMP` comment), so cross-endian transport requires explicit normalization.
- Buffer sizing rules are non-obvious (`midi_maxsize < 8`, `ump_maxsize < 16` checks) and easy to misuse.

**Study notes**
- Return-unit asymmetry is important:
  - `spa_ump_to_midi` returns MIDI byte count.
  - `spa_ump_from_midi` returns UMP byte count (`size * 4`), not word count.
- The SysEx path in both directions is stateful and the most error-prone area to test.

