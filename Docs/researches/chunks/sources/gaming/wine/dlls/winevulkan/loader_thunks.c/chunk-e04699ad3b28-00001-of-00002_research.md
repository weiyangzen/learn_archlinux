## `sources/gaming/wine/dlls/winevulkan/loader_thunks.c` (chunk `00001/00002`)

### Purpose
Auto-generated Wine Vulkan thunk layer: exposes Win32-callable Vulkan entry points (`WINAPI vk...`) and forwards them to Wine’s Unix-side Vulkan implementation via `UNIX_CALL(...)`. This chunk is a large dispatch surface, not business logic.

### Important symbols / configuration
- `#include "vulkan_loader.h"`: supplies thunk param structs (`struct vk..._params`), `UNIX_CALL`, and Vulkan/Wine types.
- `WINE_DEFAULT_DEBUG_CHANNEL(vulkan)`: ties logging/debug to Wine’s `vulkan` channel.
- Per-function pattern:
  - Fill `struct <func>_params`.
  - Call `UNIX_CALL(<func>, &params)`.
  - Return `params.result` for non-void APIs.
- Error handling split:
  - Many non-void wrappers check `NTSTATUS status` + `assert(!status && "...")`.
  - Many `vkCmd*` void wrappers skip explicit status/assert checks.

### Dependencies
- Vulkan API schema generation inputs: `vk.xml` + `video.xml` (per file header).
- Wine cross-boundary call mechanism (`UNIX_CALL`) and NT status conventions.
- Matching Unix-side handlers with identical function IDs and param ABI layout.

### Integration role
This file is the ABI bridge between Windows Vulkan callers and Wine’s Unix Vulkan backend. It centralizes marshalling for core + extension APIs (`KHR`, `EXT`, `NV`, `ARM`, `QCOM`, etc.), including command recording, object lifecycle, memory queries, sync, debug, ray tracing, video, and vendor-specific paths.

### Risks
- **Generated ABI drift**: if generator output and Unix handler signatures diverge, calls can corrupt data or misroute.
- **Pointer marshalling sensitivity**: many APIs pass nested pointers/arrays; correctness depends on exact shared struct contracts.
- **Inconsistent status checking**: command wrappers without `assert` may hide transport failures.
- **High-call-frequency overhead**: `vkCmd*` forwarding adds per-call boundary cost; hot-path performance depends on `UNIX_CALL` efficiency.

### Study notes
- Treat as generated artifact (`DO NOT EDIT`); changes belong in generator/templates or XML-driven codegen path.
- For behavior/debugging, inspect:
  - companion chunk (`00002/00002`) for remaining entry points,
  - `vulkan_loader.h` for param struct/layout definitions,
  - Unix-side dispatch implementation that services `UNIX_CALL` targets.
- Useful mental model: this file is a giant RPC stub table for Vulkan in Wine.
