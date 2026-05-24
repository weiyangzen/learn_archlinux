# Research: sources/gaming/vkd3d-proton/include/shader-debug/debug_channel.h

Source group: `group-018321-3cbfeca06536`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/vkd3d-proton/include/shader-debug/GNUmakefile`

- **Purpose**: Builds SPIR-V shader binaries (`.spv`) from shader-debug GLSL sources across many Vulkan stages (graphics, mesh/task, ray tracing).
- **Important symbols/configuration**:
  - `INCLUDE_DIR := $(CURDIR)` sets include root for shader `#include`s.
  - `*_SOURCES` variables collect files by extension from `$(M)` (caller-provided directory/module root).
  - `SPV_OBJECTS` maps all discovered shader sources to `.spv` outputs.
  - `VULKAN_ENV := --target-env=vulkan1.1 --target-spv=spv1.4` pins compilation target.
  - `.frag` rule adds `-DDEBUG_CHANNEL_HELPER_LANES`; other stages do not.
  - `GLSLC_FLAGS` is externally injectable for extra compiler options.
- **Dependencies**:
  - Requires `glslc` in `PATH`.
  - Assumes GNU make pattern rules and wildcard behavior.
  - Assumes shader sources live under `$(M)` and include files resolve via current directory.
- **Integration role**:
  - Acts as the shader-debug build entrypoint (`all`) and cleanup point (`clean`) for generated SPIR-V artifacts consumed by host/runtime tooling.
  - Provides stage-aware compile paths so debug helpers can be built for multiple pipeline types.
- **Risks / caveats**:
  - Reliance on external `$(M)` means silent no-op builds if unset/mis-set.
  - `DEBUG_CHANNEL_HELPER_LANES` only for fragment shaders may create stage-specific behavior differences.
  - Targeting Vulkan 1.1/SPIR-V 1.4 may fail on older toolchains or if newer shader features are used without matching flags.
- **Study notes**:
  - Verify where `$(M)` and `GLSLC_FLAGS` are defined upstream.
  - Check if any stage now needs helper-lane handling beyond fragment.
  - Confirm host expects exactly these `.spv` filenames/locations.

## `sources/gaming/vkd3d-proton/include/shader-debug/debug_channel.h`

- **Purpose**: GLSL header implementing a GPU-side debug message channel via atomic ring buffer writes, with metadata (shader hash, instance, invocation ID) and typed payload helpers.
- **Important symbols/configuration**:
  - Extensions required: buffer references, 64-bit ints, subgroup basic/ballot; optional helper-lane demotion path under `DEBUG_CHANNEL_HELPER_LANES`.
  - Buffer-reference structs:
    - `ControlBlock`: `message_counter`, `instance_counter`.
    - `RingBuffer`: `data[]` payload words.
  - Specialization constants:
    - `DEBUG_SHADER_HASH`, `DEBUG_SHADER_ATOMIC_BDA`, `DEBUG_SHADER_RING_BDA`, `DEBUG_SHADER_RING_SIZE`.
    - `DEBUG_SHADER_RING_ACTIVE` gates all behavior.
  - Message format:
    - Word 0 = `num_words | DEBUG_CHANNEL_WORD_COOKIE`.
    - Header words include 64-bit shader hash split to 2x32, instance counter, 3D ID, and format mask.
  - API surface:
    - `DEBUG_CHANNEL_INIT` / `_IMPLICIT_INSTANCE`.
    - Overloaded `DEBUG_CHANNEL_MSG` for `uint/int/float` up to 4 args.
    - `DEBUG_CHANNEL_MSG_UNIFORM` variants enforce subgroup-uniform emission (elect + barrier).
- **Dependencies**:
  - Vulkan GLSL compiler/runtime with required extensions.
  - Host-side setup of valid device addresses (`*_BDA`) and ring size (expected power-of-two due to mask arithmetic).
  - Host consumer/parser must understand header layout, cookie, and format encoding.
- **Integration role**:
  - Shared include for instrumented shaders; provides a standardized wire format for runtime debug extraction.
  - Couples shader-side emission with host-side ring polling/crash forensics (cookie helps recovery in device-lost cases).
- **Risks / caveats**:
  - Ring size mask assumes `DEBUG_SHADER_RING_SIZE` is power-of-two; otherwise wrap logic breaks.
  - No explicit overflow/backpressure handling; heavy logging can overwrite unread messages.
  - Helper invocations cannot emit side effects; misuse without `DEBUG_CHANNEL_HELPER_LANES` handling may produce undefined behavior in fragment/helper contexts.
  - Correctness relies on memory barriers and host synchronization; weak host-side ordering assumptions can surface partial reads.
- **Study notes**:
  - Trace host decoder implementation to confirm exact expected header/payload semantics.
  - Validate specialization-constant plumbing in pipeline creation.
  - Check subgroup behavior across vendors (election/broadcast assumptions, helper-lane quirks).

