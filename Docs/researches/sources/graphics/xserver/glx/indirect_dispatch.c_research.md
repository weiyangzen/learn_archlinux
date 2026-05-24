# Research: sources/graphics/xserver/glx/indirect_dispatch.c

Source group: `group-022358-385880c79874`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/xserver/glx/indirect_dispatch.c`

- **Purpose**: Implements GLX **indirect rendering opcode handlers** on the server side. Each `__glXDisp_*` function decodes request bytes (`GLbyte *pc`) and calls the corresponding OpenGL entry point, sometimes returning data via GLX replies.
- **Important symbols/configuration**:
  - `__GLX_PAD(x)`: 4-byte protocol alignment helper.
  - `__GLXpixel3DHeader` / `__GLX_PIXEL_3D_HDR`: decode packed pixel-store state for 3D uploads.
  - `dummy_answer[2]`: placeholder payload for scalar-return replies.
  - `__GLX_ALIGN64`: enables runtime realignment (`memmove(pc - 4, ...)`) before reading `GLdouble`.
  - Header-size constants: `__GLX_SINGLE_HDR_SIZE`, `__GLX_VENDPRIV_HDR_SIZE`.
- **Core dependency pattern**:
  - Context-gated calls use `__glXForceCurrent(...)`; return `Success` only when context is valid.
  - Variable-size query replies use `__gl*size(...)` helpers + `__glXGetAnswerBuffer(...)` + `__glXSendReply(...)`.
  - Extension/modern calls resolve function pointers lazily through `__glGetProcAddress("...")`.
  - Pixel transfer paths set unpack state from protocol headers before `glTexImage*`, `glDrawPixels`, `glBitmap`, etc.
- **Integration role**: This is the main non-byte-swapped execution body behind GLX dispatch tables for indirect clients; it bridges X11 GLX wire protocol to server-side GL implementation.
- **Risks / fragility**:
  - Heavy manual byte-offset decoding is error-prone and hard to audit.
  - `__GLX_ALIGN64` path mutates request memory in place; correctness depends on buffer layout/headroom guarantees.
  - Many `__glGetProcAddress` results are not null-checked; relies on higher-level opcode/extension gating.
  - Suspicious decoding in `__glXDisp_PrioritizeTextures` passes `(pc+4)` for both texture IDs and priorities; likely requires protocol-format confirmation.
  - Error-path behavior varies: some handlers clear/check GL error state, others send replies without explicit GL error validation.
- **Study notes**:
  - Read by handler families: fixed-function core, pixel/image ops, texture/object ops, query/FBO/program/vertex-attribute extensions.
  - Cross-check each family with corresponding `indirect_size*.h` helpers and swap handlers to validate packet layout assumptions.

## `sources/graphics/xserver/glx/indirect_dispatch.h`

- **Purpose**: Auto-generated declaration surface for GLX indirect dispatch functions (`__glXDisp_*`) and byte-swapped variants (`__glXDispSwap_*`).
- **Important symbols/configuration**:
  - Generated notice (`glX_proto_recv.py`) indicates this file should not be hand-edited.
  - Include guard `_INDIRECT_DISPATCH_H_`.
  - `_X_HIDDEN` on all externs limits symbol visibility to internal linkage boundaries.
  - Forward declaration of `struct __GLXclientStateRec`.
- **Dependencies**:
  - `X11/Xfuncproto.h` for `_X_HIDDEN`.
  - Implementations spread across dispatch source files (`indirect_dispatch.c`, swap/source companions, protocol op files).
- **Integration role**:
  - Contract between GLX opcode dispatch tables and concrete handlers.
  - Encodes both request classes: pure command handlers (`void ... (GLbyte *pc)`) and state/reply handlers (`int ... (__GLXclientStateRec*, GLbyte*)`).
- **Risks / maintenance notes**:
  - Very large prototype surface; drift is possible if generation pipeline is bypassed.
  - Build/link failures often indicate generator mismatch rather than manual code bugs.
  - Presence of both core and extension entrypoints implies opcode routing must stay synchronized with extension enablement.
- **Study notes**:
  - Treat as an index of protocol coverage.
  - When tracing a GLX opcode, use this header to locate both normal and swapped handlers first, then inspect implementation and size calculators.

