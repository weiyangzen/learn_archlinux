# Research: sources/virtualization-containers/qemu/include/exec/helper-proto-common.h

Source group: `group-036367-89dc431dde37`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/include/exec/abi_ptr.h`
- **Purpose:** Defines `abi_ptr`, an ABI-facing guest pointer type.
- **Important symbols/config:** `CONFIG_USER_ONLY`, `TARGET_VIRT_ADDR_SPACE_BITS`, `TARGET_ABI_FMT_ptr`.
- **Dependencies:** `cpu-param.h`; in system mode also `exec/target_long.h`.
- **Integration role:** Normalizes pointer-width handling across user/system emulation and printf formatting.
- **Risks:** Width mismatches if target virtual space differs from target long size (explicit SPARC32+ caveat).
- **Study notes:** Trace callers of `g2h()/h2g()` and confirm format macros stay aligned with `abi_ptr`.

## `sources/virtualization-containers/qemu/include/exec/breakpoint.h`
- **Purpose:** Declares CPU breakpoint/watchpoint record structs.
- **Important symbols/config:** `CPUBreakpoint`, `CPUWatchpoint`, `flags /* BP_* */`, queue entries.
- **Dependencies:** `qemu/queue.h`, `exec/vaddr.h`, `exec/memattrs.h`.
- **Integration role:** Data containers used by debug/watchpoint management APIs.
- **Risks:** Flag semantics are external; misuse can cause incorrect stop/hit behavior.
- **Study notes:** Pair with insertion/removal APIs (`watchpoint.h`) and BP flag definitions.

## `sources/virtualization-containers/qemu/include/exec/cpu-common.h`
- **Purpose:** Target-independent CPU execution/control interfaces.
- **Important symbols/config:** `EXCP_*`, CPU list lock API, address-space init/destroy, `cpu_exec`, TCG loop-exit helpers.
- **Dependencies:** CPU core types (`hw/core/cpu.h`), memory/page headers, atomics under `CONFIG_TCG`.
- **Integration role:** Central contract between CPU threads, memory subsystem, TCG execution loop, and interrupts/exits.
- **Risks:** Concurrency correctness (CPU list lock ordering), misuse of loop-exit APIs, KVM single-AS limitation.
- **Study notes:** Follow call graph around `cpu_exec`, `cpu_loop_exit*`, and address-space registration in targets.

## `sources/virtualization-containers/qemu/include/exec/cpu-defs.h`
- **Purpose:** Enforces per-target compile context and required target constants.
- **Important symbols/config:** `COMPILING_PER_TARGET` guard, checks for `TARGET_LONG_BITS`, `TARGET_VIRT_ADDR_SPACE_BITS`, page bits.
- **Dependencies:** `cpu-param.h`, `exec/target_long.h`.
- **Integration role:** Compile-time sanity gate for target CPU definitions.
- **Risks:** Inclusion from common code triggers hard error; build-system coupling is strict.
- **Study notes:** Verify target `cpu-param.h` completeness before including common execution headers.

## `sources/virtualization-containers/qemu/include/exec/cpu-interrupt.h`
- **Purpose:** Defines interrupt bit flags for `cpu_interrupt()`.
- **Important symbols/config:** `CPU_INTERRUPT_*`, non-sequential bit allocation, `CPU_INTERRUPT_SSTEP_MASK`.
- **Dependencies:** None beyond preprocessor.
- **Integration role:** Shared bit-level protocol for interrupt delivery, TB exits, reset/halt/debug events.
- **Risks:** Bit compatibility is migration/vmstate sensitive; careless reuse of unused bits can break compatibility.
- **Study notes:** Cross-check target-specific aliases in `target/*/cpu.h` and single-step masking behavior.

## `sources/virtualization-containers/qemu/include/exec/cputlb.h`
- **Purpose:** Public API for TLB population, flushing, and dirty/protect operations.
- **Important symbols/config:** `tlb_set_page*`, `tlb_flush*` variants, `MMUIdxMap`, heavy `CONFIG_TCG && !CONFIG_USER_ONLY` gating.
- **Dependencies:** `cpu-common`, `hwaddr`, `memattrs`, `vaddr`, `ram_addr`.
- **Integration role:** Bridge between target MMU page walks and softmmu TLB fast/slow paths.
- **Risks:** Wrong flush scope (single CPU vs all CPUs, mmuidx filtering) can cause stale translations or perf loss.
- **Study notes:** Map which call sites use synced-all-CPU flush APIs vs local flush for correctness/performance balance.

## `sources/virtualization-containers/qemu/include/exec/gdbstub.h`
- **Purpose:** GDB stub API for CPU register/features exposure and server control.
- **Important symbols/config:** `GDBFeature`, builder APIs, register callbacks, `gdbserver_start`.
- **Dependencies:** GLib types (`GPtrArray`, `GByteArray`, `GArray`), `CPUState`, `Error`.
- **Integration role:** Connects target register models and optional coprocessor sets to remote debugging protocol.
- **Risks:** Register numbering/base alignment mistakes can desync GDB-visible state.
- **Study notes:** Inspect target gdbstub registration paths and generated `gdb_static_features[]`.

## `sources/virtualization-containers/qemu/include/exec/helper-gen-common.h`
- **Purpose:** Expands TCG helper *codegen wrappers* for runtime helpers.
- **Important symbols/config:** Sets `HELPER_H` to `accel/tcg/tcg-runtime.h`, includes `helper-gen.h.inc`.
- **Dependencies:** Macro-inclusion pipeline with helper `.inc` files.
- **Integration role:** Produces `gen_helper_*` wrappers for common runtime helper set.
- **Risks:** Include-order/macro leakage bugs if `HELPER_H` or macro defs are altered.
- **Study notes:** Read with `helper-gen.h.inc` to understand expansion mechanics.

## `sources/virtualization-containers/qemu/include/exec/helper-gen.h`
- **Purpose:** Expands helper generation wrappers for target-local `helper.h` in addition to common helpers.
- **Important symbols/config:** Includes `helper-gen-common.h`, then redefines `HELPER_H` as `helper.h`.
- **Dependencies:** Same macro expansion stack.
- **Integration role:** Aggregates common + target helper codegen wrapper declarations.
- **Risks:** Target `helper.h` signature drift breaks generated wrappers.
- **Study notes:** Compare per-target `helper.h` helper lists against generated `helper_info_*`.

## `sources/virtualization-containers/qemu/include/exec/helper-gen.h.inc`
- **Purpose:** Macro template for generating inline `gen_helper_*` emitters calling `tcg_gen_callN`.
- **Important symbols/config:** `DEF_HELPER_FLAGS_0..7`, `TCGHelperInfo`, `dh_*` conversion macros.
- **Dependencies:** `tcg/tcg.h`, `tcg/helper-info.h`, `helper-head.h.inc`, `HELPER_H` include contract.
- **Integration role:** Converts helper declarations into TCG IR call emission glue.
- **Risks:** Arity/type mismatch between helper prototype metadata and actual helper causes miscompiled calls.
- **Study notes:** Validate `DEF_HELPER_FLAGS_n` coverage vs max helper argument counts used by targets.

## `sources/virtualization-containers/qemu/include/exec/helper-head.h.inc`
- **Purpose:** Core type/alias macro layer shared by helper proto/gen/info expansions.
- **Important symbols/config:** `dh_alias_*`, `dh_ctype_*`, `dh_typecode_*`, return/arg conversion macros.
- **Dependencies:** softfloat types; optionally `target_long.h` under `COMPILING_PER_TARGET`.
- **Integration role:** Canonical mapping from helper DSL types to C types, TCG value types, and typemask encoding.
- **Risks:** Subtle ABI errors if alias/typecode mappings diverge; pointer-size assumptions enforced at preprocess time.
- **Study notes:** This is the key file to understand helper meta-programming contracts.

## `sources/virtualization-containers/qemu/include/exec/helper-info.c.inc`
- **Purpose:** Macro template generating `TCGHelperInfo` descriptors.
- **Important symbols/config:** `DEF_HELPER_FLAGS_0..7` produce `.func`, `.name`, `.flags`, `.typemask`.
- **Dependencies:** same helper macro stack plus `HELPER_H`.
- **Integration role:** Provides runtime metadata used by helper call emission/dispatch.
- **Risks:** Incorrect typemask/flags propagate to all generated calls; hard to debug at runtime.
- **Study notes:** Compare produced typemask bit layout with `dh_typemask` and `dh_typecode` definitions.

## `sources/virtualization-containers/qemu/include/exec/helper-proto-common.h`
- **Purpose:** Expands C prototypes for common TCG runtime helpers.
- **Important symbols/config:** Includes atomic128 feature header; `HELPER_H="accel/tcg/tcg-runtime.h"`.
- **Dependencies:** `helper-proto.h.inc`, `accel/tcg/getpc.h`.
- **Integration role:** Ensures common helper declarations are visible with proper attributes/types.
- **Risks:** Build portability tied to feature macros (`HAVE_CMPXCHG128`) and helper signatures.
- **Study notes:** Pair with `helper-proto.h.inc` noinline rationale (LTO workaround).

## `sources/virtualization-containers/qemu/include/exec/helper-proto.h`
- **Purpose:** Adds target helper prototypes on top of common helper prototypes.
- **Important symbols/config:** Includes common proto header then expands `HELPER_H="helper.h"`.
- **Dependencies:** helper proto include machinery.
- **Integration role:** Single include for all helper function declarations needed by translation/runtime code.
- **Risks:** Divergence between target helper declarations and implementations.
- **Study notes:** Inspect target `helper.h` for declarations consumed by this expansion.

## `sources/virtualization-containers/qemu/include/exec/helper-proto.h.inc`
- **Purpose:** Macro template generating helper function prototypes with standardized signatures/attributes.
- **Important symbols/config:** `DEF_HELPER_ATTR __attribute__((noinline))`, `IN_HELPER_PROTO`, `DEF_HELPER_FLAGS_0..7`.
- **Dependencies:** `helper-head.h.inc`, `HELPER_H`.
- **Integration role:** Protects helper semantics under LTO/splitting while producing consistent declarations.
- **Risks:** Removing `noinline` may reintroduce incorrect return-address behavior in exception helpers.
- **Study notes:** Review linked issue (`qemu#1454`) context when modifying compiler attributes.

## `sources/virtualization-containers/qemu/include/exec/hwaddr.h`
- **Purpose:** Defines physical address type and format macros.
- **Important symbols/config:** `HWADDR_BITS=64`, `typedef uint64_t hwaddr`, print-format macros, `MemMapEntry`.
- **Dependencies:** stdint/inttypes context.
- **Integration role:** Uniform physical address typing across memory and TLB code.
- **Risks:** Assumes 64-bit physical address model globally in this header.
- **Study notes:** Confirm downstream structures and migration streams treat `hwaddr` consistently.

## `sources/virtualization-containers/qemu/include/exec/icount.h`
- **Purpose:** API for instruction-count-based virtual time accounting.
- **Important symbols/config:** `ICountMode`, `icount_enabled()` macro behavior, `icount_configure`, warp timer hooks.
- **Dependencies:** `CONFIG_TCG`, `QemuOpts`, `Error`, `CPUState`.
- **Integration role:** Couples TCG execution progress to virtual clock and determinism/replay-like timing behavior.
- **Risks:** Mode/macro poisoning guards are subtle; wrong mode in user-only builds can skew time behavior.
- **Study notes:** Track where `icount_update` and `icount_round` are called in vCPU thread loop.

## `sources/virtualization-containers/qemu/include/exec/log.h`
- **Purpose:** Convenience wrappers for CPU state logging.
- **Important symbols/config:** `log_cpu_state`, `log_cpu_state_mask`, `qemu_log_trylock`.
- **Dependencies:** logging subsystem, CPU dump APIs, disassembler flags.
- **Integration role:** Thread-safe conditional logging hook for debugging execution state.
- **Risks:** Logging path depends on lock discipline and global loglevel; misuse can impact performance.
- **Study notes:** Follow `cpu_dump_state` implementations per target for actual output semantics.

## `sources/virtualization-containers/qemu/include/exec/memattrs.h`
- **Purpose:** Defines memory transaction attributes and result codes.
- **Important symbols/config:** `MemTxAttrs` bitfields (`secure`, `space`, `user`, `debug`, IDs), `MEMTXATTRS_UNSPECIFIED`, `MemTxResult`.
- **Dependencies:** basic types; build bug check for size (`<=8` bytes).
- **Integration role:** Carries security/privilege/bus metadata through memory access pipeline.
- **Risks:** Bitfield packing/ABI concerns across compilers; ambiguous use of `unspecified` vs explicit-clear.
- **Study notes:** Check MemoryRegion dispatch paths that inspect `MemTxAttrs` and OR-combine `MemTxResult`.

## `sources/virtualization-containers/qemu/include/exec/memop.h`
- **Purpose:** Encodes memory operation size/sign/endian/alignment/atomicity attributes.
- **Important symbols/config:** `MemOp` enum (`MO_*`), `MO_ALIGN_*`, `MO_ATOM_*`, helper inlines for size/alignment.
- **Dependencies:** `qemu/host-utils.h`; target endian macros under per-target builds.
- **Integration role:** Compact descriptor passed across translator, TCG memory helpers, and TLB slow-path checks.
- **Risks:** Bitfield overloading is dense; incorrect composition yields wrong alignment or atomic semantics.
- **Study notes:** Validate target translators’ memop constants against architecture alignment/atomic rules.

## `sources/virtualization-containers/qemu/include/exec/memopidx.h`
- **Purpose:** Packs `MemOp` + `mmu_idx` into one `MemOpIdx`.
- **Important symbols/config:** `make_memop_idx`, `get_memop`, `get_mmuidx`, 5-bit index budget.
- **Dependencies:** `exec/memop.h`.
- **Integration role:** Reduces call-site argument count and keeps TCG memory op metadata compact.
- **Risks:** Implicit limit `idx <= 31`; overflow silently bad outside debug builds.
- **Study notes:** Audit target MMU index counts to ensure they fit packing constraints.

## `sources/virtualization-containers/qemu/include/exec/mmap-lock.h`
- **Purpose:** User-mode mmap lock API plus system-mode no-op stubs.
- **Important symbols/config:** `mmap_lock/unlock`, `have_mmap_lock`, `WITH_MMAP_LOCK_GUARD` cleanup idiom.
- **Dependencies:** `CONFIG_USER_ONLY`; TSA annotations.
- **Integration role:** Synchronizes host mmap manipulations in linux-user style emulation.
- **Risks:** Guard macro expands to empty in system mode; code relying on side effects must account for that.
- **Study notes:** Search for `WITH_MMAP_LOCK_GUARD()` usage to inspect lock scope patterns.

## `sources/virtualization-containers/qemu/include/exec/mmu-access-type.h`
- **Purpose:** Enumerates MMU access intent categories.
- **Important symbols/config:** `MMU_DATA_LOAD`, `MMU_DATA_STORE`, `MMU_INST_FETCH`, `MMU_ACCESS_COUNT`.
- **Dependencies:** none.
- **Integration role:** Shared discriminator for permission checks, faults, and TLB fill paths.
- **Risks:** Consumers assuming more types may break if enum extended without care.
- **Study notes:** Trace where `MMUAccessType` feeds exception/fault code paths per target.

## `sources/virtualization-containers/qemu/include/exec/page-protection.h`
- **Purpose:** Defines page permission/state flags for QEMU page tables/TLB metadata.
- **Important symbols/config:** `PAGE_READ/WRITE/EXEC`, `PAGE_WRITE_ORG`, `PAGE_WRITE_INV`, linux-user flags (`PAGE_PASSTHROUGH`, `PAGE_ANON`, `PAGE_DONTDUMP`).
- **Dependencies:** none.
- **Integration role:** Shared permission vocabulary across user/system memory handling.
- **Risks:** Mixed semantics (generic + linux-user + target bits) can lead to flag misuse.
- **Study notes:** Map which flags are persisted vs transient in page/TLB management code.

## `sources/virtualization-containers/qemu/include/exec/page-vary.h`
- **Purpose:** Supports variable target page sizes and negotiation/finalization.
- **Important symbols/config:** `TARGET_PAGE_BITS_MIN`, `TargetPageBits`, setters/finalizer, migration legacy helper.
- **Dependencies:** runtime/global target page state.
- **Integration role:** Lets generic/non-per-target code operate with runtime page-size decisions.
- **Risks:** Late calls to `set_preferred_target_page_bits` can fail; migration compatibility constraints apply.
- **Study notes:** Pair with `target_page.h` and migration code paths for finalized page-bit timing.

## `sources/virtualization-containers/qemu/include/exec/plugin-gen.h`
- **Purpose:** TCG-side plugin instrumentation hooks during TB/insn generation.
- **Important symbols/config:** `plugin_gen_tb_start/end`, `plugin_gen_insn_start/end`, `plugin_gen_disable_mem_helpers`; stubbed when `!CONFIG_PLUGIN`.
- **Dependencies:** `tcg/tcg.h`, `CPUState`, `DisasContextBase`.
- **Integration role:** Optional instrumentation bridge from translator to plugin subsystem.
- **Risks:** Behavior differs strongly by build config; callers must tolerate no-op stubs.
- **Study notes:** Read alongside `plugin.c` and translator loop hooks to understand instrumentation boundaries.

## `sources/virtualization-containers/qemu/include/exec/poison.h`
- **Purpose:** Prevents target-specific macros from being used in target-independent code.
- **Important symbols/config:** extensive `#pragma GCC poison` list for `TARGET_*`, `CONFIG_*`, etc.
- **Dependencies:** `config-poison.h`; GCC pragma behavior.
- **Integration role:** Enforces architectural layering at compile time.
- **Risks:** GCC-specific mechanism; poisoning scope controlled by include order and `COMPILING_SYSTEM_VS_USER`.
- **Study notes:** Useful when refactoring shared code: include early to catch accidental target leakage.

## `sources/virtualization-containers/qemu/include/exec/replay-core.h`
- **Purpose:** Core API for record/replay control and replay-aware interrupt/exception/random handling.
- **Important symbols/config:** `replay_mode`, configure/start/finish, reverse debug APIs, replay exception/interrupt/random functions.
- **Dependencies:** `qapi-types-replay.h`, `QemuOpts`.
- **Integration role:** Deterministic execution and reverse-debug support plumbing.
- **Risks:** Partial integration (not replaying all nondeterministic sources) breaks determinism.
- **Study notes:** Follow where `replay_exception/interrupt` are invoked in CPU loop and devices.

## `sources/virtualization-containers/qemu/include/exec/target_long.h`
- **Purpose:** Defines target long integer/address types and format macros from `TARGET_LONG_BITS`.
- **Important symbols/config:** `target_long`, `target_ulong`, `TARGET_FMT_*`, `MO_TL`.
- **Dependencies:** requires `TARGET_LONG_BITS`; uses `PRIx64`/etc for 64-bit branch.
- **Integration role:** Core ABI type bridge for target virtual addresses and helper signatures.
- **Risks:** Inclusion without correct `TARGET_LONG_BITS` is a hard error; wrong bit setting is catastrophic.
- **Study notes:** Confirm all target configs set `TARGET_LONG_BITS` consistently with ABI expectations.

## `sources/virtualization-containers/qemu/include/exec/target_page.h`
- **Purpose:** Provides target page size/mask APIs usable both per-target and generic code.
- **Important symbols/config:** `TARGET_PAGE_BITS_VARY` path, `target_page` extern, `TARGET_PAGE_*` macros, conversion helpers.
- **Dependencies:** per-target `cpu-param.h`/`target_long.h` or runtime `page-vary.h`.
- **Integration role:** Unifies page math for translation, MMU, and migration-adjacent generic code.
- **Risks:** In variable mode, using macros before page bits are decided can be unsafe (debug asserts help).
- **Study notes:** Track when `finalize_target_page_bits()` runs relative to first TB/MMU activity.

## `sources/virtualization-containers/qemu/include/exec/tb-flush.h`
- **Purpose:** Public API for global TB flush and queued per-CPU flush.
- **Important symbols/config:** `tb_flush__exclusive_or_serial`, `queue_tb_flush`, `tcg_flush_jmp_cache`.
- **Dependencies:** `CPUState`.
- **Integration role:** Translation-cache invalidation control for major mapping or code cache events.
- **Risks:** Calling global flush outside required exclusive/serial context is correctness-critical.
- **Study notes:** Inspect callers for context guarantees (`start_exclusive`, `vm_stop`, single-vCPU).

## `sources/virtualization-containers/qemu/include/exec/tlb-common.h`
- **Purpose:** Defines compact softmmu TLB entry/descriptor structures used by fast path.
- **Important symbols/config:** `CPUTLBEntry` union, `CPU_TLB_ENTRY_BITS` size selection, `CPUTLBDescFast` alignment.
- **Dependencies:** host word size macros, QEMU build-time asserts.
- **Integration role:** Data layout contract between generated TCG fast-path code and runtime TLB maintenance.
- **Risks:** Layout changes break backend assumptions/performance; alignment is explicitly performance-sensitive.
- **Study notes:** Cross-read with TCG backend code that loads `mask/table` and entry fields directly.

## `sources/virtualization-containers/qemu/include/exec/tlb-flags.h`
- **Purpose:** Defines TLB flag bits for user-only and softmmu modes.
- **Important symbols/config:** `TLB_INVALID_MASK`, `TLB_MMIO`, soft flags (`TLB_BSWAP`, `TLB_CHECK_ALIGNED`, etc.), `TLB_FORCE_SLOW`.
- **Dependencies:** `CONFIG_USER_ONLY` split, build bug overlap check.
- **Integration role:** Encodes fast/slow-path interception conditions and access semantics in TLB entries.
- **Risks:** Bit-position constraints rely on page/alignment assumptions; overlap would corrupt lookups.
- **Study notes:** Verify assumptions against `TARGET_PAGE_BITS_MIN` and backend alignment masking logic.

## `sources/virtualization-containers/qemu/include/exec/translation-block.h`
- **Purpose:** Defines `TranslationBlock` structure and TB page/chaining metadata APIs.
- **Important symbols/config:** `pc/cs_base/flags/cflags`, `CF_*` bits, page tracking dual-mode, jump chaining fields, `jmp_lock`.
- **Dependencies:** atomics, threading, CPU common, `vaddr`; mode-specific interval tree or ram addr.
- **Integration role:** Central unit of translated code lifecycle: lookup key, code buffer info, invalidation/chaining state.
- **Risks:** Complex lock/tagged-pointer invariants (`jmp_lock`, `CF_INVALID`, LSB tagging) are easy to violate.
- **Study notes:** Study TB invalidation + chaining update paths together; they are tightly coupled.

## `sources/virtualization-containers/qemu/include/exec/translator.h`
- **Purpose:** Generic translator framework API for target disassembly to TCG.
- **Important symbols/config:** `DisasContextBase`, `TranslatorOps`, `translator_loop`, instruction load/store helpers.
- **Dependencies:** `memop`, `vaddr`, TCG, `TranslationBlock`.
- **Integration role:** Standardizes TB translation loop and target plug-in points.
- **Risks:** Frontends must maintain `pc_next/is_jmp` invariants; cross-page and fake-insn handling is subtle.
- **Study notes:** Read a migrated target translator implementation to see practical `TranslatorOps` usage patterns.

## `sources/virtualization-containers/qemu/include/exec/tswap.h`
- **Purpose:** Endianness swap helpers between host and target/CPU runtime endian.
- **Important symbols/config:** `target_needs_bswap`, `tswap16/32/64`, `cpu_internal_tswap*`.
- **Dependencies:** bswap utils, target-info, CPU core endianness query.
- **Integration role:** Shared endian-conversion utilities in user-mode, legacy native-endian APIs, semihosting internals.
- **Risks:** Compile-time vs runtime endian checks differ by context; wrong helper choice can silently corrupt data.
- **Study notes:** Distinguish `tswap*` (target-global) from `cpu_internal_tswap*` (per-CPU current endianness).

## `sources/virtualization-containers/qemu/include/exec/vaddr.h`
- **Purpose:** Defines generic virtual address type `vaddr`.
- **Important symbols/config:** `typedef uintptr_t vaddr`, `VADDR_PRI*`, `VADDR_MAX`.
- **Dependencies:** pointer-width/inttypes.
- **Integration role:** Host-width-safe type for target virtual addresses in generic execution code.
- **Risks:** Depends on project guarantee that guest VA fits host pointer width.
- **Study notes:** Keep in mind distinction vs `target_ulong`; not always identical in all build contexts.

## `sources/virtualization-containers/qemu/include/exec/watchpoint.h`
- **Purpose:** Declares watchpoint management APIs.
- **Important symbols/config:** insert/remove/remove_by_ref/remove_all; uses `CPUWatchpoint`.
- **Dependencies:** `CPUState`, `vaddr`, `CPUWatchpoint` definition from breakpoint header.
- **Integration role:** Operational API around watchpoint structs used by debugger/memory access checks.
- **Risks:** Flag/mask misuse can remove wrong watchpoints or leave stale ones.
- **Study notes:** Pair with `breakpoint.h` and CPU execution debug exception paths (`EXCP_DEBUG`).

