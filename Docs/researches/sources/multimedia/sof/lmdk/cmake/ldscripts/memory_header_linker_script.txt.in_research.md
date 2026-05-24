# Research: sources/multimedia/sof/lmdk/cmake/ldscripts/memory_header_linker_script.txt.in

Source group: `group-025694-38554051954f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/sof/lmdk/cmake/ldscripts/bss_linker_script.txt`
- **Purpose:** Defines `.bss` placement in `HPSRAM_seg` with its own `PT_LOAD` program header and heap tail markers.
- **Important symbols/configuration:** `max_instances`, `_first_start/_first_end`, `_next_start/_next_end`, `__stack`, `_end`, `_heap_sentry`; 4096-byte section/page alignment and 4-byte heap alignment.
- **Dependencies:** Requires memory region `HPSRAM_seg`; relies on linker input sections `.first`, `.bss`, `.bss.*`, `.heap_mem`; assumes Xtensa `sbrk` behavior (commented workaround).
- **Integration role:** Builds zero-init + heap layout contract consumed by runtime/startup and allocator logic.
- **Risks:** `max_instances-1` assignment is unusual/fragile syntax in linker scripts; heap sizing depends on page rounding and `_heap_sentry = . + 1` workaround; broad section capture can hide accidental symbols.
- **Study notes:** Verify where `max_instances` is overridden (if ever), and confirm runtime uses `__stack/_end/_heap_sentry` exactly as declared.

### `sources/multimedia/sof/lmdk/cmake/ldscripts/common_rodata_linker_script.txt`
- **Purpose:** Aggregates common read-only data, exception metadata, and C++ ctor/dtor tables into `.common.rodata`.
- **Important symbols/configuration:** `_rodata_start/_rodata_end`, `__XT_EXCEPTION_TABLE__`, `__XT_EXCEPTION_DESCS__`, `__XT_EXCEPTION_DESCS_END__`; `KEEP` on exception and lifecycle tables; 4-byte final alignment.
- **Dependencies:** Expects `rodata_phdr` to be declared elsewhere (`data_linker_script.txt`); depends on GNU/Xtensa exception and C++ section conventions.
- **Integration role:** Ensures runtime exception handling and static object lifecycle tables survive garbage collection and land in RO memory.
- **Risks:** Duplicated `.rodata` collection across scripts can cause ordering/ownership ambiguity; missing expected object files (e.g., `crtbegin.o`) may alter ctor/dtor table completeness.
- **Study notes:** Check final link map for ctor/dtor and Xtensa exception boundaries; confirm no overlap/conflict with base `.rodata` script.

### `sources/multimedia/sof/lmdk/cmake/ldscripts/common_text_linker_script.txt`
- **Purpose:** Defines `.common.text` bucket for shared executable code/literals and init/fini routines.
- **Important symbols/configuration:** `_common_text_start/_common_text_end`; `KEEP(*(.init))`, `KEEP(*(.fini))`; includes `.entry.text`, `.literal*`, `.text*`, `.stub`, linkonce text/literal groups.
- **Dependencies:** Expects `text_phdr` from `text_linker_script.txt`; relies on compiler/linker section naming patterns.
- **Integration role:** Separates common text payload from other text partitions while still mapping into executable `HPSRAM_seg`.
- **Risks:** Broad wildcards may absorb sections unexpectedly; ordering vs primary `.text` can affect branch ranges or startup expectations.
- **Study notes:** Inspect produced section order relative to `.text` and `.cmi.text`; validate init/fini execution path in runtime.

### `sources/multimedia/sof/lmdk/cmake/ldscripts/data_linker_script.txt`
- **Purpose:** Declares loadable data/rodata program headers and places `.data`, `.rodata`, and `.module`.
- **Important symbols/configuration:** `PHDRS { data_phdr; rodata_phdr; }`, `EXTERN(HPSRAM)`, `_data_start/_data_end`, `_rodata_start/_rodata_end`, `KEEP(*(.module))`.
- **Dependencies:** Requires `HPSRAM_seg` memory declaration; depends on module manifest being emitted in `.module`.
- **Integration role:** Core script for writable and read-only runtime payload and module metadata packaging.
- **Risks:** `.rodata` also handled in `common_rodata_linker_script.txt`, so composition order matters; `EXTERN(HPSRAM)` requires symbol presence at link time.
- **Study notes:** Confirm whether both rodata scripts are linked together and how they avoid symbol/section conflicts.

### `sources/multimedia/sof/lmdk/cmake/ldscripts/guard_linker_script.txt`
- **Purpose:** Defines a catch-all `.guard` section mapped to its own `PT_LOAD`.
- **Important symbols/configuration:** `_guard_section_start/_guard_section_end`; `*(.*)` wildcard captures all remaining sections; 4096-byte alignment.
- **Dependencies:** Needs `HPSRAM_seg`.
- **Integration role:** Likely terminal/fallback sink to ensure no section is silently dropped.
- **Risks:** Extremely broad capture can mask misplacement bugs and unintentionally pull debug/aux sections into loadable image.
- **Study notes:** Verify intended use order; if included late, confirm it only catches expected leftovers.

### `sources/multimedia/sof/lmdk/cmake/ldscripts/memory_header_linker_script.txt.in`
- **Purpose:** Template defining the memory region and a base loadable program header.
- **Important symbols/configuration:** `HPSRAM_seg : org = ${HPSRAM}, len = 0xFFFFFFFF`; `HPSRAM_phdr PT_LOAD`.
- **Dependencies:** `${HPSRAM}` must be substituted by CMake/config generation.
- **Integration role:** Shared memory header included before section scripts so all `>HPSRAM_seg` references resolve.
- **Risks:** `len = 0xFFFFFFFF` is effectively unbounded unless constrained elsewhere; wrong `${HPSRAM}` substitution breaks all placement.
- **Study notes:** Trace CMake generation path for `${HPSRAM}` and confirm real address constraints come from platform config/link invocation.

### `sources/multimedia/sof/lmdk/cmake/ldscripts/text_linker_script.txt`
- **Purpose:** Defines primary executable text and separate `.cmi.text` segment with dedicated PHDRs.
- **Important symbols/configuration:** `text_phdr`, `cmi_text_phdr`; `_text_start/_text_end`, `_cmi_text_start/_cmi_text_end`; `KEEP(*(.buildinfo))` required at start of `.text`.
- **Dependencies:** Requires `HPSRAM_seg`; expects `.buildinfo` producer and optional `.cmi.*` emitters.
- **Integration role:** Establishes code layout contract, including API/version metadata placement and optional CMI code partition.
- **Risks:** Buildinfo ordering is critical (comment indicates ABI/API dependency); wildcard text/literal patterns can duplicate intent with `common_text_linker_script.txt`.
- **Study notes:** Confirm final ELF places `.buildinfo` first in text; inspect whether `.cmi.literal` and `.cmi.text` are consumed by runtime/loader logic.

### `sources/multimedia/sof/lmdk/cmake/ldscripts/xt_linker_script.txt`
- **Purpose:** Collects Xtensa metadata/debug/profile sections at address `0`, mostly with `KEEP` to retain toolchain metadata.
- **Important symbols/configuration:** Debug sections (`.debug_*`, `.line`, `.comment`, `.xtensa.info`) and Xtensa-specific groups (`.xt.insn`, `.xt.prop`, `.xt.lit`, `.xt.profile_*`).
- **Dependencies:** Depends on Xtensa toolchain section emission conventions.
- **Integration role:** Preserves architecture/tooling metadata that may be needed for debug, profiling, or Xtensa post-link tooling.
- **Risks:** Address `0` placement is intentional for non-runtime sections but can be confusing in map analysis; over-retention may inflate artifact size.
- **Study notes:** Validate which of these sections are stripped in final deployable binaries vs retained for analysis/debug builds.

