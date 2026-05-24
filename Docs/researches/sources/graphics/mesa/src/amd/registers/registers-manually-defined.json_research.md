# Research: sources/graphics/mesa/src/amd/registers/registers-manually-defined.json

Source group: `group-020741-c8341504fe4e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/amd/registers/canonicalize.py`
- **Purpose:** Post-process a register-db JSON: dedupe enums/types, infer missing `type_ref` on sequentially named registers, then emit canonical pretty JSON.
- **Important symbols/config:** `deduce_missing_register_types`, `json_canonicalize`, `RE_number` (digit normalization for bucket grouping), optional `chips` override arg.
- **Dependencies:** `regdb.RegisterDatabase`, `deduplicate_enums`, `deduplicate_register_types`, Python `json/re/sys`.
- **Integration role:** Utility stage used by generation/parsing scripts (notably `parse_kernel_headers.py`) to normalize output before committing/generated headers consume it.
- **Risks:** Type inference is heuristic and may over-assign if similarly named registers diverge semantically; CLI assumes `sys.argv[2]` exists in `main()`, so one-arg invocation can fail.
- **Study notes:** Good place to verify whether missing `type_ref` values in raw JSON are intentional vs inferred.

## FILE: `sources/graphics/mesa/src/amd/registers/gfx10-rsrc.json`
- **Purpose:** Resource register schema for `gfx10`/`gfx103` (SQ buffer/image/sampler resource words + enums).
- **Important symbols/config:** Large `GFX10_FORMAT` enum, chip-split `type_ref`s (e.g., `*_gfx103` variants), `SQ_BUF_RSRC_WORD*`, `SQ_IMG_RSRC_WORD*`, `SQ_IMG_SAMP_WORD*`.
- **Dependencies:** Consumed by `regdb` tooling and header generation (`makeregheader.py`), linked to enum refs inside `register_types`.
- **Integration role:** Per-generation ground truth for packet/register programming helpers.
- **Risks:** Contains subtle data-quality issues (e.g., trailing space in enum entry name `GFX10_FORMAT_MM_10_IN_16_16_16_16_UNORM `), sparse/commented constraints (“must be 0/1”) are advisory only.
- **Study notes:** Compare `gfx10` vs `gfx103` type deltas (`LLC_NOALLOC`, `BIG_PAGE`, `PITCH_MSB`) to understand architecture stepping changes.

## FILE: `sources/graphics/mesa/src/amd/registers/gfx11-rsrc.json`
- **Purpose:** `gfx11` resource register schema, similar structure to gfx10 but with layout/semantic updates.
- **Important symbols/config:** `GFX11_FORMAT`, unified chip list `["gfx11"]`, revised field layouts (`MIN_LOD` split behavior, deprecated fields marked in comments).
- **Dependencies:** Same register-db pipeline (`regdb`, canonicalization, header generation).
- **Integration role:** Defines ABI-facing bitfield contracts for gfx11 resource descriptors and samplers.
- **Risks:** Deprecated fields remain present and can be misused; enum/name continuity with gfx10 is partial, so cross-gen reuse needs care.
- **Study notes:** Key migration differences from gfx10: compressed format encoding changes, sampler word bit moves (`BORDER_COLOR_PTR` relocation).

## FILE: `sources/graphics/mesa/src/amd/registers/gfx12-rsrc.json`
- **Purpose:** `gfx12` resource register schema.
- **Important symbols/config:** Reuses enum name `GFX11_FORMAT` (intentional compatibility or transitional naming), adds/reshapes compression and stride-related fields (`STRIDE_SCALE`, `COMPRESSION_ACCESS_MODE`, etc.).
- **Dependencies:** Same JSON schema and `regdb` processing pipeline.
- **Integration role:** Next-gen descriptor layout source for generated macros and tooling.
- **Risks:** Enum naming (`GFX11_FORMAT` in gfx12 file) can confuse downstream assumptions; bit-range changes are extensive and easy to mis-port from gfx11.
- **Study notes:** Treat as a layout fork, not a small patch over gfx11; verify every bitfield boundary during cross-gen code paths.

## FILE: `sources/graphics/mesa/src/amd/registers/gfx940.json`
- **Purpose:** Large CDNA (`gfx940`) register DB slice including wave debug/status, CP/SPI/compute control, tiling, resource descriptors, and thread trace.
- **Important symbols/config:** Very broad `register_mappings`; enums for tiling, formats, shader/resource types; many `SPI_SHADER_*`, `COMPUTE_*`, `SQ_WAVE_*`, `GRBM_*`, `CP_COHER_*`.
- **Dependencies:** Parsed/merged by `regdb`; used for generated headers and runtime register programming metadata.
- **Integration role:** Main CDNA-specific register definition body; complements auto-parsed + manually patched sources.
- **Risks:** Size/complexity increases chance of silent inconsistencies (shared `type_ref` across many registers, repeated patterns, typos); mixed graphics/compute blocks can blur ownership boundaries.
- **Study notes:** Useful anchor for CDNA-vs-RDNA divergence, especially resource descriptor and compute pipeline registers.

## FILE: `sources/graphics/mesa/src/amd/registers/makeregheader.py`
- **Purpose:** Generate combined C header (`#define` registers/fields/enums) from one or more register JSON DBs.
- **Important symbols/config:** `CHIPS` chronological list, `HeaderWriter`, merge/disambiguation logic, `detect_conflict`, chip-range comment generation.
- **Dependencies:** `regdb` APIs (`RegisterDatabase`, dedup helpers), argparse/json/re.
- **Integration role:** Final emission step for consumable register macros in C/C++ code.
- **Risks:** Merge/disambiguation is sophisticated and order-sensitive; subtle bugs can produce wrong aliases. Hardcoded `CHIPS` must stay synced with dataset chips.
- **Study notes:** Read `HeaderWriter.__init__` and `print()` together; most behavior (merging, naming, comments) is there.

## FILE: `sources/graphics/mesa/src/amd/registers/mergedbs.py`
- **Purpose:** Minimal CLI to merge multiple register JSON files into one canonicalized JSON.
- **Important symbols/config:** Iterative `regdb.update(...)`, then `deduplicate_enums/types`, then pretty print.
- **Dependencies:** `regdb`, Python `json/sys`.
- **Integration role:** Batch composition utility before header generation or analysis.
- **Risks:** No argument validation or conflict reporting customization; unused imports (`defaultdict`, `re`) suggest light maintenance.
- **Study notes:** Good sanity tool for checking whether per-file DB fragments can coexist.

## FILE: `sources/graphics/mesa/src/amd/registers/parse_kernel_headers.py`
- **Purpose:** Primary extractor from AMD kernel headers (`offset/sh_mask/enum`) into register-db JSON per gfx level.
- **Important symbols/config:** `gfx_levels`, `register_filter`, huge `enum_map`, `missing_enums*`, `fields_missing`, regex parsers (`re_offset/re_shift/re_mask`), `generate_json`.
- **Dependencies:** Kernel header layout conventions, `canonicalize.json_canonicalize`, Python regex/json/io.
- **Integration role:** Upstream data-ingestion stage feeding generated `gfx*.json` files.
- **Risks:** Heavy hardcoded policy; header format drift can break parsing silently. Register inclusion filter is heuristic. Manual enum/field patch sets can diverge from hardware docs.
- **Study notes:** This file encodes project knowledge/history; review hardcoded tables first when output looks wrong.

## FILE: `sources/graphics/mesa/src/amd/registers/parseheader.py`
- **Purpose:** Legacy parser for generated register headers back into register-db JSON (reference/back-compat utility).
- **Important symbols/config:** `HeaderParser`, regexes for `R_/S_/V_` macros, inline enum construction, fixed `chips` list.
- **Dependencies:** `regdb` object model + dedup helpers.
- **Integration role:** Reverse-conversion/forensics path; not the primary pipeline.
- **Risks:** Appears brittle and stale (`sys.exit('Missing (x) ...'.line)` bug, old chip names like `fiji/stoney`), likely to fail on modern macro variants.
- **Study notes:** Treat as reference code; validate thoroughly before relying on it in automation.

## FILE: `sources/graphics/mesa/src/amd/registers/pkt3.json`
- **Purpose:** Manual packet-3 register/field/enum definitions not present in generated packet headers.
- **Important symbols/config:** `CP_DMA_*`, `DMA_DATA_*`, `IB_CONTROL`, `GCR_CNTL`, `RELEASE_MEM_OP` with chip-specific variants.
- **Dependencies:** Merged with other DB fragments; consumed by header generation and command packet encoding logic.
- **Integration role:** Fills generation gaps for packet command programming across gfx6–gfx12.
- **Risks:** Variant drift (`*_cik`, `*_gfx11`) can cause wrong field selection if chip matching is mishandled.
- **Study notes:** Key file for command processor packet semantics absent from kernel-derived tables.

## FILE: `sources/graphics/mesa/src/amd/registers/regdb.py`
- **Purpose:** Core library for register DB representation, validation, merge/update/dedup, canonical JSON encoding.
- **Important symbols/config:** `Object`, `RegisterDatabase`, `UnionFind`, `merge_dicts/merge_objects`, `deduplicate_enums`, `deduplicate_register_types`.
- **Dependencies:** Standard Python libs only; all helper scripts depend on this module.
- **Integration role:** Central abstraction layer and correctness gate for every ingest/merge/emit script.
- **Risks:** Complex merge paths; some code looks error-prone (e.g., `add_register_type` duplicate check uses `if regtype in self.__register_types` instead of name; `merge_chips` has suspicious `enum_ref` remap/use sites).
- **Study notes:** Highest-value file to understand first; behavior here explains most downstream output quirks.

## FILE: `sources/graphics/mesa/src/amd/registers/registers-manually-defined.json`
- **Purpose:** Hand-authored supplemental mappings/types missing from auto-parsed headers.
- **Important symbols/config:** Status/debug blocks (`SRBM_STATUS*`, `SDMA*_STATUS_REG`), `COMPUTE_MAX_WAVE_ID`, `GE_VRS_RATE`, plus chip-scoped mappings.
- **Dependencies:** Merged with generated JSON via `mergedbs.py`/`regdb.update`.
- **Integration role:** Patch layer to close known extraction gaps and chip-specific omissions.
- **Risks:** Manual entries can become stale against newer headers/hardware; lacks explicit provenance per entry.
- **Study notes:** Check this file whenever a needed register is missing from parsed output before changing parser logic.

