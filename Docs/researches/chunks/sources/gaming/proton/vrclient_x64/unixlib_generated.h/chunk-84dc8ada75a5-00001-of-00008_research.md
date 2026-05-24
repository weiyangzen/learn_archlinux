## Chunk Notes: `sources/gaming/proton/vrclient_x64/unixlib_generated.h` (chunk-84dc8ada75a5-00001-of-00008)

### Purpose
- Auto-generated ABI bridge header defining call-parameter structs for many OpenVR interfaces.
- Encodes RPC/thunk call layouts for both native x64 and WOW64 (`wow64_...`) paths.
- This chunk is a partial file view ending mid-definition at `IVRCompositor_IVRCompositor_021_*`.

### Important symbols / configuration
- File-level markers:
  - `/* This file is auto-generated, do not edit. */`
  - `#include <pshpack1.h>` indicates packed struct layout (1-byte packing).
- Core marshalling fields:
  - `struct u_iface u_iface;` appears first in nearly every call struct (interface/method dispatch handle).
  - `_ret` fields carry return values (`uint32_t`, `int8_t`, `uint64_t`, `float`, pointers via wrappers).
  - `struct u_buffer _ret;` used for string-like return payloads.
- WOW64 bridge pattern:
  - Parallel `wow64_*` structs mirror native structs.
  - Pointer fields wrapped with `W32_PTR(...)` to represent 32-bit pointer payloads on a 64-bit host boundary.

### API surface present in this chunk
- `IVRApplications` versions `001` through `008`:
  - Common app lifecycle/property methods across versions.
  - Progressive additions (examples in chunk): template launch, mime-type launch/defaulting, subprocess registration, internal process launch.
- `IVRChaperoneSetup` versions `004` to `006`:
  - Working/live bounds, seated/standing transforms, import/export buffers, preview/show/hide workflow.
- `IVRChaperone` versions `002` to `004`:
  - Calibration/play-area/bounds visibility/color controls; reset-zero-pose appears in newer version shown.
- `IVRClientCore` versions `002` to `003`:
  - Init/cleanup/interface lookup/error string helpers.
- `IVRCompositor` versions `005` through `020` (start of `021` visible):
  - Pose wait/get-last-pose pipeline, submit, frame timing/stats, fade/grid/skybox, mirror texture interop (D3D11/GL), reconnection/suspend controls, Vulkan extension query in later versions.
  - Versioned timing struct types (`w_Compositor_FrameTiming_*`) evolve across interface revisions.

### Dependencies
- C runtime types: `<stdarg.h>`, `<stddef.h>`, `<stdint.h>`.
- Internal bridge/runtime types (not defined in this chunk): `u_iface`, `u_buffer`, `W32_PTR`, `w_Texture_t`, `w32_*` mirror types, OpenVR math/pose types (`Hmd*`, `TrackedDevicePose_t`, etc.), Vulkan handle type `VkPhysicalDevice_T`.

### Integration role
- Serves as generated contract between caller and Unix-side implementation for VR client/compositor/chaperone/application APIs.
- Stable binary layout is the key integration function; call dispatch code elsewhere depends on these exact field orders/types.
- Multi-version structs allow runtime compatibility with differing OpenVR interface versions.

### Risks / pitfalls
- ABI fragility:
  - `pshpack1` + manual/auto-generated field order means any mismatch breaks marshalling.
- Cross-arch hazards:
  - `W32_PTR` conversion errors can cause pointer truncation/invalid dereference on WOW64 paths.
- Boolean and enum marshalling:
  - `int8_t` booleans and `uint32_t` enum-like fields require strict consistency with implementation.
- Buffer APIs:
  - Many methods take `char*` + length + optional error out pointers; size/termination handling bugs are easy.
- Version drift:
  - Similar method names with subtly different signatures between compositor/app versions increase dispatch risk.

### Study notes
- Treat this as generated ABI metadata, not business logic.
- Best reading strategy:
  - Compare same method across versions to spot signature changes.
  - Track when methods first appear (`LaunchTemplateApplication`, Vulkan extension queries, mirror texture release variants).
  - Verify native/wow64 struct parity method-by-method when debugging 32-bit client issues.
- Since chunk is partial, defer conclusions about full interface coverage until remaining chunks are reviewed.
