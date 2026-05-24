# Research: sources/graphics/mesa/docs/drivers/kosmickrisp.rst

Source group: `group-020587-99fced4a4bac`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/docs/drivers/anv.rst`
- **Purpose:** Internal architecture/debug doc for Intel ANV Vulkan driver, focused on bindless descriptors, binding tables, dynamic pipeline state emission, indirect draw generation, runtime firmware requirements, and shader profiling.
- **Important symbols/config:** `anv_*_descriptor` structs, `anv_descriptor_set_binding_layout::{descriptor_offset,array_size}`, `anv_gfx_dynamic_state`, `ANV_GFX_STATE_*`, `genX_pipeline.c`, `genX_gfx_state.c`, `genX(cmd_buffer_flush_gfx_runtime_state)`, debug envvars `INTEL_DEBUG=*`, `ANV_QUEUE_OVERRIDE`, `ANV_DEBUG=shader-dump`.
- **Dependencies:** Vulkan 1.2 descriptor indexing model; Intel HW packet/state model (`3DSTATE_BINDING_TABLE_POINTERS_*`, `STATE_BASE_ADDRESS`); GuC firmware (recommended `>= 70.6.3` for newer Intel generations); Intel profiling tools (`intel_monitor`, `intel_eu_stall_viewer`).
- **Integration role:** Bridges Vulkan descriptor abstractions to Intel binding table/surface state machinery; explains split between prepacked pipeline state and runtime dynamic patching; describes command streamer optimization path for high-rate indirect draws.
- **Risks:** Binding-table offset/base-address constraints are error-prone; dynamic-state re-emit masks can cause stale state bugs; side-batch/ring indirect generation has barrier/secondary-cmdbuf edge conditions; firmware mismatch can look like driver instability.
- **Study notes:** Treat this as a “how ANV maps API state to packet streams” reference; pair with `genX_pipeline.c` and `genX_gfx_state.c` when debugging state emission or descriptor indexing issues.

## `sources/graphics/mesa/docs/drivers/asahi.rst`
- **Purpose:** Low-level implementation notes for Asahi (AGX) OpenGL stack, especially varyings pipeline, image layout schemes, sparse mapping, and tooling (`wrap`, `drm-shim`).
- **Important symbols/config:** `st_var`, `iter`, `ldcf`, coefficient registers `cf*`; AGX layout library path `src/asahi/layout`; build flags `-Dtools=asahi` and `-Dtools=drm-shim`; envvars `DYLD_INSERT_LIBRARIES`, `LD_PRELOAD`, `AGX_MESA_DEBUG`, `ASAHI_MESA_DEBUG`.
- **Dependencies:** Apple AGX hardware behavior; macOS IOKit tracing path; Linux drm-shim path for non-Apple testing; shader tooling (`shaderdb`) for compiler-focused workflows.
- **Integration role:** Documents hardware-facing contracts compiler/backend must satisfy (varying ordering/remap/coefficient bindings) and memory layout logic that must stay consistent across texture/PBE/sparse paths.
- **Risks:** Varying slot/coefficient misalignment causes interpolation corruption; clip-distance handling requires API lowering; non-power-of-two mip tiling logic is subtle; sparse table layering/padding can cause addressing mistakes.
- **Study notes:** Start with “Hardware varyings” end-to-end path, then “Image layouts”; keep compiler IR expectations aligned with coefficient register binding generation strategy.

## `sources/graphics/mesa/docs/drivers/d3d12.rst`
- **Purpose:** Short overview of Mesa Gallium D3D12 backend and core debug/utility envvars.
- **Important symbols/config:** `D3D12_DEBUG` flags (`verbose`, `blit`, `experimental`, `dxil`, `disass`, `res`, `debuglayer`, `gpuvalidator`), `DXIL_DEBUG` flags, `MESA_D3D12_DEFAULT_ADAPTER_NAME`.
- **Dependencies:** Microsoft D3D12 runtime and optional debug tooling (debug layer + GPU validator).
- **Integration role:** Acts as OpenGL-on-D3D12 compatibility path for systems lacking native GL driver support.
- **Risks:** Experimental shader-model paths and adapter selection by substring can lead to non-obvious behavior; debug layer overhead can heavily change timing.
- **Study notes:** Minimal doc; main operational value is envvar matrix for reproducing issues and collecting shader/translation diagnostics.

## `sources/graphics/mesa/docs/drivers/freedreno.rst`
- **Purpose:** Broad architecture and debugging manual for Freedreno (GL/GLES) and Turnip (Vulkan) on Adreno, including cache/pipeline model, bindless descriptors, crash analysis, captures/replay, breadcrumbs, and autotune.
- **Important symbols/config:** `TU_DEBUG`, `FD_MESA_DEBUG`, `IR3_SHADER_DEBUG`, `FD_RD_DUMP*`, `TU_BREADCRUMBS`, `TU_DEBUG_FILE`, `TU_AUTOTUNE_ALGO`, `TU_AUTOTUNE_FLAGS`; packet/state constructs like `CP_LOAD_STATE6*`, `SP_BINDLESS_BASE[n]`, `HLSQ_BINDLESS_BASE[n]`.
- **Dependencies:** Adreno generation-specific CP/SQE behavior; Linux devcoredump/debugfs interfaces; tooling (`crashdec`, `qrisc-disasm`, `replay`, `rddecompiler`).
- **Integration role:** Central “how hardware/software interact” reference across compiler, command-stream generation, cache coherence, and runtime tuning paths.
- **Risks:** High complexity in clustered pipelining and cache domains (UCHE/CCU/TP L1) makes ordering/coherency bugs common; runtime debug toggles may alter behavior; replay/edit workflow depends on full captures and kernel features.
- **Study notes:** For faults, follow sequence: devcoredump -> crashdec -> optional rd capture/replay -> packet bisect; for perf, separate sysmem/gmem decisions from shader issues and autotune behavior.

## `sources/graphics/mesa/docs/drivers/kosmickrisp.rst`
- **Purpose:** Build/runtime guide for KosmicKrisp Vulkan-on-Metal driver targeting Apple Silicon on macOS.
- **Important symbols/config:** Meson config (`-Dplatforms=macos -Dvulkan-drivers=kosmickrisp -Dopengl=false ...`), envvars `MESA_KK_DEBUG`, `MESA_KK_GPU_CAPTURE`, `MESA_KK_GPU_CAPTURE_DIRECTORY`, `MESA_KK_DISABLE_WORKAROUNDS`.
- **Dependencies:** macOS 26+, Metal 4, Apple Silicon; LLVM/translator/SPIR-V tools; Python toolchain.
- **Integration role:** New Vulkan backend in Mesa for Apple platform, with explicit workaround framework for API/compiler/runtime mismatches.
- **Risks:** Strong toolchain version sensitivity; disabling workarounds can expose Metal/MSL bugs; no iOS support yet despite design consideration.
- **Study notes:** Treat as onboarding doc; validate toolchain versions first, then use capture/debug envvars to triage shader translation or Metal backend failures.

## `sources/graphics/mesa/docs/drivers/lima.rst`
- **Purpose:** User/developer status + limitations doc for Lima (Mali Utgard/Mali-4xx) open driver.
- **Important symbols/config:** `LIMA_DEBUG` flags, `LIMA_CTX_NUM_PLB`, `LIMA_PLB_MAX_BLK`, `LIMA_PPIR_FORCE_SPILLING`, `LIMA_PLB_PP_STREAM_CACHE_SIZE`; display integration via `kmsro`.
- **Dependencies:** Utgard hardware only; Linux DRM display drivers listed; Mesa/Gallium compatibility layers for partial desktop GL.
- **Integration role:** Defines scope boundaries versus Panfrost and clarifies realistic API capability (GLES2 focus, partial GL/OpenGL ES 1.x).
- **Risks:** Fundamental hardware limits (FP16 fragment precision, limited index/feature support) can’t be “fixed” in driver; users may misattribute display issues to GPU driver.
- **Study notes:** Good first-stop for support triage; use envvars for compiler/tiling/BO behavior when reproducing issues; FAQ sets expectation on non-goals (no Vulkan/ES3+).

## `sources/graphics/mesa/docs/drivers/llvmpipe.rst`
- **Purpose:** Build, platform, profiling, and development guidance for LLVMpipe software rasterizer.
- **Important symbols/config:** `LP_NATIVE_VECTOR_WIDTH`, `GALLIUM_OVERRIDE_CPU_CAPS`, `JIT_SYMBOL_MAP_DIR`; test binaries `lp_test_blend/conv/format`; Linux perf and FlameGraph integration artifacts (`*.map`, `*.map.asm`).
- **Dependencies:** LLVM (version/platform-specific), CPU SIMD capabilities (SSE/VSX/Altivec), Meson/Ninja; extra complexity for Android cross-build.
- **Integration role:** Fallback/high-compat Gallium renderer and important reference implementation for software path + JIT behavior.
- **Risks:** Performance/correctness sensitive to CPU feature detection and LLVM config; Windows CRT mismatch with static LLVM is a frequent build pitfall; Android LLVM wrapping is fragile.
- **Study notes:** For code learning start at `lp_state_fs.c` and `lp_bld_*`; for regressions, combine unit tests with JIT-symbol-aware profiling.

## `sources/graphics/mesa/docs/drivers/nvk.rst`
- **Purpose:** High-level status/debug doc for NVK Vulkan driver on NVIDIA GPUs.
- **Important symbols/config:** `NVK_DEBUG` flags (`push`, `push_sync`, `vm`, `no_cbuf`, `gart`, etc.), `NAK_DEBUG` compiler flags, `NVK_I_WANT_A_BROKEN_VULKAN_DRIVER`.
- **Dependencies:** Linux kernel `>= 6.6`; Nouveau stack; Zink for OpenGL-on-NVK on newer generations.
- **Integration role:** Primary Vulkan path for supported NVIDIA generations and foundation for modern OpenGL via Zink on Turing+.
- **Risks:** Forcing unsupported GPUs via broken-driver envvar can cause severe instability; push debugging can perturb timing; memory forcing modes (`gart`, `coherent`) can mask or introduce behavior differences.
- **Study notes:** Use this doc as a quick operational matrix: hardware coverage, kernel floor, and debug knobs.

## `sources/graphics/mesa/docs/drivers/panfrost.rst`
- **Purpose:** Capability and build overview for Panfrost/PanVK on Midgard/Bifrost/Valhall/5th-gen Mali.
- **Important symbols/config:** Build flags `-Dvulkan-drivers=panfrost -Dgallium-drivers=panfrost`; cross-build options around `mesa-clc` and precomp compiler tools.
- **Dependencies:** LLVM at build time; kmsro for display-controller pairing; kernel/display support on target boards.
- **Integration role:** Main open stack for post-Utgard Mali, split between GLES/OpenGL (Gallium) and Vulkan (PanVK), with explicit conformance distinctions per GPU.
- **Risks:** Support matrix is architecture- and model-specific; unsupported chips (e.g., G71) can be confused with nearby supported families.
- **Study notes:** Keep conformance vs “runs” distinction clear; cross-compilation flows depend on prebuilt compiler tool availability.

## `sources/graphics/mesa/docs/drivers/powervr.rst`
- **Purpose:** Status, hardware matrix, architecture-dispatch design, and drm-shim usage for Mesa PowerVR Vulkan driver.
- **Important symbols/config:** `PVR_I_WANT_A_BROKEN_VULKAN_DRIVER`, `PVR_SHIM_DEVICE_BVNC`, `PVR_SHIM_MUSTHAVE_QUIRKS`, `PVR_SHIM_QUIRKS`, `PVR_SHIM_ENHANCEMENTS`; macro system `PVR_ARCH_DISPATCH(_RET)`, `PER_ARCH_FUNCS(arch)`.
- **Dependencies:** Rogue+ hardware feature/quirk definitions by BVNC; optional drm-shim for offline testing.
- **Integration role:** Provides multi-architecture Vulkan implementation with compile-time per-arch duplication and runtime dispatch patterns.
- **Risks:** BVNC mismatch can invalidate assumptions even for same product name; arch-dispatch macros are explicitly error-prone; non-conformant devices gated behind opt-in envvar.
- **Study notes:** When adding architecture-specific code, follow `pvr_arch_*` conventions strictly to avoid dispatch/link breakage.

## `sources/graphics/mesa/docs/drivers/radv.rst`
- **Purpose:** Introductory architecture/development guide for RADV Vulkan driver on AMD GCN/RDNA.
- **Important symbols/config:** Driver entrypoint mapping (`vk*` -> `radv_*`), shader pipeline (`spirv_to_nir` -> NIR lowers -> ACO/LLVM backend), kernel boot args for older GPUs (`radeon.*`/`amdgpu.*` toggles).
- **Dependencies:** Linux `amdgpu` KMD, DRM/libdrm userspace interface, AMD firmware/hardware queues and PM4 packet formats.
- **Integration role:** Core AMD Vulkan UMD in Mesa; explains UMD/KMD split and command-stream model essential for debugging and feature work.
- **Risks:** Old GFX6-7 systems may silently run unsupported KMD unless boot args set; queue/packet behavior varies by generation; LLVM backend exists but is not recommended for users.
- **Study notes:** Use as conceptual map before diving into `src/amd/vulkan`; especially useful for understanding winsys boundaries and command submission flow.

## `sources/graphics/mesa/docs/drivers/svga3d.rst`
- **Purpose:** End-to-end setup/build/use guide for VMware SVGA3D guest driver stack on Linux VMs.
- **Important symbols/config:** `SVGA_GL43=0` toggle; Mesa build flags `-Dgallium-drivers=svga`; validation check via `glxinfo` vendor/renderer/version strings.
- **Dependencies:** VMware Workstation/Fusion hypervisor, guest `vmwgfx` kernel module (>=2.20 for GL4.3), libdrm, Mesa, VM hardware version >=20.
- **Integration role:** Enables hardware-accelerated guest OpenGL by connecting guest Mesa/libdrm/kernel components to VMware virtual GPU interface.
- **Risks:** Version skew across VM hardware level, vmwgfx, and Mesa causes feature drops (e.g., GL4.1 instead of 4.3); manual install paths can conflict with distro packages.
- **Study notes:** Useful for reproducing from-source virtualization environments; checklist format makes it good for CI/lab provisioning docs.

## `sources/graphics/mesa/docs/drivers/v3d.rst`
- **Purpose:** Short orientation doc for V3D/V3DV stack (notably Raspberry Pi 4/5), kernel linkage, and available hardware documentation paths.
- **Important symbols/config:** kmsro exposure of `vc4_dri.so` for display interop with V3D render node; references to `src/broadcom/drm-shim/`.
- **Dependencies:** V3D DRM for rendering, VC4 DRM for display on Pi4/5, optional NDA docs/simpenrose for deeper development.
- **Integration role:** Clarifies split-driver architecture on Raspberry Pi platforms and historical hardware support boundaries.
- **Risks:** Documentation for V3D 3.x/4.x is limited publicly; simulator API drift can break tooling assumptions.
- **Study notes:** Treat as ecosystem map; pair with kernel V3D docs and Mesa broadcom sources for implementation details.

## `sources/graphics/mesa/docs/drivers/vc4.rst`
- **Purpose:** VC4 driver capabilities, caveats, performance tuning, and debugging guide for VideoCore IV.
- **Important symbols/config:** `VC4_DEBUG=perf`; tools `vc4_dump_hang_state`, `apitrace`, kernel `perf` event `vc4:vc4_wait_for_seqno_begin`; system tuning via `cma=` and `gpu_mem` boot/config settings.
- **Dependencies:** VC4 kernel DRM (render + KMS), optional vc4-gpu-tools, apitrace/perf/sysprof.
- **Integration role:** Documents architectural constraints of tiled-only renderer and practical app-level behaviors impacting correctness/perf.
- **Risks:** GL2.1 caveats (32-bit indices emulation, occlusion query limitations, primitive-mode mismatch) can cause subtle incompatibilities; memory pool tuning affects whole system.
- **Study notes:** For performance triage, follow the doc’s staged method (known issues -> CPU/GPU balance -> profiling path).

## `sources/graphics/mesa/docs/drivers/venus.rst`
- **Purpose:** Protocol/runtime guide for Virtio-GPU Venus Vulkan serialization stack, including host/guest requirements and virtualization launch recipes.
- **Important symbols/config:** `VN_DEBUG=vtest`, `VK_DRIVER_FILES`, virglrenderer `--venus`; virtio params (`VIRTGPU_PARAM_*`); host-visible memory caveat section.
- **Dependencies:** virglrenderer + venus-protocol; host Vulkan driver capabilities; guest virtio-gpu kernel features; hypervisors (QEMU/crosvm).
- **Integration role:** Connects guest Vulkan ICD to host renderer through virtio protocol, enabling virtualized Vulkan acceleration.
- **Risks:** Explicit reliance on spec-violating/implementation-defined `HOST_VISIBLE` memory behavior; strong kernel/QEMU version constraints for some host/GPU combos; external-memory assumptions reduce portability.
- **Study notes:** Most critical part is the memory-model caveat (`VK_MEMORY_PROPERTY_HOST_VISIBLE_BIT`); treat compatibility claims as host-driver-specific, not generic Vulkan compliance.

## `sources/graphics/mesa/docs/drivers/virgl.rst`
- **Purpose:** High-level project description/status/scope for VirGL virtual 3D GPU.
- **Important symbols/config:** Conceptual stack centers on Gallium/TGSI in guest and OpenGL-based host rendering via virglrenderer/QEMU.
- **Dependencies:** Linux kernel virtio-gpu support, Mesa VirGL driver, QEMU/virglrenderer integration.
- **Integration role:** Foundational virtual GPU approach for OpenGL acceleration in VMs; precursor ecosystem context for later virtio graphics work.
- **Risks:** Doc is conceptual and somewhat historical; practical setup details are sparse compared to newer Venus/SVGA docs.
- **Study notes:** Use as architectural context, not operational runbook.

## `sources/graphics/mesa/docs/drivers/zink.rst`
- **Purpose:** Capability/dependency matrix and debug guidance for Zink (OpenGL-on-Vulkan Gallium driver).
- **Important symbols/config:** `VP_ZINK_requirements.json`, `zink_check_requirements` tool, `ZINK_DESCRIPTORS`, `ZINK_DEBUG` flags, `VK_LOADER_LAYERS_ENABLE=VK_LAYER_KHRONOS_validation`.
- **Dependencies:** Vulkan core/features/extensions per GL version level; optional `VK_KHR_external_memory` for DRI path; Vulkan Profiles tooling.
- **Integration role:** Translation layer enabling broad OpenGL exposure on Vulkan-capable systems; often paired with native Vulkan drivers (e.g., NVK).
- **Risks:** Missing specific Vulkan feature bits/extensions can yield partial functionality or validation/crash behavior even when baseline starts; debug flags can alter synchronization/perf significantly.
- **Study notes:** Best used as a strict requirements checklist per target GL level; combine with runtime requirement checker before triaging rendering bugs.

