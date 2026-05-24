# Research: sources/desktop/qtbase/mkspecs/features/win32/separate_debug_info.prf

Source group: `group-013800-77d4ccc99741`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/desktop/qtbase/mkspecs/features/win32/console.prf](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/mkspecs/features/win32/console.prf)
- Purpose: Switch target subsystem to console app on Windows.
- Important symbols/config: `CONFIG -= windows`, `QMAKE_LFLAGS += QMAKE_LFLAGS_CONSOLE`, and for app templates also `QMAKE_LFLAGS_EXE`.
- Dependencies: Relies on toolchain-specific vars pre-defined in mkspec (`QMAKE_LFLAGS_*`).
- Integration role: Feature toggle that rewrites linker flags when `console` behavior is desired.
- Risks: Conflicts with other subsystem features (`windows.prf`) if both are enabled; ordering matters.
- Study notes: This is symmetric with `windows.prf` (inverse behavior).

### [sources/desktop/qtbase/mkspecs/features/win32/default_pre.prf](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/mkspecs/features/win32/default_pre.prf)
- Purpose: Windows-specific pre-default config bootstrap.
- Important symbols/config: Sets `CONFIG = windows $$CONFIG entrypoint`, then `load(default_pre)`.
- Dependencies: Depends on shared `default_pre` feature script.
- Integration role: Ensures Windows GUI subsystem and `entrypoint` are in baseline config before common pre-processing.
- Risks: Hard-sets `windows` early; can surprise projects expecting console defaults.
- Study notes: Order is intentional: inject Windows config first, then run common defaults.

### [sources/desktop/qtbase/mkspecs/features/win32/dumpcpp.prf](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/mkspecs/features/win32/dumpcpp.prf)
- Purpose: Generate C++ wrapper/header sources from COM type libraries (`TYPELIBS`) using `dumpcpp`.
- Important symbols/config: `qtPrepareTool(QMAKE_DUMPCPP, dumpcpp)`, extra compilers `dumpcpp_decl` (`.h`) and `dumpcpp_impl` (`.cpp`), optional `-compat` under `qaxcontainer_compat`.
- Dependencies: Requires `dumpcpp` tool and `TYPELIBS` input list; uses qmake extra-compiler pipeline.
- Integration role: Adds generated headers to `HEADERS`, generated cpp to `SOURCES`, and prebuild generation for missing files.
- Risks: Shell quoting/path handling can break with unusual typelib names; conditional first-run `system()` calls may hide failures in incremental builds.
- Study notes: `dumpcpp_impl` has dummy command and depends on header generation; real work occurs in declaration rule and prebuild bootstrap block.

### [sources/desktop/qtbase/mkspecs/features/win32/idcidl.prf](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/mkspecs/features/win32/idcidl.prf)
- Purpose: Post-link ActiveQt/COM registration pipeline: generate IDL/TLB and optionally register server.
- Important symbols/config: Removes `entrypoint`; sets `ACTIVEQT_*` vars; appends `QMAKE_POST_LINK` commands for `idc`/`idl`; honors `qaxserver_no_postlink` and `qaxserver_no_register`.
- Dependencies: `idc`, `idl`, RC file presence, build template flavor (`vc.*` vs others), ActiveQt version (`VERSION` fallback `1.0`).
- Integration role: Automates COM metadata generation and registration from built target.
- Risks: Explicit warning for `console` builds (unsupported); post-link command composition is fragile across quoting/tool availability; behavior diverges when no `RC_FILE` (separate `.tlb` output).
- Study notes: This is central for QAxServer packaging correctness, not just compile-time behavior.

### [sources/desktop/qtbase/mkspecs/features/win32/msvc_mp.prf](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/mkspecs/features/win32/msvc_mp.prf)
- Purpose: Enable MSVC multi-processor compilation flags.
- Important symbols/config: Adds `QMAKE_CFLAGS_MP` and `QMAKE_CXXFLAGS_MP`.
- Dependencies: Only meaningful for MSVC-compatible mkspecs with those vars defined.
- Integration role: Performance feature for faster builds.
- Risks: Can increase memory pressure and amplify race-sensitive compile issues.
- Study notes: Minimal feature file; pure flag injection.

### [sources/desktop/qtbase/mkspecs/features/win32/opengl.prf](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/mkspecs/features/win32/opengl.prf)
- Purpose: Link OpenGL libraries/flags on Windows unless dynamic GL dispatch is enabled.
- Important symbols/config: `QT_FOR_CONFIG += gui`; guarded by `!qtConfig(dynamicgl)` then adds `QMAKE_LIBS_OPENGL` and `QMAKE_LFLAGS_OPENGL`.
- Dependencies: Qt configure feature `dynamicgl`, GUI config context.
- Integration role: Build-time GL linkage policy switch.
- Risks: Mis-match with runtime GL strategy if `dynamicgl` expectation differs from build config.
- Study notes: Guard prevents hard-linking when Qt is built for dynamic GL loading.

### [sources/desktop/qtbase/mkspecs/features/win32/separate_debug_info.prf](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/mkspecs/features/win32/separate_debug_info.prf)
- Purpose: Split debug symbols into sidecar `.debug` file and strip target binary.
- Important symbols/config: Conditions on `have_target:!static:!isEmpty(QMAKE_OBJCOPY)`; computes `QMAKE_TARGET_DEBUG_INFO`; post-link sequence `--only-keep-debug`, `--strip-debug`, `--add-gnu-debuglink`.
- Dependencies: `resolve_target` feature, working `objcopy`, non-static target.
- Integration role: Produces deployable stripped binaries while preserving debugability.
- Risks: Toolchain compatibility on Windows can vary; failed post-link chain can leave inconsistent artifacts; symbol stripping may affect diagnostics if debug file lost.
- Study notes: Adds debug artifact to build targets and `DISTCLEAN`, so lifecycle is integrated into qmake rules.

### [sources/desktop/qtbase/mkspecs/features/win32/stl.prf](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/mkspecs/features/win32/stl.prf)
- Purpose: Force STL-on compilation mode.
- Important symbols/config: `CONFIG -= stl_off`; multiplies flags with `QMAKE_CFLAGS_STL_ON`, `QMAKE_CXXFLAGS_STL_ON` via `*=`.
- Dependencies: Compiler-specific STL-on flag vars.
- Integration role: Positive toggle counterpart to `stl_off.prf`.
- Risks: If both features are selected, ordering determines final flags.
- Study notes: Uses `*=` (append unique semantics) instead of plain `+=`.

### [sources/desktop/qtbase/mkspecs/features/win32/stl_off.prf](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/mkspecs/features/win32/stl_off.prf)
- Purpose: Disable STL usage mode for builds that require it.
- Important symbols/config: `CONFIG -= stl`; adds `QMAKE_CFLAGS_STL_OFF`, `QMAKE_CXXFLAGS_STL_OFF`.
- Dependencies: Availability of STL-off compiler flags in mkspec.
- Integration role: Explicit negative toggle for legacy/interop constraints.
- Risks: Can break modern C++ code expecting STL headers/types; easy to produce incompatible ABI/feature sets.
- Study notes: Direct inverse of `stl.prf`, but uses additive `+=` not `*=`.

### [sources/desktop/qtbase/mkspecs/features/win32/windeployqt.prf](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/mkspecs/features/win32/windeployqt.prf)
- Purpose: Adds custom targets to run `windeployqt` and clean deployed files.
- Important symbols/config: `qtPrepareTool(QMAKE_WINDEPLOYQT, windeployqt)`, `windeployqt` target writes `-list target` output file, `windeployqt_clean` parses file and deletes deployed files/dirs, recursive fallback outside `build_pass`.
- Dependencies: `resolve_target`, Windows shell commands (`if exist`, `for /f`), `windeployqt` executable.
- Integration role: Deployment bookkeeping integrated into qmake target graph and `DISTCLEAN`.
- Risks: Clean command depends on list-file correctness and Windows cmd parsing; path quoting errors can cause incomplete cleanup.
- Study notes: Default option sets `-qmldir` to project dir if user didn’t specify `WINDEPLOYQT_OPTIONS`.

### [sources/desktop/qtbase/mkspecs/features/win32/windows.prf](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/mkspecs/features/win32/windows.prf)
- Purpose: Switch target subsystem to Windows GUI app (non-console).
- Important symbols/config: `CONFIG -= console`, adds `QMAKE_LFLAGS_WINDOWS`, and for app templates `QMAKE_LFLAGS_EXE`.
- Dependencies: Toolchain linker flag variables.
- Integration role: Default subsystem feature for GUI executables.
- Risks: Conflicts with `console.prf` if both are active; final linker subsystem depends on evaluation order.
- Study notes: Functional mirror of `console.prf`.

### [sources/desktop/qtbase/mkspecs/features/win32/windows_vulkan_sdk.prf](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/mkspecs/features/win32/windows_vulkan_sdk.prf)
- Purpose: Auto-resolve Vulkan include directory from `VULKAN_SDK` env var on Windows.
- Important symbols/config: Sets `QMAKE_INCDIR_VULKAN = $$(VULKAN_SDK)/include` when empty; clears it if it duplicates a default include dir; sets `QMAKE_EXPORT_INCDIR_VULKAN = -` to avoid exporting.
- Dependencies: Environment variable `VULKAN_SDK`, `QMAKE_DEFAULT_INCDIRS`.
- Integration role: Convenience include-path setup for Vulkan builds without persistent export side effects.
- Risks: Missing or malformed `VULKAN_SDK` silently yields unusable include path; duplicate include handling is subtle but necessary for `#include_next` behavior.
- Study notes: The non-export behavior forces recalculation each qmake run, reducing stale configuration issues.

