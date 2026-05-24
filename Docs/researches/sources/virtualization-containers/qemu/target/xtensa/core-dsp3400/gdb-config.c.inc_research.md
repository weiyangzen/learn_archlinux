# Research: sources/virtualization-containers/qemu/target/xtensa/core-dsp3400/gdb-config.c.inc

Source group: `group-036780-5f626327c61e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/target/xtensa/core-dsp3400/core-isa.h`

**Purpose**
- Auto-generated Xtensa core capability header for `dsp3400_RC2`; defines ISA, memory system, interrupts, exceptions, debug, and MMU constants used by HAL/QEMU target glue.
- Acts as the single feature contract for compile-time conditionals (`XCHAL_HAVE_*`, sizes, vector addresses, interrupt layouts).

**Important symbols / configuration**
- ISA/features: windowed regs enabled (`XCHAL_HAVE_WINDOWED=1`, `XCHAL_NUM_AREGS=32`), density/loops/NSA/MINMAX/SEXT present; no 32-bit mul/div; FP present (`XCHAL_HAVE_FP=1`), no DFP/vector packages.
- Memory/cache: 8 KiB I$ + 8 KiB D$, 32-byte lines, 2-way (`SETWIDTH=7`, `WAYS=2`), D$ writeback, no coherence.
- Local memories: 2 instruction RAMs + 2 data RAMs at fixed `0x5FFE/0x5FFF/0x5FFD...` ranges.
- Interrupt model: 13 interrupts, 6 levels, timers on int0/int11, software int10, write-error int12; explicit level/type/mask maps.
- Exception model: XEA2, relocatable vectors with `VECBASE` reset at `0x5FFE0400`; fixed offsets for user/kernel/double/level vectors.
- MMU model: TLB-based (`XCHAL_HAVE_TLBS=1`), no full PTP MMU, 1 ring, ASID bits = 0.

**Dependencies**
- Included via `xtensa/config/core.h`; privileged block gated by `XTENSA_HAL_NON_PRIVILEGED_ONLY`.
- Uses `XTHAL_INTTYPE_*`, `XTHAL_TIMER_UNCONFIGURED` enum/macros from Xtensa HAL headers.
- Coupled with `core-matmap.h` for cache-attr and TLB mapping semantics.

**Integration role**
- Drives QEMU Xtensa target build-time behavior (decoder options, CPU state fields, interrupt/exc wiring, debug register availability).
- Must stay consistent with GDB register config and translator assumptions for this core variant.

**Risks**
- Any mismatch between these constants and implemented emulation logic causes silent ABI/debug breakage (wrong vectors, bad interrupt priority, wrong cache/MMU behavior).
- Unaligned access flags indicate exceptions (not HW fixup); emulation shortcuts here would change guest-visible behavior.
- Many features are disabled; accidental generic Xtensa codepaths (expecting mul32/div/PTP MMU) can regress this core.

**Study notes**
- Read in clusters: ISA flags → interrupt table → vectors → MMU flags.
- Treat `XCHAL_HAVE_*` as authoritative truth over inferred behavior.

---

### `sources/virtualization-containers/qemu/target/xtensa/core-dsp3400/core-matmap.h`

**Purpose**
- Defines cache attribute encodings and concrete ITLB/DTLB mapping layout for this core; complements `core-isa.h` MMU/cache capability bits.

**Important symbols / configuration**
- Cache-attribute mode tables: `XCHAL_FCA_LIST`, `XCHAL_LCA_LIST`, `XCHAL_SCA_LIST` map 4-bit CA values to fetch/load/store behavior.
- Canonical CA constants: bypass=`2`, writethru=`1`, writeback=`4`, illegal=`15`, isolate=`14`.
- MMU envelope: `XCHAL_MMU_CA_BITS=4`, ASID invalid/kernel=`0`, min/max PTE page size log2=`29` (512 MiB pages only).
- ITLB/DTLB are symmetric: 1 way, 8 entries, no autorefill, no min-wired sets, single page size.
- Entry defaults partition virtual space in 8 large regions (`E0..E7` VPN/PPN at `0x00000000`..`0xE0000000`) with reset CA=`0x02` (bypass).

**Dependencies**
- Relies on HAL constants like `XTHAL_*AM_*`, `XCHAL_SEP`.
- Semantically bound to `core-isa.h` flags (`HAVE_TLBS`, cache presence/writeback mode, etc.).

**Integration role**
- Provides the authoritative translation/access policy tables consumed by low-level Xtensa HAL and by emulator MMU/cache modeling for dsp3400.
- Encodes default boot-time virtual-to-physical mapping behavior.

**Risks**
- Non-autorefill TLB means software-managed translations; emulation that assumes refill hardware will diverge.
- Very coarse 512 MiB page granularity increases chance of misunderstanding fine-grained protection behavior in analysis/tests.
- CA list interpretation errors can flip memory type semantics (cached vs bypass vs exception).

**Study notes**
- First decode CA constants/mode lists, then inspect ITLB/DTLB reset entries to understand boot mapping.
- Cross-check with exception behavior in `core-isa.h` when reasoning about translation faults.

---

### `sources/virtualization-containers/qemu/target/xtensa/core-dsp3400/gdb-config.c.inc`

**Purpose**
- Register-file schema for GDB integration of this Xtensa core variant, expressed as a dense `XTREG(...)` table ending with `XTREG_END`.
- Defines register ordering, offsets in GDB reg packet/layout, widths, access classes, and named logical/alias/bitfield views.

**Important symbols / configuration**
- Core architectural regs: `pc`, `ar0..ar31`, loop regs (`lbeg/lend/lcount`), `sar`, `ps`, `threadptr`, exception/debug/timer regs (`epc*`, `eps*`, `excsave*`, `int*`, `vecbase`, `ccount`, `ccompare*`, etc.).
- Floating-point regs: `f0..f15`, `fcr`, `fsr`, plus FP control/status bitfields (`roundmode`, exception enables/flags).
- Boolean register set `b0..b15` plus many extracted bitfield pseudo-regs using `xtensa_mask*`.
- Large custom DSP/coproc blocks (`acu*`, `cm*`, `pq*`, `llr_buf_*`, `smod_buf_*`, `max_reg_*`, etc.) indicate substantial extension state.
- Includes both windowed AR view (`ar*`) and call ABI view (`a0..a15`), important for debugger presentation.

**Dependencies**
- Consumed by Xtensa GDB stub/remote-register machinery; `XTREG`/`XTREG_END` macros and `xtensa_mask*` symbols must be defined by including framework.
- Must align with CPU state struct layout and feature flags from core config headers.

**Integration role**
- Canonical mapping between emulator CPU state and external debugger register protocol for this specific core.
- Determines what GDB can inspect/modify and how composite/bitfield registers are exposed.

**Risks**
- Offset/width mismatches cause corrupted debug sessions (wrong register decoded, truncated state, broken unwinding).
- If QEMU CPU state evolves without regenerating this table, debugger behavior silently degrades.
- Extended DSP register blocks are high-volume and error-prone; partial implementation can expose stale/undefined values.

**Study notes**
- Parse by register groups (ARs, control, FP, DSP extensions) rather than linearly.
- Verify consistency against feature macros (`HAVE_FP`, windowed regs, interrupts/debug presence) when auditing.

