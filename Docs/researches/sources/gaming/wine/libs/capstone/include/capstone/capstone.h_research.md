# Research: sources/gaming/wine/libs/capstone/include/capstone/capstone.h

Source group: `group-020027-20e410b7f8b2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/libs/capstone/include/capstone/arm.h`
- **Purpose:** ARM/A32+Thumb public schema for Capstone detail mode: operand shapes, register IDs, instruction IDs, and grouping tags.
- **Important symbols/config:**
  - Operand/data model: `cs_arm`, `cs_arm_op`, `arm_op_mem`.
  - Semantic enums: `arm_cc`, `arm_shifter`, `arm_mem_barrier`, `arm_sysreg`, `arm_vectordata_type`.
  - Identity enums: `arm_reg`, `arm_insn`, `arm_insn_group`.
  - Large operand capacity: `cs_arm.operands[36]`.
- **Dependencies:** Includes `platform.h`; uses `bool`, fixed-width ints, and MSVC anonymous-union warning suppression (`#pragma warning(disable:4201)`).
- **Integration role:** Consumed via `cs_detail.arm` union member from `capstone.h`; IDs here must match decoder/backend tables and name lookup APIs.
- **Risks:** Enum value stability is ABI-critical; alias regs (`R13/SP`, etc.) and mixed bitmask/non-bitmask sysreg values can be misused; large operand array increases struct footprint.
- **Study notes:** Treat this file as the ARM contract boundary: decoder emits these IDs/fields, API clients read them directly.

### `sources/gaming/wine/libs/capstone/include/capstone/arm64.h`
- **Purpose:** ARM64/AArch64 public schema for Capstone: full register/sysreg/opcode/group ID space plus operand encoding metadata.
- **Important symbols/config:**
  - Core structs: `cs_arm64`, `cs_arm64_op`, `arm64_op_mem`, `arm64_op_sme_index`.
  - Semantic enums: `arm64_cc`, `arm64_shifter`, `arm64_extender`, `arm64_vas`, `arm64_barrier_op`, `arm64_pstate`, `arm64_sys_op`, `arm64_svcr_op`, `arm64_prefetch_op`.
  - Identity enums: massive `arm64_reg`, `arm64_sysreg`, `arm64_insn`, `arm64_insn_group`.
  - Operand count fixed at `operands[8]`.
- **Dependencies:** `platform.h`, MSVC warning suppression for anonymous unions.
- **Integration role:** Backing type for `cs_detail.arm64`; the large sysreg/sys-op enums let disassembly preserve precise architectural operands (MRS/MSR/SYS/TLBI/etc).
- **Risks:** Extremely large manually-maintained enums are drift-prone vs upstream ARM specs; numeric IDs must remain stable for bindings/serialized tooling; alias instructions and alias regs complicate canonicalization.
- **Study notes:** Separate “operand kind” (`arm64_op_type`) from “payload enum” (`sys`, `pstate`, `barrier`, etc.) when building analyzers.

### `sources/gaming/wine/libs/capstone/include/capstone/bpf.h`
- **Purpose:** Capstone schema for cBPF + eBPF instruction modeling.
- **Important symbols/config:**
  - Operand types include classic-only concepts: `BPF_OP_MMEM`, `BPF_OP_MSH`, `BPF_OP_EXT`.
  - Registers split by ISA generation: `A/X` (cBPF) and `R0..R10` (eBPF).
  - Detail structs: `cs_bpf_op`, `cs_bpf` (`operands[4]`).
  - Instruction/group enums distinguish ALU/ALU64/load/store/jump/misc.
- **Dependencies:** `platform.h`; MSVC warning suppression.
- **Integration role:** Exposed through `cs_detail.bpf` and common APIs (`cs_op_count`, group checks).
- **Risks:** Mixed cBPF/eBPF surface can cause invalid combinations if consumers ignore mode; alias opcodes (`LD/LDX/ST/STX`) can hide canonical instruction IDs.
- **Study notes:** Always pair decode mode (`CS_MODE_BPF_CLASSIC` vs `CS_MODE_BPF_EXTENDED`) with operand interpretation.

### `sources/gaming/wine/libs/capstone/include/capstone/capstone.h`
- **Purpose:** Main Capstone C API and cross-arch data contract.
- **Important symbols/config:**
  - ABI/version macros: `CS_API_MAJOR/MINOR`, `CS_VERSION_*`, `CS_NEXT_VERSION`, `CS_MAKE_VERSION`.
  - Handle/types: `csh`, `cs_arch`, `cs_mode`, `cs_err`, options (`cs_opt_type`, `cs_opt_value`).
  - Result model: `cs_insn`, `cs_detail` (union of all arch detail structs), common enums (`cs_op_type`, `cs_group_type`, `cs_ac_type`).
  - Runtime APIs: `cs_open/close`, `cs_disasm`, `cs_disasm_iter`, `cs_option`, `cs_regs_access`, naming/group helpers.
  - AArch64 compatibility macros (`CS_AARCH64*`) bridge old ARM64 naming.
- **Dependencies:** C runtime headers + `platform.h`, then includes all arch headers.
- **Integration role:** Single public entrypoint for clients and bindings; all backend headers plug into `cs_detail` union.
- **Risks:** Struct layout is ABI-sensitive (explicit note warns `cs_detail` changes require backend updates); `cs_mode` bit values overlap by architecture (must not mix arch domains); detail pointer invalid in skipdata/detail-off modes.
- **Study notes:** For robust tooling, enable `CS_OPT_DETAIL`, check `cs_errno` on failure paths, and use `cs_free` ownership rules strictly.

### `sources/gaming/wine/libs/capstone/include/capstone/evm.h`
- **Purpose:** Ethereum VM backend interface for opcode IDs plus stack/gas metadata.
- **Important symbols/config:**
  - `cs_evm` exposes `pop`, `push`, `fee`.
  - `evm_insn` maps closely to byte opcode values (many explicit numeric assignments).
  - `evm_insn_group` categorizes stack/memory/storage/jump/halt behavior.
- **Dependencies:** `platform.h`; MSVC warning suppression.
- **Integration role:** `cs_detail.evm` feeds analysis tooling with stack effect and base gas cost.
- **Risks:** EVM hard-fork evolution can outdate opcode/gas semantics; `EVM_INS_INVALID = 512` is a sentinel outside opcode byte range and needs explicit handling.
- **Study notes:** Treat `fee` as backend-provided metadata, not a chain/fork-accurate execution oracle.

### `sources/gaming/wine/libs/capstone/include/capstone/m680x.h`
- **Purpose:** Rich operand/addressing model for Motorola/Hitachi 680x-family variants.
- **Important symbols/config:**
  - `M680X_OPERAND_COUNT = 9`.
  - Complex addressing structs: `m680x_op_idx`, `m680x_op_rel`, `m680x_op_ext`.
  - Indexed-mode flags/width macros (`M680X_OFFSET_BITS_*`, `M680X_IDX_*`).
  - `cs_m680x_op` includes operand `size` and `access`.
- **Dependencies:** `platform.h`; MSVC warning suppression.
- **Integration role:** `cs_detail.m680x` preserves addressing nuance across many CPU subfamilies selected by `CS_MODE_M680X_*`.
- **Risks:** Family-specific semantics are dense; wrong mode selection leads to valid-looking but incorrect decode/operand meaning.
- **Study notes:** Pay special attention to indexed mode flags (`post inc/dec`, indirect) when building emulator or lifter logic.

### `sources/gaming/wine/libs/capstone/include/capstone/m68k.h`
- **Purpose:** M68K operand/address-size/FPU-aware detail schema and instruction IDs.
- **Important symbols/config:**
  - `M68K_OPERAND_COUNT = 4`.
  - Addressing taxonomy: `m68k_address_mode`.
  - Operand unions support integer, float, register pairs, memory and branch displacement.
  - Size model split: `m68k_op_size` with CPU vs FPU sizes.
- **Dependencies:** `platform.h`; MSVC warning suppression.
- **Integration role:** Used in `cs_detail.m68k` for high-fidelity decode including FPU forms and branch displacement width.
- **Risks:** Similar mnemonics with different size/addressing semantics can be misinterpreted if `op_size` and `address_mode` are ignored.
- **Study notes:** For control-flow tooling, prefer `br_disp` + group tags over mnemonic string parsing.

### `sources/gaming/wine/libs/capstone/include/capstone/mips.h`
- **Purpose:** MIPS ISA detail schema with broad instruction/group coverage across MIPS/MicroMIPS/ASE features.
- **Important symbols/config:**
  - Undefines toolchain macro `mips` to avoid macro collisions.
  - Core types: `cs_mips_op`, `cs_mips` (`operands[10]`), `mips_op_mem`.
  - Huge register/insn/group enums including many aliases and ISA feature groups.
- **Dependencies:** `platform.h`; MSVC warning suppression.
- **Integration role:** `cs_detail.mips` enables per-insn operand parsing and feature grouping in mixed MIPS environments.
- **Risks:** Very large enum surface is maintenance-heavy; aliases (`ZERO`, `AT`, etc.) and multiple ISA modes can confuse downstream canonical forms.
- **Study notes:** Couple decode mode (`CS_MODE_MIPS*`, `CS_MODE_MICRO`, endianness) with operand interpretation to avoid false analyses.

### `sources/gaming/wine/libs/capstone/include/capstone/mos65xx.h`
- **Purpose:** MOS65xx/65816-family disassembly metadata (registers, addressing mode, instruction IDs).
- **Important symbols/config:**
  - Address mode enum is central (`mos65xx_address_mode`).
  - `cs_mos65xx` exposes `am`, `modifies_flags`, `op_count`, `operands[3]`.
  - Register set includes bank/direct-page registers used by 65816 variants.
- **Dependencies:** `platform.h`.
- **Integration role:** `cs_detail.mos65xx` gives compact but practical metadata for retro CPU analysis.
- **Risks:** Immediate width and banked-address semantics vary by CPU mode; consumers can over-assume 8-bit behavior.
- **Study notes:** Use `CS_MODE_MOS65XX_*` and `am` together; they are the key to correct operand/address meaning.

### `sources/gaming/wine/libs/capstone/include/capstone/platform.h`
- **Purpose:** Cross-platform integer/format compatibility layer for Capstone public headers.
- **Important symbols/config:**
  - Fallback typedefs for legacy MSVC/kernel/Windows CE environments lacking `<stdint.h>/<inttypes.h>`.
  - Defines `PRId*`/`PRIu*`-style macros when system headers are unavailable.
  - Optional `strtoull` remap for older MSVC.
- **Dependencies:** `<stdbool.h>` and conditionally `<stdint.h>`/`<inttypes.h>` or local fallback header.
- **Integration role:** Foundation header required by all arch/API headers for stable fixed-width types.
- **Risks:** Conditional typedef/macro branches are compiler-version sensitive; mismatches can cause subtle ABI/format issues on niche targets.
- **Study notes:** If porting/building on unusual toolchains, verify this header path first before debugging backend failures.

### `sources/gaming/wine/libs/capstone/include/capstone/ppc.h`
- **Purpose:** PPC backend interface with extensive register/instruction coverage and branch metadata.
- **Important symbols/config:**
  - Branch semantics: `ppc_bc`, `ppc_bh`.
  - Operand model includes CR-field form via `PPC_OP_CRX` and `ppc_op_crx`.
  - Detail struct `cs_ppc` carries `bc`, `bh`, `update_cr0`, operands.
  - Very large `ppc_insn` and feature groups (`ALTIVEC`, `VSX`, `SPE`, etc.).
- **Dependencies:** `platform.h`; MSVC warning suppression.
- **Integration role:** `cs_detail.ppc` supplies decode + condition register semantics needed for control-flow/flag analysis.
- **Risks:** Massive ISA surface and feature groups are easy to mis-handle; branch-condition encoding is nontrivial and should not be reduced to mnemonic-only logic.
- **Study notes:** Prefer using `bc/bh` fields and group tags directly rather than reconstructing condition behavior from text.

### `sources/gaming/wine/libs/capstone/include/capstone/riscv.h`
- **Purpose:** RISC-V backend contract for registers, operands, instruction IDs, and ISA extension grouping.
- **Important symbols/config:**
  - `cs_riscv` includes `need_effective_addr` plus up to 8 operands.
  - Register enum provides canonical aliases (`Xn` + ABI names like `RA`, `SP`, etc.).
  - Instruction/group enums include compressed (`C_*`), atomics (`AMO*`), FP, privileged ops.
- **Dependencies:** `platform.h`; optional `<stdint.h>` include guard for MSVC kernel builds.
- **Integration role:** `cs_detail.riscv` enables extension-aware decode metadata under `CS_MODE_RISCV32/64/C`.
- **Risks:** Alias-heavy register naming can duplicate IDs in client logic; extension group tags must be honored to avoid assuming unavailable ISA features.
- **Study notes:** `need_effective_addr` is a useful hint for analysis/lifting pipelines handling address-generation behavior.

### `sources/gaming/wine/libs/capstone/include/capstone/sh.h`
- **Purpose:** SuperH backend interface, including classic SH and SH-DSP operand/instruction modeling.
- **Important symbols/config:**
  - Broad register enum: GPR/FP/banked/system/DSP.
  - Operand model: `cs_sh_op` with `reg/imm/mem/dsp` union.
  - Memory addressing subtype enum `sh_op_mem_type`.
  - DSP-specific enums/structs (`sh_dsp_insn_type`, `sh_op_dsp`, condition codes).
  - Detail struct `cs_sh` includes `insn`, `size`, `op_count`, `operands[3]`.
- **Dependencies:** `platform.h`; MSVC warning suppression.
- **Integration role:** `cs_detail.sh` provides both standard and DSP instruction details for SH-family decoding.
- **Risks:** DSP path is structurally richer and can be misread as regular operands; multiple SH generation groups mean mode/feature mismatches are likely if unchecked.
- **Study notes:** Separate handling for `SH_INS_DSP`/DSP operand payload is essential in downstream analyzers.

