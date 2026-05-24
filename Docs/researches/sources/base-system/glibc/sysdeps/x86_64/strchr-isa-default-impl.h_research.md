# Research: sources/base-system/glibc/sysdeps/x86_64/strchr-isa-default-impl.h

Source group: `group-003229-f335b29f6d2e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/x86_64/Implies`
- Purpose: Declares inherited sysdeps for x86_64.
- Key symbols/config: `x86`, IEEE-754 format dirs (`float128`, `ldbl-96`, `dbl-64`, `flt-32`).
- Dependencies: glibc sysdeps resolver.
- Integration role: Controls which generic/arch floating-point ABI code is selected.
- Risks/study notes: Wrong implies chain can silently pick incompatible ABI implementations.

### `sources/base-system/glibc/sysdeps/x86_64/Makefile`
- Purpose: x86_64 build/test orchestration for many subdirs.
- Key symbols/config: `long-double-fcts`, CET flags, `have-z-mark-plt`, many test/module lists, per-test `CFLAGS`/`ENV`.
- Dependencies: configure vars (`have-x86-apx`, `enable-cet`, `have-insert`), `readelf`, awk/sed, test harness.
- Integration role: Enables PLT rewrite/CET/hwcaps/audit/tlsdesc tests and generated headers (`link-defines.sym`, `rtld-offsets.sym`, `locale-defines.sym`).
- Risks/study notes: Highly conditional; small var changes alter large test matrix and loader behavior validation coverage.

### `sources/base-system/glibc/sysdeps/x86_64/Versions`
- Purpose: x86_64 symbol version map additions.
- Key symbols/config: `memcpy@GLIBC_2.14`, `__fentry__@GLIBC_2.13`, `GLIBC_ABI_DT_X86_64_PLT` marker, `exp2l@GLIBC_2.1`.
- Dependencies: version script processing (`scripts/versions.awk`).
- Integration role: ABI contract for libc/libm exports and DT_X86_64_PLT ABI marker.
- Risks/study notes: Version map mistakes break backward compatibility immediately.

### `sources/base-system/glibc/sysdeps/x86_64/____longjmp_chk.S`
- Purpose: Stub forcing OS-specific checked longjmp implementation.
- Key symbols/config: `#error "OS-specific version needed"`.
- Dependencies: OS sysdeps override.
- Integration role: Prevents accidental generic build.
- Risks/study notes: Missing override becomes hard build failure (intentional guardrail).

### `sources/base-system/glibc/sysdeps/x86_64/__longjmp.S`
- Purpose: Core register-restoring `__longjmp` for x86_64.
- Key symbols/config: `PTR_DEMANGLE`, `CHECK_INVALID_LONGJMP`, `JB_*` offsets, shadow-stack restore (`rdsspq`, `rstorssp`, `incsspq`), probes.
- Dependencies: `jmpbuf-offsets.h`, pointer guard, CET/SHSTK macros, libc probes.
- Integration role: Runtime nonlocal jump semantics + CET shadow stack coherence.
- Risks/study notes: Security-critical control-flow path; CET and mangling mismatches can cause crashes or bypasses.

### `sources/base-system/glibc/sysdeps/x86_64/_mcount.S`
- Purpose: Profiling entry stubs `_mcount` and `__fentry__`.
- Key symbols/config: saves caller arg regs, calls `__mcount_internal`, weak alias `mcount`.
- Dependencies: ABI calling convention, gmon runtime.
- Integration role: Supports `-pg`/fentry instrumentation on x86_64 safely.
- Risks/study notes: Stack/alignment assumptions are strict; recursion avoided via Makefile noprof handling.

### `sources/base-system/glibc/sysdeps/x86_64/abort-instr.h`
- Purpose: Defines arch abort instruction.
- Key symbols/config: `ABORT_INSTRUCTION asm ("hlt")`.
- Dependencies: signal/CPU exception behavior.
- Integration role: Used where guaranteed crash is needed.
- Risks/study notes: `hlt` semantics depend on privilege context but still trap in user mode.

### `sources/base-system/glibc/sysdeps/x86_64/add_n.S`
- Purpose: GMP limb-wise add (`__mpn_add_n`) for equal-length vectors.
- Key symbols/config: unrolled loop by 4 limbs, `ADCSBB` macro (`adc` by default), carry return in `%eax`.
- Dependencies: GMP mpn calling conventions.
- Integration role: Big integer arithmetic primitive in libc-bundled GMP code.
- Risks/study notes: Carry propagation and pointer arithmetic are delicate; reused by subtraction variant via macro.

### `sources/base-system/glibc/sysdeps/x86_64/addmul_1.S`
- Purpose: GMP `__mpn_addmul_1` (multiply by limb then add).
- Key symbols/config: uses `mul`, multi-register carry chain, `ADDSUB` macro (`add` default).
- Dependencies: mpn ABI, callee-saved register discipline.
- Integration role: Core multi-precision multiplication helper.
- Risks/study notes: High complexity loop state; easy to break with minor refactors.

### `sources/base-system/glibc/sysdeps/x86_64/bsd-_setjmp.S`
- Purpose: BSD `_setjmp` tail-calls `__sigsetjmp(env,0)`.
- Key symbols/config: sets `%esi=0`, jumps to hidden or direct target.
- Dependencies: `__sigsetjmp`, PIC mode macros.
- Integration role: Ensures tail-call semantics for correct unwinding/longjmp behavior.
- Risks/study notes: Must remain tail call; C wrapper would risk extra frame.

### `sources/base-system/glibc/sysdeps/x86_64/bsd-setjmp.S`
- Purpose: BSD `setjmp` tail-calls `__sigsetjmp(env,1)`.
- Key symbols/config: sets `%esi=1`.
- Dependencies: same as `_setjmp`.
- Integration role: signal-mask-saving variant entrypoint.
- Risks/study notes: Same tail-call constraint.

### `sources/base-system/glibc/sysdeps/x86_64/check-cet.awk`
- Purpose: Verifies `readelf -n` outputs contain CET (IBT+SHSTK) note.
- Key symbols/config: `result` codes 0/1/2, `sanity` check on “Displaying notes”.
- Dependencies: Makefile-generated `.note` files.
- Integration role: post-build CET compliance gate for DSOs.
- Risks/study notes: String matching is brittle to tool output format drift.

### `sources/base-system/glibc/sysdeps/x86_64/configure`
- Purpose: Generated x86_64 configure fragment.
- Key symbols/config: tests for `-mprefer-vector-width=128`, `-z mark-plt`, CET compiler/assembler support, `-mamx-tile`, APX (`__APX_F__`), config vars output.
- Dependencies: toolchain feature probes, Autoconf cache vars.
- Integration role: Produces build-time feature toggles consumed by Makefiles/headers.
- Risks/study notes: Generated file; edit `configure.ac` instead. Probe false positives/negatives affect correctness/perf.

### `sources/base-system/glibc/sysdeps/x86_64/configure.ac`
- Purpose: Source Autoconf logic for x86_64 feature detection.
- Key symbols/config: macros `LIBC_TRY_*`, `LIBC_LINKER_FEATURE`, `LIBC_CONFIG_VAR`, CET defaults.
- Dependencies: Autoconf macro library and top-level glibc build system.
- Integration role: Canonical policy for enabling CET/APX/AMX/PLT features.
- Risks/study notes: Any logic change must regenerate `configure` and validate across GCC/Clang/binutils variants.

### `sources/base-system/glibc/sysdeps/x86_64/crti.S`
- Purpose: Prologue fragments for `.init` and `.fini`.
- Key symbols/config: defines `_init`, `_fini`, optional weak `__gmon_start__`, `_CET_ENDBR`, stack alignment.
- Dependencies: linker section concatenation with `crtn.S`.
- Integration role: Emits DT_INIT/DT_FINI function bodies.
- Risks/study notes: Must pair precisely with `crtn.S` epilogues; mismatch corrupts init/fini control flow.

### `sources/base-system/glibc/sysdeps/x86_64/crtn.S`
- Purpose: Epilogue fragments for `.init`/`.fini`.
- Key symbols/config: `addq $8,%rsp; ret` in both sections.
- Dependencies: preceding prologue from `crti.S`.
- Integration role: closes synthetic init/fini functions.
- Risks/study notes: Tiny but ABI-critical; stack adjustment must match prologue exactly.

### `sources/base-system/glibc/sysdeps/x86_64/dl-cache.h`
- Purpose: x86_64 ld.so.cache policy helpers.
- Key symbols/config: `_DL_CACHE_DEFAULT_ID=0x303`, `add_system_dir` normalization among `/lib`, `/lib64`, `/libx32`.
- Dependencies: generic `sysdeps/generic/dl-cache.h`.
- Integration role: loader search-path canonicalization and cache flag validation.
- Risks/study notes: Path rewrite logic affects library resolution precedence.

### `sources/base-system/glibc/sysdeps/x86_64/dl-cet.c`
- Purpose: Runtime CET policy enforcement for startup and `dlopen`.
- Key symbols/config: `dl_cet_info`, legacy-object scanning, permissive/always-on/off handling, `GL(dl_x86_feature_1)` sync, thread feature updates.
- Dependencies: `link_map`, tunables, CPU features, CET syscalls/helpers (`dl_cet_disable_cet`, lock/status helpers).
- Integration role: central decision engine for IBT/SHSTK enable/disable and compatibility failures.
- Risks/study notes: Security-critical and concurrency-sensitive (single-thread restrictions when disabling features).

### `sources/base-system/glibc/sysdeps/x86_64/dl-dtprocnum.h`
- Purpose: Defines number of processor-specific dynamic tags.
- Key symbols/config: `DT_THISPROCNUM DT_X86_64_NUM`.
- Dependencies: ELF dynamic tag constants.
- Integration role: sizes/indices for loader `l_info` processing.
- Risks/study notes: Incorrect value breaks tag parsing bounds.

### `sources/base-system/glibc/sysdeps/x86_64/dl-hwcaps-subdirs.c`
- Purpose: Advertises active glibc-hwcaps subdirs (`x86-64-v2/v3/v4`).
- Key symbols/config: `_dl_hwcaps_subdirs`, `_dl_hwcaps_subdirs_active`, ISA-level bit checks.
- Dependencies: CPU feature detection and `get_isa_level`.
- Integration role: runtime selection of optimized hwcaps libraries.
- Risks/study notes: Ordering is preference-sensitive; wrong bitmask changes loaded DSOs.

### `sources/base-system/glibc/sysdeps/x86_64/dl-irel.h`
- Purpose: Static binary IFUNC relocation helper.
- Key symbols/config: `ELF_MACHINE_IRELA`, `elf_irela`, accepts only `R_X86_64_IRELATIVE`.
- Dependencies: `__libc_fatal`, ELF relocation structs.
- Integration role: resolves IRELATIVE during static startup.
- Risks/study notes: Explicit hard-fail for unexpected relocation type prevents silent corruption.

### `sources/base-system/glibc/sysdeps/x86_64/dl-machine.h`
- Purpose: Core x86_64 dynamic loader machine backend.
- Key symbols/config: runtime GOT/PLT setup, resolver entrypoint macro `RTLD_START`, relocation handlers, TLS reloc handling, IFUNC, optional PLT rewrite pipeline.
- Dependencies: many loader internals (`link_map`, TLSdesc, CET, CPU features, `dl-machine-rel.h`).
- Integration role: architecture heart of ld.so relocation, lazy binding, audit hooks, and startup handoff.
- Risks/study notes: Extremely high blast radius; security/perf/ABI all concentrated here.

### `sources/base-system/glibc/sysdeps/x86_64/dl-plt-rewrite.h`
- Purpose: Arch capability hook for PLT rewrite feature.
- Key symbols/config: `dl_plt_rewrite_supported() -> true`.
- Dependencies: runtime code in `dl-machine.h`.
- Integration role: enables x86_64-specific direct-branch PLT rewriting path.
- Risks/study notes: Actual safety checks live elsewhere; this only gates capability.

### `sources/base-system/glibc/sysdeps/x86_64/dl-procinfo.c`
- Purpose: x86_64 processor capability data glue.
- Key symbols/config: includes shared x86 procinfo and declares `_dl_x86_64_runtime_resolve`.
- Dependencies: `sysdeps/x86/dl-procinfo.c`, shared/nonshared initialization mode macros.
- Integration role: provides resolver function pointer storage for loader.
- Risks/study notes: Macro-heavy inclusion style is easy to misread; context-dependent declarations.

### `sources/base-system/glibc/sysdeps/x86_64/dl-procruntime.c`
- Purpose: Runtime global storage for x86 feature state.
- Key symbols/config: `_dl_x86_feature_1`, `_dl_x86_feature_control` defaults (`ibt`, `shstk`, `plt_rewrite`).
- Dependencies: `DEFAULT_DL_X86_CET_CONTROL`, feature-control struct.
- Integration role: mutable knobs consumed by CET/PLT logic.
- Risks/study notes: Incorrect defaults change global security posture.

### `sources/base-system/glibc/sysdeps/x86_64/dl-runtime.h`
- Purpose: PLT relocation index/offset helpers.
- Key symbols/config: `reloc_offset` and `reloc_index` treat `pltn` as index.
- Dependencies: PLT ABI expectations, `_dl_profile_fixup`/audit paths.
- Integration role: avoids offset<->index churn in trampoline logic.
- Risks/study notes: Assumes x86_64 ABI contract that PLT passes index.

### `sources/base-system/glibc/sysdeps/x86_64/dl-tls.c`
- Purpose: x86_64-specific `__tls_get_addr` integration and slow path.
- Key symbols/config: compatibility alias `___tls_get_addr`, `__tls_get_addr_slow`.
- Dependencies: generic `elf/dl-tls.c`, thread DTV, generation counters.
- Integration role: TLS lookup correctness with GCC stack-alignment workaround split in asm.
- Risks/study notes: Reentrancy path and generation checks are subtle; affects all dynamic TLS accesses.

### `sources/base-system/glibc/sysdeps/x86_64/dl-tlsdesc-dynamic.h`
- Purpose: Template assembly for dynamic TLS descriptor resolver variants.
- Key symbols/config: fast path DTV/gen check; slow path saves GPR + FP/SIMD state, calls `__tls_get_addr`.
- Dependencies: `dl-trampoline-state.h`, offsets from `tlsdesc.sym`, xsave/fxsave variants.
- Integration role: instantiated by `dl-tlsdesc.S` for fxsave/xsave/xsavec resolvers.
- Risks/study notes: Register/state preservation correctness is critical for ABI and auditing.

### `sources/base-system/glibc/sysdeps/x86_64/dl-tlsdesc.S`
- Purpose: TLS descriptor resolver entrypoints.
- Key symbols/config: `_dl_tlsdesc_return`, `_dl_tlsdesc_undefweak`, dynamic variant inclusions per ISA/state-save mode.
- Dependencies: `dl-tlsdesc-dynamic.h`, CPU ISA level macros.
- Integration role: runtime implementation of TLSDESC ABI hooks.
- Risks/study notes: Multi-variant generation raises maintenance complexity.

### `sources/base-system/glibc/sysdeps/x86_64/dl-tlsdesc.h`
- Purpose: Type definitions/APIs for TLSDESC.
- Key symbols/config: `struct tlsdesc`, `tls_index`, `tlsdesc_dynamic_arg`, extern resolver declarations.
- Dependencies: pointer size guarantees across x32/x86_64.
- Integration role: shared contract between C and asm TLSdesc code.
- Risks/study notes: Layout stability is mandatory; offsets are consumed by generated asm constants.

### `sources/base-system/glibc/sysdeps/x86_64/dl-trampoline-state.h`
- Purpose: Compile-time constraints/macros for resolver state-save stack layout.
- Key symbols/config: checks alignment invariants, defines `REGISTER_SAVE_AREA`, `LOCAL_STORAGE_AREA`, `BASE`.
- Dependencies: `STATE_SAVE_ALIGNMENT`, `STATE_SAVE_OFFSET`, `DL_RUNTIME_RESOLVE_REALIGN_STACK`.
- Integration role: common foundation for trampoline/tlsdesc asm templates.
- Risks/study notes: Miscomputed constants lead to hard-to-debug register corruption.

### `sources/base-system/glibc/sysdeps/x86_64/dl-trampoline.S`
- Purpose: Instantiates PLT resolver/profile trampolines for SSE/AVX/AVX512 + xsave modes.
- Key symbols/config: includes `dl-trampoline.h` multiple times with different `VEC_SIZE` and `_dl_runtime_*` names.
- Dependencies: ISA level, shared build, vector ISA support.
- Integration role: generates concrete resolver entrypoints chosen at runtime.
- Risks/study notes: Template instantiation errors propagate to all lazy-binding calls.

### `sources/base-system/glibc/sysdeps/x86_64/dl-trampoline.h`
- Purpose: Template body for `_dl_runtime_resolve` and `_dl_runtime_profile`.
- Key symbols/config: saves registers/FPU state, calls `_dl_fixup` or `_dl_profile_fixup`, audit `pltenter/pltexit` stack frame handling.
- Dependencies: link-defines offsets, state-save macros, audit ABI structs.
- Integration role: hot-path lazy binding/auditing machinery.
- Risks/study notes: Extremely sensitive to ABI, alignment, CET ENDBR, and vector state restoration.

### `sources/base-system/glibc/sysdeps/x86_64/feature-control.h`
- Purpose: Declares loader feature policy enums/struct.
- Key symbols/config: `dl_x86_cet_control`, `dl_plt_rewrite_control`, `struct dl_x86_feature_control` bitfields.
- Dependencies: consumed by rtld globals and tunables parsing.
- Integration role: typed policy model for CET and PLT rewrite.
- Risks/study notes: Bitfield width assumptions should stay synchronized with enum ranges.

### `sources/base-system/glibc/sysdeps/x86_64/ifuncmain8.c`
- Purpose: Test driver for IFUNC selector with FP argument passing.
- Key symbols/config: calls `foo(2)` expecting `3`.
- Dependencies: `ifuncmod8.so`, test skeleton.
- Integration role: regression test for IFUNC resolution + calling convention state.
- Risks/study notes: Minimal functional test; does not cover broader IFUNC edge cases.

### `sources/base-system/glibc/sysdeps/x86_64/ifuncmod8.c`
- Purpose: IFUNC test module providing `foo` selector.
- Key symbols/config: `foo` declared `%gnu_indirect_function`, selector mutates `xmm0`, returns `foo_impl`.
- Dependencies: SIMD intrinsics, stack-protector inhibition macro.
- Integration role: validates selector can use FP/vector context safely.
- Risks/study notes: Crafted to catch resolver ABI/state-save bugs.

### `sources/base-system/glibc/sysdeps/x86_64/isa-default-impl.h`
- Purpose: Chooses default implementation file by minimum ISA level.
- Key symbols/config: `DEFAULT_IMPL_V1..V4`, `ISA_DEFAULT_IMPL`, compile-time errors on missing/unsupported level.
- Dependencies: `isa-level.h`.
- Integration role: backbone for many string/memory dispatcher wrappers.
- Risks/study notes: Build-time selection only; runtime cpu dispatch lives elsewhere.

### `sources/base-system/glibc/sysdeps/x86_64/isa.h`
- Purpose: Defines architecture minimum ISA identifier.
- Key symbols/config: `MINIMUM_ISA 8664`.
- Dependencies: generic ISA framework.
- Integration role: baseline arch classification for sysdeps.
- Risks/study notes: Mostly declarative; wrong value misroutes many includes.

### `sources/base-system/glibc/sysdeps/x86_64/jmpbuf-offsets.h`
- Purpose: Index constants for saved registers in `__jmp_buf`.
- Key symbols/config: `JB_RBX..JB_PC`, `JB_SIZE`.
- Dependencies: used by setjmp/longjmp asm and unwind helpers.
- Integration role: shared ABI map between save/restore paths.
- Risks/study notes: Any offset drift is catastrophic control-flow breakage.

### `sources/base-system/glibc/sysdeps/x86_64/jmpbuf-unwind.h`
- Purpose: Helpers/macros to test whether longjmp unwinds past a frame.
- Key symbols/config: `_JMPBUF_UNWINDS*`, `_jmpbuf_sp` with `PTR_DEMANGLE`, `__libc_unwind_longjmp`.
- Dependencies: unwind API, pointer guard, jmpbuf offsets.
- Integration role: exception/unwind compatibility around longjmp.
- Risks/study notes: Pointer mangling must match setjmp/longjmp exactly.

### `sources/base-system/glibc/sysdeps/x86_64/l10nflist.c`
- Purpose: Optional POPCNT optimization hook for locale filename list logic.
- Key symbols/config: `pop()` using `_mm_popcnt_u32`, `ARCH_POP`.
- Dependencies: `__POPCNT__`, generic `intl/l10nflist.c`.
- Integration role: faster population count where compiler target supports POPCNT.
- Risks/study notes: Compile-time feature only; fallback comes from included generic code.

### `sources/base-system/glibc/sysdeps/x86_64/ldsodefs.h`
- Purpose: x86_64 extension wrapper around generic `ldsodefs.h`.
- Key symbols/config: includes `feature-control.h`, then `#include_next <ldsodefs.h>`.
- Dependencies: preprocessor include ordering.
- Integration role: injects x86 feature control types into rtld global definitions.
- Risks/study notes: Include-order bugs here can cascade through loader internals.

### `sources/base-system/glibc/sysdeps/x86_64/libc-start.h`
- Purpose: Static executable startup hooks (IREL + CET setup).
- Key symbols/config: `ARCH_SETUP_IREL`, `ARCH_SETUP_TLS`, `get_cet_feature`, PT_GNU_PROPERTY scan.
- Dependencies: cpu features, main link_map, CET enable macros.
- Integration role: early static startup alignment with CET properties and kernel state.
- Risks/study notes: Must not return after shadow-stack enabling path; startup ordering is security-critical.

### `sources/base-system/glibc/sysdeps/x86_64/link-defines.sym`
- Purpose: Generates asm constants for audit struct sizes/offsets.
- Key symbols/config: `LR_*`, `LRV_*`, vector/XMM/YMM/ZMM sizes.
- Dependencies: `link.h` ABI layout.
- Integration role: consumed by trampoline asm for correct field addressing.
- Risks/study notes: Tight coupling to `La_x86_64_*` structs; ABI changes require regeneration.

### `sources/base-system/glibc/sysdeps/x86_64/link_map.h`
- Purpose: Adds x86_64-specific field to `struct link_map`.
- Key symbols/config: `bool l_has_jump_slot_reloc;`.
- Dependencies: includes shared x86 `link_map.h`.
- Integration role: tracks whether object has JUMP_SLOT relocations (used by PLT rewrite decision).
- Risks/study notes: Struct layout compatibility matters across loader objects.

### `sources/base-system/glibc/sysdeps/x86_64/locale-defines.sym`
- Purpose: Generates locale struct offsets/constants for asm users.
- Key symbols/config: `LOCALE_T___LOCALES`, `_NL_CTYPE_NONASCII_CASE`, values array offsets/sizes.
- Dependencies: locale internal headers.
- Integration role: supports locale-aware optimized asm routines.
- Risks/study notes: Locale struct drift can break casefolding/string routines subtly.

### `sources/base-system/glibc/sysdeps/x86_64/localplt.data`
- Purpose: Whitelist of expected PLT/GOT relocations.
- Key symbols/config: allowed entries for `malloc` family and `matherr`.
- Dependencies: `scripts/check-localplt.awk`, linker relocation behavior.
- Integration role: regression gate preventing unintended PLT usage growth.
- Risks/study notes: Binutils behavior changes may require updates; too-permissive entries hide regressions.

### `sources/base-system/glibc/sysdeps/x86_64/lshift.S`
- Purpose: GMP `__mpn_lshift` limb-array left shift.
- Key symbols/config: unrolled by 4, `shld`/`shl`, returns shifted-out high bits in `%rax`.
- Dependencies: mpn ABI.
- Integration role: multiprecision shift primitive.
- Risks/study notes: Edge-length buckets (`n mod 4`) are hand-optimized and error-prone.

### `sources/base-system/glibc/sysdeps/x86_64/machine-gmon.h`
- Purpose: x86_64 profiling declarations/macros.
- Key symbols/config: `mcount_internal` aliasing, `_MCOUNT_DECL`, `MCOUNT` empty.
- Dependencies: `_mcount.S` implementation.
- Integration role: wires gmon interface without generic builtin return-address logic.
- Risks/study notes: Intent is to avoid clobbering regs; mixing with other mcount assumptions can break profiling.

### `sources/base-system/glibc/sysdeps/x86_64/math-use-builtins-ffs.h`
- Purpose: Enable compiler builtins for `ffs`/`ffsll`.
- Key symbols/config: `USE_FFS_BUILTIN`, `USE_FFSLL_BUILTIN`.
- Dependencies: compiler builtin support.
- Integration role: performance/size optimization for math bitscan routines.
- Risks/study notes: Usually low risk; depends on compiler correctness.

### `sources/base-system/glibc/sysdeps/x86_64/memchr.S`
- Purpose: non-multiarch/rtld dispatch wrapper for `__memchr`.
- Key symbols/config: default impls V1 SSE2, V3 AVX2, V4 EVEX; aliases.
- Dependencies: `isa-default-impl.h`, multiarch backend files.
- Integration role: compile-time ISA baseline binding.
- Risks/study notes: Wrong include mapping can silently downgrade performance or break rtld constraints.

### `sources/base-system/glibc/sysdeps/x86_64/memcmp.S`
- Purpose: wrapper selecting memcmp implementation.
- Key symbols/config: V1 SSE2, V3 AVX2-MOVBE, V4 EVEX-MOVBE; alias `bcmp`.
- Dependencies: isa-default infra.
- Integration role: default memcmp binding for non-runtime-dispatch builds.
- Risks/study notes: MOVBE variants assume relevant ISA at selected baseline.

### `sources/base-system/glibc/sysdeps/x86_64/memcmpeq.S`
- Purpose: wrapper for internal `__memcmpeq`.
- Key symbols/config: SSE2/AVX2/EVEX defaults, hidden def.
- Dependencies: multiarch impl files.
- Integration role: equality-specialized compare path used internally.
- Risks/study notes: Internal symbol visibility matters for inlining/callsites.

### `sources/base-system/glibc/sysdeps/x86_64/memcpy.S`
- Purpose: indicates memcpy implementation is provided via `memmove.S`.
- Key symbols/config: comment-only forwarding.
- Dependencies: symbol aliasing in `memmove.S`.
- Integration role: avoids duplicate implementation.
- Risks/study notes: readers must inspect `memmove.S` for actual behavior/versioning.

### `sources/base-system/glibc/sysdeps/x86_64/memcpy_chk.S`
- Purpose: fortify checked `__memcpy_chk` for static builds.
- Key symbols/config: compare `len` vs object size (`%rdx` vs `%rcx`), jump to `__chk_fail` or `memcpy`.
- Dependencies: only built when `!SHARED`.
- Integration role: avoids pulling chk machinery into normal memcpy path in static archives.
- Risks/study notes: register contract must match fortified call ABI.

### `sources/base-system/glibc/sysdeps/x86_64/memmove.S`
- Purpose: central memmove/memcpy/mempcpy implementation selector and alias hub.
- Key symbols/config: impls SSE2/AVX/EVEX ERMS, symbol macro plumbing, versioned `memcpy@GLIBC_2.14`.
- Dependencies: multiarch asm files, shlib compat macros.
- Integration role: defines ABI-visible relationships among move/copy symbols.
- Risks/study notes: ABI/versioning-sensitive; symbol alias mistakes are high impact.

### `sources/base-system/glibc/sysdeps/x86_64/memmove_chk.S`
- Purpose: static-build checked `__memmove_chk`.
- Key symbols/config: bounds check then jump `memmove` or `__chk_fail`.
- Dependencies: same pattern as memcpy_chk.
- Integration role: fortified static wrapper.
- Risks/study notes: simple but must preserve tail behavior/perf for success path.

### `sources/base-system/glibc/sysdeps/x86_64/mempcpy.S`
- Purpose: comment-only forwarding (`implemented in memcpy.S` path).
- Key symbols/config: none beyond note.
- Dependencies: memmove/memcpy symbol hub.
- Integration role: keeps source tree structure consistent.
- Risks/study notes: code location indirection can confuse audits.

### `sources/base-system/glibc/sysdeps/x86_64/mempcpy_chk.S`
- Purpose: static checked `__mempcpy_chk`.
- Key symbols/config: bounds check then jump `__mempcpy`.
- Dependencies: non-shared build.
- Integration role: fortify wrapper analogous to memcpy/memmove.
- Risks/study notes: uses internal `__mempcpy` symbol, so alias stability matters.

### `sources/base-system/glibc/sysdeps/x86_64/memrchr.S`
- Purpose: wrapper dispatch for `__memrchr`.
- Key symbols/config: SSE2/AVX2/EVEX defaults, weak alias `memrchr`.
- Dependencies: `isa-default-impl.h`.
- Integration role: baseline-specific reverse-search routine.
- Risks/study notes: same wrapper pattern as other string/mem functions.

### `sources/base-system/glibc/sysdeps/x86_64/memset.S`
- Purpose: wrapper for memset/wmemset implementations.
- Key symbols/config: impl set SSE2/AVX2/EVEX ERMS; exports hidden defs and `wmemset` aliases in libc.
- Dependencies: multiarch backends, symbol macros.
- Integration role: unified byte/wide memset bindings.
- Risks/study notes: wide-char aliasing tied to libc build context (`IS_IN(libc)`).

### `sources/base-system/glibc/sysdeps/x86_64/memset_chk.S`
- Purpose: static checked `__memset_chk`.
- Key symbols/config: bounds check then jump `memset`.
- Dependencies: `!SHARED`.
- Integration role: fortify wrapper.
- Risks/study notes: same as other chk wrappers.

### `sources/base-system/glibc/sysdeps/x86_64/mul_1.S`
- Purpose: GMP `__mpn_mul_1` (vector × single limb).
- Key symbols/config: unrolled loop, carries via `%r10/%rdx`, returns final carry in `%rax`.
- Dependencies: mpn ABI, preserves `%rbx`.
- Integration role: core multiprecision primitive.
- Risks/study notes: complicated unroll states; correctness must be verified with exhaustive limb tests.

### `sources/base-system/glibc/sysdeps/x86_64/preconfigure`
- Purpose: generated preconfigure fragment selecting x32 vs x86_64/64.
- Key symbols/config: probe for `__ILP32__`, sets `machine=x86_64/x32` or `x86_64/64`.
- Dependencies: compiler default mode.
- Integration role: early sysdeps directory selection.
- Risks/study notes: cross-toolchain defaults can surprise; generated file not hand-edited.

### `sources/base-system/glibc/sysdeps/x86_64/preconfigure.ac`
- Purpose: Autoconf source for x32 preselection logic.
- Key symbols/config: `AC_CACHE_CHECK` with `AC_TRY_COMPILE` on `__ILP32__`.
- Dependencies: autoconf.
- Integration role: source-of-truth for generated preconfigure script.
- Risks/study notes: legacy `AC_TRY_COMPILE` style but clear intent.

### `sources/base-system/glibc/sysdeps/x86_64/rawmemchr.S`
- Purpose: wrapper dispatch for `__rawmemchr`.
- Key symbols/config: SSE2/AVX2/EVEX defaults; weak alias `rawmemchr`.
- Dependencies: isa-default machinery.
- Integration role: default raw search binding.
- Risks/study notes: no bounds argument by design; callers must guarantee terminator exists.

### `sources/base-system/glibc/sysdeps/x86_64/rshift.S`
- Purpose: GMP `__mpn_rshift` limb-array right shift.
- Key symbols/config: unrolled `shrd`/`shr`, size-class branches.
- Dependencies: mpn ABI.
- Integration role: multiprecision right shift primitive.
- Risks/study notes: boundary cases for small `n` and carry-out in `%rax` deserve targeted tests.

### `sources/base-system/glibc/sysdeps/x86_64/rtld-offsets.sym`
- Purpose: generates rtld global offset constants.
- Key symbols/config: `GL_TLS_GENERATION_OFFSET`.
- Dependencies: `struct rtld_global` layout.
- Integration role: used by assembly fast paths (`tls_get_addr.S`).
- Risks/study notes: loader struct layout changes require regen/rebuild of asm users.

### `sources/base-system/glibc/sysdeps/x86_64/setjmp.S`
- Purpose: x86_64 `__sigsetjmp` implementation.
- Key symbols/config: saves callee-saved regs + mangled SP/PC; optional SHSTK save; tail call `__sigjmp_save` (except rtld).
- Dependencies: pointer guard, jmpbuf offsets, CET feature offset.
- Integration role: counterpart to `__longjmp.S`.
- Risks/study notes: save format must stay synchronized with longjmp/unwind macros.

### `sources/base-system/glibc/sysdeps/x86_64/stackguard-macros.h`
- Purpose: access macros for canaries in TCB via `%fs`.
- Key symbols/config: `STACK_CHK_GUARD`, `POINTER_CHK_GUARD`.
- Dependencies: `tcbhead_t` layout.
- Integration role: stack protector/pointer guard retrieval in libc internals.
- Risks/study notes: TCB layout drift would silently weaken protection if mismatched.

### `sources/base-system/glibc/sysdeps/x86_64/stackinfo.h`
- Purpose: stack growth/protection metadata and SP access helpers.
- Key symbols/config: `_STACK_GROWS_DOWN`, `DEFAULT_STACK_PROT_PERMS` includes `PROT_EXEC`, `stackinfo_get_sp/sub_sp`.
- Dependencies: ABI registers (`rsp`/`esp`), ELF stack policy.
- Integration role: used by allocation/unwind internals.
- Risks/study notes: executable-stack default is intentionally conservative absent PT_GNU_STACK.

### `sources/base-system/glibc/sysdeps/x86_64/start.S`
- Purpose: process entry `_start` for ELF x86_64 ABI.
- Key symbols/config: extracts argc/argv/env, aligns stack, passes args to `__libc_start_main`, halts if return.
- Dependencies: ABI register conventions, GOT call to `__libc_start_main`.
- Integration role: canonical crt startup path into libc runtime.
- Risks/study notes: tiny changes here can break all executables.

### `sources/base-system/glibc/sysdeps/x86_64/stpcpy.S`
- Purpose: wrapper dispatch for `__stpcpy`.
- Key symbols/config: defaults SSE2-unaligned/AVX2/EVEX; weak alias `stpcpy`.
- Dependencies: isa-default includes.
- Integration role: compile-time default implementation binding.
- Risks/study notes: standard wrapper pattern.

### `sources/base-system/glibc/sysdeps/x86_64/stpncpy.S`
- Purpose: wrapper dispatch for `__stpncpy`.
- Key symbols/config: SSE2-unaligned/AVX2/EVEX defaults.
- Dependencies: isa-default.
- Integration role: baseline binding.
- Risks/study notes: same wrapper caveats.

### `sources/base-system/glibc/sysdeps/x86_64/strcasecmp.S`
- Purpose: placeholder note; real implementation through `strcasecmp_l.S`.
- Key symbols/config: comment only.
- Dependencies: `strcasecmp_l` machinery.
- Integration role: source-tree redirection.
- Risks/study notes: auditing should follow actual implementation file.

### `sources/base-system/glibc/sysdeps/x86_64/strcasecmp_l-nonascii.c`
- Purpose: builds non-ASCII locale-aware `__strcasecmp_l_nonascii` from generic source.
- Key symbols/config: macro remap `__strcasecmp_l`, `USE_IN_EXTENDED_LOCALE_MODEL`.
- Dependencies: `string/strcasecmp.c`.
- Integration role: extended locale fallback/helper built in string subdir.
- Risks/study notes: macro-inclusion pattern requires careful symbol tracking.

### `sources/base-system/glibc/sysdeps/x86_64/strcasecmp_l.S`
- Purpose: dispatch for `__strcasecmp_l`/`__strcasecmp`.
- Key symbols/config: impl tiers SSE2/SSE4.2/AVX2/EVEX; exports weak aliases.
- Dependencies: isa-default impl selection.
- Integration role: case-insensitive compare baseline binding.
- Risks/study notes: comments note SSE4.2 regressions on some CPUs.

### `sources/base-system/glibc/sysdeps/x86_64/strcat.S`
- Purpose: wrapper dispatch for `strcat`.
- Key symbols/config: SSE2-unaligned/AVX2/EVEX defaults.
- Dependencies: isa-default.
- Integration role: baseline string concat selection.
- Risks/study notes: wrapper only; behavior defined in backend files.

### `sources/base-system/glibc/sysdeps/x86_64/strchr-isa-default-impl.h`
- Purpose: maps ISA level to default `__strchr_*` symbol names.
- Key symbols/config: `DEFAULT_STRCHR` selection for levels 1-4.
- Dependencies: `isa-level.h`.
- Integration role: used by strchr-family dispatch compositions.
- Risks/study notes: compile-time mapping must align with available backend symbols.

### `sources/base-system/glibc/sysdeps/x86_64/strchr.S`
- Purpose: wrapper dispatch for `strchr`.
- Key symbols/config: SSE2/AVX2/EVEX defaults; alias `index`.
- Dependencies: isa-default.
- Integration role: baseline char search binding.
- Risks/study notes: alias compatibility for BSD `index` preserved here.

### `sources/base-system/glibc/sysdeps/x86_64/strchrnul.S`
- Purpose: wrapper dispatch for `__strchrnul`.
- Key symbols/config: SSE2/AVX2/EVEX defaults; weak alias `strchrnul`.
- Dependencies: isa-default.
- Integration role: baseline nul-or-char search routine.
- Risks/study notes: internal/external visibility separation via hidden def.

### `sources/base-system/glibc/sysdeps/x86_64/strcmp.S`
- Purpose: wrapper dispatch for `strcmp`.
- Key symbols/config: SSE2 / SSE2-unaligned / AVX2 / EVEX defaults with comment on SSE4.2 drawback.
- Dependencies: isa-default.
- Integration role: baseline string compare implementation.
- Risks/study notes: chosen default intentionally avoids `pcmpstri` sensitivity.

### `sources/base-system/glibc/sysdeps/x86_64/strcpy.S`
- Purpose: wrapper dispatch for `strcpy`.
- Key symbols/config: SSE2-unaligned/AVX2/EVEX defaults.
- Dependencies: isa-default.
- Integration role: baseline copy routine.
- Risks/study notes: wrapper only.

### `sources/base-system/glibc/sysdeps/x86_64/strcspn-generic.c`
- Purpose: conditionally builds `strcspn-generic` helper for ISA>=2.
- Key symbols/config: includes `multiarch/strcspn-generic.c` only when needed.
- Dependencies: `MINIMUM_X86_ISA_LEVEL`.
- Integration role: supports SSE4 strcspn backend dependency.
- Risks/study notes: build-time dependency glue; easy to miss in non-multiarch configs.

### `sources/base-system/glibc/sysdeps/x86_64/strcspn.c`
- Purpose: strcspn hook choosing generic C (ISA1) or SSE4 backend.
- Key symbols/config: `STRCSPN` macro path for ISA>=2.
- Dependencies: `string/strcspn.c` or `multiarch/strcspn-sse4.c`.
- Integration role: baseline-specific implementation selection.
- Risks/study notes: mixed C/asm backend path can diverge behavior if not tested.

### `sources/base-system/glibc/sysdeps/x86_64/strlen.S`
- Purpose: wrapper dispatch for `strlen`.
- Key symbols/config: SSE2/AVX2/EVEX defaults.
- Dependencies: isa-default.
- Integration role: baseline length routine.
- Risks/study notes: hidden builtin def important for internal call optimization.

### `sources/base-system/glibc/sysdeps/x86_64/strncase.S`
- Purpose: placeholder note; implemented via `strncase_l.S`.
- Key symbols/config: comment only.
- Dependencies: strncase_l dispatch.
- Integration role: redirection.
- Risks/study notes: same as strcasecmp placeholder.

### `sources/base-system/glibc/sysdeps/x86_64/strncase_l-nonascii.c`
- Purpose: builds non-ASCII locale-aware `__strncasecmp_l_nonascii`.
- Key symbols/config: remaps `__strncasecmp_l` and includes generic `string/strncase.c`.
- Dependencies: locale model macros.
- Integration role: helper backend for extended locale paths.
- Risks/study notes: macro inclusion requires symbol audit during refactors.

### `sources/base-system/glibc/sysdeps/x86_64/strncase_l.S`
- Purpose: dispatch for `__strncasecmp_l` and `__strncasecmp`.
- Key symbols/config: SSE2/SSE4.2/AVX2/EVEX defaults, weak aliases.
- Dependencies: isa-default.
- Integration role: case-insensitive length-bounded compare.
- Risks/study notes: same SSE4.2 caveat as strcasecmp_l.

### `sources/base-system/glibc/sysdeps/x86_64/strncat.S`
- Purpose: wrapper dispatch for `strncat`.
- Key symbols/config: SSE2-unaligned/AVX2/EVEX defaults; strong alias `__strncat`.
- Dependencies: isa-default.
- Integration role: exported and internal symbol linkage.
- Risks/study notes: aliasing affects fortified/internal call sites.

### `sources/base-system/glibc/sysdeps/x86_64/strncmp.S`
- Purpose: wrapper dispatch for `strncmp`.
- Key symbols/config: SSE2/SSE4.2/AVX2/EVEX defaults.
- Dependencies: isa-default.
- Integration role: baseline bounded compare selection.
- Risks/study notes: SSE4.2 path has known CPU-specific regressions.

### `sources/base-system/glibc/sysdeps/x86_64/strncpy.S`
- Purpose: wrapper dispatch for `strncpy`.
- Key symbols/config: SSE2-unaligned/AVX2/EVEX defaults.
- Dependencies: isa-default.
- Integration role: baseline fixed-length copy routine.
- Risks/study notes: semantics are legacy/tricky; backend must preserve zero-fill contract.

### `sources/base-system/glibc/sysdeps/x86_64/strnlen.S`
- Purpose: wrapper dispatch for `__strnlen`.
- Key symbols/config: SSE2/AVX2/EVEX defaults; exports `strnlen`.
- Dependencies: isa-default.
- Integration role: bounded length routine.
- Risks/study notes: dual hidden defs (`__strnlen` and `strnlen`) are intentional.

### `sources/base-system/glibc/sysdeps/x86_64/strpbrk-generic.c`
- Purpose: conditional build glue for `strpbrk-generic` at ISA>=2.
- Key symbols/config: includes multiarch generic helper.
- Dependencies: ISA-level macro.
- Integration role: dependency of SSE4 `strpbrk`.
- Risks/study notes: missing this file in builds causes unresolved references.

### `sources/base-system/glibc/sysdeps/x86_64/strpbrk.c`
- Purpose: hook selecting C `strpbrk` (ISA1) or SSE4 path.
- Key symbols/config: `STRPBRK` macro for SSE4 include.
- Dependencies: generic string source or multiarch SSE4 implementation.
- Integration role: baseline selection.
- Risks/study notes: behavior parity between C and SSE4 implementations should be regression-tested.

### `sources/base-system/glibc/sysdeps/x86_64/strrchr.S`
- Purpose: wrapper dispatch for `strrchr`.
- Key symbols/config: SSE2/AVX2/EVEX defaults; alias `rindex`.
- Dependencies: isa-default.
- Integration role: baseline reverse-char-search binding.
- Risks/study notes: BSD alias compatibility maintained here.

### `sources/base-system/glibc/sysdeps/x86_64/strspn-generic.c`
- Purpose: conditional build glue for `strspn-generic` at ISA>=2.
- Key symbols/config: includes multiarch generic helper.
- Dependencies: ISA level.
- Integration role: supports SSE4 `strspn` backend.
- Risks/study notes: same glue pattern as `strcspn/strpbrk` generic hooks.

### `sources/base-system/glibc/sysdeps/x86_64/strspn.c`
- Purpose: hook selecting C or SSE4 `strspn`.
- Key symbols/config: ISA1 uses `string/strspn.c`; higher uses `multiarch/strspn-sse4.c`.
- Dependencies: ISA-level compile-time selection.
- Integration role: baseline binding for prefix-span routine.
- Risks/study notes: mixed backend codepaths need parity tests.

### `sources/base-system/glibc/sysdeps/x86_64/sub_n.S`
- Purpose: GMP `__mpn_sub_n` generated by reusing `add_n.S`.
- Key symbols/config: `func __mpn_sub_n`, `ADCSBB sbb`.
- Dependencies: macro-parametrized include of `add_n.S`.
- Integration role: subtraction primitive with shared optimized loop body.
- Risks/study notes: clever reuse; edits to `add_n.S` affect both add/sub semantics.

### `sources/base-system/glibc/sysdeps/x86_64/submul_1.S`
- Purpose: GMP `__mpn_submul_1` via `addmul_1.S` template.
- Key symbols/config: `func __mpn_submul_1`, `ADDSUB sub`.
- Dependencies: macro include of `addmul_1.S`.
- Integration role: multiply-subtract primitive.
- Risks/study notes: same template-coupling risk as `sub_n.S`.

### `sources/base-system/glibc/sysdeps/x86_64/sysdep.h`
- Purpose: x86_64 sysdep macro hub for C and asm.
- Key symbols/config: CET feature bits, `ENTRY_P2ALIGN`, profiling `CALL_MCOUNT`, jump target rules, LP register macros, vector zeroing helpers.
- Dependencies: base x86 sysdep, LP size header, build flags (`SHARED`, `PROF`, CET).
- Integration role: foundational macro layer used by most x86_64 assembly.
- Risks/study notes: macro changes can globally alter calling/CFI/security behavior.

### `sources/base-system/glibc/sysdeps/x86_64/tls_get_addr.S`
- Purpose: stack-aligning fast/slow `__tls_get_addr` asm wrapper (shared builds).
- Key symbols/config: fast path generation/module lookup; slow path aligns stack then calls `__tls_get_addr_slow`.
- Dependencies: DTV offsets, rtld TLS generation offset, `tlsdesc.h`.
- Integration role: fixes GCC PR58066 while preserving fast-path TLS performance.
- Risks/study notes: alignment and offset correctness are crucial for all TLS accesses.

### `sources/base-system/glibc/sysdeps/x86_64/tlsdesc.c`
- Purpose: overrides `_dl_unmap` to also free TLS descriptor hash table.
- Key symbols/config: calls `_dl_unmap_segments`; `htab_delete(map->l_mach.tlsdesc_table)`.
- Dependencies: tlsdeschtab and link_map machine fields.
- Integration role: resource cleanup for dlopen/dlclose TLSdesc metadata.
- Risks/study notes: cleanup path correctness matters for long-running plugin-heavy processes.

### `sources/base-system/glibc/sysdeps/x86_64/tlsdesc.sym`
- Purpose: generates assembly offsets for TLSdesc/TLS index/DTV fields.
- Key symbols/config: `DTV_OFFSET`, `TLSDESC_*`, `TI_*_OFFSET`.
- Dependencies: struct layouts in `pthread`, `tlsdesc`, `tls_index`.
- Integration role: consumed by TLSdesc and tls_get_addr asm fast paths.
- Risks/study notes: struct layout drift must be synchronized by regenerating constants.

### `sources/base-system/glibc/sysdeps/x86_64/tst-audit.h`
- Purpose: architecture mapping helpers for audit tests.
- Key symbols/config: maps `pltenter/pltexit`, `La_regs`, `La_retval` per LP64 vs x32.
- Dependencies: link auditing ABI names.
- Integration role: shared header reducing duplication across audit test modules.
- Risks/study notes: keeps tests dual-ABI aware; wrong mapping invalidates test assumptions.

### `sources/base-system/glibc/sysdeps/x86_64/tst-audit10-aux.c`
- Purpose: AVX512 helper test function.
- Key symbols/config: calls `audit_test` with zeroed ZMM args; expects returned vector set to `0x12349876`; returns 77 when not compiled with AVX512.
- Dependencies: `immintrin.h`, `memcmp`.
- Integration role: validates register preservation/mutation path under AVX512.
- Risks/study notes: compile-time and runtime feature checks are split across aux/main.

### `sources/base-system/glibc/sysdeps/x86_64/tst-audit10.c`
- Purpose: main AVX512 audit trampoline test.
- Key symbols/config: `avx512_enabled()` via CPUID + XGETBV; executes aux or skips (77).
- Dependencies: CPU feature detection intrinsics.
- Integration role: prevents false failures on unsupported machines.
- Risks/study notes: relies on OSXSAVE state bits, not just CPU flags.

### `sources/base-system/glibc/sysdeps/x86_64/tst-audit3.c`
- Purpose: baseline XMM register preservation audit test.
- Key symbols/config: calls `audit_test` with zero vectors and checks unchanged return.
- Dependencies: `tst-auditmod3a/b` modules and audit loader path.
- Integration role: regression test for SSE register integrity across PLT audit.
- Risks/study notes: simple functional guard; complements mutation tests.

### `sources/base-system/glibc/sysdeps/x86_64/tst-audit4-aux.c`
- Purpose: AVX aux checker (`-mavx` compiled part).
- Key symbols/config: expects `audit_test` return vector rewritten to sentinel; skips with 77 when `__AVX__` absent.
- Dependencies: AVX intrinsics.
- Integration role: part of AVX register-preservation test pair.
- Risks/study notes: compile-time AVX gating prevents illegal instruction on non-AVX toolchains.

### `sources/base-system/glibc/sysdeps/x86_64/tst-audit4.c`
- Purpose: AVX runtime feature gate and test driver.
- Key symbols/config: CPUID + XGETBV for AVX enablement; runs aux or skips.
- Dependencies: `tst-audit4-aux`.
- Integration role: robust runtime gating for AVX audit tests.
- Risks/study notes: necessary to avoid spurious CI failures on older kernels/CPUs.

### `sources/base-system/glibc/sysdeps/x86_64/tst-audit5.c`
- Purpose: SSE audit test variant expecting modified return vector.
- Key symbols/config: input zero vectors, expects return set to `0x12349876`.
- Dependencies: paired audit modules 5a/5b.
- Integration role: validates that audit module can modify retval without ABI breakage.
- Risks/study notes: targeted at pltexit return-register handling.

### `sources/base-system/glibc/sysdeps/x86_64/tst-audit6.c`
- Purpose: mixed AVX/SSE audit consistency test driver.
- Key symbols/config: runtime AVX check; validates returned XMM sentinel `0x98abcdef`.
- Dependencies: audit modules 6a/6b/6c and CPU checks.
- Integration role: exercises vector register handoff under AVX-enabled path.
- Risks/study notes: conditional execution can hide regressions on AVX-incapable platforms.

### `sources/base-system/glibc/sysdeps/x86_64/tst-audit7.c`
- Purpose: reuses `tst-audit6.c` test logic.
- Key symbols/config: single include of previous test source.
- Dependencies: build-level differences in linked modules/env create distinct scenario.
- Integration role: variant test scenario with shared logic.
- Risks/study notes: include-based reuse can obscure differences unless build rules are inspected.

### `sources/base-system/glibc/sysdeps/x86_64/tst-auditmod10a.c`
- Purpose: target function for AVX512 audit test.
- Key symbols/config: `audit_test` verifies each ZMM arg equals lane-specific constants 1..8.
- Dependencies: AVX512 intrinsics; compiled only under `__AVX512F__`.
- Integration role: detects parameter corruption from trampolines/audit callbacks.
- Risks/study notes: strict memcmp checks make failures very diagnostic.

### `sources/base-system/glibc/sysdeps/x86_64/tst-auditmod10b.c`
- Purpose: AVX512 audit library implementing `la_*`, `pltenter`, `pltexit`.
- Key symbols/config: logs audit events; `pltenter_avx512f` mutates incoming regs and clobbers live ZMM; `pltexit_avx512f` validates/restores sentinel.
- Dependencies: audit ABI (`link.h`, `tst-audit.h`), CPUID/XGETBV, AVX512 intrinsics.
- Integration role: stress-tests dynamic linker trampoline save/restore and audit-frame paths.
- Risks/study notes: intentionally intrusive; excellent reference for audit ABI structure fields.

### `sources/base-system/glibc/sysdeps/x86_64/tst-auditmod3a.c`
- Purpose: baseline audited function for SSE test.
- Key symbols/config: ensures all XMM args are zero and returns zero vector.
- Dependencies: module loaded by test harness.
- Integration role: detects corruption before audit mutations are introduced.
- Risks/study notes: straightforward oracle function.

### `sources/base-system/glibc/sysdeps/x86_64/tst-auditmod3b.c`
- Purpose: SSE audit module that intentionally clobbers XMM regs in `pltenter/pltexit`.
- Key symbols/config: full set of `la_*` callbacks, writes `-1` to `xmm0..xmm7`.
- Dependencies: rtld auditing API and test header mappings.
- Integration role: verifies linker preserves function ABI despite audit-side vector clobbering.
- Risks/study notes: core regression detector for trampoline register-save correctness.

### `sources/base-system/glibc/sysdeps/x86_64/tst-auditmod4a.c`
- Purpose: AVX target function validating arg vectors 1..8.
- Key symbols/config: checks eight `__m256i` inputs, returns zero vector.
- Dependencies: compiled only with AVX support.
- Integration role: counterpart for AVX audit stress tests.
- Risks/study notes: strict vector checks expose lane/state save issues.

### `sources/base-system/glibc/sysdeps/x86_64/tst-auditmod4b.c`
- Purpose: AVX audit module mutating/validating `lr_vector`/retval.
- Key symbols/config: in `pltenter`, verifies zeroed vectors then writes patterns; in `pltexit`, verifies and sets sentinel return vector.
- Dependencies: audit ABI, AVX runtime check helper.
- Integration role: tests AVX register preservation across resolver and audit callbacks.
- Risks/study notes: frame-size manipulation (`*framesizep=1024`) exercises copied-stack path too.

### `sources/base-system/glibc/sysdeps/x86_64/tst-auditmod5a.c`
- Purpose: SSE target function expecting XMM args 1..8.
- Key symbols/config: validates each arg and returns zero vector.
- Dependencies: used with auditmod5b.
- Integration role: detects correct parameter rewriting by audit module.
- Risks/study notes: complements 5b’s register mutation behavior.

### `sources/base-system/glibc/sysdeps/x86_64/tst-auditmod5b.c`
- Purpose: SSE audit module that rewrites input regs and return regs via `La_x86_64_*` fields.
- Key symbols/config: `pltenter` checks zero args, sets `lr_xmm[i]`; `pltexit` validates `inregs` and sets `lrv_xmm0`.
- Dependencies: audit ABI structures and callbacks.
- Integration role: validates audit register-structure translation path (not just raw clobbering).
- Risks/study notes: good reference for manipulating `La_x86_64_regs/retval` safely.

### `sources/base-system/glibc/sysdeps/x86_64/tst-auditmod6a.c`
- Purpose: target function for mixed XMM/YMM audit scenario.
- Key symbols/config: expects values `0x100..0x107` across args.
- Dependencies: module pairing with 6b/6c.
- Integration role: verifies transformed arguments after complex audit rewriting.
- Risks/study notes: distinguishes each lane/arg to catch ordering bugs.

### `sources/base-system/glibc/sysdeps/x86_64/tst-auditmod6b.c`
- Purpose: complex AVX audit module checking both XMM and YMM views.
- Key symbols/config: `pltenter` verifies zero state, sets alternating `lr_xmm` and `lr_vector.ymm`; `pltexit` validates mixed-width propagation and sets sentinel.
- Dependencies: audit ABI, AVX checks, cpuid.
- Integration role: stress test for interoperability between XMM legacy slots and wider vector slots in trampolines.
- Risks/study notes: one of the best files for understanding glibc’s AVX audit compatibility handling.

