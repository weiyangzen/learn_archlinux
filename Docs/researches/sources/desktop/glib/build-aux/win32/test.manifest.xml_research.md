# Research: sources/desktop/glib/build-aux/win32/test.manifest.xml

Source group: `group-009736-da57a8621f86`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/glib/build-aux/win32/app.c`
- Purpose: Early-process Windows runtime hardening/bootstrap for GLib executables/tests (before `main`), focused on CRT behavior, stderr reliability, and safer process defaults.
- Important symbols/configuration:
  - `set_process_wide_settings()`: enables heap corruption termination and DEP policy on x86, sets `SEM_FAILCRITICALERRORS`.
  - `set_crt_non_interactive()`: routes CRT assert/error/warn reports to `stderr` (avoids GUI dialogs).
  - `set_stderr_unbuffered_mode()`: forces `_IONBF` on `stderr` for older MinGW/UCRT combinations.
  - `early_flush_exit_handler()` + `register_early_flush_at_exit()`: pre-DllMain stream flush via `atexit`.
  - `HAVE_MINGW_W64_14_1` gate: skips older workarounds when toolchain has fixes.
  - CRT constructor boilerplate: MSVC section allocation (`.CRT$XCT`) and GCC/Clang `constructor` attribute.
- Dependencies: `windows.h`, CRT headers (`crtdbg.h`, `vcruntime.h` optional), generated `config.h`, MinGW version macros.
- Integration role: Built into a static helper library and linked whole into Windows targets so startup policy applies consistently.
- Risks:
  - Behavior is compiler/toolchain-sensitive (MSVC pragma section/linker include naming, MinGW macro availability).
  - `assert()`-guarded runtime calls can abort debug builds if assumptions fail.
  - x86-only security APIs mean different behavior across architectures.
- Study notes: This file encodes historical Windows CRT/MinGW edge-case mitigation; when updating toolchains, re-validate if guards/workarounds are still needed.

### `sources/desktop/glib/build-aux/win32/app.manifest.xml`
- Purpose: Embedded application manifest for normal executables.
- Important symbols/configuration:
  - `<activeCodePage>UTF-8</activeCodePage>` (SMI 2019 WindowsSettings namespace).
  - `supportedOS` GUIDs for Vista through Windows 11.
  - UAC execution level `asInvoker`, `uiAccess="false"`.
- Dependencies: Consumed by `app.rc` as manifest resource.
- Integration role: Ensures process metadata/capabilities are declared at load time (codepage, compatibility, privilege model).
- Risks:
  - `activeCodePage` availability/behavior depends on OS support and manifest parsing.
  - Compatibility GUID drift can affect reported OS compatibility behavior.
- Study notes: Distinct from `test.manifest.xml` mainly by UTF-8 codepage declaration.

### `sources/desktop/glib/build-aux/win32/app.rc`
- Purpose: Resource script embedding `app.manifest.xml` into executable resources.
- Important symbols/configuration:
  - `#pragma code_page(65001)` for UTF-8 source interpretation.
  - `CREATEPROCESS_MANIFEST_RESOURCE_ID RT_MANIFEST "app.manifest.xml"`.
- Dependencies: Windows resource compiler (`rc`/windres), `windows.h`, manifest file.
- Integration role: Produces compiled `.res` used by Meson `windows.compile_resources('app.rc')`.
- Risks:
  - Resource compilation path/encoding issues can silently break manifest embedding.
- Study notes: Minimal wrapper; logic lives in XML manifest and Meson wiring.

### `sources/desktop/glib/build-aux/win32/lib.rc.in`
- Purpose: Template for DLL version resource metadata (`VS_VERSION_INFO`) with Meson substitutions.
- Important symbols/configuration:
  - Tokens: `@MAJOR@`, `@MINOR@`, `@MICRO@`, `@COPYRIGHTYEAR@`, plus per-target `@DESCRIPTION@`, `@NAME@`, `@FILENAME@`.
  - `FILETYPE VFT_DLL`, language/translation set to en-US (`040904B0`, `0x409,1200`).
- Dependencies: Meson configure step to materialize `.rc`; Windows resource compiler.
- Integration role: Standardized Windows file properties for GLib DLL artifacts.
- Risks:
  - Incorrect token substitution yields wrong file metadata.
  - Hardcoded locale/translation may not reflect localized packaging needs.
- Study notes: Base config (`rc_conf_base`) in Meson supplies version/year; per-library fields likely supplied elsewhere.

### `sources/desktop/glib/build-aux/win32/meson.build`
- Purpose: Windows-specific build wiring for startup profile library and resource compilation; shared RC template configuration.
- Important symbols/configuration:
  - Conditional on `host_system == 'windows'`.
  - `static_library('os-profile-app-static-lib', sources: ['app.c'])`.
  - `windows.compile_resources('app.rc', ...)` and `windows.compile_resources('test.rc', ...)`.
  - `declare_dependency(link_whole: [static_lib], sources: [*_resources])` to force constructor object inclusion.
  - `rc_conf_base` with `MAJOR/MINOR/MICRO/COPYRIGHTYEAR`.
  - `lib_rc_in = files('lib.rc.in')`.
- Dependencies: Meson, Windows module in Meson, version vars (`major_version`, etc.), `configinc`.
- Integration role: Central integration point binding code (`app.c`) + manifests/resources into app/test dependency bundles.
- Risks:
  - `link_whole` is essential; dropping it may strip startup constructor.
  - Non-Windows branch returns empty dependencies; consumers must handle both paths correctly.
- Study notes: This file explains how policy code is applied repo-wide without touching each target manually.

### `sources/desktop/glib/build-aux/win32/test.manifest.xml`
- Purpose: Embedded manifest for test executables.
- Important symbols/configuration:
  - Compatibility GUIDs Vista→Windows 11.
  - UAC `asInvoker`, `uiAccess="false"`.
  - No `activeCodePage` node (unlike `app.manifest.xml`).
- Dependencies: Consumed by `test.rc`.
- Integration role: Provides consistent compatibility/UAC metadata for test binaries.
- Risks:
  - Divergence from app manifest may cause subtle test-vs-app runtime differences (notably codepage behavior).
- Study notes: Intent appears to keep tests closer to default system encoding behavior.

### `sources/desktop/glib/build-aux/win32/test.rc`
- Purpose: Resource script embedding `test.manifest.xml`.
- Important symbols/configuration:
  - `#pragma code_page(65001)`.
  - `CREATEPROCESS_MANIFEST_RESOURCE_ID RT_MANIFEST "test.manifest.xml"`.
- Dependencies: Windows resource compiler, `windows.h`, test manifest.
- Integration role: Compiled into test resource object via Meson and attached through `test_profile_dep`.
- Risks:
  - Same as `app.rc`: encoding/path/resource-toolchain issues can break manifest embedding.
- Study notes: Parallels `app.rc`; difference is manifest payload only.

