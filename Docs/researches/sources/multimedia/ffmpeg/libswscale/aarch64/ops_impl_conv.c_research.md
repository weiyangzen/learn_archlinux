# Research: sources/multimedia/ffmpeg/libswscale/aarch64/ops_impl_conv.c

Source group: `group-023615-dd366146357f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/libswscale/aarch64/.gitignore`
- **Purpose:** Ignores generated host tool binary `ops_asmgen`.
- **Important symbols/config:** Single pattern `/ops_asmgen`.
- **Dependencies:** Tied to Makefile `HOSTPROGS` generation.
- **Integration role:** Keeps build artifacts out of source control for AArch64 ops codegen flow.
- **Risks:** If path changes (or out-of-tree builds differ), generated artifacts may leak into git status.
- **Study notes:** Confirms `ops_asmgen` is a build-time generator, not runtime code.

## `sources/multimedia/ffmpeg/libswscale/aarch64/Makefile`
- **Purpose:** Defines AArch64 libswscale objects and generation rules for unstable ops backend.
- **Important symbols/config:** `OBJS`, `NEON-OBJS`, `NEON-OBJS-$(CONFIG_UNSTABLE)`, `HOSTPROGS = aarch64/ops_asmgen`.
- **Dependencies:** Uses generated outputs `ops_neon.gen.S` and `ops_lookup.gen.c` from `ops_asmgen -ops/-lookup`; depends on FFmpeg build macros (`$(SUBDIR)`, `$(M)`, `$(CP)`).
- **Integration role:** Wires static NEON asm plus optional generated op-kernel backend into libswscale build.
- **Risks:** `CONFIG_UNSTABLE` gates critical files for new ops pipeline; mismatched generator output can break compile/link.
- **Study notes:** `clean::` explicitly removes generated files via `CLEANSUFFIXES`, showing expected generated file lifecycle.

## `sources/multimedia/ffmpeg/libswscale/aarch64/asm-offsets.h`
- **Purpose:** Hardcoded struct-field offsets for AArch64 asm access.
- **Important symbols/config:** `SL_IN/SL_OUT` (SwsLuts), `SCX_*` offsets (SwsColorXform matrices/gamma).
- **Dependencies:** Must match C struct layouts used by assembly kernels.
- **Integration role:** Shared ABI contract between C-side structs and hand-written/generated assembly.
- **Risks:** Silent corruption if struct layout changes and offsets are not updated.
- **Study notes:** Newer copyright year indicates active maintenance around color transform paths.

## `sources/multimedia/ffmpeg/libswscale/aarch64/hscale.S`
- **Purpose:** Hand-optimized NEON horizontal scaling kernels for multiple pixel widths/precisions.
- **Important symbols/config:** Families like `ff_hscale8to15_*`, `ff_hscale8to19_*`, `ff_hscale16to15_*`, `ff_hscale16to19_*`; `X8` vs `X4` variants; helper macro `hscale_iter`.
- **Dependencies:** Uses `libavutil/aarch64/asm.S` macros; called from libswscale horizontal scaler dispatch.
- **Integration role:** Performance-critical inner loops for polyphase filtering and intermediate precision conversion.
- **Risks:** Highly assumption-driven (e.g., filter size mod constraints, `dstW` alignment, saturation ranges); easy to regress correctness on edge widths/tails.
- **Study notes:** Strong pattern: vectorized main loops + scalar/tail cleanup; separate clamp behavior for 15-bit/19-bit outputs.

## `sources/multimedia/ffmpeg/libswscale/aarch64/input.S`
- **Purpose:** NEON RGB(A)/BGR(A)/ARGB-to-YUV input conversion kernels (Y, UV, and half-chroma UV).
- **Important symbols/config:** Macro-generated function families `rgbToY_neon`, `rgbToUV_neon`, `rgbToUV_half_neon`; `HAVE_DOTPROD` fast path (`*_dotprod`).
- **Dependencies:** `asm.S` NEON macro layer; coefficient tables passed via pointers (`x5/x6`) from swscale pipeline.
- **Integration role:** Front-end pixel ingestion/conversion stage before scaling/output.
- **Risks:** Many format/order branches (`alpha_first`, 3-byte vs 4-byte layouts); scalar fallback paths must remain numerically consistent with SIMD.
- **Study notes:** Heavy macro reuse keeps variants aligned; dotprod path packs coefficients into byte masks for `udot` acceleration.

## `sources/multimedia/ffmpeg/libswscale/aarch64/ops.c`
- **Purpose:** Runtime AArch64 ops backend compiler that builds executable op chains from `SwsOpList`.
- **Important symbols/config:** `backend_aarch64`, `aarch64_compile`, `aarch64_setup_linear`, `aarch64_setup_dither`, `aarch64_optimize`.
- **Dependencies:** `ops_chain.h`, `ops_lookup.h`, `ops_impl_conv.c`, CPU flag detection (`AV_CPU_FLAG_NEON`), shared setup helpers (`ff_sws_setup_*`).
- **Integration role:** Bridges generic swscale op IR to AArch64-specific generated kernel functions and per-op private data.
- **Risks:** `aarch64_optimize` currently placeholder; unsupported parameter combos return `ENOTSUP`; setup/lookup mismatch can fail chain construction.
- **Study notes:** Dither setup intentionally over-allocates rows to avoid per-component y-mask work in asm.

## `sources/multimedia/ffmpeg/libswscale/aarch64/ops_asmgen.c`
- **Purpose:** Standalone build-time generator for AArch64 ops assembly and lookup table source.
- **Important symbols/config:** CLI `-ops` / `-lookup`; `impl_params[]` from `ops_entries.c`; `asmgen_op*` emitters; CPS process/process_return generation.
- **Dependencies:** Includes `rasm.c`, `rasm_print.c`, `ops_impl.c`; redefines av* helpers to avoid linking full FFmpeg internals.
- **Integration role:** Produces `ops_neon.gen.S` and `ops_lookup.gen.c`, enabling static dispatch to specialized kernels.
- **Risks:** Codegen and runtime conversion must stay perfectly synchronized (field ordering, naming, masks); register-allocation assumptions are architecture-sensitive.
- **Study notes:** Uses continuation-passing style chain where each kernel branches directly to the next, minimizing call overhead.

## `sources/multimedia/ffmpeg/libswscale/aarch64/ops_entries.c`
- **Purpose:** Auto-generated manifest of all `SwsAArch64OpImplParams` variants to emit/lookup.
- **Important symbols/config:** Large list of `{ .op = ..., ... }` tuples across masks, block sizes, types, swizzle/pack/linear/dither variants.
- **Dependencies:** Consumed by `ops_asmgen` to emit both function bodies and lookup conditions.
- **Integration role:** Defines the compile-time surface area of supported AArch64 ops combinations.
- **Risks:** Staleness vs conversion logic (`convert_to_aarch64_impl`) causes runtime `NULL` lookups/`ENOTSUP`.
- **Study notes:** Generated by `make sws_ops_entries_aarch64`; do not hand edit.

## `sources/multimedia/ffmpeg/libswscale/aarch64/ops_impl.c`
- **Purpose:** Shared metadata/serialization logic for AArch64 op-impl parameter identity and printing.
- **Important symbols/config:** `ParamField`, `op_fields` hierarchy, type/op string tables, `buf_appendf`, comparators/printers (`cmp_u16`, `print_u40_val`, etc.).
- **Dependencies:** `ops_impl.h`, light libc, `avassert` only.
- **Integration role:** Canonicalizes how parameter sets map to generated function names and lookup-tree conditions.
- **Risks:** Any inconsistency in field definitions/order breaks deterministic function naming and lookup generation.
- **Study notes:** Designed to be dual-use (tool + runtime-adjacent generation path), avoiding deep FFmpeg deps.

## `sources/multimedia/ffmpeg/libswscale/aarch64/ops_impl.h`
- **Purpose:** Core ABI/schema for AArch64 ops implementation parameters and bitfield helpers.
- **Important symbols/config:** Enums `SwsAArch64PixelType`, `SwsAArch64OpType`; struct `SwsAArch64OpImplParams`; mask/linear macros; layout constants (`offsetof_exec_*`, `sizeof_impl`).
- **Dependencies:** References `SwsOpExec`/`SwsOpImpl` layouts via static asserts when `ARCH_AARCH64 && HAVE_NEON`.
- **Integration role:** Contract between conversion logic, asm generator, runtime chain execution, and generated asm field access.
- **Risks:** ABI drift is high impact; incorrect offsets corrupt function-pointer chaining or data pointers.
- **Study notes:** Linear-mask encoding (2-bit states per coefficient) is central to compact linear-op specialization.

## `sources/multimedia/ffmpeg/libswscale/aarch64/ops_impl_conv.c`
- **Purpose:** Converts generic `SwsOp` IR nodes to simplified `SwsAArch64OpImplParams`.
- **Important symbols/config:** `convert_to_aarch64_impl`, `sws_pixel_to_aarch64`, swizzle/pack/linear/dither mapping rules, `linear_index_from_sws_op`.
- **Dependencies:** `libswscale/ops.h`, `libavutil/error.h`, `libavutil/rational.h`, `ops_impl.h`.
- **Integration role:** Front-door normalization step used by both backend runtime compile path and ops-entry generation tooling.
- **Risks:** Unsupported features early-return `ENOTSUP`; subtle mask derivation bugs can select wrong generated kernel.
- **Study notes:** Explicitly splits READ/WRITE op kinds into multiple AArch64-specific op types to simplify asm generation.

## `sources/multimedia/ffmpeg/libswscale/aarch64/ops_lookup.h`
- **Purpose:** Public interface for AArch64 generated lookup.
- **Important symbols/config:** `SwsFuncPtr ff_sws_aarch64_lookup(const SwsAArch64OpImplParams *p);`
- **Dependencies:** `ops_chain.h`, `ops_impl.h`.
- **Integration role:** Runtime bridge from normalized params to generated kernel function pointer.
- **Risks:** Header/API is small, but any signature/layout mismatch with generated `ops_lookup.gen.c` is fatal at runtime.
- **Study notes:** Central seam between codegen products and backend compiler (`ops.c`).

