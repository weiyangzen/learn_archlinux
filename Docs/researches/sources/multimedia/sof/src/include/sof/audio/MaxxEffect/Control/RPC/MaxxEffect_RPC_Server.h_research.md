# Research: sources/multimedia/sof/src/include/sof/audio/MaxxEffect/Control/RPC/MaxxEffect_RPC_Server.h

Source group: `group-025869-e443936aef50`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/sof/src/include/sof/audio/MaxxEffect/Control/RPC/MaxxEffect_RPC_Server.h`

### Purpose
Defines the public RPC server-side interface for a `MaxxEffect_t` instance: one API to query required message buffer sizes, and one API to process a request buffer into a response buffer.

### Important Symbols / Configuration
- `MaxxEffect_GetMessageMaxSize(MaxxEffect_t* effect, uint32_t* requestBytes, uint32_t* responseBytes)`
  - Reports maximum required request/response buffer sizes for communication.
  - Contract implies caller must provide an initialized `effect` and writable output pointers.
- `MaxxEffect_Message(MaxxEffect_t* effect, const void* request, uint32_t requestBytes, void* response, uint32_t* responseBytes)`
  - Executes RPC message handling for the effect.
  - Uses in/out byte counts (`requestBytes` in, `responseBytes` out/inout by pointer).
- Return type for both: `MaxxStatus_t` (`0` success per comments, non-zero failure).
- Include guards and C++ compatibility:
  - `#ifndef MAXX_EFFECT_RPC_SERVER_H`
  - `extern "C"` block when compiled as C++.

### Dependencies
- Standard type dependency: `<stdint.h>` for `uint32_t`.
- Internal MaxxEffect headers:
  - `<sof/audio/MaxxEffect/MaxxEffect.h>` (defines `MaxxEffect_t`)
  - `<sof/audio/MaxxEffect/MaxxStatus.h>` (defines `MaxxStatus_t`)

### Integration Role
- Acts as a narrow ABI/header boundary between control-plane messaging code and the MaxxEffect processing implementation.
- Likely consumed by higher-level control/RPC transport layers that:
  1. ask max message sizes,
  2. allocate buffers accordingly,
  3. pass serialized requests to `MaxxEffect_Message`.

### Risks / Gotchas
- Pointer validity is critical (`effect`, output size pointers, request/response buffers); header does not define null-handling behavior.
- Buffer sizing correctness depends on calling `GetMessageMaxSize` and honoring returned limits.
- `responseBytes` semantics in `MaxxEffect_Message` are not fully specified here (capacity-in vs written-out), so misuse risk exists without implementation/docs.
- No thread-safety/reentrancy guarantees stated.

### Study Notes
- Follow up in corresponding `.c` implementation to confirm:
  - exact `responseBytes` contract,
  - error code mapping in `MaxxStatus_t`,
  - validation behavior for malformed requests.
- Map where transport framing/serialization occurs; this header only covers effect-local RPC dispatch, not wire protocol details.

