# Research: sources/virtualization-containers/qemu/target/riscv/XVentanaCondOps.decode

Source group: `group-036751-c9f301e76b2a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/target/riscv/Kconfig`
- **Purpose:** Defines base `RISCV32`/`RISCV64` target config dependencies.
- **Important symbols/config:** `select ARM_COMPATIBLE_SEMIHOSTING if TCG`; `select DEVICE_TREE` (explicitly needed by `boot.c`).
- **Dependencies:** Kconfig symbols `TCG`, semihosting subsystem, device-tree support.
- **Integration role:** Ensures RISC-V targets auto-enable semihosting compatibility and DT plumbing when appropriate.
- **Risks:** If a new RISC-V target variant bypasses these symbols, semihosting/boot behavior can silently diverge.

## `sources/virtualization-containers/qemu/target/riscv/XVentanaCondOps.decode`
- **Purpose:** Decode spec for Ventana custom conditional-op instructions.
- **Important symbols/config:** Field extracts `%rs2/%rs1/%rd`; arg set `&r`; format `@r`; opcodes `vt_maskc` and `vt_maskcn` on custom-3 opcode `1111011`.
- **Dependencies:** QEMU decodetree pipeline and matching translation helpers for these mnemonics.
- **Integration role:** Front-end decode entry point for `xventanacondops` support.
- **Risks:** Custom opcode-space collisions or missing translator-side handlers will produce illegal-instruction behavior.

## `sources/virtualization-containers/qemu/target/riscv/arch_dump.c`
- **Purpose:** Emits RISC-V ELF core dump notes (`NT_PRSTATUS`) for RV32/RV64.
- **Important symbols/config:** Packed Linux-compatible note structs with `QEMU_BUILD_BUG_ON` size checks; `riscv_cpu_write_elf64_note`, `riscv_cpu_write_elf32_note`, `cpu_get_dump_info`, `cpu_get_note_size`.
- **Dependencies:** `DumpState`, ELF note headers, CPU env (`env->pc`, `env->gpr[]`), endian conversion helpers.
- **Integration role:** Wired via sysemu CPU ops to produce debugger/crash-consumable register notes.
- **Risks:** Layout/padding mismatch against kernel ABI would corrupt dumps; endian derived from `MSTATUS_UBE` may surprise if mixed-mode expectations exist.

## `sources/virtualization-containers/qemu/target/riscv/bitmanip_helper.c`
- **Purpose:** Implements helper semantics for bitmanip/crypto-related instructions in TCG execution.
- **Important symbols/config:** `HELPER(clmul/clmulr/brev8/unzip/zip/xperm4/xperm8/crc32/crc32c)`; internal `do_swap`, `do_shuf_stage`, `do_xperm`.
- **Dependencies:** `TARGET_LONG_BITS`, helper ABI, CRC lookup tables.
- **Integration role:** Runtime helper layer used by translated instructions that are expensive/awkward inline in TCG ops.
- **Risks:** Bit-width-sensitive shifts and loops are correctness-critical across RV32/RV64; helper-heavy paths can become hot for bitmanip-intensive workloads.

## `sources/virtualization-containers/qemu/target/riscv/common-semi-target.c`
- **Purpose:** RISC-V target hooks for ARM-compatible semihosting glue.
- **Important symbols/config:** Arg/ret mapping via `a0+argno`; `common_semi_sys_exit_is_extended` tied to XLEN; stack bottom from `sp`; `common_semi_has_synccache = true`.
- **Dependencies:** `cpu.h`, semihosting common interface.
- **Integration role:** Connects generic semihosting calls to RISC-V ABI register conventions.
- **Risks:** Assumes ABI register placement and 64-bit exit semantics from XLEN; behavior mismatch if nonstandard ABI is used.

## `sources/virtualization-containers/qemu/target/riscv/cpu-param.h`
- **Purpose:** Compile-time architectural parameters for address space and page size.
- **Important symbols/config:** `TARGET_VIRT_ADDR_SPACE_BITS` (`48` for RV64, `32` for RV32), `TARGET_PAGE_BITS=12`.
- **Dependencies:** `TARGET_RISCV32/64` build-time target selection.
- **Integration role:** Feeds MMU/page-table related generic code with target limits.
- **Risks:** Missing branch for other XLEN modes would require explicit extension.

## `sources/virtualization-containers/qemu/target/riscv/cpu-qom.h`
- **Purpose:** QOM type naming contract for RISC-V CPU classes/models.
- **Important symbols/config:** `TYPE_RISCV_CPU*` family, `RISCV_CPU_TYPE_NAME()`, `OBJECT_DECLARE_CPU_TYPE`.
- **Dependencies:** QOM core (`hw/core/cpu.h`).
- **Integration role:** Stable object/type IDs for `-cpu` selection, class lookup, and inheritance.
- **Risks:** Type-name drift breaks model lookup and migration compatibility expectations.

## `sources/virtualization-containers/qemu/target/riscv/cpu.c`
- **Purpose:** Core RISC-V CPU implementation: class registration, reset/realize, feature finalization, model/profile definitions, ISA extension policy, properties, IRQ wiring, dump/disasm/GDB hooks.
- **Important symbols/config:** `isa_edata_arr`; extension config arrays (`riscv_cpu_extensions`, vendor/experimental/named); implied-rule tables (`riscv_misa_ext_implied_rules`, `riscv_multi_ext_implied_rules`); profiles (`RVA22*`, `RVA23*`); `riscv_cpu_type_infos`; property handlers for PMU/MMU/PMP/priv/vext/vector/CBO/vendor IDs.
- **Dependencies:** QOM/device model, TCG/KVM backends, CSR infrastructure, FDT writer, dump/gdb subsystems.
- **Integration role:** Central policy engine translating user CPU options + model defaults + accelerator constraints into final emulated CPU state.
- **Risks:** Very high coupling and rule-order sensitivity; extension implication/default interactions can be non-obvious; many `assert`/`g_assert_not_reached` paths mean malformed configs fail hard; offset-based extension tables depend on config struct stability.
- **Study notes:** For any new extension, trace end-to-end through `cpu_cfg_fields.h.inc` field, `cpu.c` extension tables/rules/defaults, decoder entries, helper/translator implementation, and model/profile exposure.

## `sources/virtualization-containers/qemu/target/riscv/cpu.h`
- **Purpose:** Primary RISC-V target header exposing CPU state, config/profile types, inline arch helpers, and cross-file APIs.
- **Important symbols/config:** `CPURISCVState` (full architectural + system-mode state), MISA macros (`RVI`..`RVB`), implied-rule/profile structs, TB flag fields, CSR op interfaces, public helper prototypes.
- **Dependencies:** `cpu_bits.h`, `cpu_cfg.h`, QEMU core CPU/QOM/gdb interfaces.
- **Integration role:** Contract layer used by virtually all RISC-V target source files.
- **Risks:** State layout is migration-sensitive; inline privilege/XLEN helpers are subtle and easy to misuse if privilege virtualization context is ignored.

## `sources/virtualization-containers/qemu/target/riscv/cpu_bits.h`
- **Purpose:** Canonical constants/macros for CSR numbers, status bits, exceptions/interrupts, satp modes, PTE fields, AIA/PMU/debug encodings.
- **Important symbols/config:** `get_field/set_field`, CSR ID map (`CSR_*`), privilege enums, `MSTATUS_*`, `RISCVException`, IRQ bit assignments, `MENVCFG/HENVCFG/SENVCFG` masks.
- **Dependencies:** Used pervasively by CSR, interrupt, MMU, trap, debug, and PMU code.
- **Integration role:** Shared hardware-encoding vocabulary across the entire RISC-V target.
- **Risks:** Manual constant maintenance is error-prone; bitfield helpers assume valid contiguous masks and can misbehave with invalid inputs.

## `sources/virtualization-containers/qemu/target/riscv/cpu_cfg.h`
- **Purpose:** Defines `RISCVCPUConfig` (via generated field list) plus extension predicate helpers.
- **Important symbols/config:** `struct RISCVCPUConfig`, `has_xmips_p`, `has_xthead_p`, materialized `has_<ext>_p` helpers (including `XVentanaCondOps`).
- **Dependencies:** `cpu_cfg_fields.h.inc` macro expansion.
- **Integration role:** Single config object consumed by decoder gating, finalize checks, and model/property handling.
- **Risks:** Predicate naming/case must match field names exactly; macro-generated APIs can hide missing-field errors until compile time.

## `sources/virtualization-containers/qemu/target/riscv/cpu_cfg_fields.h.inc`
- **Purpose:** Master field inventory for `RISCVCPUConfig` booleans and typed settings.
- **Important symbols/config:** All extension flags (`ext_*`), named-feature flags, platform flags (`mmu`, `pmp`, `debug`, `misa_w`), numeric tunables (`mvendorid`, `vlenb`, `max_satp_mode`, etc.).
- **Dependencies:** Included by multiple translation units with differing `BOOL_FIELD`/`TYPED_FIELD` macro meanings.
- **Integration role:** Defines canonical config schema and, via `CPU_CFG_OFFSET`, underpins extension metadata tables and implied-rule logic.
- **Risks:** Reordering/renaming fields can break offset-based extension references and any migration/compat assumptions tied to config layout.

