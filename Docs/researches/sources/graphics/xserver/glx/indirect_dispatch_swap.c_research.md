# Research: sources/graphics/xserver/glx/indirect_dispatch_swap.c

Source group: `group-022359-e039a9d70285`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/xserver/glx/indirect_dispatch_swap.c`
- **Purpose**: Byte-swapped GLX indirect dispatcher implementation. It decodes client protocol payloads (`GLbyte *pc`) from opposite-endian clients and calls server-side OpenGL entrypoints.
- **Important symbols/configuration**:
  - `bswap_CARD{16,32}`, `bswap_FLOAT{32,64}`, `bswap_*_array`: core endian conversion helpers (many mutate payload buffers in place).
  - `__GLX_ALIGN64` blocks with `memmove`: 64-bit alignment fixups before reading `GLdouble` data.
  - `__glXForceCurrent`, `xGLXSingleReq` / `xGLXVendorPrivateReq`: context binding for commands that need current context.
  - `__glXSendReplySwap`, `__glXGetAnswerBuffer`, `__glXClearErrorOccured`: swapped reply path for getter/query commands.
  - `__glGetProcAddress(...)`: runtime lookup for many extension functions (ARB/NV/EXT/FBO/query/etc.).
- **Dependencies**: `glxserver.h`, `indirect_dispatch.h`, `indirect_size.h`, `indirect_size_get.h`, `indirect_util.h`, `singlesize.h`, plus OpenGL API and GLX protocol structs/macros.
- **Integration role**: This is the large “swap-side execution layer” paired with non-swap dispatch files. It sits after GLX request decode/size validation and before actual GL driver calls.
- **Risks / anomalies observed in source**:
  - Repeated dynamic `__glGetProcAddress` per call adds overhead and has no local NULL checks.
  - Heavy in-place byte swapping of request memory can be fragile if buffers are reused unexpectedly.
  - Several calls pass `count=0` into `bswap_*_array` where variable-length payload data is expected (e.g., some texture/query list paths), which is suspicious and worth targeted audit.
  - `__glXDispSwap_PrioritizeTextures` appears to use the same pointer base for texture IDs and priorities (`pc + 4`), which looks error-prone.
  - Very broad legacy/extension surface area increases maintenance and security audit burden.
- **Study notes**: Read this as repeated patterns, not function-by-function. Group by command class (fixed-function state, texture/image upload, getters/replies, extension dispatch) and trace one full request lifecycle including context force + swapped reply.

## `sources/graphics/xserver/glx/indirect_program.c`
- **Purpose**: Hand-written support for programmable pipeline `glGetProgramString*` paths (normal and byte-swapped).
- **Important symbols/configuration**:
  - `DoGetProgramString(...)`: shared implementation used by both dispatch entrypoints.
  - `REQUEST_FIXED_SIZE(...)`: protocol length guard.
  - `get_programiv(..., GL_PROGRAM_LENGTH_ARB, &compsize)`: length query before payload fetch.
  - Reply path uses `xGLXSingleReply` and sets `width` field via `xGLXGetTexImageReply` cast.
  - `do_swap` branch manually swaps `target` and `pname`.
- **Dependencies**: `glxserver.h`, `glxext.h`, `unpack.h`, `indirect_size_get.h`, `indirect_dispatch.h`, and runtime proc lookups for `glGetProgramivARB` / `glGetProgramStringARB`.
- **Integration role**: Specialized supplement to generated dispatch logic for a tricky variable-length reply command.
- **Risks**:
  - No local NULL checks after `__glGetProcAddress`.
  - Correctness depends on `GL_PROGRAM_LENGTH_ARB` numeric equivalence with NV path (explicitly documented in comment).
- **Study notes**: Good reference for how GLX handles variable-length string replies with optional byte swapping and shared code between swap/non-swap entrypoints.

## `sources/graphics/xserver/glx/indirect_reqsize.c`
- **Purpose**: Auto-generated request payload sizers for variable-length GLX indirect commands.
- **Important symbols/configuration**:
  - `__glX*ReqSize(const GLbyte *pc, Bool swap, int reqlen)` family.
  - Uses `safe_mul`, `safe_add`, `safe_pad` to reduce overflow risk.
  - Uses `__glXImageSize(...)` for pixel/image uploads and `__gl*_*_size(...)` helpers for enum-dependent vector lengths.
  - `ALIAS` macro maps equivalent size functions; platform guards disable alias attributes on some toolchains.
- **Dependencies**: `indirect_size.h`, `indirect_reqsize.h`, `glxserver.h`, `misc.h` (safe math), OpenGL enums.
- **Integration role**: Early protocol validation layer; determines how much variable data should follow fixed headers before dispatch.
- **Risks**:
  - Generated alias mappings must stay semantically correct; subtle offset mistakes can break parsing.
  - If new GL enums/extensions are added but generator tables lag, size may resolve to 0 and cause malformed handling.
- **Study notes**: Compare these offsets with corresponding handlers in `indirect_dispatch_swap.c` to audit parser/dispatcher consistency.

## `sources/graphics/xserver/glx/indirect_reqsize.h`
- **Purpose**: Public/internal declarations for all generated `__glX*ReqSize` functions.
- **Important symbols/configuration**:
  - `PURE` attribute for side-effect-free size calculators.
  - `_X_HIDDEN` visibility markers.
  - Include guard `_INDIRECT_REQSIZE_H_`.
- **Dependencies**: X11 function proto headers and GLX typedef visibility from included headers.
- **Integration role**: Contract between request validation/parsing code and generated size calculators.
- **Risks**: Prototype drift if generation/regeneration gets out of sync with `indirect_reqsize.c`.
- **Study notes**: Useful index of variable-length GLX requests supported by this build.

## `sources/graphics/xserver/glx/indirect_size.h`
- **Purpose**: Declarations for enum-to-component-count helpers used in request sizing and argument decoding.
- **Important symbols/configuration**:
  - `PURE`, `FASTCALL` (fastcall enabled on specific i386+GCC targets).
  - Functions like `__glFogfv_size`, `__glTexEnvfv_size`, `__glMap*d_size`, etc.
- **Dependencies**: X11 proto definitions, GL enum types.
- **Integration role**: Shared sizing API used by both request-size calculators and dispatch logic.
- **Risks**: ABI/calling-convention sensitivity (`FASTCALL`) on old x86 paths; must match definitions.
- **Study notes**: Keep in sync with `indirect_size_get.c` implementations and generator inputs.

## `sources/graphics/xserver/glx/indirect_size_get.c`
- **Purpose**: Auto-generated implementations mapping GL enums to expected component counts for many `glGet*` and parameter vector commands.
- **Important symbols/configuration**:
  - Massive switch-based functions: `__glGetBooleanv_size`, `__glGetTexParameterfv_size`, `__glGetProgramivARB_size`, etc.
  - `ALIAS` macro reuses implementations across type variants (`GetFloatv` -> `GetBooleanv`, etc.).
  - Defaults generally return `0` for unsupported/unknown enums.
- **Dependencies**: `indirect_size_get.h`, `indirect_size.h`, `glxserver.h`, `indirect_util.h` (e.g., variable-size fallback helpers).
- **Integration role**: Central sizing oracle for reply buffer allocation and request argument vector sizing in indirect GLX paths.
- **Risks**:
  - Missing enum coverage yields 0-size behavior, potentially causing subtle protocol/reply truncation issues.
  - Large generated switch tables are difficult to manually validate; relies on generator correctness.
- **Study notes**: Treat as generated data logic; verify by spot-checking high-risk APIs (queries, FBO, program, texture params) against GL spec enums.

## `sources/graphics/xserver/glx/indirect_size_get.h`
- **Purpose**: Header for generated `__glGet*_*_size` declarations.
- **Important symbols/configuration**:
  - `PURE` and conditional `FASTCALL`.
  - Declares sizing entrypoints for getters, program queries, and FBO attachment queries.
- **Dependencies**: X11 proto headers and GL enum types.
- **Integration role**: Type-safe interface consumed by dispatch/reply code (notably swap and non-swap getter handlers).
- **Risks**: Header/source mismatch if regeneration is partial.
- **Study notes**: Use as a quick map of all getter-size helper APIs available to indirect GLX code.

