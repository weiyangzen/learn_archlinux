# Research: sources/multimedia/ffmpeg/libavcodec/vvc/Makefile

Source group: `group-023470-647366e95f07`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/libavcodec/vvc/Makefile`
- **Purpose**: Build wiring for the VVC decoder objects inside `libavcodec`.
- **Important symbols/config**:
  - `OBJS-$(CONFIG_VVC_DECODER)` gates compilation of all VVC units (`dec.o`, `cabac.o`, `ctu.o`, `inter.o`, `intra.o`, etc.).
  - `clean:: $(RM) $(CLEANSUFFIXES:%=libavcodec/vvc/%)` extends cleanup behavior for generated suffix artifacts.
- **Dependencies/integration role**: Central entry in FFmpeg build system; controls whether the VVC decoder is linked at all.
- **Risks**: Missing object entries can cause link-time undefined symbols; stale object list can silently exclude new modules.
- **Study notes**: This file is the fastest place to confirm module boundaries for VVC decoding pipeline stages.

---

### `sources/multimedia/ffmpeg/libavcodec/vvc/cabac.c`
- **Purpose**: Implements VVC CABAC entropy decoding and syntax-element decoding helpers (SAO/ALF/split/pred/motion/residual/transform/end flags).
- **Important symbols/config**:
  - `enum SyntaxElement` + `VVC_CONTEXTS` static assert bind context index layout to state array size.
  - `init_values[4][SYNTAX_ELEMENT_LAST]` stores CABAC init and shift tables (slice-type dependent + shift row).
  - `ff_vvc_cabac_init()` handles per-CTU/slice/tile context initialization and reinit behavior.
  - `ResidualCoding` struct and `hls_residual_*` functions implement transform-skip and non-transform residual parsing.
  - Binarization helpers: truncated binary, k-th order Exp-Golomb, limited Exp-Golomb, fixed-length decode.
- **Dependencies**:
  - CABAC primitives from `libavcodec/cabac_functions.h`.
  - VVC context/types from `cabac.h`, `ctu.h`, `data.h` (scan tables).
  - Uses SPS/PPS/slice header fields extensively for mode gating and context derivation.
- **Integration role**: Entropy decode backbone called by CTU parser (`ctu.c`); feeds parsed symbols and coefficient levels into CU/TU/TB state.
- **Risks**:
  - Heavy context-index arithmetic: off-by-one errors can corrupt decode state.
  - Multiple `fixme` markers and hand-rolled CABAC refill path (`vvc_refill2`) increase maintenance risk.
  - Large constant tables are fragile; mismatch with spec/profile revisions can cause subtle bitstream failures.
  - Extensive stateful coupling (`lc->parse`, `ep->stat_coeff`, neighbor tabs) makes regression surface broad.
- **Study notes**:
  - Start from `ff_vvc_cabac_init` and `GET_CABAC` flow, then follow syntax groups in `cabac.h`.
  - Residual decode is the densest part; track pass1/pass2/remainder and `qstate`/sign-hiding interactions separately.

---

### `sources/multimedia/ffmpeg/libavcodec/vvc/cabac.h`
- **Purpose**: Public interface for CABAC/VVC syntax decode routines used by CTU parsing and related decode stages.
- **Important symbols/config**:
  - Declares grouped APIs: SAO, ALF, coding-tree, coding-unit, intra, inter, transform, end-of-slice/tile/subset.
  - Exposes `ff_vvc_residual_coding()` as transform-coefficient decode entry.
- **Dependencies**: Includes `ctu.h` for core VVC types (`VVCLocalContext`, `TransformBlock`, enums).
- **Integration role**: Contract layer between bit-level entropy decode (`cabac.c`) and structural parse logic (`ctu.c`).
- **Risks**:
  - Header/API drift risk if signatures in `cabac.c` change.
  - Minor typo in prototype parameter name (`bit_dpeth`) is harmless but indicates polish debt.
- **Study notes**: Good map of decode syntax coverage; use it as index when tracing from `ctu.c`.

---

### `sources/multimedia/ffmpeg/libavcodec/vvc/ctu.c`
- **Purpose**: Parses CTUs/CUs/TUs, drives split recursion, intra/inter mode parsing, transform tree handling, palette coding, and CTU-level SAO/ALF/deblock param decode.
- **Important symbols/config**:
  - Split decision pipeline: `can_split()` → `ff_vvc_split_cu_flag()`/`ff_vvc_split_mode()` → recursive `hls_coding_tree()`.
  - Core unit builders: `add_cu()`, `add_tu()`, `add_tb()`.
  - Mode pipelines:
    - Intra: `intra_luma_pred_modes()`, `intra_chroma_pred_modes()`, palette path.
    - Inter: merge/MMVD/GPM/CIIP/MVP paths, MVD parsing, AMVR/affine handling.
  - Transform/residual path: `hls_transform_tree()` + `ff_vvc_residual_coding()`, then LFNST/MTS derivation.
  - CTU wrapper: `ff_vvc_coding_tree_unit()` + neighbor setup (`ff_vvc_decode_neighbour`, `ff_vvc_set_neighbour_available`).
- **Dependencies**:
  - CABAC symbol decoders (`cabac.h` APIs).
  - Motion and prediction helpers (`inter.h`, `mvs.h`, `intra.h`).
  - Shared frame tables and syntax state from `ctu.h`/`dec.h`.
- **Integration role**: Main structural decoder stage that converts entropy symbols into decoded block structure/motion/coeffs and updates per-picture state tables.
- **Risks**:
  - Deep recursion and many conditional paths increase bug density and hard-to-test corner cases.
  - Strong dependence on boundary flags/tile/slice/subpicture logic; errors can break neighbor availability and context modeling.
  - Multiple spec-workaround branches (e.g., 4:4:4/MIP behavior) are correctness-critical and brittle.
- **Study notes**:
  - Trace one CU through `hls_coding_tree` → `hls_coding_unit` → intra/inter → transform for comprehension.
  - Keep a separate map of per-tab side effects (`fc->tab.*`) since many downstream filters/motion steps depend on them.

---

### `sources/multimedia/ffmpeg/libavcodec/vvc/ctu.h`
- **Purpose**: Defines core VVC decoder data structures, constants, enums, and CTU/CABAC-related function declarations.
- **Important symbols/config**:
  - Geometry and limits: CTU/CU/TU sizes, palette bounds, motion/control-point limits.
  - Core structs: `CodingUnit`, `TransformUnit`, `TransformBlock`, `MotionInfo`, `PredictionUnit`, `EntryPoint`, `VVCLocalContext`.
  - CABAC state: `VVCCabacState`, `VVC_CONTEXTS=378`.
  - Neighbor/boundary flags and macros (`SAMPLE_CTB`, `CTB`) used throughout parser.
- **Dependencies**:
  - Includes FFmpeg CABAC headers and `dec.h`; many types are shared across decoder modules.
- **Integration role**: Central schema for parser, entropy decode, motion, transform, filtering, and threading data exchange.
- **Risks**:
  - Large shared structs make ABI/internal-layout changes high-impact.
  - Macro-heavy indexing (`SAMPLE_CTB`, `CTB`) can hide out-of-bounds risks if caller invariants fail.
- **Study notes**:
  - Understand `VVCLocalContext.parse` fields first; they are key transient state in CTU parsing.
  - `EntryPoint` is the CABAC + predictor + HMVP state carrier per entry point.

---

### `sources/multimedia/ffmpeg/libavcodec/vvc/data.h`
- **Purpose**: Declarations for shared static VVC tables (scan orders, transforms, filters, GPM, ALF, scaling).
- **Important symbols/config**:
  - Diagonal scan tables: `ff_vvc_diag_scan_x/y`.
  - Transform matrices: DCT8/DST7/LFNST tables.
  - Inter/intra interpolation filters and DMVR filters.
  - GPM partition/weight lookup tables.
  - ALF fixed coefficients and class mapping tables.
  - `ff_vvc_default_scale_m` global default scaling matrix and `ff_vvc_get_mip_matrix()` accessor.
- **Dependencies**: Consumers include CABAC residual parsing, transform, intra/inter prediction, ALF.
- **Integration role**: Read-only constants backbone shared across multiple decode stages.
- **Risks**:
  - Table dimension/type mismatch causes silent memory issues.
  - Any divergence from spec tables manifests as visual corruption or bitstream incompatibility.
- **Study notes**: Pair this header with its data definition source to validate table shapes and intended index domains.

---

### `sources/multimedia/ffmpeg/libavcodec/vvc/dec.c`
- **Purpose**: Top-level VVC decoder orchestration: frame/slice/NAL lifecycle, per-frame table allocation, threading, DPB/ref management, output and flush.
- **Important symbols/config**:
  - `TabList`/`TL_ADD` framework for sizing/allocating many frame-local tables by granularity (CTU/min-CB/min-PU/min-TU/pixel buffers/MSM/IBC).
  - Frame context lifecycle: `frame_context_init/free/setup`, `pic_arrays_init/free`, `ff_vvc_per_frame_init`.
  - Slice entry-point setup: `slice_init_entry_points()`, `ep_init()`, CABAC decoder init per entry-point segment.
  - Decode flow: `decode_nal_units()` → `decode_nal_unit()` → `decode_slice()` → frame submit/wait/output.
  - Threading/output: delayed-frame queue, frame executor hooks, hwaccel start/decode/end hooks.
- **Dependencies**:
  - FFmpeg CBS/H266 parser, threading APIs, hwaccel interfaces, film grain/hash verification helpers.
  - VVC modules: `ctu.h`, `refs.h`, `thread.h`, `data.h`.
- **Integration role**: Decoder control plane; binds bitstream parsing, memory topology, reference management, and per-slice CTU decode execution.
- **Risks**:
  - Complex ownership/lifetime (`AVFrame`, refstruct pools, per-frame contexts) is leak/UAF-sensitive.
  - Multi-thread + delayed output + hwaccel branching creates synchronization and state-transition risk.
  - Table reallocation logic depends on accurate size-change detection fields in `fc->tab.sz`.
- **Study notes**:
  - Follow init path (`vvc_decode_init`), then one packet through `decode_nal_units`, then output path (`submit_frame`/`wait_delayed_frame`).
  - `TabList` machinery is essential for understanding memory pressure and per-frame reset behavior.

