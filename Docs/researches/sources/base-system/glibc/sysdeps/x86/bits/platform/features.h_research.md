# Research: sources/base-system/glibc/sysdeps/x86/bits/platform/features.h

Source group: `group-003220-5479cda9d6aa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/x86/bits/platform/features.h`

- **Purpose**: Provides inline x86 platform feature helpers; in this snapshot it only defines `x86_cpu_cet_active`.
- **Important symbols/configuration**:
  - Hard include policy: errors unless included via `<sys/platform/x86.h>` (`_SYS_PLATFORM_X86_H` must be set).
  - `static __inline__ bool x86_cpu_cet_active (unsigned int __index)` currently always returns `false`.
- **Dependencies**:
  - Requires a visible `bool` type and the public wrapper header inclusion path.
  - Conceptually tied to CET feature indexing (parameter `__index`), though unused here.
- **Integration role**:
  - Acts as a low-level backend hook for CET activity queries on x86.
  - Current behavior is a no-op/stub implementation (all CET queries inactive).
- **Risks**:
  - Callers may assume per-index CET state exists; this implementation ignores index and can mask expected CET behavior.
  - Stub semantics can diverge from hardware/kernel reality if not overridden elsewhere.
- **Study notes**:
  - Track where `<sys/platform/x86.h>` includes this and whether other sysdeps variants provide non-stub `x86_cpu_cet_active`.
  - Check call sites for fallback behavior when CET is always reported inactive.

---

### `sources/base-system/glibc/sysdeps/x86/bits/platform/x86.h`

- **Purpose**: Defines x86 CPUID leaf/register indexing and a large canonical enum of CPU feature bit identifiers for glibc internals.
- **Important symbols/configuration**:
  - Include discipline identical to above: must come through `<sys/platform/x86.h>`.
  - `CPUID_INDEX_*` enum: logical slots for CPUID leaves/subleaves (e.g., `1`, `7`, `0x80000001`, `7:ecx=1`, `0x24:ecx=0`).
  - `struct cpuid_feature`:
    - `cpuid_array[4]` (raw register data).
    - `active_array[4]` (post-processed/usable bits).
  - `enum cpuid_register_index` maps `eax/ebx/ecx/edx` to `0..3`.
  - Main feature enum builds **global bit offsets**:
    - Base offset formula uses `CPUID_INDEX * 8 * 4 * sizeof(unsigned int) + reg * 8 * sizeof(unsigned int)`.
    - Then individual features are `+ bit` (e.g., `x86_cpu_AVX2`, `x86_cpu_IBT`, `x86_cpu_AMX_TILE`, `x86_cpu_AVX10`, `x86_cpu_APX_F`).
- **Dependencies**:
  - Depends on consistent `unsigned int` width assumptions in offset math (practically 32-bit words for CPUID registers).
  - Used together with code that fills CPUID data and interprets these offsets.
- **Integration role**:
  - Serves as the central feature-ID vocabulary for x86 capability checks across glibc.
  - Enables uniform indexing into feature bitsets independent of CPUID leaf/register origin.
- **Risks**:
  - Fragile coupling between enum ordering/formula and any code that allocates/stores feature bitsets.
  - Reserved placeholders (`INDEX_*`) and comments (e.g., MAWAU bits) require strict maintenance to avoid bit drift.
  - New ISA features (AVX10/APX/etc.) increase synchronization burden with detection logic and consumers.
- **Study notes**:
  - Verify downstream helpers/macros that convert `x86_cpu_*` IDs into array/bit positions.
  - Check how `active_array` differs from raw `cpuid_array` (OS-enabled vs hardware-advertised filtering).
  - Audit for tests/validation ensuring offsets remain stable when adding new CPUID indices/features.

