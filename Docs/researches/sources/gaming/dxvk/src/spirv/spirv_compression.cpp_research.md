# Research: sources/gaming/dxvk/src/spirv/spirv_compression.cpp

Source group: `group-017822-e030ac6d112f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/dxvk/src/spirv/meson.build`
- **Purpose:** Defines the `spirv` static library target from three implementation units: code buffer, compression, and module builder.
- **Important symbols/config:** `spirv_src`, `spirv_lib`, `static_library('spirv', ...)`, `include_directories : [ dxvk_include_path ]`.
- **Dependencies:** Meson build system; shared include path from DXVK root config.
- **Integration role:** Build boundary for SPIR-V authoring/compression utilities used by higher shader translation layers.
- **Risks:** No per-target compile options or explicit external deps here; correctness depends on global Meson settings.
- **Study notes:** Start from this file to see module composition and where to add/remove SPIR-V source units.

### `sources/gaming/dxvk/src/spirv/spirv_code_buffer.cpp`
- **Purpose:** Implements low-level mutable SPIR-V word buffer with insertion pointer support, serialization, and instruction/word emit helpers.
- **Important symbols/config:** `SpirvCodeBuffer`, `allocId`, `append`, `putIns`, `putStr`, `putHeader`, `beginInsertion/endInsertion` behavior via `m_ptr`.
- **Dependencies:** STL (`vector`, `istream/ostream`, `memcpy`), SPIR-V enums through `spirv_instruction.h`.
- **Integration role:** Core storage primitive used by `SpirvModule` sections (capabilities, types, code, etc.) and by compression/decompression.
- **Risks:**  
  - `istream` constructor assumes seekable stream and truncates non-4-byte tails.  
  - No bounds checks in `erase`/insertion pointer APIs if caller misuses `m_ptr`.  
  - Binary IO is raw host-endian `uint32_t` words.
- **Study notes:** Track invariants: `m_code` is dword stream, `m_ptr` is insertion index in dwords, `size()` returns bytes (used by memcpy).

### `sources/gaming/dxvk/src/spirv/spirv_code_buffer.h`
- **Purpose:** Public API for SPIR-V word-buffer construction, random insertion, iteration over instructions, and stream persistence.
- **Important symbols/config:** `data/dwords/size`, iterators `begin/end`, `allocId`, typed emitters (`putInt64`, `putFloat64`, `putStr`), insertion pointer APIs.
- **Dependencies:** `spirv_instruction.h` (instruction and iterator types), STL.
- **Integration role:** Shared contract between instruction-building code (`SpirvModule`) and post-processors (`SpirvCompressedBuffer`).
- **Risks:** API exposes mutable raw pointer (`uint32_t* data()`), so external mutation can violate invariants.
- **Study notes:** `begin()` relies on iterator logic to skip SPIR-V header automatically when magic number is present.

### `sources/gaming/dxvk/src/spirv/spirv_compression.cpp`
- **Purpose:** Implements fast in-memory SPIR-V compression/decompression optimized for decode speed rather than maximal ratio.
- **Important symbols/config:** `SpirvCompressedBuffer(SpirvCodeBuffer&)`, `decompress()`, 16-word block packing with 2-bit schema mask; `shiftAmounts = 0x0c101420`.
- **Dependencies:** `SpirvCodeBuffer`; `likely/unlikely` branch macros via transitive `spirv_include.h`.
- **Integration role:** Memory-footprint reduction layer for stored/generated shader blobs.
- **Risks:**  
  - Custom codec correctness is tightly coupled between pack/unpack schema rules.  
  - No explicit integrity checks for corrupted compressed streams.  
  - Compression ratio estimate assumptions may underperform on atypical shader patterns.
- **Study notes:** Schema meanings are documented inline; verify both encoder and decoder when changing token layout.

### `sources/gaming/dxvk/src/spirv/spirv_compression.h`
- **Purpose:** Declares compressed SPIR-V container and decompression entrypoint.
- **Important symbols/config:** `m_size` (original dword count), `m_code` (compressed words), `decompress()`.
- **Dependencies:** `spirv_code_buffer.h`.
- **Integration role:** Small wrapper API used by callers that want optional compressed storage.
- **Risks:** Declares `encodeDword`/`decodeDword` private methods that are not implemented/used in shown source, indicating stale interface drift.
- **Study notes:** Keep header and implementation synchronized before extending codec features.

### `sources/gaming/dxvk/src/spirv/spirv_include.h`
- **Purpose:** Central include aggregator for SPIR-V headers plus DXVK utility infrastructure.
- **Important symbols/config:** includes `spirv.hpp`, `GLSL.std.450.h`, logging, error, flags, likely macros, strings, and RC utilities.
- **Dependencies:** External SPIR-V unified headers and DXVK util modules.
- **Integration role:** Reduces include boilerplate and standardizes utility availability across SPIR-V subsystem.
- **Risks:** Broad include surface can increase compile-time coupling and accidental transitive dependency use.
- **Study notes:** If trimming dependencies, this is a key fan-in point.

### `sources/gaming/dxvk/src/spirv/spirv_instruction.h`
- **Purpose:** Defines lightweight view types for parsing and editing SPIR-V instructions in-place and iterating instruction streams.
- **Important symbols/config:** `SpirvInstruction` (`opCode`, `length`, `arg`, `setArg`, `chr`), `SpirvInstructionIterator` (auto-skip header on magic).
- **Dependencies:** `spirv_include.h` for SPIR-V constants/types.
- **Integration role:** Read/write abstraction used by module passes (e.g., dedupe scans, late-const patching, dead-code filtering).
- **Risks:**  
  - Bounds fallback (`arg` returns 0 when OOB) can hide malformed stream issues.  
  - In-place `setArg` mutates shared backing storage; caller must ensure lifetime and alias safety.
- **Study notes:** Iterator termination is pointer-nulling, not STL container-end index semantics.

### `sources/gaming/dxvk/src/spirv/spirv_module.cpp`
- **Purpose:** Implements a full SPIR-V module builder with sectioned layout, type/constant interning, instruction emission helpers, and basic CFG cleanup.
- **Important symbols/config:**  
  - `compile()` section assembly order + reachable-block filtering via `classifyBlocks`.  
  - ID management: `allocateId`, header bound via `m_id`.  
  - Type/const interning: `defType`, `defConst`, `m_uniqueTypes`, `m_lateConsts`.  
  - Massive opcode wrapper surface (`op*` methods) emitting exact word formats.  
  - Extension import bootstrap: `instImportGlsl450`.
- **Dependencies:** `SpirvCodeBuffer`, SPIR-V enums/opcodes, GLSL std450 op IDs, STL containers (`unordered_set`, `unordered_multimap`, `queue`, `array`, `vector`).
- **Integration role:** Main authoring layer used by DXVK shader backends to generate valid SPIR-V modules without manual word assembly.
- **Risks:**  
  - Very large hand-authored opcode API: high maintenance risk for wrong word counts/operand order.  
  - Many linear scans in interning/dedup paths may scale poorly for huge modules.  
  - Dead-code elimination is intentionally “crude”; CFG edge classification mistakes could affect legality in corner cases.  
  - Minimal validation for duplicate extensions/execution modes/decorations.
- **Study notes:** Best mental model is “sectioned IR emitter” rather than optimizer; correctness relies on emitted SPIR-V structural rules being respected by callers.

### `sources/gaming/dxvk/src/spirv/spirv_module.h`
- **Purpose:** Declares SPIR-V module construction API, operand structs, and internal bookkeeping contract.
- **Important symbols/config:**  
  - Operand structs: `SpirvMemoryOperands`, `SpirvImageOperands`, control-flow helper structs.  
  - Utility: `spvVersion(major, minor)`.  
  - Public API groups: capabilities/extensions, debug, constants/types, variables/functions, arithmetic/control/image/group ops, barriers.
- **Dependencies:** STL containers and `spirv_code_buffer.h`.
- **Integration role:** Primary interface consumed by shader translators; organizes SPIR-V emission into strongly named helpers.
- **Risks:** Enormous interface surface increases chance of API drift and inconsistent behavior across related op wrappers.
- **Study notes:** Header is the map of supported SPIR-V features in DXVK’s generator; pair with `.cpp` to confirm semantics for any specific op wrapper.

