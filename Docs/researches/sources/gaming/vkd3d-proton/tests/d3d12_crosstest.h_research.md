# Research: sources/gaming/vkd3d-proton/tests/d3d12_crosstest.h

Source group: `group-018345-6a6dfc0001e5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/vkd3d-proton/tests/d3d12_copy.c`

**Purpose**
- Large conformance/stress test suite for D3D12 copy/resolve paths in vkd3d-proton.
- Validates correctness across texture/buffer/depth-stencil/block-compressed/MSAA operations, queue types, and edge-case format reinterpretation.
- Also acts as a QoI smoke suite for batching/hazard tracking (several tests explicitly mention RenderDoc inspection intent).

**Important symbols and configuration**
- Core test entry points include:
  - `test_copy_texture`, `test_copy_texture_ds_edge_cases`, `test_copy_texture_buffer`, `test_copy_buffer_texture`
  - `test_copy_texture_bc_rgba`, `test_copy_block_compressed_texture`, `test_copy_texture_mismatch_format`
  - `test_multisample_resolve*` family
  - `test_copy_batch`, `test_resolve_batch`, `test_copy_buffer_overlap`
  - Cross-queue coverage via `test_queue_*` wrappers and helpers (`test_queue_buffer`, `test_queue_buffer_image`, `test_queue_render_target_inner`, `test_queue_depth_stencil_inner`)
- Includes embedded shader blobs for validation rendering:
  - `ps_copy_sample_float`, `ps_copy_sample_uint`
  - resolve setup shaders (`ps_resolve_setup_*`)
- Explicit state transition and subresource/plane control is central:
  - `transition_resource_state`, `transition_sub_resource_state`
  - `D3D12_TEXTURE_COPY_LOCATION` with both `SUBRESOURCE_INDEX` and `PLACED_FOOTPRINT`
- Uses table-driven edge-case matrices:
  - Depth/stencil copy matrix (`depth_copy_tests`)
  - Format reinterpretation/bit-pattern tests (`tests[]` in several functions)
  - Overlapping copy command stream (`copy_command commands[]`) to validate ordering and implicit sync behavior
- Vendor-specific expectations are encoded with `bug_if(...)` / `todo_if(...)`.

**Dependencies**
- Strongly depends on `d3d12_crosstest.h` and downstream `d3d12_test_utils.h` helper APIs for:
  - context creation/reset (`init_test_context`, `reset_command_list`, `destroy_test_context`)
  - resource creation/upload/readback helpers
  - assertion/macros (`ok`, `skip`, `todo_if`, `bug_if`)
  - vendor detection predicates (`is_amd_windows_device`, `is_nvidia_device`, etc.)
- Uses D3D12/DXGI COM interfaces and command list v1 resolve APIs (`ID3D12GraphicsCommandList1_ResolveSubresourceRegion`).

**Integration role**
- This file is a high-value regression net for vkd3d-proton’s D3D12-to-Vulkan translation layer.
- It probes fallback paths (shader-based resolves/copies), direct hardware-like paths, and synchronization assumptions.
- It captures known platform/driver divergence while preserving expected behavior boundaries in one place.

**Risks / fragility**
- Heavy vendor-conditional logic can hide regressions if conditions become stale.
- Some tests intentionally exercise invalid/undefined behavior; pass criteria may reflect “accepted behavior” rather than strict spec.
- Very large surface area means runtime and flakiness risk (especially queue-sync and multisample paths).
- Comments indicate unresolved implementation caveats (`FIXME`, workaround behavior, differing AMD/NV behavior).

**Study notes**
- Best read by clusters: basic copy semantics -> format/depth reinterpretation -> compressed formats -> resolve semantics -> batching/hazards -> cross-queue synchronization.
- The most architecture-revealing parts are `test_copy_batch`, `test_resolve_batch`, and `test_copy_buffer_overlap` because they encode intended hazard-tracker and batching invariants.
- The resolve tests are especially useful for understanding where vkd3d-proton must use compute/RT fallback instead of direct API forwarding.

---

## `sources/gaming/vkd3d-proton/tests/d3d12_crosstest.h`

**Purpose**
- Shared cross-platform test harness header for D3D12 crosstests.
- Normalizes platform differences (Windows vs non-Windows), threading/events/fences, device creation, adapter selection, and driver capability introspection.
- Exposes test control knobs (feature level override, debug layer setup, validation muting, behavior flags).

**Important symbols and configuration**
- Global D3D12 loader function pointers:
  - `pfn_D3D12CreateDevice`, `pfn_D3D12GetDebugInterface`, `pfn_D3D12GetInterface`, etc.
- Platform abstractions:
  - Event API wrappers: `create_event`, `wait_event`, `signal_event`, `destroy_event`
  - Thread wrappers: `create_thread`, `join_thread`
  - Sleep wrapper: `vkd3d_sleep`
- Synchronization helpers:
  - `wait_for_fence`, `wait_for_fence_no_event`
  - `wait_queue_idle_`, `wait_queue_idle_no_event_`
- Runtime/test configuration:
  - `parse_args` (`--warp`, `--adapter`, `--list-tests`)
  - `enable_feature_level_override` (`--feature-level`)
  - `enable_d3d12_debug_layer` (`--validate`, `--gbv`)
- Driver/backend detection and Vulkan interop:
  - On Windows: DXGI adapter/vendor checks
  - On non-Windows: Vulkan loader + `ID3D12DeviceExt`/`ID3D12DXVKInteropDevice`-based feature/driver probing
- vkd3d-specific debug-control hooks:
  - `vkd3d_set_running_in_test_suite`
  - `vkd3d_mute_validation_message`, `vkd3d_unmute_validation_message`
  - behavior/out-of-spec toggles

**Dependencies**
- Includes vkd3d test framework and D3D12 headers (`vkd3d_test.h`, `vkd3d_d3d12.h`, sdk layers, extension headers).
- Pulls Vulkan symbols dynamically on non-Windows (`SONAME_LIBVULKAN`, `vkGet*ProcAddr`).
- Uses OS primitives (`CreateEvent`, `eventfd`, `poll`, `pthread`, `DXGI`).

**Integration role**
- Foundational glue layer for nearly every D3D12 test source.
- Centralizes environment-dependent behavior so test files can focus on API scenarios rather than platform plumbing.
- Also provides standardized capability/vendor predicates used for conditional expectations in test assertions.

**Risks / fragility**
- Dual-path Windows/non-Windows logic can drift and produce inconsistent semantics.
- Dynamic loader/query-interface failures degrade feature detection and may silently reduce test coverage.
- Some helper branches return conservative defaults (`false`) when unavailable, which can mask intended path testing.

**Study notes**
- Read this first when analyzing any crosstest file; it explains most helper behavior and conditional macros.
- Pay attention to where vendor predicates come from: many `todo_if`/`bug_if` decisions in test files rely on these exact checks.
- Debug-control helper functions are key for interpreting “allowed out-of-spec” test behavior in vkd3d-proton CI.

