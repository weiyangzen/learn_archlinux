# Research: sources/graphics/mesa/src/gallium/targets/d3d10umd/d3d10_gdi.c

Source group: `group-021220-a8b0295241e0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/gallium/targets/d3d10umd/README.md`
- **Purpose**: Operator/build README for Mesa’s `libgallium_d3d10.dll` software D3D10 UMD path (llvmpipe/softpipe), including usage with Microsoft graphics test suites and app-side loading.
- **Important symbols/configuration**: `gallium-driver=llvmpipe|softpipe`, `-Src:SW`, `-SWDLL:libgallium_d3d10.dll`, `D3D10CreateDeviceAndSwapChain`/`D3D11CreateDeviceAndSwapChain` with `D3D*_DRIVER_TYPE_SOFTWARE`, registry key `HKLM\...\SafeDllSearchMode=0`, SDK/DDK version guidance (`10.0.26100.0`).
- **Dependencies**: Windows SDK/DDK headers, WLK/WHCK tooling behavior, and for MinGW explicit header-copy list (`d3d10umddi.h`, `d3dkmthk.h`, etc.).
- **Integration role**: Bridges build/runtime instructions to the actual Gallium D3D10 UMD target; explains how this DLL is injected/selected by test harnesses and app loader rules.
- **Risks**: WHCK 2.1 reliability regression noted; DLL renaming/system-directory placement can be fragile and risky; disabling `SafeDllSearchMode` is system-wide and security-sensitive; SDK/DDK version mismatch risk.
- **Study notes**: Treat this file as operational context for the target, not API contract. Cross-check with `meson.build` for the real artifact name and with export definitions for compatibility surface.

## `sources/graphics/mesa/src/gallium/targets/d3d10umd/d3d10.def.in`
- **Purpose**: Windows module-definition export list template controlling the DLL’s exported entry points/ordinals-compatible names.
- **Important symbols/configuration**: `OpenAdapter10@4`, `OpenAdapter10_2@4`, broad `D3DKMT*` thunk exports, and commented-out exports indicating intentionally unsupported/not-exported calls. `@4/@8` suffixes indicate 32-bit stdcall decoration expectations for GCC toolchains.
- **Dependencies**: Consumed by Meson `custom_target` generator (`gen_vs_module_defs_normal_command`) and linked into the final shared library via `vs_module_defs`.
- **Integration role**: Defines ABI boundary expected by D3D10 UMD consumers and KMT call paths; central to binary compatibility when replacing vendor UMD DLL names.
- **Risks**: Export drift can break loader/runtime expectations; architecture/calling-convention mismatches are high impact; commented exports may imply partial API coverage versus some test/runtime scenarios.
- **Study notes**: Compare this export surface against implemented symbols in `libd3d10umd` and target runtime requirements; this file is a key compatibility artifact.

## `sources/graphics/mesa/src/gallium/targets/d3d10umd/d3d10_gdi.c`
- **Purpose**: Creates a Gallium software `pipe_screen` backed by GDI winsys for D3D10 UMD software rendering.
- **Important symbols/configuration**: `d3d10_create_screen()`, `d3d10_gdi_acquire_hdc()`, `d3d10_gdi_release_hdc()`, `debug_get_option("GALLIUM_DRIVER", default_driver)`, compile-time `GALLIUM_LLVMPIPE` selection, `debug_screen_wrap`.
- **Dependencies**: Gallium util/debug helpers, `llvmpipe`/`softpipe` public APIs, `gdi_create_sw_winsys`, Windows DDK types (`D3DKMT_PRESENT`, `HWND`, `HDC`) via `d3dkmthk.h` and compatibility header.
- **Integration role**: Runtime glue between D3DKMT present structures and Gallium software raster backend; chooses driver (`llvmpipe` preferred when built, else fallback `softpipe`) and returns the screen consumed by higher D3D10 UMD layers.
- **Risks**: Assumes `winsys_drawable_handle` is valid `D3DKMT_PRESENT*`; HDC acquisition/release correctness depends on window handle validity and call sequencing; env-var driver override can force unsupported choice; failure paths rely on proper winsys teardown.
- **Study notes**: This file is thin platform glue and driver-selection logic; core D3D10 UMD behavior likely lives in linked `libd3d10umd` and Gallium winsys/driver internals.

## `sources/graphics/mesa/src/gallium/targets/d3d10umd/meson.build`
- **Purpose**: Build recipe for `libgallium_d3d10` shared library and optional test executable.
- **Important symbols/configuration**: `gallium-d3d10-dll-name` option, generated `d3d10.def` from `d3d10.def.in`, `vs_module_defs`, `name_prefix: ''` (Windows-style DLL naming), `with_tests` gate for `test_d3d10`.
- **Dependencies**: Source `d3d10_gdi.c`; `link_whole: [libd3d10umd]`; link libs `libgallium`, `libwsgdi`; deps `dep_ws2_32`, `idep_nir`, `driver_swrast`, `idep_mesautil`; test links to system `d3d11`.
- **Integration role**: Assembles the deliverable DLL that exposes D3D10 UMD exports while embedding Gallium software stack; ties export ABI file, implementation source, and runtime/link dependencies together.
- **Risks**: Incorrect DLL name option can break runtime substitution workflows described in README; export-def generation failure breaks ABI; `link_whole` can pull broad symbol surface and complicate size/conflicts; test coverage appears minimal (`tests/tri.cpp` only).
- **Study notes**: This file is the authoritative build integration point for target composition and naming; correlate with README runtime instructions and `d3d10.def.in` ABI surface.

