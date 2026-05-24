## FILE: `sources/base-system/glibc/sysdeps/x86/sys/platform/x86.h`

### Purpose
Public/internal x86 platform helper header for glibc that exposes lightweight feature queries over a CPUID-derived feature table. It provides inline predicates and macros to test whether a CPU feature is **present** vs **active**.

### Important Symbols / Configuration
- `__x86_get_cpuid_feature_leaf(unsigned int)`  
  Returns `const struct cpuid_feature *` for a computed feature-leaf index; marked `pure`.
- `x86_cpu_present(unsigned int __index)`  
  Bit-tests `cpuid_array` for feature support.
- `x86_cpu_active(unsigned int __index)`  
  Bit-tests `active_array` for enabled/usable state, except:
  - `x86_cpu_IBT`
  - `x86_cpu_SHSTK`  
  These are delegated to `x86_cpu_cet_active(__index)`.
- Macros:
  - `CPU_FEATURE_PRESENT(name)` → `x86_cpu_present(x86_cpu_##name)`
  - `CPU_FEATURE_ACTIVE(name)` → `x86_cpu_active(x86_cpu_##name)`

Bit mapping logic:
- Features are grouped per leaf with `8 * sizeof(unsigned int) * 4` bits (4 registers worth).
- Within a leaf, `__reg` and `__bit` are derived from `__index` to select register slot and bit.

### Dependencies
- `<features.h>`, `<stdbool.h>`
- `<bits/platform/x86.h>` (feature index constants, `struct cpuid_feature`, arrays)
- `<bits/platform/features.h>` (CET activity helper, related feature plumbing)

### Integration Role
This header is an inline access layer between higher-level glibc CPU dispatch/ifunc logic and the underlying CPUID feature storage. Callers use symbolic macro names (`CPU_FEATURE_PRESENT/ACTIVE`) instead of manual bit arithmetic.

### Risks / Caveats
- No explicit bounds/null checks in inline accessors; correctness depends on valid feature indices and proper backing table setup.
- Bit math assumes stable packing/layout of `cpuid_array`/`active_array` and matching enum/index definitions.
- CET features (`IBT`, `SHSTK`) intentionally bypass generic `active_array`; misuse or misunderstanding can cause inconsistent “active” interpretation.

### Study Notes
- Distinguish semantics:
  - **present** = hardware advertises support.
  - **active** = enabled/usable in current runtime context.
- The CET special-case indicates some features require runtime policy/state checks beyond raw CPUID bits.
- To trace end-to-end behavior, next useful files are where:
  - `struct cpuid_feature` is defined/populated.
  - `x86_cpu_cet_active` is implemented.

