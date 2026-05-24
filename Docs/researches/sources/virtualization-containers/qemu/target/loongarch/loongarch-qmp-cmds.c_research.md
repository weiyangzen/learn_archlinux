# Research: sources/virtualization-containers/qemu/target/loongarch/loongarch-qmp-cmds.c

Source group: `group-036725-e341d3e99e3b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/target/loongarch/insns.decode`
- **Purpose:** Master decodetree spec for LoongArch instruction decoding in QEMU, covering scalar, FP, LSX, and LASX opcodes.
- **Important symbols/config:** `%...` field extractors with transforms (`shl_*`, `plus_1`), `&...` argument sets, `@...` bitfield formats, then opcode-to-format mappings (e.g., `add_w ... @rrr`).
- **Dependencies:** Consumed by Meson `decodetree.process(...)` to generate decoder code; tightly coupled with translator handlers (`trans_*`) and feature gating in translator logic.
- **Integration role:** Defines the canonical encoding map used by target decode paths; also encodes ISA-extension families (FP/LSX/LASX) that must align with CPU feature bits.
- **Risks:** Very large manually maintained table; high risk of opcode drift/duplication, feature-gating mismatches (decode present but extension disabled), and subtle immediate-shift/sign-extension errors.
- **Study notes:** Read in layers: `Fields -> Argument sets -> Formats -> Families`. For changes, validate both decode acceptance and extension availability checks (`avail_*`) together.

## `sources/virtualization-containers/qemu/target/loongarch/internals.h`
- **Purpose:** Internal LoongArch target interface header for translation, exceptions, timers/IRQs (system mode), migration state, and debug/GDB hooks.
- **Important symbols/config:** `FCMP_*` bit flags, `TARGET_VIRT_MASK`, `do_raise_exception(...)`, `vmstate_loongarch_cpu`, GDB register callbacks, `read_fcc/write_fcc`.
- **Dependencies:** Uses `CPUState`, `CPULoongArchState`, `TranslationBlock`, migration and dump/GDB types; conditional APIs under `CONFIG_TCG` and `!CONFIG_USER_ONLY`.
- **Integration role:** Connects translator/runtime helpers with system emulation and tooling interfaces.
- **Risks:** Split behavior by build mode can hide missing wiring; FCMP bit semantics must match FP compare decode/execute paths.
- **Study notes:** Track declarations to implementations first (`cpu.c`, translator, machine/migration paths) to map runtime flow quickly.

## `sources/virtualization-containers/qemu/target/loongarch/loongarch-qmp-cmds.c`
- **Purpose:** Implements LoongArch QMP CPU model queries (`query-cpu-definitions`, `query-cpu-model-expansion`).
- **Important symbols/config:** `cpu_model_advertised_features[] = {"lsx","lasx","lbt","pmu","kvm-pv-ipi","kvm-steal-time","msgint","ptw"}`, `cpu_class_by_name(...)`, QOM property set/get via visitors.
- **Dependencies:** QAPI machine commands, QOM object model, QObject/QDict visitor APIs, LoongArch CPU class registration.
- **Integration role:** Exposes discoverable CPU types/features to management tooling and validates/normalizes model properties.
- **Risks:** Feature whitelist can go stale vs actual CPU properties; unsupported expansion types explicitly rejected; property parse errors propagate and abort expansion.
- **Study notes:** Check this file whenever adding/removing LoongArch CPU properties to keep QMP-facing model expansion consistent.

## `sources/virtualization-containers/qemu/target/loongarch/machine.c`
- **Purpose:** Migration VMState definitions for LoongArch CPU core and optional feature subsections.
- **Important symbols/config:** `vmstate_loongarch_cpu` (`version_id = 4`), feature-gated subsections (`fpu`, `lsx`, `lasx`, `lbt`, `msgint`, `pmu`, and TCG-only `tlb`), `*_needed()` predicates using `cpucfg` bits.
- **Dependencies:** `migration/vmstate.h`, CPU env layout (`cpu.h`), vector lane access macros from `vec.h` (`UD(...)`), and `tcg_enabled()` in system TCG builds.
- **Integration role:** Defines serialized architectural state for save/restore and live migration compatibility.
- **Risks:** Migration compatibility sensitivity (ordering/versioning), feature predicate mismatches between source/dest CPU config, and split TCG/KVM behavior for TLB state.
- **Study notes:** When adding CPU state, update VMState with explicit version strategy and ensure predicates mirror architectural feature exposure.

## `sources/virtualization-containers/qemu/target/loongarch/meson.build`
- **Purpose:** Build wiring for LoongArch target sources and generated decode artifacts.
- **Important symbols/config:** `gen = decodetree.process('insns.decode')`; source sets for user/system/common-system; conditional disassembler inclusion via `CONFIG_LOONGARCH_DIS`.
- **Dependencies:** Meson source-set infrastructure, decodetree generator, subdirs `tcg` and `kvm`.
- **Integration role:** Controls which LoongArch components are compiled per build mode and registers the arch in global target maps.
- **Risks:** Misplaced source in wrong source-set can break user/system builds; decode generation tied to disassembly config in this file path.
- **Study notes:** Use this as the first stop when a LoongArch file compiles in one mode but not another.

## `sources/virtualization-containers/qemu/target/loongarch/trace-events`
- **Purpose:** Declares LoongArch tracepoints (currently KVM-focused register/counter/cpucfg get/put and interrupt/exit tracing).
- **Important symbols/config:** `kvm_failed_*`, `kvm_arch_handle_exit`, `kvm_set_intr`.
- **Dependencies:** QEMU tracing generator and backend selected at build/runtime.
- **Integration role:** Observability hooks for KVM LoongArch bring-up/debug and failure diagnosis.
- **Risks:** Limited scope (mostly KVM); missing trace coverage in TCG or non-KVM paths can hinder debugging symmetry.
- **Study notes:** Correlate these names with `kvm.c` callsites to map failure handling quickly.

## `sources/virtualization-containers/qemu/target/loongarch/trace.h`
- **Purpose:** Local include bridge to generated target-specific trace header.
- **Important symbols/config:** `#include "trace/trace-target_loongarch.h"`.
- **Dependencies:** Generated tracing headers from `trace-events`.
- **Integration role:** Standardizes access to trace macros/functions from LoongArch target sources.
- **Risks:** Build-order/generation issues surface here if trace generation is misconfigured.
- **Study notes:** Minimal file; debugging here usually means upstream trace generation or include-path problems.

## `sources/virtualization-containers/qemu/target/loongarch/translate.h`
- **Purpose:** Shared translation-layer definitions for LoongArch decode-to-TCG handlers.
- **Important symbols/config:** `TRANS/TRANS64` wrapper macros, `avail_*` feature predicates (FP/LSX/LASX/CRC/IOCSR/etc), `DisasContext` (opcode, mode bits, cpucfg snapshots, vector length), `generate_exception(...)`.
- **Dependencies:** `exec/translator.h`, CPUCFG bitfield macros/constants, TCG globals (`cpu_gpr`, `cpu_fpr`, `cpu_pc`, `cpu_fscr0`).
- **Integration role:** Central contract between generated decode (`arg_*` types) and per-instruction translator implementations.
- **Risks:** Feature-predicate correctness is critical; mismatch with decode tables or cpu model feature exposure can incorrectly accept/reject instructions.
- **Study notes:** For any instruction bug, verify three points together: decode entry, `avail_*` gate, and execution helper used by `trans_*`.

## `sources/virtualization-containers/qemu/target/loongarch/vec.h`
- **Purpose:** Vector utility macro header for lane indexing, arithmetic helpers, bit ops, comparisons, and shifts used by LSX/LASX logic.
- **Important symbols/config:** Endianness-dependent lane selectors (`B/H/W/D/UB/UH/UW/UD/Q`), arithmetic helpers (`DO_*`), safe divide/remainder macros, count-leading macros, compare mask macros (`VSEQ/VSLE/VSLT`), `SHF_POS`.
- **Dependencies:** Host endianness macros, `clz32/clz64`, `unlikely`, and vector register union field naming conventions.
- **Integration role:** Provides low-level semantic building blocks reused by vector execution/migration code paths.
- **Risks:** Macro-heavy design can hide type/precedence pitfalls; signed overflow/div-by-zero corner handling must stay architecture-accurate.
- **Study notes:** When debugging vector semantics, inspect these macros first before deeper helper code; lane-index macros are especially important on big-endian hosts.

