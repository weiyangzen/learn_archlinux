# Research: sources/graphics/mesa/src/nouveau/mme/mme_bitpack_helpers.h

Source group: `group-021698-13dcd8cd2ab6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/nouveau/mme/isa.h`
- **Purpose:** Minimal ISA umbrella header for the MME area.
- **Important symbols/config:** Include guard `_ISA_H_`; only includes `compiler/isaspec/isaspec.h`.
- **Dependencies:** Mesa ISA spec infrastructure.
- **Integration role:** Placeholder/bridge so MME code can pull ISA spec types consistently.
- **Risks/study notes:** No local logic; any behavior is entirely in `isaspec.h`.

## `sources/graphics/mesa/src/nouveau/mme/meson.build`
- **Purpose:** Build graph for the `nouveau_mme` static library, tests, and `nv_mme_dump` tool.
- **Important symbols/config:** `libnouveau_mme_files`; `_libnouveau_mme`; `idep_nouveau_mme`; test gating via `with_tests` and `not with_platform_android`; tool gating via `with_tools.contains('nouveau')`.
- **Dependencies:** `idep_mesautil`, `idep_nvidia_headers`, plus test deps (`dep_libdrm`, `idep_gtest`, `idep_nouveau_ws`).
- **Integration role:** Central compile/link wiring for builder/ISA/sim components.
- **Risks/study notes:** Tests are conditional; Android path skips coverage here.

## `sources/graphics/mesa/src/nouveau/mme/mme_bitpack_helpers.h`
- **Purpose:** Small wrappers for packing/unpacking signed/unsigned bitfields into 32-bit word arrays.
- **Important symbols/config:** `pack_uint`, `pack_sint`, `unpack_uint`, `unpack_sint`; supports fields crossing 32-bit boundaries (up to `<64` bits after normalization).
- **Dependencies:** `util/bitpack_helpers.h`, `util/u_math.h`.
- **Integration role:** Shared codec primitive used by Fermi/TU104 encode/decode.
- **Risks/study notes:** Uses `|=` writes (caller must zero buffers first); relies on `assert` for bounds.

## `sources/graphics/mesa/src/nouveau/mme/mme_builder.h`
- **Purpose:** Architecture-agnostic MME macro builder API that dispatches to Fermi or TU104 backends.
- **Important symbols/config:** `struct mme_builder`; class cutoffs `MME_CLS_FERMI=0x9000`, `MME_CLS_TURING=0xc500`; generic ALU/cf helpers (`mme_add`, `mme_loop`, `mme_if`, `mme_exit_if`, etc.); register allocation helpers.
- **Dependencies:** `mme_value.h`, `mme_tu104.h`, backend builder headers, `nv_device_info.h`.
- **Integration role:** Primary front-end used by higher-level macro construction code; hides ISA/backend differences.
- **Risks/study notes:** Heavy inline dispatch and `UNREACHABLE` paths if device class unsupported; behavior differs by backend (e.g., some ops emulated on Fermi).

## `sources/graphics/mesa/src/nouveau/mme/mme_fermi.c`
- **Purpose:** Fermi ISA codec + pretty-printer/dumper.
- **Important symbols/config:** String tables for op/alu/assign enums; `mme_fermi_encode`, `mme_fermi_decode`, `mme_fermi_print_inst`, `mme_fermi_dump`.
- **Dependencies:** `mme_fermi.h`, bitpack helpers, `util_mask_sign_extend`.
- **Integration role:** Converts between `mme_fermi_inst` structs and 32-bit machine words; debugging output for tooling/tests.
- **Risks/study notes:** Assumes valid enum values/instruction shapes; branch/immediate interpretation is sign-extended 18-bit.

## `sources/graphics/mesa/src/nouveau/mme/mme_fermi.h`
- **Purpose:** Fermi MME ISA definition.
- **Important symbols/config:** Register/op/alu/assign enums; `struct mme_fermi_inst`; defaults macro `MME_FERMI_INST_DEFAULTS`; limits `MME_FERMI_DRAM_COUNT`, `MME_FERMI_SCRATCH_COUNT`.
- **Dependencies:** `util/macros.h`.
- **Integration role:** Contract shared by Fermi builder, codec, simulator, tests.
- **Risks/study notes:** Many ALU op slots marked reserved; consumers must not assume unsupported encodings are safe.

## `sources/graphics/mesa/src/nouveau/mme/mme_fermi_builder.c`
- **Purpose:** Low-level instruction scheduler/emitter for building Fermi MME macros from generic builder ops.
- **Important symbols/config:** Instruction assembly lifecycle (`mme_fermi_new_inst`, `inst_parts` flags), control-flow patching (`cf_stack`, start/end helpers), immediate handling (`is_int18`, split imm load), emulated multiply/shift paths.
- **Dependencies:** Generic builder API and Fermi ISA.
- **Integration role:** Backend implementation of `mme_builder.h` operations for pre-Turing GPUs.
- **Risks/study notes:** Fixed caps (`MME_FERMI_BUILDER_MAX_INSTS`, CF depth); many constraints enforced by `assert`; arithmetic/control-flow emulation can grow instruction count quickly.

## `sources/graphics/mesa/src/nouveau/mme/mme_fermi_builder.h`
- **Purpose:** Fermi backend builder state/API declarations.
- **Important symbols/config:** `struct mme_fermi_builder` (`insts[128]`, `cf_stack[8]`, `loop_counter`, `first_loaded`); `mme_fermi_asm` macro for manual instruction injection.
- **Dependencies:** `mme_fermi.h`, `mme_value.h`.
- **Integration role:** Internal backend header included only via `mme_builder.h`.
- **Risks/study notes:** Header guard intentionally tied to parent include order; tight static array limits.

## `sources/graphics/mesa/src/nouveau/mme/mme_fermi_sim.c`
- **Purpose:** Fermi MME interpreter plus a concrete state/memory simulation environment.
- **Important symbols/config:** Core VM `mme_fermi_sim_core`; assign-op semantics; branch delay-slot handling; `mme_fermi_state_sim_*` hooks for params/state/method writes.
- **Dependencies:** `mme_fermi.h`, `mme_sim.h`, NV push-class headers (`cl9097`, `cl902d`), `util/u_math.h`.
- **Integration role:** Test/validation runtime for generated Fermi macros and behavior modeling.
- **Risks/study notes:** Unknown op paths (`UNK6`) and TODO comments indicate incomplete reverse engineering; lots of `assert/abort` on unexpected addresses/flows.

## `sources/graphics/mesa/src/nouveau/mme/mme_fermi_sim.h`
- **Purpose:** Public simulator interface for Fermi instruction streams.
- **Important symbols/config:** `struct mme_fermi_sim_mem`; `mme_fermi_sim_core`; `mme_fermi_sim`.
- **Dependencies:** `mme_sim.h`.
- **Integration role:** Shared entrypoints for tests and higher-level simulation dispatch.
- **Risks/study notes:** Caller must provide valid bounded memory ranges for method side effects.

## `sources/graphics/mesa/src/nouveau/mme/mme_sim.c`
- **Purpose:** Device-class dispatcher for simulation.
- **Important symbols/config:** `mme_sim_core` chooses TU104 vs Fermi decode/sim based on `devinfo->cls_eng3d`; class thresholds mirror builder.
- **Dependencies:** Both ISA/sim backends and `nv_device_info`.
- **Integration role:** Unifies simulation callsite for all supported Nouveau MME classes.
- **Risks/study notes:** Allocates temp decoded instruction arrays; strict macro-size alignment asserts (12 bytes TU104, 4 bytes Fermi).

## `sources/graphics/mesa/src/nouveau/mme/mme_sim.h`
- **Purpose:** Common simulation callback interface.
- **Important symbols/config:** `struct mme_sim_state_ops` with `load/state/mthd/barrier/map_dram`.
- **Dependencies:** `nv_device_info.h`.
- **Integration role:** Backend-agnostic contract used by `mme_sim_core` and architecture simulators.
- **Risks/study notes:** Some callbacks may be backend-specific in practice (`barrier`, `map_dram` used by TU104 paths).

## `sources/graphics/mesa/src/nouveau/mme/mme_tu104.c`
- **Purpose:** TU104 ISA codec + disassembler helpers + dependency predicates for scheduling.
- **Important symbols/config:** Pred/op string tables; 3-word encode/decode with reversed word ordering; op classifiers (`has_implicit_imm`, `has_side_effects`, `is_control_flow`, dependency checks); print/dump functions.
- **Dependencies:** bitpack helpers, `nv_push_clc597.h`.
- **Integration role:** Shared TU104 representation utilities used by builder, simulator, tooling.
- **Risks/study notes:** Contains HW-behavior assumptions/comments (“Annoyingly”, TODO-like notes); correctness depends on nuanced immediate/source interpretation.

## `sources/graphics/mesa/src/nouveau/mme/mme_tu104.h`
- **Purpose:** TU104 MME ISA data model.
- **Important symbols/config:** Predicates, register file (`R0..R23`, `ZERO`, `IMM`, `LOAD0/1`, etc.), ALU/out enums, instruction structs/default macros.
- **Dependencies:** `util/macros.h`.
- **Integration role:** Canonical TU104 instruction schema for encode/build/sim/print paths.
- **Risks/study notes:** Mixed literal/register source encoding is dense; wrong enum usage can silently mis-encode.

## `sources/graphics/mesa/src/nouveau/mme/mme_tu104_builder.c`
- **Purpose:** TU104 macro builder backend with instruction-packing/scheduling logic.
- **Important symbols/config:** `inst_parts` resource tracking (IMM/LOAD/ALU/MTHD/EMIT slots), ALU push rules, immediate packing, mthd/emit packing, CF construction (`LOOP/JAL/B*` encoding), finish with end marker.
- **Dependencies:** Generic builder API + TU104 ISA utilities.
- **Integration role:** Main implementation translating generic `mme_builder` operations to TU104 machine encoding constraints.
- **Risks/study notes:** Complex packing constraints and hardware quirks enforced by asserts; easy regression surface in dependency/immediate scheduling rules.

## `sources/graphics/mesa/src/nouveau/mme/mme_tu104_builder.h`
- **Purpose:** TU104 backend builder declarations and state layout.
- **Important symbols/config:** `enum mme_tu104_instr_parts`; `struct mme_tu104_builder` (`insts[128]`, CF stack depth 8); APIs and `mme_tu104_asm`.
- **Dependencies:** Parent include contract via `MME_BUILDER_H`.
- **Integration role:** Internal header for TU104 backend implementation and inline generic wrappers.
- **Risks/study notes:** Fixed instruction/control-flow capacities; misuse outside parent include is intentionally blocked.

## `sources/graphics/mesa/src/nouveau/mme/mme_tu104_sim.c`
- **Purpose:** TU104 instruction interpreter plus detailed state simulation (methods, RAM, DMA read-fifo, scratch, semaphores).
- **Important symbols/config:** Predicate execution mask, dual-ALU evaluation, out/method emission, loop/JAL/branch semantics, `EXTENDED` barrier handling, DRAM map hooks.
- **Dependencies:** `mme_tu104.h`, `mme_sim.h`, `nv_push_clc597.h`, math helpers.
- **Integration role:** Functional model used to validate TU104 builder output and macro behavior.
- **Risks/study notes:** Multiple “hardware rule”/unknown-bit comments; assert-heavy; simulation behavior for undocumented cases may diverge from silicon.

## `sources/graphics/mesa/src/nouveau/mme/mme_tu104_sim.h`
- **Purpose:** TU104 simulator interface.
- **Important symbols/config:** `struct mme_tu104_sim_mem`; core and convenience sim entrypoints.
- **Dependencies:** `mme_sim.h`.
- **Integration role:** Used by tests and architecture dispatcher.
- **Risks/study notes:** Caller responsibility for memory bounds and parameter stream validity.

## `sources/graphics/mesa/src/nouveau/mme/mme_value.h`
- **Purpose:** Common typed-value abstraction (`zero/imm/reg`) and register allocator utility.
- **Important symbols/config:** `struct mme_value`, `struct mme_value64`, constructors (`mme_zero`, `mme_imm`, `mme_imm64`), `mme_reg_alloc_*`.
- **Dependencies:** `util/bitscan.h`, `util/macros.h`.
- **Integration role:** Foundational utility used by both builders to represent operands and manage virtual register lifetimes.
- **Risks/study notes:** Allocator is 32-bit bitmask based; relies on strict alloc/free discipline and asserts.

## `sources/graphics/mesa/src/nouveau/mme/nv_mme_dump.c`
- **Purpose:** CLI utility to disassemble raw MME binary blobs.
- **Important symbols/config:** Usage `nv_mme_dump file.bin <FERMI|TURING>`; selects `mme_fermi_dump` vs `mme_tu104_dump`.
- **Dependencies:** stdio/stdlib/string + both ISA dump APIs.
- **Integration role:** Developer/debug tool built when Nouveau tools are enabled.
- **Risks/study notes:** Arch parsing treats any non-`FERMI` input as TU104 path; reads file via `fopen(...,"r")` (text mode) rather than binary mode, which can be platform-sensitive.

