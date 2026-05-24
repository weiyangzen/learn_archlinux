# Research: sources/gaming/wine/libs/unwind/include/mach-o/compact_unwind_encoding.h

Source group: `group-020251-36eafef25bb2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/libs/unwind/include/mach-o/compact_unwind_encoding.h`

**Purpose**
- Defines Darwin/Mach-O compact unwind ABI constants and data layouts used to represent function unwind metadata more compactly than DWARF.
- Documents how unwind info flows from relocatable `__LD,__compact_unwind` rows into linked-image `__TEXT,__unwind_info` lookup tables.

**Important symbols and configuration**
- Core type: `compact_unwind_encoding_t` (`uint32_t`).
- Arch-independent flags: `UNWIND_IS_NOT_FUNCTION_START`, `UNWIND_HAS_LSDA`, `UNWIND_PERSONALITY_MASK`.
- Per-arch mode/mask families:
  - x86: `UNWIND_X86_MODE_*`, EBP-frame/frameless/DWARF field masks, register ids `UNWIND_X86_REG_*`.
  - x86_64: `UNWIND_X86_64_MODE_*`, RBP-frame/frameless/DWARF field masks, register ids `UNWIND_X86_64_REG_*`.
  - arm64: `UNWIND_ARM64_MODE_*`, frame pair bits (`X19..X28`, `D8..D15`), frameless stack mask.
- Final section format constants/structs:
  - `UNWIND_SECTION_VERSION` and header/index/LSDA structs.
  - Second-level page kinds: `UNWIND_SECOND_LEVEL_REGULAR`, `UNWIND_SECOND_LEVEL_COMPRESSED`.
  - Compressed entry extractors: `UNWIND_INFO_COMPRESSED_ENTRY_FUNC_OFFSET`, `UNWIND_INFO_COMPRESSED_ENTRY_ENCODING_INDEX`.

**Dependencies**
- Only includes `<stdint.h>`.
- Semantically depends on Mach-O section conventions (`__eh_frame`, `__compact_unwind`, `__unwind_info`) and linker/runtime behavior described in comments.

**Integration role**
- Serves as a shared contract between compiler output, linker transformation, and unwinder/runtime lookup logic.
- Enables fast two-level function-to-unwind record lookup in final binaries, with DWARF fallback via encoded FDE offsets.
- In this repo path (`wine/libs/unwind`), it likely provides compatibility definitions for Darwin-style unwind metadata handling.

**Risks and constraints**
- Bitfield/mask misuse can silently break stack unwinding and exception propagation.
- Architecture-specific assumptions are strict (frame shape, saved-register order, stack-size unit scaling).
- `UNWIND_*_MODE_DWARF` entries are linker-emitted in final images, not object files; producer/consumer confusion here is a common failure mode.
- On arm64, contiguous register-pair ordering requirements are easy to violate in custom emitters.
- Structs are on-disk section layout contracts; packing/size/offset mismatches are high risk.

**Study notes**
- Read this header as an ABI spec, not just constants.
- Decode workflow to remember:
  1. Check top-level flags (`LSDA`, personality, function-start bit).
  2. Select arch mode via `MODE_MASK`.
  3. Interpret low bits per mode (frame-based vs frameless vs DWARF offset).
  4. For linked binaries, follow `unwind_info_section_header` → second-level page → entry decode macros.
- The included Lehmer-code permutation comment is key for understanding frameless register-save ordering on x86/x86_64.

