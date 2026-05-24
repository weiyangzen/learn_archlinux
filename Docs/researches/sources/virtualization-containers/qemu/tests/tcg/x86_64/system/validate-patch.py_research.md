# Research: sources/virtualization-containers/qemu/tests/tcg/x86_64/system/validate-patch.py

Source group: `group-036982-735a3b62bdad`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/tests/tcg/x86_64/system/boot.S`

**Purpose**
- Bare-metal/PVH boot shim for x86_64 TCG system tests.
- Transitions from Xen PVH 32-bit entry state into 64-bit long mode, sets stack, calls `main`, then exits/powers off QEMU.

**Important symbols/configuration**
- Xen ELF note macros: `ELFNOTE_*` emit PVH metadata in `.note.*`.
- Xen note constants used: `XEN_ELFNOTE_VIRT_BASE`, `...ENTRY`, `...PHYS32_ENTRY`, `...PADDR_OFFSET`.
- Entry symbol: `_start` (`.code32`), then far jump to `.Lenter64` (`.code64`).
- Mode switch sequence:
  - Load 32-bit GDT (`gdtr`), set segment registers.
  - Enable PAE (`cr4` bit 5), set EFER.LME (MSR `0xc0000080`, bit 8), load `cr3`, enable paging (`cr0` bit 31).
  - Load 64-bit GDT (`gdtr64`) and far jump.
- Runtime helpers:
  - `__sys_outc`: debug byte output to I/O port `0xE9`.
  - `_exit`: non-zero `AL` written to `0xF4` (ISA debug exit), else ACPI poweroff via `0x604 <- 0x2000`.
- Memory tables:
  - Static page tables (`.Lpd`, `.Lpdp`, `.Lpml4`) identity-map low 4 GiB using 2 MiB pages.
- Stack: `stack`/`stack_end` in `.bss` (64 KiB).

**Dependencies**
- Assumes Xen PVH-compatible loader semantics and register contract.
- Assumes external `main` symbol (from test C code / minilib-linked binary).
- Depends on QEMU test environment supporting debug/ACPI I/O ports used for shutdown/exit signaling.

**Integration role**
- Core bootstrap artifact shared by x86_64 system-mode TCG tests; lets tiny C tests run without full OS/kernel runtime.
- Provides deterministic exit behavior for harness automation.

**Risks**
- IDT entries are zeroed; unexpected exceptions likely triple-fault/reset.
- Hardcoded paging/GDT assumptions (identity map and low load address) may break if link/load layout changes.
- Exit semantics depend on specific emulated devices/ports; portability to non-QEMU targets is low.
- No validation of PVH handoff data (`ebx` ignored).

**Study notes**
- Good reference for minimal long-mode bring-up in test harnesses.
- Compare with i386 sibling boot path to understand architecture-specific divergence.
- Verify `.head` + `.notes` placement with linker script when debugging PVH boot failures.

---

## `sources/virtualization-containers/qemu/tests/tcg/x86_64/system/kernel.ld`

**Purpose**
- Linker script for test “kernel” image layout at fixed virtual/physical base `0x100000`.
- Defines program headers for executable load segment and note segment.

**Important symbols/configuration**
- `PHDRS`:
  - `text PT_LOAD FLAGS(5)` (R+X).
  - `note PT_NOTE FLAGS(0)`.
- Section order:
  - `.text` includes `*(.head)` then `*(.text)`; sets `__load_st`.
  - `.rodata` in `:text`.
  - Discards `*(.note.gnu*)`.
  - Collects all `.note.*` into `.notes` mapped to `:note`.
  - `.data` sets `__load_en`; `.bss` sets `__bss_en`.

**Dependencies**
- Expects assembly/C objects to provide `.head`, `.text`, `.data`, `.bss`, and Xen notes (`.note.*`).
- Works with boot code assumptions in `boot.S` (notably base address and note visibility).

**Integration role**
- Ensures Xen PVH notes are emitted as `PT_NOTE` and executable code/data are contiguous in loadable segment.
- Provides boundaries used by runtime/init code or diagnostics (if referenced elsewhere).

**Risks**
- Fixed load address may conflict if test framework changes boot protocol.
- Broad `*(.note.*)` capture could unintentionally include extra notes (except GNU notes explicitly discarded).
- `.bss` lacks explicit PHDR mapping tag; behavior relies on linker defaults.

**Study notes**
- Inspect produced ELF with `readelf -l -n` to confirm PVH notes and segment assignment.
- `__load_st/__load_en/__bss_en` are useful anchors when tracing memory footprint.

---

## `sources/virtualization-containers/qemu/tests/tcg/x86_64/system/patch-target.c`

**Purpose**
- Test payload for code-patching plugin behavior: baseline loops 100 times incrementing `x`; plugin is expected to neutralize most increments.

**Important symbols/configuration**
- `main()`:
  - Prints start and final value using `ml_printf`.
  - Inline asm: `inc %[x]` with `"+a"(x)` constraint (forces accumulator register operand).
- Expected post-patch observable output is `Value: 1` (per companion validator/comments).

**Dependencies**
- `minilib.h` / `ml_printf` from test runtime.
- Plugin/harness that patches generated code path (not implemented in this file).

**Integration role**
- Acts as deterministic target binary for plugin patch validation pipeline.
- Provides human-readable observable for pass/fail checks.

**Risks**
- Inline asm form/encoding may vary by compiler/options, which can affect patcher matching reliability.
- If optimizer reorders/changes loop around asm constraints, patch point assumptions may drift.
- Uses `%d` for unsigned value; benign here but technically format mismatch style issue.

**Study notes**
- Disassemble built binary (`objdump -d`) to confirm exact `inc` instruction form targeted by plugin.
- Keep compile flags stable in CI for reproducible patch offsets/opcodes.

---

## `sources/virtualization-containers/qemu/tests/tcg/x86_64/system/validate-patch.py`

**Purpose**
- Minimal validator script that returns success only when test output contains patched-result marker.

**Important symbols/configuration**
- CLI args:
  - `test_output`
  - `plugin_output` (parsed but not semantically used).
- Logic:
  - Reads both files.
  - Exits `0` iff `"Value: 1"` appears in `test_data`; else exits `1`.

**Dependencies**
- Python 3 stdlib only (`sys`, `argparse`).
- Depends on upstream harness to provide output file paths.

**Integration role**
- CI/test harness gate for patching test outcome.
- Encodes expected behavior contract in a simple grep-like check.

**Risks**
- `plugin_output` is ignored; script does not actually verify plugin-side evidence despite docstring intent.
- String containment check is fragile (format changes, localization, extra context).
- No error handling for missing/unreadable files.

**Study notes**
- If stricter validation is needed, parse numeric value explicitly and assert plugin output signatures.
- Small cleanup opportunity: fix typo “injest” and align docstring with actual checks.

