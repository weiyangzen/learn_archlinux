# Research: sources/graphics/mesa/src/nouveau/compiler/nak_nir_lower_kepler_shared_atomics.c

Source group: `group-021652-142ae0fb849d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/nouveau/compiler/.editorconfig`
- **Purpose:** Local editor policy for Rust files in this subtree.
- **Important symbols/configuration:** `max_line_length = 80` for `*.rs`.
- **Dependencies:** Editor support for EditorConfig.
- **Integration role:** Keeps Rust style consistent with compiler codebase conventions.
- **Risks:** Only applies if contributors’ editors honor `.editorconfig`.
- **Study notes:** Small but useful signal that Rust code readability/formatting constraints are enforced here.

### `sources/graphics/mesa/src/nouveau/compiler/meson.build`
- **Purpose:** Build orchestration for Nouveau’s NAK compiler C/Rust components.
- **Important symbols/configuration:** Rust deps (`paste`, `rustc-hash`), bindgen generation (`nak_bindings.rs` with strict allow/block lists), static libs (`acorn`, `nak_bindings`, proc-macro `nak_ir_proc`, `nak_rs`, C `nak`), generated `nak_nir_algebraic.c`, conditional Rust tests (disabled under sanitizers).
- **Dependencies:** Meson Rust support, bindgen, Python, libdrm/nouveau ws, multiple Mesa internal deps.
- **Integration role:** Wires the mixed-language compiler pipeline and links Rust backend pieces into C-facing `libnak`.
- **Risks:** Complex Rust/C ABI + linker behavior; sanitizer/test incompatibility is explicitly acknowledged.
- **Study notes:** Read this first to understand artifact graph and generated-source flow.

### `sources/graphics/mesa/src/nouveau/compiler/nak.h`
- **Purpose:** Public C API and ABI contracts for NAK compiler and shader/QMD outputs.
- **Important symbols/configuration:** `nak_compiler_create/destroy`, `nak_preprocess_nir`, `nak_postprocess_nir`, `nak_compile_shader`, `nak_fill_qmd`; ABI-critical structs (`nak_shader_info`, `nak_fs_key`, `nak_constant_offset_info`) with padding/static-assert discipline; constants like `NAK_SUBGROUP_SIZE`, `NAK_PRINTF_BUFFER_SIZE`.
- **Dependencies:** NIR types, Mesa shader enums, NVIDIA device info.
- **Integration role:** Boundary between drivers/frontends and NAK compilation/runtime metadata.
- **Risks:** Any struct layout drift breaks cross-language/API boundaries; padding warnings are intentionally fatal in key structs.
- **Study notes:** Treat as contract file; verify size/assert invariants before changing fields.

### `sources/graphics/mesa/src/nouveau/compiler/nak_bindings.h`
- **Purpose:** C header surface for Rust bindgen to access internal/private Nouveau + DRM items.
- **Important symbols/configuration:** Includes `nak_private.h` and Nouveau/DRM headers; maps ioctl constants via `DRM_RS_IOCTL` enum.
- **Dependencies:** `xf86drm.h`, Nouveau UAPI headers, internal Nouveau objects.
- **Integration role:** Controlled FFI bridge so Rust side can call/interpret DRM/Nouveau interfaces.
- **Risks:** Header churn upstream can silently affect generated Rust bindings.
- **Study notes:** Pairs directly with Meson `rust.bindgen(...)` allowlist strategy.

### `sources/graphics/mesa/src/nouveau/compiler/nak_nir.c`
- **Purpose:** Core NIR preprocessing/postprocessing and optimization pipeline for NAK lowering.
- **Important symbols/configuration:** Pass macros (`OPT`, `LOOP_OPT`), system-value lowering, FS I/O lowering hooks, bit-size/legalization callbacks, load/store rewriting to NV intrinsics, barrier/printf handling, late control-flow lowering trigger.
- **Dependencies:** NIR pass framework, `nak_private.h`, many stage-specific helper passes from sibling files.
- **Integration role:** Central coordinator transforming generic NIR into NAK-ready IR respecting GPU `sm` capabilities.
- **Risks:** Pass ordering is delicate; many SM-gated behaviors and non-idempotent passes can cause regressions if reordered.
- **Study notes:** Map the function boundaries: `nak_preprocess_nir()` vs `nak_postprocess_nir()` and stage switches.

### `sources/graphics/mesa/src/nouveau/compiler/nak_nir_algebraic.py`
- **Purpose:** Generates C algebraic-lowering pass definitions for late NAK-specific rewrites.
- **Important symbols/configuration:** `algebraic_lowering` patterns keyed on `nak->sm` and FP16 rounding mode; outputs pass `nak_nir_lower_algebraic_late`.
- **Dependencies:** `nir_algebraic` Python module, Meson custom target generation.
- **Integration role:** Encodes pattern-rewrite knowledge outside C for maintainable, generated optimization code.
- **Risks:** Pattern guards (SM/rounding assumptions) are correctness-sensitive.
- **Study notes:** Compare generated C with source patterns when debugging unexpected peephole rewrites.

### `sources/graphics/mesa/src/nouveau/compiler/nak_nir_lower_cf.c`
- **Purpose:** Converts structured NIR control flow into NAK-required unstructured form with explicit sync/escape behavior.
- **Important symbols/configuration:** Scope model (`scope_type`, `scope`), break/continue escape cascade via `esc_reg`, warp-barrier handling (`nir_bar_set_nv`/`nir_bar_sync_nv`), divergence recomputation.
- **Dependencies:** NIR CFG manipulation, dominance/divergence metadata.
- **Integration role:** Backend-critical lowering for NVIDIA execution semantics and convergence control.
- **Risks:** Highly subtle correctness space around divergence, merges, and jump escape depth.
- **Study notes:** Understand `lower_cf_list()` recursion and `pop_scope()` escape redirection first.

### `sources/graphics/mesa/src/nouveau/compiler/nak_nir_lower_cmat.c`
- **Purpose:** Lowers cooperative matrix (`cmat`) operations/types into hardware-compatible vectorized/NV intrinsic forms.
- **Important symbols/configuration:** Matrix type/layout inference, load/store address mapping, transpose rules, MMA lowering (`nir_cmat_muladd_nv`) including software-emulated layouts.
- **Dependencies:** GLSL cooperative matrix metadata, NIR builder, NAK SM capability checks.
- **Integration role:** Enables SPIR-V cooperative matrix workloads on supported hardware paths.
- **Risks:** Layout/stride/alignment mistakes can silently corrupt results; many hardware-specific shape assumptions.
- **Study notes:** Follow the path: type remap -> load/store lowering -> muladd lowering/fallback.

### `sources/graphics/mesa/src/nouveau/compiler/nak_nir_lower_fs_inputs.c`
- **Purpose:** Lowers fragment shader input/barycentric/sample intrinsics to NVIDIA attribute/interpolation intrinsics.
- **Important symbols/configuration:** `interp_fs_input`, barycentric offset packing, sample-mask adjustments for sample shading and forced sample shading via `nak_fs_key`.
- **Dependencies:** NIR FS intrinsics, NAK attribute/sysval mapping, constant-offset tables.
- **Integration role:** Converts high-level FS input semantics into hardware fetch/interpolation sequences.
- **Risks:** Precision and interpolation-mode handling are correctness-critical; sample-mask behavior differs by shading mode.
- **Study notes:** Pay attention to `force_sample_shading` and perspective `inv_w` handling.

### `sources/graphics/mesa/src/nouveau/compiler/nak_nir_lower_gs_intrinsics.c`
- **Purpose:** Rewrites GS emit/end primitive and related intrinsics to NV handle-based forms.
- **Important symbols/configuration:** Local `gs_handle` variable threading through `emit_vertex_nv`, `end_primitive_nv`, `final_primitive_nv`.
- **Dependencies:** NIR GS intrinsics and NV-specific replacements.
- **Integration role:** Adapts geometry shader primitive emission protocol to backend expectations.
- **Risks:** Handle lifetime/order bugs can break stream output/primitive boundaries.
- **Study notes:** Sequence integrity matters: initialize handle, rewrite emits, append final primitive per predecessor.

### `sources/graphics/mesa/src/nouveau/compiler/nak_nir_lower_image_addrs.c`
- **Purpose:** Lowers image/buffer deref accesses to explicit NVIDIA address-generation/load-store atomic intrinsics.
- **Important symbols/configuration:** Descriptor-field loads (`nil_su_info`), block-linear/pitch-linear coordinate clamping, MSAA coordinate lowering, OOB/null-descriptor handling, GA offset packing modes.
- **Dependencies:** NIR image intrinsics, NIL descriptor layout, NV custom ops (`suclamp`, `subfm`, `sueau`, etc.).
- **Integration role:** Hardware-addressing bridge for image operations before final codegen.
- **Risks:** Address math is intricate; dimensionality/layout mistakes can cause memory safety/corruption bugs.
- **Study notes:** Distinguish buffer vs image paths; null descriptor behavior is intentionally encoded.

### `sources/graphics/mesa/src/nouveau/compiler/nak_nir_lower_kepler_shared_atomics.c`
- **Purpose:** Emulates shared-memory atomics on Kepler using lock/load/store-unlock loops.
- **Important symbols/configuration:** `build_atomic()` loop with `nir_load_shared_lock_nv` and `nir_store_shared_unlock_nv`; ALU expansion per atomic op.
- **Dependencies:** NIR builder, NV lock/unlock intrinsics.
- **Integration role:** Compatibility fallback for architectures lacking native shared atomic support behavior used elsewhere.
- **Risks:** Potential performance cost and lock-loop contention; correctness depends on lock intrinsic semantics.
- **Study notes:** Good example of backend emulation of missing hardware ops.

### `sources/graphics/mesa/src/nouveau/compiler/nak_nir_lower_non_uniform_ldcx.c`
- **Purpose:** Handles constant-buffer loads (`ldcx_nv`) in divergent control flow using hoisting, pinning, or lowering to global loads.
- **Important symbols/configuration:** Handle hoist analysis, non-uniform sections, live-handle ranking/pinning (`nir_pin_cx_handle_nv`), fallback decode of handle->(addr,size).
- **Dependencies:** Prior `nak_nir_mark_lcssa_invariants`, divergence metadata, NIR CFG traversal.
- **Integration role:** Preserves correctness and improves uniform-register usage across divergent regions.
- **Risks:** Misclassification of uniformity/hoistability can produce wrong data or register-pressure issues.
- **Study notes:** Read with `nak_nir_mark_lcssa_invariants.c`; they are designed as a pair.

### `sources/graphics/mesa/src/nouveau/compiler/nak_nir_lower_scan_reduce.c`
- **Purpose:** Lowers subgroup scan/reduce intrinsics to shuffle/ballot/vote-based implementations.
- **Important symbols/configuration:** `cluster_mask`, boolean fast paths, full-subgroup vs partial-mask algorithms, identity element handling.
- **Dependencies:** Subgroup intrinsics, divergence checks (`nak_block_is_divergent`), reduction op metadata.
- **Integration role:** Ensures portable subgroup operations where direct hardware op is unavailable/inapplicable.
- **Risks:** Partial-mask logic is algorithmically subtle; wrong mask evolution breaks scan semantics.
- **Study notes:** Compare `build_scan_full` and `build_scan_reduce` to understand optimization split.

### `sources/graphics/mesa/src/nouveau/compiler/nak_nir_lower_tex.c`
- **Purpose:** Lowers texture/image query and bindless image access forms into NAK backend encoding and source packing.
- **Important symbols/configuration:** Texture handle modes (bindless/cbuf), LOD/offset modes, scalarization heuristics, txq helpers, MSAA image coord lowering, image load/store component shrinking.
- **Dependencies:** NIR tex/intrinsic APIs, format utilities, NAK backend flag packing.
- **Integration role:** Major translation layer from generic texture ops to backend-ready encoded texture instructions.
- **Risks:** Backend packing conventions are SM-dependent; component shrinking and null-descriptor behavior must stay aligned with hardware semantics.
- **Study notes:** Start with `lower_tex()` source packing rules, then txq/image-special-case helpers.

### `sources/graphics/mesa/src/nouveau/compiler/nak_nir_lower_vtg_io.c`
- **Purpose:** Lowers vertex/tess/geometry stage I/O intrinsics to ALD/AST/ISBE/VILD NV forms.
- **Important symbols/configuration:** Attribute address mapping, patch/per-vertex/per-primitive mode handling, TCS vertex index remap (`tess_ctrl_output_vtx`), vectorization/alignment restrictions.
- **Dependencies:** Stage semantics from NIR, NAK sysval and attribute constants.
- **Integration role:** Connects high-level stage I/O semantics with physical attribute memory operations.
- **Risks:** Stage-specific addressing errors can corrupt linkage between pipeline stages.
- **Study notes:** The TCS lane/invocation remap comment is key to understanding hardware indexing.

### `sources/graphics/mesa/src/nouveau/compiler/nak_nir_mark_lcssa_invariants.c`
- **Purpose:** Inserts `as_uniform` after divergent-CF exits for convergent LCSSA phis to enable later uniform-register usage.
- **Important symbols/configuration:** Divergent-if/loop successor handling, phi filtering (`!phi->def.divergent`), rewrites after phi.
- **Dependencies:** Requires prior LCSSA conversion and divergence metadata.
- **Integration role:** Preconditioning pass for non-uniform `ldcx` lowering/pinning quality.
- **Risks:** If run at wrong time or with stale metadata, can mis-hint uniformity.
- **Study notes:** Minimal pass, but strategically important for later register allocation/legalization.

### `sources/graphics/mesa/src/nouveau/compiler/nak_nir_rematerialize_load_const.c`
- **Purpose:** Rematerializes constants per block/use region to reduce cross-block constant dependencies.
- **Important symbols/configuration:** Per-block remap hash, cloning `nir_load_const`, phi-predecessor handling.
- **Dependencies:** NIR source rewriting, hash table utility.
- **Integration role:** Late pipeline cleanup aiding register pressure and control-flow robustness before final lowering phases.
- **Risks:** Extra instructions vs pressure tradeoff; must preserve SSA/use correctness.
- **Study notes:** Especially relevant before aggressive control-flow transforms.

### `sources/graphics/mesa/src/nouveau/compiler/nak_private.h`
- **Purpose:** Internal NAK backend contract: private structs, enums, bitfield flag packs, pass declarations, attr/sysval maps.
- **Important symbols/configuration:** `struct nak_compiler`, attr/sysval enums, backend flag structs (`nak_nir_tex_flags`, `nak_nir_ipa_flags`, etc.), `NAK_AS_U32`, pass prototypes.
- **Dependencies:** `nak.h`, NIR, NVIDIA device info, GLSL base-type enums.
- **Integration role:** Shared internal vocabulary tying all lowering passes and codegen-facing metadata together.
- **Risks:** Bitfield layout/size assumptions (many `sizeof==4` constraints) are ABI-critical; careless changes can break encoded instruction flags.
- **Study notes:** Use as the index for private enums/flags when reading implementation files.

