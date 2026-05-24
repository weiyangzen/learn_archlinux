# Research: sources/desktop/qtbase/src/3rdparty/pixman/pixman-arm-neon-asm.h

Source group: `group-014036-4c2cbc96267a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/3rdparty/pixman/LICENSE`
- **Purpose:** Declares MIT license terms for this vendored pixman subset.
- **Important symbols/configuration:** No code symbols; legal requirements are notice preservation and “AS IS” warranty disclaimer.
- **Dependencies:** None at runtime; compliance dependency for redistribution workflows.
- **Integration role:** Canonical license file referenced by Qt attribution metadata.
- **Risks:** Packaging/compliance risk if notice text is omitted in downstream distributions.
- **Study notes:** Copyright holder shown as Nokia (2009), matching other files.

### `sources/desktop/qtbase/src/3rdparty/pixman/README`
- **Purpose:** High-level upstream project description and contribution/contact pointers.
- **Important symbols/configuration:** Identifies pixman scope (compositing, trapezoid rasterization), bug tracker, mailing lists, and upstream git locations.
- **Dependencies:** Organizational dependency on freedesktop/Xorg/cairo ecosystem for maintenance channels.
- **Integration role:** Provenance/origin context for the bundled third-party code.
- **Risks:** Links and process references may be stale versus current upstream practices.
- **Study notes:** Useful for tracing historical source and intent; not build-affecting.

### `sources/desktop/qtbase/src/3rdparty/pixman/REUSE.toml`
- **Purpose:** Machine-readable licensing metadata for REUSE/SPDX workflows.
- **Important symbols/configuration:**  
  - `version = 1`  
  - `[[annotations]] path = ["**"]`  
  - `SPDX-License-Identifier = "MIT"`  
  - `SPDX-FileCopyrightText = "Copyright © 2009 Nokia Corporation"`
- **Dependencies:** REUSE/SPDX tooling in CI or release auditing.
- **Integration role:** Automates license scanning consistency across this subtree.
- **Risks:** Broad `["**"]` annotation can hide per-file license exceptions if any are later introduced.
- **Study notes:** Confirms subtree is treated as uniformly MIT in this Qt snapshot.

### `sources/desktop/qtbase/src/3rdparty/pixman/pixman-arm-neon-asm.S`
- **Purpose:** Handwritten ARMv7 NEON implementations of pixman fast compositing paths.
- **Important symbols/configuration:**
  - Build gate: `#if defined(ENABLE_PIXMAN_DRAWHELPERS)`.
  - Arch/toolchain assumptions: `.fpu neon`, `.arch armv7a`, GNU as macros.
  - Tuning knobs: `RESPECT_STRICT_ALIGNMENT`, `PREFETCH_TYPE_DEFAULT`, `PREFETCH_DISTANCE_SIMPLE`.
  - Core generation API usage: repeated `generate_composite_function` / `_single_scanline` invocations.
  - Representative exported kernels include:
    - `pixman_composite_over_8888_0565_asm_neon`
    - `pixman_composite_over_8888_8888_asm_neon`
    - `pixman_composite_src_*`, `pixman_composite_add_*`
    - masked and component-alpha variants (`*_ca_*`).
  - ABI-sensitive init/cleanup macros save/restore `d8-d15` where needed.
- **Dependencies:** Strongly depends on macro framework in `pixman-arm-neon-asm.h` (register aliases, load/store helpers, loop templates, prefetch macros).
- **Integration role:** Performance-critical backend for Qt GUI/pixman operations on ARM NEON targets.
- **Risks:**
  - High maintenance complexity (macro-heavy, software-pipelined assembly).
  - Architecture lock-in (ARMv7/NEON, assembler dialect expectations).
  - Correctness sensitivity around alignment, partial trailing pixels, and ABI register preservation.
  - Several `TODO` comments indicate some paths are less optimized/scheduled.
- **Study notes:** The file is structured as reusable per-kernel `head/tail/tail_head` blocks plus generated wrappers; understanding one full kernel (e.g., `over_8888_0565`) gives the pattern for most others.

### `sources/desktop/qtbase/src/3rdparty/pixman/pixman-arm-neon-asm.h`
- **Purpose:** Macro template engine that generates full compositing functions from small per-kernel pixel-processing macros.
- **Important symbols/configuration:**
  - Flags: `FLAG_DST_WRITEONLY`, `FLAG_DST_READWRITE`, `FLAG_DEINTERLEAVE_32BPP`.
  - Stack convention helper: `ARGS_STACK_OFFSET`.
  - Prefetch modes: `PREFETCH_TYPE_NONE/SIMPLE/ADVANCED`.
  - Generic pixel I/O macros: `pixld*`, `pixst*`, `pixld_a`, `pixst_a`, plus 24bpp special cases.
  - Channel conversion helpers: `pixdeinterleave`, `pixinterleave`.
  - Control-flow helpers: `ensure_destination_ptr_alignment`, `process_trailing_pixels`, `advance_to_next_scanline`.
  - Main generators:
    - `generate_composite_function` (2D image loop with scanlines/prefetch)
    - `generate_composite_function_single_scanline` (combine-style single-line path)
- **Dependencies:** Consumed by `pixman-arm-neon-asm.S`; depends on ARM register/ABI assumptions and GNU assembler macro features.
- **Integration role:** Central abstraction reducing duplication across many NEON kernels while handling alignment, tail pixels, and prefetch uniformly.
- **Risks:**
  - Template complexity can obscure generated control flow and register pressure behavior.
  - Conditional register allocation (`regs_shortage`) introduces subtle stack/register state paths.
  - 24bpp exceptional handling and prefetch mode switches are easy regression points.
- **Study notes:** Treat this as the execution framework and `.S` as per-operation math plugins; debugging requires mapping expanded macro behavior mentally.

### `sources/desktop/qtbase/src/3rdparty/pixman/qt_attribution.json`
- **Purpose:** Qt third-party attribution manifest entry for pixman.
- **Important symbols/configuration:** Package identity (`Id`, `Name`), module usage (`QDocModule: qtgui`, `QtUsage`), version (`0.17.12`), SPDX/license fields, homepage/PURL, copyright.
- **Dependencies:** Qt documentation/compliance tooling that ingests attribution metadata.
- **Integration role:** Connects bundled source, legal metadata, and Qt GUI usage context.
- **Risks:** Metadata drift risk if vendored code or version changes without updating this file.
- **Study notes:** Explicitly states ARM NEON usage context, matching the assembly files in this group.

