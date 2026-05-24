# Research: sources/gaming/wine/include/winnt.h

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/wine/include/winnt.h`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/wine/include/winnt.h/chunk-4fbe2adabdb1-00001-of-00002_research.md` |
| 2 | 262144-282223 | `Docs/researches/chunks/sources/gaming/wine/include/winnt.h/chunk-4fbe2adabdb1-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-4fbe2adabdb1-00001-of-00002`

## CHUNK Notes — `sources/gaming/wine/include/winnt.h` (bytes `0-262144`)

### Purpose
This chunk is the foundational Win32/NT ABI contract header for Wine: it defines cross-compiler attributes, calling conventions, core scalar/string types, OS constants, kernel/user structures, PE/COFF format layouts, security/token/ACL data models, and many NTDLL-facing function prototypes.

### Important symbols and configuration
- Compiler/ABI adaptation macros: `NTSYSAPI`, `NTAPI`, `DECLSPEC_*`, `FORCEINLINE`, `C_ASSERT`, `DEFAULT_UNREACHABLE`.
- Nameless struct/union compatibility controls: `NONAMELESSSTRUCT`, `NONAMELESSUNION`, `WINE_NO_NAMELESS_EXTENSION`.
- Type model controls: `WINE_NO_LONG_TYPES`, `WINE_UNIX_LIB`, `__MSABI_LONG`, `UNICODE`, `STRICT`.
- Core Win32 types and aliases: `HANDLE`, `HRESULT`, `WCHAR`, `UNICODE_STRING_MAX_CHARS`, `LIST_ENTRY`, `SLIST_HEADER`.
- Large constant surfaces:
  - NTSTATUS/debug codes (`STATUS_*`, `DBG_*`)
  - Memory/page/allocation flags (`PAGE_*`, `MEM_*`, `SEC_*`)
  - CPU/feature IDs (`PROCESSOR_*`, `PF_*`)
  - Product/lang/locale IDs (`PRODUCT_*`, `MAKELANGID`, `LOCALE_*`)
  - File/registry/service flags (`FILE_*`, `REG_*`, `SERVICE_*`)
- Architecture-specific thread/context/unwind definitions:
  - `I386_CONTEXT`, `AMD64_CONTEXT`, `ARM_CONTEXT`, `ARM64_NT_CONTEXT`, `ARM64EC_NT_CONTEXT`
  - `RUNTIME_FUNCTION`, `DISPATCHER_CONTEXT`, `RtlVirtualUnwind*`.
- PE/COFF and loader structures: `IMAGE_DOS_HEADER`, `IMAGE_NT_HEADERS*`, `IMAGE_SECTION_HEADER`, reloc/import/export/resource/TLS/load-config structures.
- Security model types: `SID`, `ACL`, `SECURITY_DESCRIPTOR`, `TOKEN_*`, `ACE_*`, `WELL_KNOWN_SID_TYPE`.
- Runtime helpers/prototypes: `NtCurrentTeb()`, `RtlCaptureContext`, `RtlAddFunctionTable`, memory helper macros (`RtlCopyMemory`, etc.).
- Chunk ends in intrinsic mapping/declarations (`BitScan*`, `Interlocked*`), indicating continuation in next chunk.

### Dependencies
- Direct includes: `basetsd.h`, `guiddef.h`, `winapifamily.h`, `specstrings.h`, `excpt.h`, `winnt.rh`.
- C runtime use gated by `RC_INVOKED`: `ctype.h`, `stddef.h`, `string.h`.
- Compiler intrinsics paths for MSVC/arch combos (`intrin.h`, inline asm branches).

### Integration role
- Central ABI anchor used by nearly all Windows-facing Wine code and headers.
- Ensures struct layout, constant values, and calling conventions match Windows expectations across x86/x64/ARM/ARM64/ARM64EC.
- Enables low-level interop for exception handling, loader behavior, security descriptors, and PE parsing.

### Risks
- ABI fragility: packing/alignment/bitfields (`#pragma pack`, `DECLSPEC_ALIGN`, bitfield unions) must exactly match Windows SDK behavior.
- Architecture conditionals can silently diverge (`__i386__`, `__x86_64__`, `__arm__`, `__aarch64__`, `__arm64ec__`).
- LP64 vs LLP64 hazards around `LONG` and literal width (`__MSABI_LONG`, `WINE_NO_LONG_TYPES`).
- Macro alias collisions and duplicate semantic values (`PAGE_TARGETS_*`, relocation aliases, legacy synonyms).
- Security constants/enums are large and version-sensitive; omissions or mismatches can break policy/token logic.

### Study notes
- Treat this file as reference truth for Wine’s Windows ABI surface, not business logic.
- When debugging compatibility bugs, first verify:
  - compile-time switches (`UNICODE`, `STRICT`, `WINE_UNIX_LIB`, long-type mode),
  - struct sizes/offsets against expected Windows layouts,
  - selected `CONTEXT_*` family for target architecture.
- For PE/loader/security issues, map failing code paths back to the exact struct/flag block in this header before changing implementation.

### Chunk 2: `chunk-4fbe2adabdb1-00002-of-00002`

## CHUNK Notes: `sources/gaming/wine/include/winnt.h` (chunk-4fbe2adabdb1-00002-of-00002)

### Purpose
This chunk implements cross-compiler, cross-architecture Windows-compatible low-level primitives in Wine: bit scan ops, `Interlocked*` atomics, memory barriers, acquire/release load-store helpers, fast-fail traps, pointer-width wrappers, and 128-bit arithmetic/exchange helpers.

### Important symbols and configuration
- Compiler/arch split is driven by preprocessor gates:
  - `#if defined(_MSC_VER)` path uses MSVC intrinsics (`_Interlocked*`, `_ReadWriteBarrier`, `__iso_volatile_*`, `__faststorefence`, `__dmb`).
  - `#elif defined(__GNUC__)` path uses GCC builtins (`__sync_*`, `__atomic_*`) plus inline asm fallback.
- `InterlockedAnd64`, `InterlockedExchangeAdd64`, etc. have CAS-loop fallbacks on some `__i386__` configurations.
- Memory ordering API surface:
  - `MemoryBarrier()`
  - `ReadAcquire`, `ReadAcquire64`, `ReadNoFence`, `ReadNoFence64`
  - `WriteRelease`, `WriteRelease64`, `WriteNoFence`, `WriteNoFence64`
- `_WIN64` branch maps pointer-size operations to 64-bit implementations and defines pointer acquire/release helpers:
  - `ReadPointerAcquire`, `WritePointerRelease`, etc.
- 128-bit compare-exchange path:
  - `InterlockedCompareExchange128` intrinsic when available.
  - Inline asm `cmpxchg16b` or `__sync_bool_compare_and_swap` fallback otherwise.
- Utility/CPU hints:
  - `YieldProcessor()` emits architecture-specific pause/yield sequence.
  - `ShiftRight128` / `UnsignedMultiply128` are provided/intrinsic-mapped depending on toolchain/arch.

### Dependencies
- Depends on compiler intrinsics/builtins and arch-specific instructions:
  - MSVC intrinsics, ARM `__dmb`, x86 fences/`rep; nop`, trap instructions for `__fastfail`.
  - GCC `__sync_*`, `__atomic_*`, inline asm for x86 and i386 64-bit load/store via x87.
- Depends on prior typedef/macros from `winnt.h` (e.g., `LONG`, `LONG64`, `DWORD64`, `FORCEINLINE`, `WINAPI`, `C_ASSERT`).

### Integration role
- Serves as foundational ABI-compatibility layer for synchronization semantics expected by Windows code.
- Higher-level Wine/user-mode code can call Windows-style atomics and memory-ordering helpers without compiler/arch-specific branching.
- Pointer-width macro mapping (`SizeT`, `LongPtr`, pointer acquire/release) normalizes 32/64-bit behavior across builds.

### Risks and edge cases
- Mixed use of legacy `__sync_*` and newer `__atomic_*` semantics can be subtle; ordering expectations must match Windows semantics exactly.
- Inline asm/i386 x87-based 64-bit loads/stores are fragile and architecture/toolchain sensitive.
- `InterlockedCompareExchange128` correctness depends on hardware/toolchain support and likely alignment requirements of 16-byte CAS targets.
- Many paths are highly conditional; untested compiler-version combinations may silently take weaker/older fallback paths.
- `YieldProcessor()` is a hint only; spin-loop fairness/perf remains workload- and CPU-dependent.

### Study notes
- Read this chunk as a “portability matrix”: each primitive has multiple implementations selected by compiler + CPU + word size.
- Key conceptual split:
  - Atomic read-modify-write APIs (`Interlocked*`)
  - Explicit memory-order APIs (`Acquire/Release/NoFence`)
  - Pointer-size adaptation (`_WIN64` vs non-`_WIN64`)
- If validating behavior, focus first on memory ordering guarantees of `ReadAcquire`/`WriteRelease` and 128-bit CAS paths, since they are most correctness-critical.
