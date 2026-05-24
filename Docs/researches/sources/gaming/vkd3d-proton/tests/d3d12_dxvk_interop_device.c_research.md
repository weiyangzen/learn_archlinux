# Research: sources/gaming/vkd3d-proton/tests/d3d12_dxvk_interop_device.c

Source group: `group-018346-4ce052628207`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/vkd3d-proton/tests/d3d12_depth_stencil.c`

- **Purpose**: Large conformance/regression suite for D3D12 depth/stencil behavior as implemented through vkd3d-proton (Vulkan backend), including depth clip, sampling, layout transitions, stencil export, dynamic write/read-only behavior, and depth bias edge cases.
- **Important symbols/configuration**:
  - Core tests: `test_depth_clip`, `test_depth_stencil_sampling`, `test_depth_load`, `test_depth_read_only_view`, `test_stencil_load`, `test_early_depth_stencil_tests`, `test_stencil_export_*`, `test_depth_stencil_layout_tracking`, `test_dynamic_depth_stencil_write`, `test_depth_stencil_front_and_back`, `test_depth_bias_behaviour`, `test_depth_bias_formats`.
  - Helper: `check_depth_stencil_sampling_()` (plus macro wrapper with `__LINE__`).
  - Heavy use of precise PSO fields (`DepthClipEnable`, `DepthWriteMask`, `DepthFunc`, stencil ops/masks, `DSVFormat`, dynamic depth bias flags).
  - Uses many shader blobs via `#include "shaders/.../headers/*.h"`.
- **Dependencies**:
  - `d3d12_crosstest.h` helper ecosystem (`init_test_context`, resource creation, transitions, readback/check helpers, vendor detection, skip/todo machinery).
  - D3D12 feature queries (`OPTIONS`, `OPTIONS14`, `OPTIONS16`) and newer interfaces (`ID3D12GraphicsCommandList8/9`, `ID3D12Device2`).
- **Integration role**: Acts as a backend correctness fence for DS state tracking and synchronization in translation layers; validates both functional output and implicit/explicit layout state behavior expected by higher-level D3D12 apps/games.
- **Risks / fragile points**:
  - Vendor-specific exceptions/skips (`AMD Windows`, Vulkan AMD todo path, etc.) indicate known cross-driver instability.
  - Exact-value depth/stencil checks can be sensitive to format quantization and driver rounding.
  - State-transition-heavy tests can fail from subtle barrier/layout tracking regressions.
  - Some tests assume advanced feature availability and silently skip on missing capability.
- **Study notes**:
  - Read this file by feature cluster (clip, sampling, load, layout tracking, bias) rather than function order.
  - The `test_depth_stencil_layout_tracking` table-driven sequences are key for understanding expected implicit promotions/decays.
  - `test_dynamic_depth_stencil_write` is especially useful for distinguishing clear-time vs draw-time effects of read-only DSV flags.

---

## `sources/gaming/vkd3d-proton/tests/d3d12_device.c`

- **Purpose**: Broad D3D12 device/runtime API behavior validation: object creation, interface semantics, feature queries, format support policy, allocator/list lifetimes, removal behavior, SDK/device-factory APIs, and destruction-notifier semantics.
- **Important symbols/configuration**:
  - Creation/lifetime tests: `test_create_device`, `test_create_command_*`, `test_reset_command_allocator`, `test_device_removed_reason`.
  - Capability tests: `test_check_feature_support`, `test_format_support`, `test_multisample_quality_levels`.
  - COM/object semantics: `test_object_interface*`, `test_multithread_private_data`.
  - Newer/runtime config paths: `test_sdk_configuration*`, `test_device_factory*`, `test_device_configuration`.
  - Static policy tables: format lists (`depth_stencil_formats`, per-feature-level optional/unspecified format lists).
- **Dependencies**:
  - `d3d12_crosstest.h` creation and assertion helpers.
  - D3D12/DXGI COM interfaces across versions (`ID3D12Device5`, `ID3D12SDKConfiguration1`, `ID3D12DeviceFactory`, `ID3D12DeviceConfiguration1`, `ID3DDestructionNotifier`, etc.).
  - Windows-only checks under `#ifdef _WIN32` (`VirtualQuery`, module-origin assertions).
- **Integration role**: Defines expected runtime contract surface for vkd3d-proton’s D3D12 emulation/interop layer; catches behavioral drift in API return codes, refcounting, and feature exposure.
- **Risks / fragile points**:
  - Some expectations are intentionally marked `todo` or note doc/runtime mismatches; behavior may vary by OS/runtime revision.
  - Format-support tests encode policy assumptions that may need updates with newer SDK/runtime changes.
  - Multithreaded private-data stress is race-sensitive and may surface nondeterministic backend issues.
- **Study notes**:
  - Treat this file as API-contract documentation by example.
  - Separate “strict contract” checks (hard `ok`) from “known divergence” checks (`todo_if`, comments).
  - Device factory/configuration tests are useful for understanding singleton-vs-independent device behavior in this codebase.

---

## `sources/gaming/vkd3d-proton/tests/d3d12_dstorage.c`

- **Purpose**: Validates DirectStorage-style GPU decompression through D3D12 meta command execution (GDeflate path), including capability probing and output correctness.
- **Important symbols/configuration**:
  - `IID_META_COMMAND_DSTORAGE` GUID identifies target metacommand.
  - FNV-1 hash helpers (`hash_fnv1_*`, `verify_hash`) verify decompressed byte output.
  - Main flow in `test_dstorage_decompression()`:
    - Enumerate metacommands and confirm DirectStorage one exists.
    - Query meta-command capability (`D3D12_FEATURE_QUERY_META_COMMAND`, `query_in/query_out`).
    - Create metacommand via `ID3D12Device5_CreateMetaCommand` with `create_args`.
    - Execute via `ID3D12GraphicsCommandList4_ExecuteMetaCommand` using packed `exec_args`.
- **Dependencies**:
  - `d3d12_dstorage_blobs.h` test compressed inputs.
  - `d3d12_crosstest.h` resource/queue/readback helpers.
  - Device5 / command list4 interfaces and compute queue path.
- **Integration role**: Ensures vkd3d-proton can map DirectStorage decompression semantics to backend implementation and produce deterministic decoded outputs.
- **Risks / fragile points**:
  - Uses undocumented/driver-specific metacommand argument ABI; portability risk is high.
  - Explicit vendor skip (Intel/NVIDIA Windows path) due to known device-loss behavior.
  - Scratch buffer sizing and alignment assumptions are implementation-sensitive.
- **Study notes**:
  - The two-stage capability gate (enumeration + query) is important; both must pass.
  - Hash-based validation is robust against format/view interpretation errors and focuses on raw bytes.

---

## `sources/gaming/vkd3d-proton/tests/d3d12_dxvk_interop_device.c`

- **Purpose**: Verifies DXVK interop extension for mixing Vulkan command recording into a D3D12 command list, then observing results through normal D3D12 readback.
- **Important symbols/configuration**:
  - Single test: `test_vkd3d_dxvk_cmdbuf_interop`.
  - Key interop API: `ID3D12DXVKInteropDevice1` methods:
    - `GetVulkanHandles`
    - `CreateInteropCommandAllocator`
    - `BeginVkCommandBufferInterop` / `EndVkCommandBufferInterop`
    - `GetVulkanResourceInfo1`
  - Vulkan op under test: `vkCmdUpdateBuffer` loaded via `vkGetDeviceProcAddr`.
- **Dependencies**:
  - `d3d12_crosstest.h` for context setup, buffer upload/readback, queue execution.
  - Vulkan loader bootstrap (`init_vulkan_loader`) and Vulkan handles from interop device.
- **Integration role**: Smoke/regression test for cross-API command submission interoperability, critical for advanced interop workflows between vkd3d and DXVK/Vulkan tooling.
- **Risks / fragile points**:
  - Depends on optional interop interface availability; skips if absent.
  - Correctness relies on synchronization/ordering between Vulkan-recorded updates and D3D12 execution boundaries.
  - Error-path handling in test is skip-heavy; partial coverage if feature surface is missing.
- **Study notes**:
  - Good minimal example of exporting a D3D12 resource to Vulkan and writing it in-place.
  - Data pattern checks validate partial overwrite semantics, not just full-buffer replacement.

