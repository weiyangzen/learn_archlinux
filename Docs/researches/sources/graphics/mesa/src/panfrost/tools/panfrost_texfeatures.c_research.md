# Research: sources/graphics/mesa/src/panfrost/tools/panfrost_texfeatures.c

Source group: `group-021747-c59f22d7bbf8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/panfrost/tools/meson.build`

**Purpose**
Builds and installs two Panfrost user-space tooling executables: `panfrostdump` and `panfrost_texfeatures`.

**Important symbols/configuration**
- Defines `coredumpdec = executable('panfrostdump', ...)`.
- Defines `panfrost_texfeatures = executable('panfrost_texfeatures', ...)`.
- Shared build settings for both:
  - `c_args`: `c_msvc_compat_args`, `no_override_init_args`, `compile_args_panfrost`
  - `gnu_symbol_visibility : 'hidden'`
  - `include_directories : [inc_include, inc_src]`
  - `dependencies: [libpanfrost_dep]`
  - `build_by_default : true`, `install: true`

**Dependencies**
- Relies on Meson variables defined elsewhere (`libpanfrost_dep`, include dirs, compile arg groups).

**Integration role**
- Registers Panfrost debugging/diagnostic tools into Mesa build/install flow, making them available in default builds.

**Risks**
- If shared arg/dependency variables drift, both tools fail together.
- Hidden symbol visibility can complicate ad-hoc external symbol debugging (intentional for binaries).

**Study notes**
- This file is only wiring; tool behavior lives in the two C sources.
- Useful pivot for finding how/where these binaries are packaged by downstream builds.

---

## `sources/graphics/mesa/src/panfrost/tools/panfrost_texfeatures.c`

**Purpose**
Runtime probe tool that opens a Panfrost render node, queries compressed texture-format support bits, and prints a human-readable support matrix.

**Important symbols/configuration**
- `struct format { unsigned bit; const char *name; }` plus static `formats[]` map from feature-bit to label.
- `FMT(bit, name)` macro appends `":"` to labels for aligned output.
- Color macros: `RED`, `GREEN`, `RESET` for terminal YES/NO display.
- Core flow:
  - `drmOpenWithType("panfrost", NULL, DRM_NODE_RENDER)`
  - `pan_kmod_dev_create(...)`
  - `pan_query_compressed_formats(&props)` -> bitmask
  - Iterates `formats[]`, checks `supported & BITFIELD_BIT(bit)`

**Dependencies**
- External: `xf86drm` (`drmOpenWithType`), Panfrost kernel-interface helpers (`pan_kmod.h`, `pan_props.h`).
- Uses Mesa-style macros (`ARRAY_SIZE`, `BITFIELD_BIT`) via included Panfrost/Mesa headers.

**Integration role**
- Provides quick operator/developer visibility into SoC texture compression capabilities and expected emulation penalties.

**Risks**
- `assert(strlen(formats[i].name) <= 12)` can abort debug builds if labels change.
- Hardcoded bit-to-format map is device-family-specific (“Mali-G57, others similar”), so future GPU variance could mislead output.
- One label appears duplicated/inconsistent (`ASTC 3D HDR` listed for bits 21 and 23), worth verifying against source-of-truth docs.

**Study notes**
- Output messaging explicitly frames missing formats as hardware capability, not driver bug.
- Good entry point for understanding how Panfrost exposes compressed-format support from kernel props.

---

## `sources/graphics/mesa/src/panfrost/tools/panfrostdump.c`

**Purpose**
Offline crashdump analyzer for Panfrost devcoredump blobs; parses dump headers, optionally prints GPU registers/BO physical pages, writes BO payloads to files, and invokes pandecode job-chain decode.

**Important symbols/configuration**
- Host-order header mirror: `struct panfrost_dump_object_header_ho`.
- Endianness-safe readers:
  - `read_header(...)` validates `PANFROSTDUMP_MAGIC`, decodes per-type unions.
  - `read_register(...)`, `read_page_addr(...)` convert LE on read.
- Global process-state for cleanup: `hdr_fp`, `data_fp`, `bos`, `bo_num`; `atexit(cleanup)`.
- CLI flags via `getopt_long`:
  - `-a/--addr`: print BO page physical addresses
  - `-r/--regs`: print register dump
  - `-h/--help`
- Decode pipeline:
  - parse REG header (`jc`, `gpu_id`, `nbos`)
  - parse BOMAP/BO records until `PANFROSTDUMP_BUF_TRAILER`
  - dump each BO to `bodump-<n>.dump`
  - `pandecode_inject_mmap(...)`
  - final `pandecode_jc(ctx, jc, gpu_id)`

**Dependencies**
- Kernel UAPI struct/enum definitions: `<drm-uapi/panfrost_drm.h>`.
- Pandecode interfaces: `"decode.h"` (`pandecode_create_context`, inject/decode/destroy).

**Integration role**
- Bridge between kernel crash artifacts and Mesa’s pandecode analysis path; critical for Panfrost GPU hang/crash debugging workflows.

**Risks**
- Uses text mode `"r"` for binary dump input; on non-POSIX platforms this can corrupt binary reads.
- Memory scales with BO sizes (`malloc(doh.file_size)` per BO, retained until exit); large dumps can be heavy.
- `bo_num` from dump header is trusted for allocation size; malformed dumps could cause large allocations.
- Partial-read paths continue in some loops, potentially producing incomplete diagnostics without hard failure.
- Writes BO dumps in current directory, which may overwrite prior `bodump-<n>.dump` files from earlier runs.

**Study notes**
- Parsing strategy uses two file streams (`hdr_fp`, `data_fp`) on same file: header cursor + random-access data cursor.
- Useful reference for Panfrost dump format semantics (`REG`, `BOMAP`, `BO`, `TRAILER`) and little-endian on-disk encoding.

