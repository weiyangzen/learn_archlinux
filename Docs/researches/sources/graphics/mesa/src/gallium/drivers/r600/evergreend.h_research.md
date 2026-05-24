# Research: sources/graphics/mesa/src/gallium/drivers/r600/evergreend.h

Source group: `group-021105-e437f2c3a68d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/gallium/drivers/r600/evergreend.h`

- **Purpose:** Central Evergreen/Cayman-era hardware definition header for Gallium `r600`; maps packet opcodes, register addresses, bitfields, and enum values used to build GPU command streams.
- **Important symbols/configuration:**  
  - Register window/range constants (`EVERGREEN_*_OFFSET/END`) for config/context/resource/sampler spaces.  
  - Command packet constants (`PKT3_*`, `PKT0`, `PKT_TYPE_*`, `PKT_COUNT_*`) and event types (`EVENT_TYPE_*`).  
  - Bitfield helper convention: `S_*` (set/shift), `G_*` (get/extract), `C_*` (clear mask), `V_*` (enumerants), `R_*` (register addresses).  
  - Large state coverage: CB/DB (color/depth), PA/SC (raster/scissor/AA), SQ/SPI/VGT (shader + primitive), streamout, tessellation, texture resources/samplers, cache coherency, DMA packets.
- **Dependencies:** Consumed by many `r600` driver C/C++ units for state emission and command construction; also directly used as input to `egd_tables.py` generation (`egd_tables.h`).
- **Integration role:** Acts as a single source of truth for hardware programming constants so frontend state trackers and backend command emitters can stay aligned.
- **Risks:**  
  - Very high maintenance surface; copy/paste drift is plausible.  
  - Duplicate/redeclared macros appear in this file (some intentional for chip variants, some suspicious).  
  - There are visibly suspicious definitions (e.g., repeated `R_028744_GDS_APPEND_COUNT_*` names, repeated `R_028BA4_CB_IMMED*` prefixes, malformed `G_028818_*` macro parentheses) that are easy to miss and can cause subtle build/runtime issues when referenced.
- **Study notes:** Start with naming conventions and packet builders (`PKT3`, `S/G/C/V`), then trace one pipeline path (e.g., texture resource setup + sampler setup + draw initiator) into state emission files to understand real usage.

## FILE: `sources/graphics/mesa/src/gallium/drivers/r600/meson.build`

- **Purpose:** Build manifest for the Gallium `r600` driver static library and related generated sources.
- **Important symbols/configuration:**  
  - `files_r600`: explicit source list (legacy C path + `sfn` C++ shader compiler path).  
  - `egd_tables_h` custom target: runs `egd_tables.py` with `evergreend.h` input to generate `egd_tables.h`.  
  - `sfn_nir_algebraic_c` custom target: generates algebraic lowering C code from Python script with NIR path input.  
  - `r600_cpp_args`: conditionally adds `-DHAVE_MEMORY_RESOURCE` if `std::pmr::monotonic_buffer_resource` exists.  
  - `libr600`: static library with `-Wstrict-overflow=0`, hidden symbol visibility, and NIR/mesautil deps.  
  - `driver_r600`: exported dependency (`-DGALLIUM_R600`) linking `libr600`, `libmesa`, `libradeonwinsys`.
- **Dependencies:** Relies on Python generators, NIR infrastructure (`idep_nir`, `idep_nir_headers`), Mesa util libs, and Radeon winsys.
- **Integration role:** Defines how r600-specific code is compiled and linked into Gallium’s driver stack; also gates optional SFN tests (`subdir('sfn/tests')` when `with_tests`).
- **Risks:**  
  - Long manual source list can drift (missing new file, stale removed file).  
  - Generated-source pipeline depends on script determinism and Python environment.  
  - Warning suppression (`-Wstrict-overflow=0`) can hide overflow-related issues in older low-level code.
- **Study notes:** If debugging build/runtime mismatches, verify generated files (`egd_tables.h`, `sfn_nir_algebraic.c`) first, then check that the relevant source is actually in `files_r600` and whether `HAVE_MEMORY_RESOURCE` toggled SFN behavior.

