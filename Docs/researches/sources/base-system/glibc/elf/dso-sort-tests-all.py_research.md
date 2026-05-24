# Research: sources/base-system/glibc/elf/dso-sort-tests-all.py

Source group: `group-002276-a5005d1e5f12`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/glibc/elf/do-rel.h`
- **Purpose:** Templated relocation engine used twice (REL and RELA forms) for runtime dynamic linking.
- **Important symbols/config:**
  - Macro remapping under `DO_RELA` aliases `Rel` logic to `Rela`.
  - `elf_dynamic_do_Rel(...)`: main pass over relocations.
  - `elf_dynamic_do_Rel_irelative(...)`: second pass for IFUNC/IRELATIVE only.
  - `elf_dynamic_is_Rel_irelative(...)`: classifier for `STT_GNU_IFUNC` or `ELF_MACHINE_IRELATIVE`.
  - `elf_dynamic_Rel_audit_symbind(...)`: invokes audit hooks for `JMP_SLOT`.
- **Dependencies:** `ldsodefs.h`, arch hooks (`elf_machine_rel`, `elf_machine_lazy_rel`, relative helpers), version tables (`DT_VERSYM`), loader globals (`GLRO`), audit entrypoints.
- **Integration role:** Core relocation worker included by `dynamic-link.h`; handles bootstrap vs normal runtime, lazy vs eager, versioned symbol relocation, audit callbacks.
- **Risks:** Heavy CPP indirection; behavior is highly architecture- and build-mode-dependent (`RTLD_BOOTSTRAP`, `SHARED`, `ELF_MACHINE_*`); IFUNC ordering is subtle and correctness-critical.

### FILE: `sources/base-system/glibc/elf/dso-sort-tests-1.def`
- **Purpose:** Declarative regression tests for DSO init/fini ordering under both loader sort algorithms.
- **Important symbols/config:**
  - Global tunables: `glibc.rtld.dynamic_sort=1` and `=2`.
  - Test DSL entries like `a->b`, groups `[cd]`, executable `{}`, dynamic edges `=>`, and per-tunable `output(...)`.
  - Includes bug regressions (`tst-bz15311`, `tst-bz28937`) and explicitly “unspecified behavior” cycle cases.
- **Dependencies:** Consumed by `../scripts/dso-ordering-test.py` (per file header) and wired via `elf/Makefile`.
- **Integration role:** Locks expected constructor/destructor orderings and protects behavior during loader algorithm changes.
- **Risks:** Expected outputs encode current behavior even for unspecified cycles; can become brittle when sorting internals evolve.

### FILE: `sources/base-system/glibc/elf/dso-sort-tests-2.def`
- **Purpose:** Large stress/bug-regression dataset (Red Hat Bugzilla 1162810 lineage) for dynamic sort behavior at scale.
- **Important symbols/config:**
  - Uses `xtest(...)` with massive graph definitions (`A*`, `B*`, `C*`, `M*` families).
  - Distinguishes `xfail_output(glibc.rtld.dynamic_sort=1)` vs `output(glibc.rtld.dynamic_sort=2)`.
- **Dependencies:** Same DSO-order test parser/generator infrastructure as other `.def` test files.
- **Integration role:** Exercises extreme dependency graphs, cycles, and ordering stability/performance.
- **Risks:** Very high maintenance cost; giant literal outputs are hard to review; expected divergence between algorithms can mask unintended changes if not carefully audited.

### FILE: `sources/base-system/glibc/elf/dso-sort-tests-all.py`
- **Purpose:** Programmatically generates exhaustive DAG-based ordering tests for a given object count.
- **Important symbols/config:**
  - `gen_postorder_old` models old loader ordering.
  - `gen_postorder_new` + `gen_postorder_dfs` models new ordering.
  - `gen_dags*` recursively enumerates rooted reachable DAGs; `gen_orderings*` permutes edge order significance.
  - `print_dag` emits `.def`-style tests, including per-tunable outputs when algorithms differ.
- **Dependencies:** Python stdlib (`argparse`, `sys`); output format expected by `dso-ordering-test.py`.
- **Integration role:** Expands coverage beyond hand-written cases; useful for finding algorithm deltas systematically.
- **Risks:** Combinatorial explosion (runtime grows quickly with `num_objects`); recursion depth/performance constraints for larger inputs.

### FILE: `sources/base-system/glibc/elf/dynamic-link.h`
- **Purpose:** Inline/macro relocation orchestration layer for the dynamic loader.
- **Important symbols/config:**
  - Arch hook prototypes: `elf_machine_rel/rela/lazy_rel` and relative variants.
  - `_ELF_DYNAMIC_DO_RELOC(...)`: computes REL/RELA/JMPREL ranges, handles overlap/adjacency rules, drives passes.
  - `ELF_DYNAMIC_DO_REL`, `ELF_DYNAMIC_DO_RELA`, `ELF_DYNAMIC_DO_RELR`.
  - `ELF_DYNAMIC_RELOCATE(...)`: top-level relocation sequence including runtime setup and post-hook.
  - Explicit deferred IFUNC/IRELATIVE handling (non-bootstrap path) across both relocation ranges.
- **Dependencies:** `dl-machine.h`, `elf.h`, included `do-rel.h`, link_map/dynamic tags, machine macros (`ELF_MACHINE_NO_REL`, etc.).
- **Integration role:** Central glue between generic loader logic and architecture-specific relocation implementations.
- **Risks:** Macro-heavy control flow with many compile-time branches; correctness depends on subtle DT_REL*/DT_JMPREL layout assumptions and IFUNC ordering guarantees.

### FILE: `sources/base-system/glibc/elf/elf.h`
- **Purpose:** Canonical ELF ABI header used by libc/loader/toolchain interfaces.
- **Important symbols/config:**
  - Core ELF types/structures (`Elf{32,64}_{Ehdr,Phdr,Shdr,Sym,Rel,Rela,Dyn,...}`).
  - Global constants for class/data/version, sections/segments, dynamic tags (`DT_*` including `DT_RELR`), symbol metadata, and note types.
  - Very large architecture-specific relocation and ABI constant sets (x86, AArch64, RISC-V, MIPS, PPC, etc.).
- **Dependencies:** `<stdint.h>` only.
- **Integration role:** Shared contract for object format parsing, relocation processing, symbol/version semantics across runtime linker and related components.
- **Risks:** Extremely broad surface area; stale or mismatched constants can cause cross-arch loader/linker breakage; easy to misuse without arch-specific context.

### FILE: `sources/base-system/glibc/elf/enbl-secure.c`
- **Purpose:** Defines `__libc_enable_secure` for static libc builds (shared libc initializes it elsewhere).
- **Important symbols/config:**
  - `int __libc_enable_secure = 1;` default-safe value.
  - `#if BUILD_PIE_DEFAULT` hidden visibility pragma for static PIE early self-relocation.
- **Dependencies:** `startup.h`, `libc-internal.h`; build split with `dl-sysdep.c` for shared case.
- **Integration role:** Early process-security mode flag used by libc startup/security-sensitive code paths.
- **Risks:** If initialization path fails, default remains secure (safe but potentially behavior-restrictive); build-path separation must avoid duplicate/incorrect initialization.

