# Research: sources/gaming/wine/libs/unwind/src/DwarfInstructions.hpp

Source group: `group-020252-3778f4853411`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/libs/unwind/src/AddressSpace.hpp`
- **Purpose:** Core address-access abstraction for unwinding, with `LocalAddressSpace` for in-process memory reads and optional `RemoteAddressSpace` scaffolding for cross-process unwinds.
- **Important symbols/config:** `UnwindInfoSections`, `_LIBUNWIND_USE_DLADDR`, `_LIBUNWIND_SUPPORT_*` feature gates, `getEncodedP`, `getULEB128/getSLEB128`, `findUnwindSections`, `findFunctionName`.
- **Dependencies:** `dlfcn`/`dl_iterate_phdr`/Mach-O APIs/Win32 module APIs, `EHHeaderParser.hpp`, `Registers.hpp`, `dwarf2.h`.
- **Integration role:** Feeds section locations (`.eh_frame`, `.eh_frame_hdr`, compact unwind, ARM exidx) and encoded pointer decoding into higher-level FDE/CFI parsing and cursor stepping.
- **Risks:** Heavy platform-conditional complexity; unsupported DW_EH encodings abort; several `UNW_REMOTE` paths are incomplete (`FIX ME`) and include apparent type-name inconsistencies (`OtherAddressSpace` vs `RemoteAddressSpace`), suggesting remote mode fragility.
- **Study notes:** Start here to understand how unwind metadata is discovered per OS and how raw pointer encodings are normalized before parser/unwinder logic.

## `sources/gaming/wine/libs/unwind/src/CompactUnwinder.hpp`
- **Purpose:** Fast-path unwinding via compact unwind encodings for x86, x86_64, and arm64.
- **Important symbols/config:** `EXTRACT_BITS`, per-arch `CompactUnwinder_*::stepWithCompactEncoding*`, `UNWIND_*` mode/bitfield macros from Mach-O compact unwind headers.
- **Dependencies:** `Registers.hpp` (register models), address space `get32/get64/getDouble`, `libunwind.h` result codes.
- **Integration role:** Used when compact unwind info is available instead of full DWARF CFA evaluation.
- **Risks:** Assumes encoded bitfields are valid; bad encodings abort. Frameless permutation decoding is dense and error-prone to maintain.
- **Study notes:** Compare frame vs frameless algorithms per arch; understanding saved-register permutation logic is key for debugging wrong backtraces.

## `sources/gaming/wine/libs/unwind/src/DwarfInstructions.hpp`
- **Purpose:** Executes parsed DWARF unwind state against current registers to produce caller frame state.
- **Important symbols/config:** `DwarfInstructions<A,R>::stepWithDwarf`, `getCFA`, `getSavedRegister*`, `evaluateExpression`, architecture-specific post-processing (AArch64 PAC, SPARC delay-slot handling, PPC64 TOC restore).
- **Dependencies:** `DwarfParser.hpp` (`CFI_Parser`), `dwarf2.h` opcodes, `Registers.hpp`, address-space readers.
- **Integration role:** Main DWARF-based step engine after FDE/CIE decode.
- **Risks:** Many DWARF expression opcodes are unimplemented and abort; expression stack is fixed-size (`stack[100]`); unsupported register-save locations abort.
- **Study notes:** Focus on `stepWithDwarf` flow: decode FDE/CIE -> parse prolog -> compute CFA -> restore regs -> set SP/IP.

## `sources/gaming/wine/libs/unwind/src/DwarfParser.hpp`
- **Purpose:** Parses CIE/FDE records and interprets DWARF CFI instruction streams into `PrologInfo`.
- **Important symbols/config:** `CIE_Info`, `FDE_Info`, `PrologInfo`, `decodeFDE`, `findFDE`, `parseCIE`, `parseInstructions`, `kMaxRegisterNumber`.
- **Dependencies:** Address space encoding helpers (`getEncodedP`, LEB128), `dwarf2.h` CFA opcodes, register-limit macros from config.
- **Integration role:** Produces unwind plan consumed by `DwarfInstructions`; also supports linear `.eh_frame` scans when header index is unavailable.
- **Risks:** Malformed inputs can fail parse early; unsupported/unknown CFA ops return false; remember/restore-state stack depends on heap unless `_LIBUNWIND_NO_HEAP`.
- **Study notes:** This is the semantic bridge from raw CFI bytes to register/CFA recovery rules; track how augmentation (`zPLRSB`) affects pointer and LSDA parsing.

## `sources/gaming/wine/libs/unwind/src/EHHeaderParser.hpp`
- **Purpose:** Parses ELF `.eh_frame_hdr` and performs indexed FDE lookup.
- **Important symbols/config:** `EHHeaderInfo`, `decodeEHHdr`, `findFDE` (binary search), `getTableEntrySize`.
- **Dependencies:** `DwarfParser.hpp` for final FDE decode, DW_EH pointer encodings via address space.
- **Integration role:** Fast lookup path before falling back to linear `.eh_frame` traversal.
- **Risks:** Binary search requires fixed-width table encodings; variable-length table encodings intentionally abort.
- **Study notes:** Key optimization component for large binaries; understand how table encoding controls entry size and lookup correctness.

## `sources/gaming/wine/libs/unwind/src/RWMutex.hpp`
- **Purpose:** Small cross-platform reader/writer lock wrapper.
- **Important symbols/config:** `_LIBUNWIND_HAS_NO_THREADS`, `_WIN32`, class `RWMutex` with `lock_shared/lock`.
- **Dependencies:** SRWLOCK on Windows, `pthread_rwlock_t` on POSIX, no-op implementation for no-thread builds.
- **Integration role:** Synchronization primitive for shared libunwind internal state without leaking platform APIs.
- **Risks:** No fairness/priority policy abstraction; behavior differs subtly by platform primitive.
- **Study notes:** Straightforward utility header; little unwind logic here.

## `sources/gaming/wine/libs/unwind/src/Registers.hpp`
- **Purpose:** Architecture-specific register context models and accessor APIs used by unwind cursors and instruction interpreters.
- **Important symbols/config:** `v128`, `REGISTERS_*` enum, per-arch `Registers_*` classes, `valid/get/setRegister`, float/vector accessors, `lastDwarfRegNum`, `getArch`.
- **Dependencies:** `libunwind.h` register IDs, `config.h` target macros, `check_fit<..., unw_context_t>` ABI-size assertions.
- **Integration role:** Central register abstraction layer allowing templated unwinder logic to run across x86/x64/PPC/PPC64/ARM/ARM64/MIPS/SPARC/OR1K.
- **Risks:** Very large macro-gated surface; subtle ABI quirks (e.g., Apple x86 EBP/ESP numbering differences); many unsupported register paths abort.
- **Study notes:** For any unwind bug, confirm register number mapping and per-arch `UNW_*` constants here first.

## `sources/gaming/wine/libs/unwind/src/Unwind-EHABI.h`
- **Purpose:** ARM EHABI support header with PREL31 helpers and personality routine declarations.
- **Important symbols/config:** `_LIBUNWIND_ARM_EHABI`, `UNW_EXIDX_CANTUNWIND`, `signExtendPrel31`, `readPrel31`, `__aeabi_unwind_cpp_pr{0,1,2}` declarations.
- **Dependencies:** `unwind.h`, target config macros.
- **Integration role:** Shared definitions for ARM exception index table handling and personality linkage.
- **Risks:** Only active under EHABI builds; PREL31 math correctness is critical for address resolution.
- **Study notes:** Small but foundational for ARM table-driven unwind flows.

## `sources/gaming/wine/libs/unwind/src/Unwind-seh.cpp`
- **Purpose:** Implements SEH-backed Itanium-style unwinding on Windows targets.
- **Important symbols/config:** `_GCC_specific_handler`, `__libunwind_seh_personality`, `_Unwind_RaiseException`, `_Unwind_Resume`, `_Unwind_ForcedUnwind`, custom statuses `STATUS_GCC_THROW/UNWIND`.
- **Dependencies:** Windows SEH/NT APIs (`RaiseException`, `RtlUnwindEx`), `UnwindCursor`, register backends for x86_64/ARM/AArch64.
- **Integration role:** Adapts libunwind’s `_Unwind_*` ABI to native Windows dispatcher semantics and two-phase unwinding.
- **Risks:** Complex phase/state translation; architecture-specific register shuttling must stay exact; foreign exception wrapping allocates heap objects that rely on cleanup callbacks.
- **Study notes:** Read with Windows exception flow in mind (search phase vs cleanup/collided unwind); this file is the key interoperability layer.

## `sources/gaming/wine/libs/unwind/src/Unwind-sjlj.c`
- **Purpose:** Implements setjmp/longjmp-based unwinding ABI (`_Unwind_SjLj_*`).
- **Important symbols/config:** `_Unwind_FunctionContext`, thread-local handler stack, `unwind_phase1/phase2/phase2_forced`, `_Unwind_SjLj_RaiseException`, `_Unwind_SjLj_Resume`.
- **Dependencies:** `unwind.h`, TLS mechanisms (`_Thread_local`/`__thread`/Windows TLS), compiler builtins (`__builtin_longjmp`).
- **Integration role:** Alternate unwind runtime path for SJLJ exception model, independent of DWARF/SEH metadata walking.
- **Risks:** Relies on compiler-emitted register/unregister discipline; no real CFA, only approximated from jmpbuf; forced unwind stop behavior is strict.
- **Study notes:** Useful contrast with DWARF/SEH implementations: explicit linked-list frame contexts replace metadata parsing entirely.

