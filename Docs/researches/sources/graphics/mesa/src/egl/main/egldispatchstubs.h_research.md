# Research: sources/graphics/mesa/src/egl/main/egldispatchstubs.h

Source group: `group-020894-ae16ddef6902`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## sources/graphics/mesa/src/egl/main/50_mesa.json
- Purpose: EGL ICD JSON template; points loader to Mesa’s EGL shared library (`ICD.library_path`).
- Important symbols/configuration: `file_format_version` (`1.0.0`), placeholder `@library_path@` substituted at build/install time.
- Dependencies: Consumed by EGL loader/ICD discovery flow (especially GLVND-style setups).
- Integration role: Packaging/install artifact that connects runtime loader to Mesa EGL implementation.
- Risks: Wrong substitution/path breaks EGL discovery entirely.
- Study notes: Track where Meson/autotools fills `@library_path@` and where this file is installed.

## sources/graphics/mesa/src/egl/main/egl.def.in
- Purpose: Windows export-definition template listing exported EGL/interop symbols.
- Important symbols/configuration: stdcall exports with `@N` suffix for 32-bit ABI; cdecl interop exports (`MesaGLInteropEGL*`) without suffix.
- Dependencies: Windows linker/export pipeline; must align with implemented symbols in `eglapi.c`.
- Integration role: Ensures stable external ABI and symbol visibility on Windows builds.
- Risks: Mismatch between exported names/calling convention and implementation causes runtime link failures.
- Study notes: Compare with generated `.def` and 32-bit vs 64-bit behavior.

## sources/graphics/mesa/src/egl/main/eglapi.c
- Purpose: Main public EGL API layer: validates handles/state, manages locking/error semantics, dispatches to driver vtable.
- Important symbols/configuration: `RETURN_EGL_*` macros; `_EGL_CHECK_*`; `egl_relax` lock-drop pattern; `_eglLockDisplay/_eglUnlockDisplay`; extension/API string builders; `eglGetProcAddress` table via `eglentrypoint.h`.
- Dependencies: Core modules (`egldisplay`, `eglcontext`, `eglsurface`, `eglsync`, `eglimage`, `egldevice`, `eglcurrent`), global state, driver hooks (`_eglDriver`), GLAPI fallback.
- Integration role: Central orchestration point between app-facing EGL ABI and backend driver implementation.
- Risks: Concurrency correctness (BDL + terminate rwlock + relaxed sections), error-code fidelity vs spec, platform-specific native handle fixups (X11/XCB pointer/value conversions), extension gating drift.
- Study notes: Follow common call pattern: lock display -> validate -> optional `egl_relax` -> driver call -> link/unlink resource -> unified return/error path.

## sources/graphics/mesa/src/egl/main/eglarray.c
- Purpose: Small dynamic pointer-array utility used by EGL core containers.
- Important symbols/configuration: `_eglCreateArray`, `_eglGrowArray` (doubling), append/erase/find/filter/flatten helpers.
- Dependencies: `egllog` for debug logging on allocation failure.
- Integration role: Backing store for config/resource lists and filtered/sorted selection workflows.
- Risks: No internal bounds checks in `_eglEraseArray` (caller must validate index); not thread-safe by itself.
- Study notes: `_eglFilterArray` can early-stop when output buffer fills, so “count” semantics depend on whether buffer is provided.

## sources/graphics/mesa/src/egl/main/eglarray.h
- Purpose: Interface and struct definition for `_EGLArray`.
- Important symbols/configuration: `_EGLArrayForEach` callback type; inline `_eglGetArraySize`.
- Dependencies: `egltypedefs.h`.
- Integration role: Shared utility ABI within EGL main code.
- Risks: Exposes raw internals (`Elements`, `Size`), so callers can bypass invariants.
- Study notes: Treat as lightweight internal container, not a general-purpose safe collection.

## sources/graphics/mesa/src/egl/main/eglconfig.c
- Purpose: EGLConfig lifecycle, validation, matching, selection, and fallback query logic.
- Important symbols/configuration: `_eglValidationTable` (type/criterion/default per attribute), `_eglValidateConfig`, `_eglMatchConfig`, `_eglParseConfigAttribList`, `_eglCompareConfigs`, `_eglChooseConfig`, `_eglGetConfigAttrib`, `_eglGetConfigs`.
- Dependencies: `_EGLArray` utilities, display/extensions state, debug printer.
- Integration role: Implements spec-critical `eglChooseConfig` and config query behavior when driver doesn’t override.
- Risks: Validation table and `_EGLConfig` mapping must stay synchronized; sort/match behavior changes can silently alter app-selected formats.
- Study notes: Understand two phases: parse criteria config (with defaults/`EGL_DONT_CARE`) then filter+sort against display configs.

## sources/graphics/mesa/src/egl/main/eglconfig.h
- Purpose: `_EGLConfig` structure and key<->field mapping helpers.
- Important symbols/configuration: `_eglOffsetOfConfig`, `_eglSetConfigKey`, `_eglGetConfigKey`; full list of core/extension config fields.
- Dependencies: `egltypedefs.h`; assumes table sync with `eglconfig.c`.
- Integration role: Canonical internal representation for config attributes across parser/validator/sorter.
- Risks: Adding/removing fields without updating mapping/comments causes hard-to-debug misreads.
- Study notes: The `offsetof`-based map is the contract between generic attribute logic and struct layout.

## sources/graphics/mesa/src/egl/main/eglconfigdebug.c
- Purpose: Debug-only human-readable dump of EGLConfig sets and chosen ordering.
- Important symbols/configuration: `eglPrintConfigDebug`, `_printHeaderFormat`, `_eglPrintConfig`; `CONFIG_DEBUG_MSG_MAX`.
- Dependencies: `egllog`, `_EGLDisplay` config array, config fields.
- Integration role: Diagnostics path used by `eglChooseConfig`/`eglGetConfigs` in debug logging mode.
- Risks: Output format assumptions (X visual type labels) may mislead on non-X11 platforms.
- Study notes: Helps verify selection ordering and why a config was chosen.

## sources/graphics/mesa/src/egl/main/eglconfigdebug.h
- Purpose: Declaration for config debug dump utility.
- Important symbols/configuration: `eglPrintConfigDebug(...)`.
- Dependencies: EGL typedefs and display/config types.
- Integration role: Optional debug support boundary.
- Risks: None major; mostly straightforward declaration surface.
- Study notes: Use when tracing config selection regressions.

## sources/graphics/mesa/src/egl/main/eglcontext.c
- Purpose: Context attribute parsing/validation, context initialization/query, and thread/surface binding logic.
- Important symbols/configuration: `_eglParseContextAttribList`, `_eglInitContext`, `_eglQueryContext`, `_eglBindContext`, `_eglCheckMakeCurrent`; extensive extension/version-specific rules.
- Dependencies: display extensions/version, current-thread state, surface/config modules.
- Integration role: Enforces EGL/KHR/EXT context creation semantics before driver context creation/binding.
- Risks: Spec corner cases (robustness/no-error/profile/version combinations), cross-thread bind checks, share-context compatibility.
- Study notes: This file is policy-heavy; most context creation failures originate in these validations.

## sources/graphics/mesa/src/egl/main/eglcontext.h
- Purpose: `_EGLContext` definition plus inline link/lookup/refcount helpers.
- Important symbols/configuration: context fields (`ClientAPI`, versions, flags, profile, reset strategy, no-error, protected), `_eglLookupContext`, `_eglGetContextHandle`.
- Dependencies: display/resource infrastructure.
- Integration role: Base class contract for driver contexts and core context lifecycle.
- Risks: Handle validity depends on resource link state; stale handles must be rejected via `_eglCheckResource`.
- Study notes: Read alongside `_EGLResource` APIs in `egldisplay.c/h`.

## sources/graphics/mesa/src/egl/main/eglcurrent.c
- Purpose: Per-thread EGL state (TLS), error storage/reporting, and debug callback dispatch.
- Important symbols/configuration: thread-local `_egl_TLS`; `_eglGetCurrentThread`; `_eglError`; `_eglDebugReport`; `LastError` semantics for `eglGetError`.
- Dependencies: global debug callback state in `_eglGlobal`, logging.
- Integration role: Centralizes EGL error model and thread context tracking.
- Risks: Error/report ordering is subtle; debug callback and last-error path both run for error types.
- Study notes: `eglGetError` clears `LastError`; any code path that sets errors must route through this layer.

## sources/graphics/mesa/src/egl/main/eglcurrent.h
- Purpose: Thread-info struct/definitions and current/error API declarations.
- Important symbols/configuration: `_EGL_API_ALL_BITS`; `_EGLThreadInfo`; `_eglIsApiValid` compile-time API gating.
- Dependencies: build flags (`HAVE_OPENGL`, GLES, Android detection).
- Integration role: Shared interface for thread-current API state across EGL core.
- Risks: Build-time feature macros directly change which APIs are accepted by `eglBindAPI`.
- Study notes: Default API is GLES per spec and initialized in `eglcurrent.c`.

## sources/graphics/mesa/src/egl/main/egldefines.h
- Purpose: Internal constants for EGL core.
- Important symbols/configuration: `_EGL_MAX_EXTENSIONS_LEN`, pbuffer conservative defaults, `_EGL_VENDOR_STRING`.
- Dependencies: Used by display/version string construction and surface defaults.
- Integration role: Shared constants baseline across EGL main.
- Risks: Fixed extension-string cap can truncate if extension set grows unexpectedly.
- Study notes: Keep an eye on `_EGL_MAX_EXTENSIONS_LEN` vs extension expansion over time.

## sources/graphics/mesa/src/egl/main/egldevice.c
- Purpose: EGLDevice discovery, list management, capability checks, and EXT query implementations.
- Important symbols/configuration: static software device `_eglSoftwareDevice`; DRM device add/refresh logic; `_eglQueryDevicesEXT`, `_eglQueryDeviceStringEXT`, `_eglQueryDeviceBinaryEXT`.
- Dependencies: global device list, optional libdrm, driver `QueryDeviceInfo`.
- Integration role: Backend for `EGL_EXT_device_*` and platform-device display creation paths.
- Risks: Conditional behavior by build flags (`HAVE_LIBDRM`, `HAVE_SWRAST`), device list refresh races if lock discipline changes, persistent-ID/query-name rely on driver support.
- Study notes: Software device is always first; non-software devices are prioritized in enumeration output.

## sources/graphics/mesa/src/egl/main/egldevice.h
- Purpose: Device API declarations and extension capability enum.
- Important symbols/configuration: `_EGLDeviceExtension`, `_eglLookupDevice`, `_eglDeviceSupports`, query/refresh prototypes.
- Dependencies: optional DRM headers and core typedefs.
- Integration role: Public internal interface used by display and API layers for device-based operations.
- Risks: `_eglLookupDevice` validity depends on global list membership check.
- Study notes: Helpful map for which queries are implemented in `egldevice.c`.

## sources/graphics/mesa/src/egl/main/egldispatchstubs.c
- Purpose: GLVND/libEGL dispatch stub plumbing: map function names to dispatch slots and fetch vendor entrypoints at runtime.
- Important symbols/configuration: `__EGL_DISPATCH_FUNC_INDICES`, `FindProcIndex`, `__eglDispatchFetchByDisplay/ByDevice/ByCurrent`, `FetchVendorFunc`.
- Dependencies: generated stub data (`g_egldispatchstubs.h`), libeglabi exports table, `_eglError`.
- Integration role: Multi-vendor dispatch layer when Mesa is used with GLVND.
- Risks: Name/index mismatches or missing dispatch indices cause null fetch and EGL errors; vendor-last tracking failure path is explicit.
- Study notes: This is glue code; behavior depends heavily on generated tables not shown here.

## sources/graphics/mesa/src/egl/main/egldispatchstubs.h
- Purpose: Declarations for generated dispatch symbols and fetch helpers.
- Important symbols/configuration: `__EGL_DISPATCH_FUNC_NAMES`, `__EGL_DISPATCH_FUNCS`, initialization/set-index APIs.
- Dependencies: `glvnd/libeglabi.h`.
- Integration role: Interface between generated EGL stubs and runtime dispatch implementation.
- Risks: ABI assumptions with GLVND headers must stay aligned.
- Study notes: Used only in GLVND dispatch configuration path.

## sources/graphics/mesa/src/egl/main/egldisplay.c
- Purpose: Display object management, native platform detection, display lookup/creation, resource list lifecycle, and platform-specific `eglGetPlatformDisplay` backends.
- Important symbols/configuration: `_eglGetNativePlatform*`; `_eglFindDisplay`; `_eglReleaseDisplayResources`; `_eglInitResource/_eglLinkResource/_eglUnlinkResource`; `_eglGet*Display` per platform.
- Dependencies: global display/device lists, platform headers (X11/XCB/Wayland/GBM/Windows/Android), sync/context/surface/image modules.
- Integration role: Core owner of `_EGLDisplay` objects and resource ownership/refcount model.
- Risks: Platform autodetection heuristics (`_eglPointerIsDereferenceable` + first-pointer checks), strict attribute-list identity semantics in `_eglFindDisplay`, resource cleanup correctness during terminate/exit.
- Study notes: Understand lock contract: display mutex protects resource lists; terminate rwlock coordinates with concurrent API calls.

## sources/graphics/mesa/src/egl/main/egldisplay.h
- Purpose: Definitions for `_EGLDisplay`, `_EGLResource`, extension flags, platform/resource enums, and display/resource helper APIs.
- Important symbols/configuration: big display lock + terminate rwlock design notes; `Options` (`Zink`, software, attrs, fd); extension bitfield struct; `_eglNumAttribs`.
- Dependencies: rwlock/mutex utilities and shared typedefs.
- Integration role: Primary structural contract used across EGL core and drivers.
- Risks: Large extension struct must stay alphabetically/semantically synced with string construction and feature checks.
- Study notes: Comments document threading model rationale; important for any concurrency changes.

## sources/graphics/mesa/src/egl/main/egldriver.h
- Purpose: Driver vtable contract between EGL core and backend implementation.
- Important symbols/configuration: `_egl_driver` function pointers for init/context/surface/sync/image/device query/interop/compression/blob cache; typecast helper macros.
- Dependencies: all major EGL object types and optional Wayland/interop structures.
- Integration role: ABI-like internal interface through which `eglapi.c` delegates actual rendering-system operations.
- Risks: Missing/NULL hooks require careful fallback checks; signature drift breaks backend compatibility.
- Study notes: When tracing behavior, map each API entrypoint in `eglapi.c` to its corresponding vtable call.

## sources/graphics/mesa/src/egl/main/eglentrypoint.h
- Purpose: Canonical entrypoint list used to build `eglGetProcAddress` function table.
- Important symbols/configuration: `EGL_ENTRYPOINT` and `EGL_ENTRYPOINT2` usage; alphabetical organization; conditional Wayland entries.
- Dependencies: Included by `eglapi.c`; compile-time feature macros gate entries.
- Integration role: Single source of truth for exported/queryable EGL function names.
- Risks: Out-of-sync with implemented functions/export definitions leads to missing proc addresses.
- Study notes: Also bridges alias names to nonstandard symbol names (GL interop mapping).

## sources/graphics/mesa/src/egl/main/eglglobals.c
- Purpose: Defines global EGL state (`_eglGlobal`), client/platform extension strings, at-exit teardown registration, pointer dereferenceability helper.
- Important symbols/configuration: `_eglGlobal` initialization (mutex, display/device lists, debug defaults, extension strings), `_eglRegisterAtExit`, `_eglPointerIsDereferenceable`.
- Dependencies: device/display finalizers, OS/page-size and optional `mincore`.
- Integration role: Process-wide coordination point for lists, debugging configuration, extension exposure.
- Risks: Platform-dependent pointer probe fallback can be heuristic (`addr >= page_size` when no `mincore`), global extension strings differ with `USE_LIBGLVND`.
- Study notes: Extension string composition here determines `EGL_NO_DISPLAY` client/platform extension reporting behavior.

