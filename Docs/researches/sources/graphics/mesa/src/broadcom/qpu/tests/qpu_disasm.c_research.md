# Research: sources/graphics/mesa/src/broadcom/qpu/tests/qpu_disasm.c

Source group: `group-020824-7d1b7d636bc3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/broadcom/qpu/tests/qpu_disasm.c`

- **Purpose**
  - Regression test for Broadcom V3D QPU instruction tooling: validates disassembly text output and pack/unpack round-trip correctness for curated 64-bit instruction words.
  - Acts as a compatibility check across hardware versions (`v4.2` as `42`, `v7.1` as `71`).

- **Important symbols / configuration**
  - `tests[]`: table-driven cases (`ver`, `inst`, `expected` disassembly string). Covers ALU ops, small immediates, branch conditions, special write addresses, SFU ops, signals, and barrier instructions.
  - `struct v3d_device_info devinfo`: only `devinfo.ver` is set per test, so decode/encode behavior is version-gated.
  - `swap_mux()` / `swap_pack()`: helper swaps used after unpack for selected ADD ALU ops (`FADD`, `FADDNF`, `FMIN`, `FMAX`) before repack, to stress operand/opcode discrimination logic.
  - Main validation stages:
    - `v3d_qpu_disasm()` output must exactly match `expected`.
    - `v3d_qpu_instr_unpack()` must succeed.
    - `v3d_qpu_instr_pack()` must succeed.
    - Repacked instruction must equal original `inst`.

- **Dependencies**
  - Mesa utilities: `util/macros.h` (`ARRAY_SIZE`), `util/ralloc.h` (`ralloc_free`).
  - Broadcom/V3D interfaces:
    - `broadcom/common/v3d_device_info.h`
    - `broadcom/qpu/qpu_disasm.h`
    - `broadcom/qpu/qpu_instr.h`

- **Integration role**
  - Sits in backend test coverage for the V3D compiler/disassembler stack.
  - Guards textual disassembly stability and binary encoding fidelity, which helps catch regressions when opcode tables, formatting, or pack/unpack logic change.

- **Risks / limitations**
  - Exact string compare makes tests sensitive to formatting-only output changes.
  - Failure path after disasm mismatch does not free `disasm_output` (small test-binary leak, low impact but real).
  - Coverage is curated, not exhaustive; mostly positive-path tests (no malformed/unsupported instruction negative cases).
  - Version coverage is limited to versions present in `tests[]`.

- **Study notes**
  - Good entry point to understand expected human-readable syntax for V3D instructions.
  - For new ISA features, add `tests[]` cases first to lock expected disasm and round-trip behavior.
  - If disasm format intentionally changes, this file is the primary update point for golden strings.

