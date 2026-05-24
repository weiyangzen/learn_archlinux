# Research: sources/graphics/xserver/glx/indirect_texture_compression.c

Source group: `group-022360-ebb0ea872ea9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/xserver/glx/indirect_table.c`
- **Purpose:** Auto-generated GLX indirect dispatch metadata (opcode decode trees + function tables + optional request-size metadata).
- **Important symbols/config:** `Single_dispatch_info`, `Render_dispatch_info`, `VendorPriv_dispatch_info`; tree arrays (`*_dispatch_tree`), handler tables (`*_function_table`), and render size tables (`Render_size_table`, `Render_size_func_table`).
- **Dependencies:** `indirect_dispatch.h` (handler entry points), `indirect_reqsize.h` (variable-size calculators), `indirect_table.h` (dispatch struct/macros).
- **Integration role:** Consumed by generic decode/validation helpers (`__glXGetProtocolDecodeFunction`, `__glXGetProtocolSizeData`) to route incoming GLX opcodes.
- **Risks:** Generated table drift vs hand-maintained handlers; `NULL` entries intentionally represent unsupported opcodes and must be handled safely by callers.

### `sources/graphics/xserver/glx/indirect_table.h`
- **Purpose:** Defines protocol-dispatch descriptor format for indirect GLX.
- **Important symbols/config:** `struct __glXDispatchInfo`, `EMPTY_LEAF`, `LEAF(x)`, `IS_LEAF_INDEX(x)`, extern dispatch descriptors.
- **Dependencies:** `gl_proto_size_func` type from indirect size machinery.
- **Integration role:** Shared contract between generated tables and decode/size logic.
- **Risks:** Leaf encoding (`LEAF` is negative) is subtle; misuse breaks decode traversal.

### `sources/graphics/xserver/glx/indirect_texture_compression.c`
- **Purpose:** Implements `GetCompressedTexImage` single-opcode handlers (native + swapped).
- **Important symbols/config:** `__glXDisp_GetCompressedTexImage`, `__glXDispSwap_GetCompressedTexImage`; dynamic lookup `__glGetProcAddress("glGetCompressedTexImageARB")`.
- **Dependencies:** GLX context binding (`__glXForceCurrent`), reply macros (`unpack.h`), size query via `glGetTexLevelParameteriv`.
- **Integration role:** Single-reply path for compressed texture image readback, wired from indirect tables.
- **Risks:** No explicit null-check on looked-up function pointer; runtime extension availability mismatch could fault if unresolved.

### `sources/graphics/xserver/glx/indirect_util.c`
- **Purpose:** Core helpers for indirect GLX: answer-buffer allocation, reply send, opcode-tree decode, request-size lookup.
- **Important symbols/config:** `__glXGetAnswerBuffer`, `__glXSendReply`, `__glXSendReplySwap`, `__glXGetProtocolDecodeFunction`, `__glXGetProtocolSizeData`, internal `get_decode_index`.
- **Dependencies:** `indirect_table.h` tree semantics, X server I/O (`WriteToClient`), byte-swap helpers, size utility types.
- **Integration role:** Central runtime glue used by many handlers and the generic dispatcher path.
- **Risks:** Tree decode is correctness-critical; any table inconsistency returns wrong function index. Buffer growth/alignment logic must remain overflow-safe.

### `sources/graphics/xserver/glx/indirect_util.h`
- **Purpose:** Public declarations for indirect utility helpers.
- **Important symbols/config:** Prototypes for reply/buffer/decode/size functions.
- **Dependencies:** `__GLXrenderSizeData`, `__glXDispatchInfo`.
- **Integration role:** Include point for indirect dispatch modules.
- **Risks:** Header-level type dependency order matters (forward declarations + included size types).

### `sources/graphics/xserver/glx/meson.build`
- **Purpose:** Build manifest for GLX server components and GLVND-side components.
- **Important symbols/config:** `srcs_glx`, `libxserver_glx`, `srcs_vnd`, `libglxvnd`; feature gates `build_glx`, `build_dri2`, `build_dri3`, `build_xorg`.
- **Dependencies:** `glproto >= 1.4.17`, `gl >= 1.2`, `dri_dep`, `dl_dep`, common server deps.
- **Integration role:** Assembles indirect dispatch, sizing, swap, and GLVND vendor dispatch into static libs.
- **Risks:** Generated code warning suppression (`-Wno-unused-function`) can hide real dead-code drift if overused.

### `sources/graphics/xserver/glx/render2.c`
- **Purpose:** Non-swapped render-op handlers for mapping commands and packed `DrawArrays`.
- **Important symbols/config:** `__glXDisp_Map1f/Map2f/Map1d/Map2d`, `__glXDisp_DrawArrays`, `__GLX_ALIGN64` alignment path.
- **Dependencies:** `indirect_size.h` (`__glMap*_*size`), GL client-state APIs, extension proc lookup for fog/secondary color pointers.
- **Integration role:** Executes selected Render protocol opcodes after decode/size validation.
- **Risks:** Assumes upstream size validation; otherwise component-loop parsing could overrun. Dynamic extension proc lookup result is not null-checked before call.

### `sources/graphics/xserver/glx/render2swap.c`
- **Purpose:** Byte-swapped equivalents of `render2.c` handlers.
- **Important symbols/config:** `swapArray`, `__GLX_SWAP_*` macros, swapped `DrawArrays` and map handlers.
- **Dependencies:** `unpack.h` swap macros; same GL APIs as non-swapped version.
- **Integration role:** Handles opposite-endian clients for Render opcodes.
- **Risks:** In-place swap mutates request buffer; correctness depends on no later code expecting original bytes.

### `sources/graphics/xserver/glx/renderpix.c`
- **Purpose:** Non-swapped pixel-render handler for `glSeparableFilter2D`.
- **Important symbols/config:** `__glXDisp_SeparableFilter2D`, unpack state setup via `glPixelStorei`, image split using `__glXImageSize`.
- **Dependencies:** `unpack.h`, indirect image-size logic.
- **Integration role:** Executes separable filter upload from packed GLX request payload.
- **Risks:** Comment notes ambiguity in row-length usage; sizing assumptions are fragile for atypical pack params.

### `sources/graphics/xserver/glx/renderpixswap.c`
- **Purpose:** Swapped version of separable filter handler.
- **Important symbols/config:** `__glXDispSwap_SeparableFilter2D`; flips scalar fields, inverts `swapBytes` before `GL_UNPACK_SWAP_BYTES`.
- **Dependencies:** Same as non-swapped + swap macros.
- **Integration role:** Endian-aware upload path for separable filter command.
- **Risks:** Uses different header-size macro constant than non-swap path; mismatch risk if protocol struct sizes diverge.

### `sources/graphics/xserver/glx/rensize.c`
- **Purpose:** Request-size calculators for variable-length Render commands and shared image/type sizing utilities.
- **Important symbols/config:** `__glXMap*ReqSize`, `__glXImageSize`, `__glXTypeSize`, `__glXDrawArraysReqSize`, `__glXSeparableFilter2DReqSize`.
- **Dependencies:** `safe_mul/safe_add/safe_pad`, GL enums/types, unpacked protocol structs.
- **Integration role:** Defensive length validation before executing handlers.
- **Risks:** Complex format/type matrix is easy to desync with GL spec/extensions; one validation expression for `GL_EDGE_FLAG_ARRAY` appears too permissive (`&&` where strict combined checks are expected).

### `sources/graphics/xserver/glx/single2.c`
- **Purpose:** Non-swapped single-op handlers for feedback/select/render-mode control, flush/finish, and `glGetString`.
- **Important symbols/config:** `__glXDisp_FeedbackBuffer`, `__glXDisp_SelectBuffer`, `__glXDisp_RenderMode`, `DoGetString`, `__glXcombine_strings`.
- **Dependencies:** Context binding, reply macros, GLX screen/client extension strings.
- **Integration role:** Implements stateful single-request commands and string filtering behavior.
- **Risks:** `__glXcombine_strings` token-append path is O(n²)-ish and duplicate-prone; render-mode select-buffer parsing trusts GL-returned structure layout.

### `sources/graphics/xserver/glx/single2swap.c`
- **Purpose:** Swapped variants of `single2.c`.
- **Important symbols/config:** `__glXDispSwap_*` handlers, swapped render-mode replies/data arrays.
- **Dependencies:** swap macros and same core GLX context machinery.
- **Integration role:** Endian-aware single-op control and reply path.
- **Risks:** Swapping returned feedback/select buffers in place mutates shared context buffers; safe only if no later unswapped reuse assumptions.

### `sources/graphics/xserver/glx/singlepix.c`
- **Purpose:** Non-swapped single-op pixel/readback handlers, plus shared helpers for single and vendor-private entrypoints.
- **Important symbols/config:** `__glXDisp_ReadPixels`, `__glXDisp_GetTexImage`, `GetSeparableFilter`, `GetConvolutionFilter`, `GetHistogram`, `GetMinmax`, `GetColorTable`.
- **Dependencies:** `singlesize` + `indirect_size_get` sizing, `__GLX_GET_ANSWER_BUFFER`, context binding.
- **Integration role:** Core server-to-client data-return path for legacy imaging/filter/readback GLX ops.
- **Risks:** Behavior relies on GL query success defaults (width/height can stay 0 on error); correctness depends on strict prior request-length checks.

### `sources/graphics/xserver/glx/singlepixswap.c`
- **Purpose:** Swapped equivalents of single-pixel/readback handlers.
- **Important symbols/config:** `__glXDispSwap_*` plus swapped helper internals.
- **Dependencies:** same as `singlepix.c` + byte-swap macros.
- **Integration role:** Endian-aware data readback and vendor-private imaging queries.
- **Risks:** Multiple helper paths build swapped replies but do not visibly send reply headers in this snippet; likely protocol break if not handled elsewhere. Also contains an apparent 1D/2D target conditional inconsistency in convolution height logic versus non-swapped file.

### `sources/graphics/xserver/glx/singlesize.c`
- **Purpose:** Computes variable-size return payload lengths for “single” getters.
- **Important symbols/config:** `__glReadPixels_size`, `__glGetMap*_size`, `__glGetPixelMap*_size`, `__glGetTexImage_size`.
- **Dependencies:** GL state queries (`glGetIntegerv/glGetMapiv`), shared image-size routine.
- **Integration role:** Used by readback handlers to size reply buffers safely.
- **Risks:** Assumes GL query fallback-to-zero semantics for error cases; extension enum coverage must stay synced with supported GL headers.

### `sources/graphics/xserver/glx/singlesize.h`
- **Purpose:** Declarations for single-return sizing helpers.
- **Important symbols/config:** prototypes for read pixels/map/pixelmap/teximage sizing.
- **Dependencies:** `indirect_size.h`.
- **Integration role:** Shared interface between handlers and sizing implementation.
- **Risks:** Minimal; mostly API surface consistency risk.

### `sources/graphics/xserver/glx/swap_interval.c`
- **Purpose:** Handles `GLX_SGI_swap_control` vendor-private swap interval requests (native + swapped).
- **Important symbols/config:** `DoSwapInterval`, `__glXDisp_SwapIntervalSGI`, `__glXDispSwap_SwapIntervalSGI`.
- **Dependencies:** context lookup by tag, per-screen callback `pGlxScreen->swapInterval`.
- **Integration role:** Bridges protocol request to screen-specific swap-interval implementation.
- **Risks:** Rejects non-positive intervals; compatibility depends on driver/spec expectations.

### `sources/graphics/xserver/glx/unpack.h`
- **Purpose:** Macro toolkit for protocol unpacking, reply construction, answer buffering, and byte swapping.
- **Important symbols/config:** `__GLX_GET_*_CONTEXT_TAG`, `__GLX_BEGIN_REPLY`, `__GLX_GET_ANSWER_BUFFER`, `__GLX_SWAP_*` macros.
- **Dependencies:** GLX protocol structs, `WriteToClient`, caller-provided local `reply/answerBuffer/client`.
- **Integration role:** Foundational macro layer used by most indirect handlers.
- **Risks:** Macro-heavy API is brittle (hidden variable requirements, side effects, argument re-evaluation hazards); alignment bump uses `long` cast assumptions.

### `sources/graphics/xserver/glx/vnd_dispatch_stubs.c`
- **Purpose:** Collection of mostly-trivial GLVND dispatch stubs (included into `vndcmds.c`) that validate IDs and forward to selected vendor.
- **Important symbols/config:** `dispatch_*` functions for many core GLX opcodes; `GlxCheckSwap`, `glxServer.forwardRequest`, XID map add/remove.
- **Dependencies:** `vndserver.h`, global `glxServer` exports, X server request macros.
- **Integration role:** Boilerplate routing layer from protocol opcode to vendor library.
- **Risks:** Large repetitive surface can hide copy/paste errors; resource map add/remove ordering is correctness-critical on failures.

### `sources/graphics/xserver/glx/vndcmds.c`
- **Purpose:** Main GLX-in-GLVND dispatcher: opcode table, vendor-private dispatch cache, special handlers for make-current/version/client-info.
- **Important symbols/config:** `dispatchFuncs`, `vendorPrivHash`, `GlxDispatchInit/Reset/Request`, `CommonMakeCurrent`, `dispatch_GLXVendorPriv`, include of `vnd_dispatch_stubs.c`.
- **Dependencies:** vendor ABI (`vndserver_priv.h`, `vndservervendor.h`), hashtable utils, X request framework.
- **Integration role:** Central routing brain for multi-vendor server-side GLX.
- **Risks:** Context-switch sequencing has TODO-noted edge cases; vendor-private dispatch lookup caches first-found proc, so vendor behavior assumptions must remain stable.

### `sources/graphics/xserver/glx/vndext.c`
- **Purpose:** GLVND-side GLX extension bootstrap/reset and exported server ABI implementation.
- **Important symbols/config:** `GlxExtensionInit`, `GLXReset`, client/screen private-key storage, `glxServer` export table.
- **Dependencies:** X server extension subsystem, callback framework, vendor mapping/context-tag subsystems.
- **Integration role:** Registers extension entrypoints and global exports used by vendor libraries.
- **Risks:** Multi-stage init has several early returns; failure-path cleanup must stay balanced to avoid leaks or partial-registration states.

### `sources/graphics/xserver/glx/vndserver.h`
- **Purpose:** Public GLVND server header exposing `glvndGetExports`.
- **Important symbols/config:** typedef aliases (`GLXContextID`, `GLXDrawable`) and exported accessor.
- **Dependencies:** `glxvndabi.h`.
- **Integration role:** Entry header for vendor modules consuming server exports.
- **Risks:** Small API shim; ABI consistency is the main concern.

### `sources/graphics/xserver/glx/vndserver_priv.h`
- **Purpose:** Internal GLVND server-private types and function declarations.
- **Important symbols/config:** `GlxScreenPriv`, `GlxContextTagInfo`, `GlxClientPriv`, mapping/context-tag APIs, inline `GlxCheckSwap`.
- **Dependencies:** X server core types, vendor ABI headers.
- **Integration role:** Shared private contract across GLVND server implementation files.
- **Risks:** Inline manual byte-swap logic duplicated from common patterns; mistakes here propagate broadly.

