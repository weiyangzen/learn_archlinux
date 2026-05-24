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

