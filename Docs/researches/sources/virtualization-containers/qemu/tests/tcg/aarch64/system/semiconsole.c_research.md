# Research: sources/virtualization-containers/qemu/tests/tcg/aarch64/system/semiconsole.c

Source group: `group-036911-b57e93250f01`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/tests/tcg/aarch64/system/asid2.c`
- **Purpose:** Validates FEAT_ASID2 behavior by checking if `TCR2_EL1` exists and whether `FNG1/FNG0/A2` bits are writable vs RES0 depending on feature presence.
- **Key symbols/config:** `ID_AA64MMFR3_EL1`, `ID_AA64MMFR4_EL1`, `TCR2_EL1`; `feature_mask` uses bits 18,17,16; feature detection via low nibble of `ID_AA64MMFR3_EL1` (TCR2 presence) and `ID_AA64MMFR4_EL1[11:8]` (ASID2 presence).
- **Dependencies:** Inline AArch64 `mrs/msr`; `minilib` for `ml_printf`; assumes system-mode test environment permits EL1 sysreg access.
- **Integration role:** Architecture conformance check in TCG system tests for new Armv9.5 extension behavior around `TCR2_EL1`.
- **Risks/notes:** On ASID2-absent path it checks `out == 0` (strict), which could fail if unrelated bits ever read nonzero; failure `printf` has an extra unused argument; no explicit ISB around `msr/mrs` pair (likely fine for this simple readback pattern).

### `sources/virtualization-containers/qemu/tests/tcg/aarch64/system/boot.S`
- **Purpose:** Minimal system-mode AArch64 runtime: exception vectors, EL transition logic, MMU/page-table setup, semihosting I/O/exit, stack setup, and handoff to C `main`.
- **Key symbols/config:** `vector_table`, `__start`, `_exit`, `__sys_outc`; semihosting opcodes (`SYS_WRITE0`, `SYS_GET_CMDLINE`, `SYS_EXIT`); command-line EL selector (`cmdline[0]` normalized to EL1-EL3).
- **Dependencies:** Requires semihosting (`hlt 0xf000`), linker-provided symbols (`mte_page`, section placement), AArch64 EL/system registers (`SCR_EL3`, `HCR_EL2`, `TCR_EL1`, `SCTLR_EL1`, etc.).
- **Integration role:** Shared bootstrap for multiple `tests/tcg/aarch64/system/*` binaries; provides common execution substrate and exported output primitive used by C tests.
- **Risks/notes:** Heavily tied to `virt` RAM layout and `kernel.ld` section geometry (1GB base, 2MB chunks); EL capability assumptions (e.g., `cntvoff_el2` tests need proper EL); page-table attributes are minimal and purpose-built for tests, not general kernel safety.

### `sources/virtualization-containers/qemu/tests/tcg/aarch64/system/feat-xs.c`
- **Purpose:** Checks FEAT_XS presence and executes XS-related TLBI forms (`VMALLE1NXS`, `VMALLE1OSNXS`).
- **Key symbols/config:** Reads `id_aa64isar1_el1`; feature check on bits `[59:56]`; raw instruction encodings via `.inst`.
- **Dependencies:** EL1 sysreg access; assembler accepting hardcoded opcodes; `minilib`.
- **Integration role:** Regression/conformance probe for decode/execute support of FEAT_XS instructions in TCG.
- **Risks/notes:** Unsupported CPUs return failure (`1`) instead of skip; no exception handling in test itself, so illegal instruction behavior depends on shared vector/boot path.

### `sources/virtualization-containers/qemu/tests/tcg/aarch64/system/kernel.ld`
- **Purpose:** Defines fixed memory map/section layout for system-mode test binaries.
- **Key symbols/config:** Memory regions `TXT` (1GB), `DAT` (+2MB), `TAG` (+4MB); `.text` includes `.rodata`; `.tag` defines `mte_page`; discards `.ARM.attributes`.
- **Dependencies:** Consumed by `boot.S` (page-table assumptions and `mte_page`) and `mte.S`.
- **Integration role:** Contract between bootstrap paging code and test payload addresses, especially for MTE-specific mapping.
- **Risks/notes:** Very rigid address plan; portability to other machine maps is low unless both linker script and boot mapping logic are updated together.

### `sources/virtualization-containers/qemu/tests/tcg/aarch64/system/mte.S`
- **Purpose:** Enables and exercises basic MTE flow for gdbstub/system tests: tagged mapping config, tag generation/store, and tagged data access.
- **Key symbols/config:** Uses `mte_page`; sets `MAIR_EL1.Attr1=0xF0`, `TCR_EL1.TBI0`, `SCTLR_EL1.ATA/TCF`; instructions `irg`, `stg`, regular `str` through tagged pointer.
- **Dependencies:** Requires `boot.S` mapping where `mte_page` uses `AttrIndx=1`; relies on FEAT_MTE-capable CPU model and EL1 sysreg access.
- **Integration role:** Targeted MTE execution point for debugger tests (`main_end` label explicitly referenced by external Python test).
- **Risks/notes:** No runtime feature probe; will fault on non-MTE CPUs/models; correctness depends on linker/bootstrap keeping `mte_page` mapped with matching MAIR index.

### `sources/virtualization-containers/qemu/tests/tcg/aarch64/system/pauth-3.c`
- **Purpose:** Validates one `PACGA` computation against known QARMA-derived test vector.
- **Key symbols/config:** Loads `APGAKeyHi/Lo_EL1`, runs `pacga`, compares output against expected high 32-bit-masked value.
- **Dependencies:** FEAT_PAuth instructions and key registers must exist; `minilib` for reporting.
- **Integration role:** Deterministic cryptographic correctness check for pointer-auth compute path in emulator.
- **Risks/notes:** No feature detection/skip path; unsupported environments will trap/fail hard. Only partial output bits checked by design (`PACGA` exposure limits).

### `sources/virtualization-containers/qemu/tests/tcg/aarch64/system/rme_gdi.c`
- **Purpose:** Verifies consistency between FEAT_RME_GDI indication and baseline RME level.
- **Key symbols/config:** `ID_AA64PFR0_EL1[55:52]` (`rme_status`), `ID_AA64MMFR4_EL1[31:28]` (`rmegdi_status`); skip if GDI absent.
- **Dependencies:** EL1 sysreg reads; `minilib`.
- **Integration role:** Sanity check that architectural feature fields are mutually coherent in CPU model.
- **Risks/notes:** Encodes specific policy (`GDI => RME >= 2`) based on current feature interpretation; future spec changes could require threshold updates.

### `sources/virtualization-containers/qemu/tests/tcg/aarch64/system/semiconsole.c`
- **Purpose:** Interactive semihosting console test: reads characters and echoes until `X`.
- **Key symbols/config:** `SYS_READC` semihosting call via `hlt 0xf000`; uses `__sys_outc` for output.
- **Dependencies:** Boot-provided semihosting environment and `__sys_outc` symbol from `boot.S`; `minilib` printing.
- **Integration role:** Validates semihosting character input/output path end-to-end.
- **Risks/notes:** Interactive behavior can block automated runs unless input is scripted; inline asm lacks explicit clobbers besides outputs, acceptable for narrow usage.

### `sources/virtualization-containers/qemu/tests/tcg/aarch64/system/semiheap.c`
- **Purpose:** Exercises semihosting `SYS_HEAPINFO`, validates returned ranges, and does basic heap R/W verification.
- **Key symbols/config:** `SYS_HEAPINFO`; local struct `{heap_base, heap_limit, stack_base, stack_limit}`; stack-vs-heap overlap sanity check.
- **Dependencies:** Semihosting implementation correctness; boot stack placement assumptions (`boot.S` comment reflected in test logic); `minilib`.
- **Integration role:** Ensures guest semihosting ABI returns usable, non-overlapping heap metadata and memory.
- **Risks/notes:** Assumes semihosting never returns heap overlapping loaded ELF/stack; writes fixed 512 words from `heap_base` without explicit bounds check beyond non-null/order.

### `sources/virtualization-containers/qemu/tests/tcg/aarch64/system/vtimer.c`
- **Purpose:** Basic virtual timer register programming/readback smoke test.
- **Key symbols/config:** `write_sysreg/read_sysreg` macros; writes `cntvoff_el2`, `cntv_cval_el0`, `cntv_ctl_el0`; loops reading `cntv_cval_el0`.
- **Dependencies:** Access to EL2 timer offset register (`cntvoff_el2`) and EL0 virtual timer registers from current EL context; `minilib`.
- **Integration role:** Quick validation of virtual timer sysreg plumbing in emulation.
- **Risks/notes:** If executed at EL1 without suitable trap configuration, EL2 register access may fault; test currently prints values but does not assert pass/fail conditions on them.

