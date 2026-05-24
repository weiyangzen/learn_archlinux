# Research: sources/virtualization-containers/qemu/target/riscv/tcg/meson.build

Source group: `group-036761-259a4b4662b1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/qemu/target/riscv/tcg/meson.build`
- **Purpose:** Wires RISC-V TCG CPU implementation into the build only when `CONFIG_TCG` is enabled.
- **Important symbols/config:** `riscv_ss.add(when: 'CONFIG_TCG', if_true: files('tcg-cpu.c'))`.
- **Dependencies:** Meson target set `riscv_ss`; compile-time config flag `CONFIG_TCG`.
- **Integration role:** Ensures `tcg-cpu.c` is part of the RISC-V target only for TCG accelerator builds.
- **Risks:** Mis-set `CONFIG_TCG` excludes core CPU/extension finalization logic for TCG.
- **Study notes:** This file is the build gate; functional behavior lives entirely in `tcg-cpu.c`.

### FILE: `sources/virtualization-containers/qemu/target/riscv/tcg/tcg-cpu.c`
- **Purpose:** Central TCG-side RISC-V CPU bring-up and policy layer: TB state encoding, CPU realize hooks, ISA extension/property plumbing, implied-extension propagation, profile validation, and feature finalization.
- **Important symbols/configuration:**
- `riscv_tcg_ops`: TCG execution hooks (`translate_code`, `get_tb_cpu_state`, `restore_state_to_opc`, MMU/index, interrupt/debug handlers in system mode).
- `riscv_get_tb_cpu_state()`: packs runtime CPU state into TB flags (`PRIV`, `FS/VS`, vector shape, CFI flags, XL/AXL, PM mode, MISA bits) affecting translation cache keys.
- `riscv_tcg_cpu_finalize_features()`: ordered pipeline: init implied-rule tables → apply implied extensions → validate privileges/profiles/extensions → PMU/timer setup.
- Property handlers: `cpu_set_misa_ext_cfg`, `cpu_set_multi_ext_cfg`, `cpu_set_profile`; they track user-set intent and mutate config.
- Implied rules engine: `riscv_cpu_init_implied_exts_rules`, `cpu_enable_implied_rule`, plus special handling for `Zc` and `Zilsd`.
- Validation core: `riscv_cpu_validate_set_extensions()` checks many dependency/incompatibility constraints across base ISA, vector, crypto, compressed, counter/timer, and privilege-related extensions.
- `CONFIG_USER_ONLY` guards: system-only pieces (MMU/pointer wrapping, SATP/profile SATP validation, PMU init, timer/delegation bits) are excluded for user-mode builds.
- **Dependencies:**
- QEMU subsystems: TCG (`accel/tcg/cpu-ops.h`, `tcg/tcg.h`), translation blocks, QOM properties/visitors, error/warn reporting, machine state, icount.
- RISC-V internals: `cpu.h`, `internals.h`, PMU/time helpers, ISA/profile tables (`isa_edata_arr`, `riscv_profiles`, implied-rule arrays, decoder table) defined elsewhere.
- GLib containers/bitmaps: hash tables for user options and implied-rule lookup; per-hart enable bitmaps in system mode.
- **Integration role:** Acts as the RISC-V TCG “policy + glue” layer between generic CPU object properties and low-level translator/exec behavior.
- **Risks:**
- Global mutable state (`misa_ext_user_opts`, `multi_ext_user_opts`, implied-rule hash tables) is process-wide; behavior assumes controlled init/lifecycle and can be fragile with multi-CPU/object ordering.
- Large validation matrix is easy to regress when adding new extensions/profiles; ordering matters (implied rules before validation, priv-version bumps, named features).
- TB flag construction is performance- and correctness-critical; missing flag dimensions can cause stale TB reuse bugs.
- System/user build divergence (`#ifndef CONFIG_USER_ONLY`) can hide mode-specific bugs.
- **Study notes:**
- Trace flow: instance init (`riscv_tcg_cpu_instance_init`) → property mutation callbacks → finalize (`riscv_tcg_cpu_finalize_features`) → realize (`riscv_tcg_cpu_realize`) → runtime TB state.
- For extension work, inspect three places together: implied rules, validation rules, and property defaults.
- Profile behavior is not only validation; enabling a profile actively sets MISA/multi-ext state and may force MMU/SATP properties.

### FILE: `sources/virtualization-containers/qemu/target/riscv/tcg/tcg-cpu.h`
- **Purpose:** Public TCG RISC-V CPU interface for validation/finalization and decoder wiring.
- **Important symbols/configuration:**
- APIs: `riscv_cpu_validate_set_extensions`, `riscv_tcg_cpu_finalize_features`, `riscv_cpu_tcg_compatible`, `riscv_tcg_cpu_finalize_dynamic_decoder`.
- `extern const TCGCPUOps riscv_tcg_ops`.
- Decoder contract: `RISCVDecoder { guard_func, riscv_cpu_decode_fn }`, plus `decoder_table` and `decoder_table_size`.
- **Dependencies:** `cpu.h` (for `RISCVCPU`, config/state types) and QEMU error types through declarations used by callers.
- **Integration role:** Defines the boundary consumed by other RISC-V target code and TCG accel registration.
- **Risks:** Header/API drift with `tcg-cpu.c` or decoder table producers can break build/runtime dispatch.
- **Study notes:** Treat this as the stable contract map; most behavioral depth is implemented in `tcg-cpu.c`.

