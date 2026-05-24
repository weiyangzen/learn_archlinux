# Research: sources/graphics/mesa/include/CL_intel/cl_ext_private.h

Source group: `group-020639-6a089d8d3cd4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/include/CL_intel/cl_ext_private.h`

**Purpose**
- Internal/private OpenCL extension header for Intel paths in Mesa’s OpenCL stack.
- Defines Intel-specific and conditionally KHR/EXT constants, types, and structs not guaranteed to exist in public `CL/cl_ext.h`.
- Acts as a compatibility bridge: fills gaps when extension macros are not already defined upstream.

**Important symbols and configuration**
- Driver/internal IDs: `CL_DEVICE_DRIVER_VERSION_INTEL`, `CL_DEVICE_DRIVER_VERSION_INTEL_NEO1`.
- Kernel exec info controls: `CL_KERNEL_EXEC_INFO_*_INTEL` (kernel type, thread arbitration policies, indirect USM access flags).
- Debug/program binary queries: `CL_PROGRAM_DEBUG_INFO_INTEL`, `CL_KERNEL_BINARIES_INTEL`, `CL_KERNEL_BINARY_GPU_ADDRESS_INTEL`.
- Intel memory flags/properties: `CL_MEM_*_INTEL` (compression hints, force linear/host, unrestricted size, allocation handle, compare modes).
- Unified shared memory fallback block under `#if !defined(cl_intel_unified_shared_memory)` adds capability bits, alloc flags, alloc info, command enums.
- Queue family fallback block under `#if !defined(cl_intel_command_queue_families)` defines queue-family properties/capabilities struct and flags.
- Device attribute query fallback under `#if !defined(cl_intel_device_attribute_query)` defines GPU topology/capability query enums.
- Resource barrier extension defines `cl_resource_barrier_descriptor_intel` with `#pragma pack(push, 1)`.
- External memory handle types (`cl_khr_external_memory*`) and SPIR-V query extension constants are conditionally provided.

**Dependencies**
- Direct includes: `CL/cl.h`, `CL/cl_ext.h`.
- Depends on OpenCL base typedefs (`cl_uint`, `cl_bitfield`, `cl_mem`, `cl_command_queue_properties`, etc.).
- Conditional guards depend on whether upstream headers already expose given extensions/macros.

**Integration role**
- Shared definition source for Intel OpenCL runtime/driver components needing these enums/types at compile time.
- Prevents compile breaks across varying OpenCL header versions by providing guarded fallback constants.
- Enables feature plumbing for queue families, USM behavior, profiling/perfcounters, external memory interop, and device capability queries.

**Risks / sharp edges**
- Numeric enum collisions are possible if upstream values diverge; this file assumes stable vendor/private values.
- Placeholder tags (`CL_DEVICE_EU_THREAD_COUNTS_INTEL`, `CL_KERNEL_EU_THREAD_COUNT_INTEL`) indicate provisional ABI surface.
- Mixed legacy/new command names (`CL_COMMAND_MEMFILL_INTEL` vs `CL_COMMAND_MEMSET_INTEL`) can confuse call-site expectations.
- Packed struct for barrier descriptor can create alignment/ABI sensitivity across compilers/platforms.
- “Internal only” definitions increase risk of accidental external API reliance.

**Study notes**
- Treat this as an ABI contract header: changes require strict value/compatibility audit.
- When tracing feature behavior, map each enum here to its runtime `clGet*Info`/`clSetKernelExecInfo`/queue creation call sites.
- Check which blocks are active in your build by inspecting extension macros from installed OpenCL headers first.

