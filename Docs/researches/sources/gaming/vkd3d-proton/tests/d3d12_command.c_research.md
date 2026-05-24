# Research: sources/gaming/vkd3d-proton/tests/d3d12_command.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/vkd3d-proton/tests/d3d12_command.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/vkd3d-proton/tests/d3d12_command.c/chunk-f9f979201b76-00001-of-00002_research.md` |
| 2 | 262144-268004 | `Docs/researches/chunks/sources/gaming/vkd3d-proton/tests/d3d12_command.c/chunk-f9f979201b76-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-f9f979201b76-00001-of-00002`

## `sources/gaming/vkd3d-proton/tests/d3d12_command.c` (Chunk `f9f979201b76-00001-of-00002`)

### Purpose
This chunk is a large conformance/regression test body for D3D12 command-list behavior in `vkd3d-proton`.  
It stress-tests graphics, compute, ExecuteIndirect, predication, barriers, viewport/scissor semantics, descriptor/root-state handling, and edge-case robustness.

### Important Symbols / Configuration
- Core harness objects used almost everywhere:
  - `struct test_context`, `struct test_context_desc`
  - `init_test_context()`, `init_compute_test_context()`, `destroy_test_context()`
  - `check_sub_resource_*()`, `get_*_readback_with_command_list()`, `reset_command_list()`, `transition_resource_state()`
- Shader test payloads are embedded via `#include "shaders/command/headers/*.h"` per test.
- Frequent state setup primitives:
  - Root signatures: `create_root_signature()`, `create_empty_root_signature()`, `create_32bit_constants_root_signature()`
  - PSO creation: `create_pipeline_state()`, `create_compute_pipeline_state()`, manual `D3D12_GRAPHICS_PIPELINE_STATE_DESC`
- Feature gating patterns:
  - `D3D12_FEATURE_D3D12_OPTIONS13` for negative viewport support (`InvertedViewportHeightFlipsYSupported`)
  - `D3D12_FEATURE_D3D12_OPTIONS21` for ExecuteIndirect tier 1.1
  - `D3D12_FEATURE_D3D12_OPTIONS7` for mesh shader tier
  - Vendor/runtime guards (`use_warp_device`, `is_vkd3d_proton_device`, `is_nvidia_device`, etc.)

### Major Tested Areas in This Chunk
- Render target binding and draw validity:
  - `OMSetRenderTargets` combinations, null/zero-count behavior
  - draw without proper state (expected ignored/no-op paths)
- Vertex/index buffer edge behavior:
  - null VBV calls, zero stride, unaligned stride, stride/size robustness corner cases
- Viewports/scissor:
  - fractional offsets and precision checks
  - negative viewport height + depth/texcoord expectations
  - scissor clipping correctness
- Depth-only rendering paths:
  - no-PS depth writes, depth-test outcomes, multi-viewport depth tiling checks
- UAV-only graphics path and UAV barriers
- Resource barriers:
  - transition + UAV + aliasing barrier permutations and spam patterns
- Bundle behavior:
  - explicit tests for what bundle state inherits vs does not inherit
- Multi-thread queue execution stress (`test_multithread_command_queue_exec`)
- ExecuteIndirect (very extensive):
  - draw / draw indexed / dispatch / dispatch mesh
  - root constants and root descriptors in signatures
  - indirect count clamping and unaligned/count-buffer offsets
  - state reset side effects after indirect execution
  - predication interactions with indirect and barrier-split patterns
- Conditional rendering (`SetPredication`) across:
  - draw, clear, ExecuteIndirect, copy, resolve, dispatch
  - predicate latching behavior tests
- Misc:
  - `WriteBufferImmediate` validation and mode checks
  - command-list initial PSO behavior
  - root-parameter preservation across graphics/compute switches
  - CBV hoisting behavior
  - conservative rasterization tier behavior
  - discard resource tests for RTV/DSV/UAV and subresource regions

### Dependencies / Integration Role
- Depends heavily on shared test infra from `d3d12_crosstest.h` and helper utilities for resource creation, transitions, queue submission, and readback verification.
- Serves as a backend-compatibility safety net for vkd3d-proton’s D3D12 command emulation on Vulkan, especially around driver-sensitive or ambiguous D3D12 behaviors.

### Risks / Fragility Signals
- Many tests intentionally exercise undefined/murky behavior; expected outcomes can be vendor/runtime-specific (explicit AMD/NV/WARP notes).
- Some checks are marked `todo`/`todo_if`, indicating known incomplete coverage or implementation gaps.
- High dependence on precise state transitions and root-state clearing semantics: easy area for regressions when optimizing command translation.
- Predication + ExecuteIndirect split-barrier stress paths are complex and likely regression-prone.

### Study Notes
- This chunk is only part 1/2 and ends mid-function (`test_uninit_root_parameters`), so full-file conclusions should wait for chunk 2.
- For understanding architecture, prioritize:
  1. ExecuteIndirect family (`test_execute_indirect_state*`, `test_execute_indirect_multi_dispatch*`)
  2. Predication (`test_conditional_rendering`, `test_execute_indirect_state_predication`)
  3. Buffer/view robustness tests (`test_vbv_stride_edge_cases`, `test_null_vbv`, zero/unaligned stride tests)  
These appear to encode the most nuanced translation/compatibility contracts.

### Chunk 2: `chunk-f9f979201b76-00002-of-00002`

## `sources/gaming/vkd3d-proton/tests/d3d12_command.c` (chunk `f9f979201b76-00002-of-00002`)

### Purpose (in this chunk)
This segment exercises D3D12 compute-root-state behavior across root-signature switches and `ClearState()`, then validates GPU output via readback. It is specifically probing whether root parameter state persists or is zeroed in different command-list state transitions.

### Important symbols and configuration
- `ID3D12GraphicsCommandList_SetComputeRootSignature(...)`
- `ID3D12GraphicsCommandList_SetComputeRootDescriptorTable(...)`
- `ID3D12GraphicsCommandList_SetComputeRootUnorderedAccessView(...)`
- `ID3D12GraphicsCommandList_SetComputeRoot32BitConstants(...)`
- `ID3D12GraphicsCommandList_ClearState(context.list, NULL)`
- `ID3D12GraphicsCommandList_Dispatch(context.list, 1, 1, 1)`
- Resource/barrier/readback helpers:
  - `transition_resource_state(...)`
  - `get_buffer_readback_with_command_list(...)`
  - `get_readback_vec4(...)`
  - `reset_command_list(...)`
- Validation:
  - `ok(compare_vec4(...))` with expected vec4 values.
- Test setup objects used here: `context` (device/list/queue/root signature/pipeline), `alt_rs`, `desc_heap`, `output`, `buf[]`.

### Behavioral expectations encoded by the test
- Switching to a different root signature and then back does **not** implicitly clear previously set root state.
- Omitting root constants should yield zeroed constants in shader-visible behavior (expected output reflects that assumption).
- `ClearState()` should behave like reset: root parameter state is cleared to zero, requiring rebind of table/UAV to avoid undefined/weird behavior.

### Dependencies and integration role
- Depends on D3D12 runtime semantics and vendor driver behavior.
- Uses vkd3d-proton test harness utilities for context creation, resource transitions, readback, and assertions.
- Integrates as a conformance/regression test for command-list/root-state handling, likely guarding translation/runtime correctness across backends and drivers.

### Risks / edge cases highlighted
- Comment notes potential AMD GPU hangs when stale root state survives signature changes without warnings.
- If bindings are not re-established after `ClearState()`, behavior can become unstable/non-deterministic.
- Test is sensitive to precise command ordering and state transitions; refactors that reorder calls may create false failures.

### Study notes
- This chunk is a good reference for practical root-state lifetime rules:
  1. Signature changes alone do not sanitize all root data.
  2. `ClearState()` is the explicit state wipe point.
  3. Readback-based vec4 checks are used to verify subtle state inheritance/zeroing effects.
- Since this is chunk `00002/00002`, shader definitions and full test scaffolding are outside this snippet and should be read from earlier file sections for full semantic mapping.
