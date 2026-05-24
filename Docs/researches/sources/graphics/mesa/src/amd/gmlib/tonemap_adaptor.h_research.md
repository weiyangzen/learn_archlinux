# Research: sources/graphics/mesa/src/amd/gmlib/tonemap_adaptor.h

Source group: `group-020731-8a1dd0b0b18f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/amd/gmlib/README.md`

### Purpose
Minimal module marker only (`# GMLib`); no architecture, API, or usage documentation is provided here.

### Important symbols/configuration
No symbols or config in this file.

### Dependencies
None declared.

### Integration role
Acts as a placeholder/readability anchor for the `gmlib` subtree.

### Risks
High documentation gap: contributors must infer behavior from build files and source.

### Study notes
Use `meson.build` and adaptor/source headers as the real entry points for understanding this component.

---

## `sources/graphics/mesa/src/amd/gmlib/meson.build`

### Purpose
Defines how AMD `gmlib` is compiled into a static library for Mesa (`libgm.a`).

### Important symbols/configuration
- `c_args_gm`: strict warning profile with several `-Werror=*` checks.
- `-DGM_SIM`: compile-time define applied globally to this library.
- `gm_files`: source list, including:
  - adaptor layer: `tonemap_adaptor.[ch]`
  - core `gm/*` modules (`csc`, `cs`, `cvd`, `gm`, `mat` APIs/funcs)
  - `ToneMapGenerator` headers/sources (`AGMGenerator`, `ToneMapGenerator`)
- `inc_amd_gm`: include roots for `gm` and ToneMapGenerator trees.
- `libgm = static_library('libgm.a', ...)`: non-installed static artifact (`install: false`).

### Dependencies
- Meson `cc` compiler object.
- Internal ToneMapGenerator and GM source trees; no external link deps shown here.

### Integration role
Packages color/tone-mapping logic into a reusable static library likely consumed by AMD display/video paths inside Mesa.

### Risks
- `GM_SIM` is always enabled here; behavior may diverge from non-sim production assumptions.
- Static library not installed: intended only for in-tree consumers.
- Warning policy can break builds on new compilers if diagnostics evolve.

### Study notes
Map each `gm/*` functional group to runtime call paths to identify which APIs are actually used by higher AMD components.

---

## `sources/graphics/mesa/src/amd/gmlib/tonemap_adaptor.c`

### Purpose
C adaptor/wrapper around ToneMapGenerator APIs:
- lifecycle management (`tm_create`, `tm_destroy`)
- LUT generation (`tm_generate3DLut`)
- LUT layout/bit-depth conversion for GPU container format (`tm_generate_formatted_3DLut`)

### Important symbols/configuration
- Internal allocators:
  - `VPEAlloc3DLut` -> `calloc`
  - `VPEFree3DLut` -> `free`
- `tm_create`:
  - allocates `struct ToneMapGenerator`
  - sets `tmAlgo = TMG_A_AGM`
  - sets `memAllocSet = false`
  - sets `agmGenerator.initalized = false` (spelling follows source)
- `tm_destroy`:
  - null-checks handle
  - calls `AGMGenerator_Exit`
  - frees and nulls caller pointer
- `tm_generate3DLut`:
  - injects internal allocators via `ToneMapGenerator_SetInternalAllocators`
  - calls `ToneMapGenerator_GenerateToneMappingParameters`
  - writes LUT into caller-provided buffer (`tmParams.lutData`)
- `tm_generate_formatted_3DLut`:
  - aligns GPU container dim to 32 (`((dim + 32) >> 5) * 32`)
  - packs RGB(3) CPU LUT into GPU stride of 4 channels
  - scales `uint16` values from `bitDepthCpu` to `bitDepthGpu`
  - returns `0` on success, `1` on invalid pointers/failure path

### Dependencies
- Standard C libs: `stdlib.h`, `stdio.h`, `string.h`, `stdint.h`
- Internal APIs:
  - `ToneMapGenerator.h`
  - `AGMGenerator.h`
  - local `tonemap_adaptor.h`

### Integration role
Bridges external callers to ToneMapGenerator internals with a simpler C API and GPU-friendly LUT formatting step.

### Risks
- No validation of `pInparam`, `tm_handle`, LUT sizes, or dimensions before dereference/use.
- No guard against divide-by-zero in `tm_generate_formatted_3DLut` (`bitDepthCpu`).
- Potential overflow/indexing issues if dimensions exceed expected ranges.
- 4th channel in GPU layout is not written; correctness depends on downstream expectations.
- Error reporting is coarse (`int` passthrough/`1` sentinel only).

### Study notes
Confirm expected LUT memory sizes/strides from callers and whether alpha/4th component must be initialized explicitly.

---

## `sources/graphics/mesa/src/amd/gmlib/tonemap_adaptor.h`

### Purpose
Public C interface for the tone-map adaptor wrapper.

### Important symbols/configuration
- `struct tonemap_param` bundles:
  - opaque `tm_handle`
  - source/destination HDR metadata (`ToneMapHdrMetaData`)
  - transfer functions (input/output)
  - output primaries
  - LUT dimension (`unsigned short lutDim`)
- API:
  - `tm_create`
  - `tm_destroy`
  - `tm_generate3DLut`
  - `tm_generate_formatted_3DLut`
- C++ compatibility via `extern "C"` guards.

### Dependencies
- `ToneMapGenerator/inc/ToneMapTypes.h` for metadata and enum types.
- Implied fixed-width integer types (`uint16_t`, `uint32_t`) used in signatures.

### Integration role
Defines the stable boundary for other Mesa/AMD components to request tone-map LUT generation without directly managing ToneMapGenerator internals.

### Risks
- Opaque handle type (`void*`) weakens type safety.
- API contracts (buffer size expectations, valid enum/dimension ranges) are undocumented in header comments.
- Uses integer widths in signatures without local include of `<stdint.h>` (relies on transitive includes in practice).

### Study notes
Add contract documentation (required buffer sizes, allowed dimensions, return-code semantics) before broader reuse or refactoring.

