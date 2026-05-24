# Research: sources/graphics/mesa/src/gallium/frontends/mediafoundation/wppconfig/rev1/km-stordefault.tpl

Source group: `group-021194-c98f746aebcb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [control.tpl](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/frontends/mediafoundation/wppconfig/rev1/control.tpl)
- **Purpose:** Core WPP control-model expansion template; turns `WPP_CONTROL_GUIDS` declarations into enums, GUID constants, bit IDs, and global control block wiring.
- **Important symbols/config:** `WPP_DEFINE_CONTROL_GUID`, `WPP_DEFINE_BIT`, `WPP_CTL_NAMES`, `WPP_BIT_*`, `WPP_FLAG_LEN`, `WPP_CB`, `WPP_LEVEL_ENABLED`, `WPP_FLAG_ENABLED`, `MAX_NUMBER_OF_ETW_FLAGS`.
- **Dependencies:** Requires Windows types/APIs (`GUID`, `TRACEHANDLE`, `WPP_TRACE_CONTROL_BLOCK`) from mode-specific headers; expects `WPP_CONTROL_GUIDS` or `WPP_DEFAULT_CONTROL_GUID`.
- **Integration role:** Shared by UM/KM templates to create per-provider enable/level/flag plumbing consumed by generated trace-call macros.
- **Risks/study notes:** Heavy macro metaprogramming; flag-count assumptions (`<34`) and initializer sentinel tricks are brittle. Wrong GUID/bit definitions break all generated logging behavior.

### [defaultwpp.ini](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/frontends/mediafoundation/wppconfig/rev1/defaultwpp.ini)
- **Purpose:** Canonical WPP configuration grammar + default type/function catalog for TMF and manifest flows.
- **Important symbols/config:** `FUNC`, `USEPREFIX`, `PUBLIC_FILTER`, `DEFINE_SIMPLE_TYPE`, `DEFINE_CPLX_TYPE`, `DEFINE_FLAVOR`, `CUSTOM_TYPE`, `DEFINE_BUILTIN_LEVEL/KEYWORD`, `WPP_FLAGS(-lookfor:WPP_INIT_TRACING)`.
- **Dependencies:** Parsed by `tracewpp`; depends on helper macros/adapters existing in generated headers (`WPP_ADAPTER_*`, `WPP_LOG*`).
- **Integration role:** Defines trace function signatures and format-type semantics that drive generated TMH/macros across drivers/apps.
- **Risks/study notes:** Misconfigured format/type mappings cause runtime decode errors or manifest mismatches; manual `Id` usage needs `TRACERANGE` coordination.

### [header.tpl](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/frontends/mediafoundation/wppconfig/rev1/header.tpl)
- **Purpose:** Minimal shared header for “simple” generation path; defines per-file identity and logger query helper.
- **Important symbols/config:** `WPP_THIS_FILE`, `WPP_TRACE` (`TraceMessage` or `WmiTraceMessage`), `WPP_INLINE`, `WPP_SELECT_ANY`, `WppQueryLogger`.
- **Dependencies:** `windows.h`, `wmistr.h`, `evntrace.h`; kernel/user split via `WPP_KERNEL_MODE`.
- **Integration role:** Prep layer before `stdout.tpl`/`tracemacro.tpl`; gives generated code a way to resolve logger handle (`stdout` default).
- **Risks/study notes:** Broad `#pragma warning(disable:4201)` and dual-mode conditional paths can hide portability issues.

### [km-default.tpl](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/frontends/mediafoundation/wppconfig/rev1/km-default.tpl)
- **Purpose:** Kernel-mode aggregate template.
- **Important symbols/config:** Includes `km-header.tpl`, `control.tpl`, `tracemacro.tpl`, and optionally `km-init.tpl` when `WPP_INIT_TRACING` detected.
- **Dependencies:** All kernel WPP support templates.
- **Integration role:** Primary TMH scaffold for KM components.
- **Risks/study notes:** Behavior depends on include ordering and whether init macro is discovered at preprocess time.

### [km-header.tpl](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/frontends/mediafoundation/wppconfig/rev1/km-header.tpl)
- **Purpose:** Kernel-specific tracing type/API surface and control block definition.
- **Important symbols/config:** `WPP_TRACE_API_SUITE`, function pointers (`pfnWppTraceMessage`, `pfnEtwRegisterClassicProvider`, etc.), `WPP_TRACE_CONTROL_BLOCK`, `WPP_CLEANUP`, recorder macros.
- **Dependencies:** `evntrace.h`, `wmistr.h`, kernel APIs (`MmGetSystemRoutineAddress`, `Rtl*`, ETW/WMI callbacks).
- **Integration role:** Supplies runtime function indirection and state container used by `km-init.tpl` and `tracemacro.tpl`.
- **Risks/study notes:** Runtime API probing by OS version is fragile; global function-pointer state must be initialized exactly once.

### [km-init.tpl](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/frontends/mediafoundation/wppconfig/rev1/km-init.tpl)
- **Purpose:** Kernel registration/enable/cleanup implementation for classic ETW/WMI providers.
- **Important symbols/config:** `WPP_INIT_TRACING`, `WppLoadTracingSupport`, `WppTraceCallback`, `WppClassicProviderCallback`, `WppInitKm`, `WppCleanupKm`, optional `WPP_GLOBALLOGGER`, recorder hooks.
- **Dependencies:** `ntddk.h`, WMI IRP minor codes, ETW classic provider APIs.
- **Integration role:** Operational lifecycle backend for generated KM trace macros.
- **Risks/study notes:** Multiple legacy paths (XP WMI vs Vista+ ETW classic); callback correctness is critical. Global logger registry parsing adds operational complexity.

### [km-stordefault.tpl](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/frontends/mediafoundation/wppconfig/rev1/km-stordefault.tpl)
- **Purpose:** Storage-stack flavored KM aggregate template.
- **Important symbols/config:** Includes `km-StorHeader.tpl`, `control.tpl`, `tracemacro.tpl`, optional `km-StorInit.tpl`.
- **Dependencies:** Storport-specific header/init templates.
- **Integration role:** Alternate scaffold for storage miniport/Storport tracing integration.
- **Risks/study notes:** Template include names use mixed case; portability depends on filesystem case-sensitivity and tool behavior.

### [km-storheader.tpl](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/frontends/mediafoundation/wppconfig/rev1/km-storheader.tpl)
- **Purpose:** Storport-oriented kernel header with local copies of ETW/WMI constants and types.
- **Important symbols/config:** `WPP_TRACE`=`StorWmiTraceMessage`, borrowed `TRACE_INFORMATION_CLASS`, `WPP_TRACE_CONTROL_BLOCK`, `WppQueryLogger` via `StorWmiQueryTraceInformation`.
- **Dependencies:** `stortrce.h`, Storport helper routines (`StorRtlInitUnicodeString`, `Stor*` memory/query APIs).
- **Integration role:** Replaces generic KM header for storage drivers where standard kernel headers/APIs differ.
- **Risks/study notes:** Duplicated/borrowed definitions can drift from platform headers; explicitly forbids `ENABLE_WPP_RECORDER`.

### [km-storinit.tpl](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/frontends/mediafoundation/wppconfig/rev1/km-storinit.tpl)
- **Purpose:** Storport-specific trace initialization/callback/cleanup.
- **Important symbols/config:** `WppTraceCallback`, `WppInitKm(DriverObject, InitInfo)`, `WppCleanupKm(TraceContext)`, `StorInitTracing`, `StorIoWMIRegistrationControl`.
- **Dependencies:** Storport runtime and WMI callback semantics; `InitInfo` expected as `STORAGE_TRACE_INIT_INFO`.
- **Integration role:** Storage analog of `km-init.tpl`, with Stor* API replacements and no recorder path.
- **Risks/study notes:** Success depends on `StorInitTracing` and correct `TraceContext`; fewer compatibility branches than generic KM but still legacy WMI-based.

### [km-w2k.tpl](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/frontends/mediafoundation/wppconfig/rev1/km-w2k.tpl)
- **Purpose:** Compatibility alias template.
- **Important symbols/config:** Sole action is `INCLUDE km-default.tpl`.
- **Dependencies:** `km-default.tpl`.
- **Integration role:** Preserves legacy template naming for builds expecting “w2k” file.
- **Risks/study notes:** Name suggests Win2K specificity, but content delegates entirely; semantics come from current default template.

### [km-wdfdefault.tpl](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/frontends/mediafoundation/wppconfig/rev1/km-wdfdefault.tpl)
- **Purpose:** WDF-named alias to kernel default template.
- **Important symbols/config:** Sole include of `km-default.tpl`.
- **Dependencies:** `km-default.tpl`.
- **Integration role:** Keeps WDF build scripts stable without separate implementation.
- **Risks/study notes:** No WDF-specific logic here; any required behavior must come from macros/config elsewhere.

### [manifest.tpl](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/frontends/mediafoundation/wppconfig/rev1/manifest.tpl)
- **Purpose:** XML emitter for manifest-based WPP providers, events, templates, maps, and localization string table.
- **Important symbols/config:** Iteration over `ControlGuids`, `TraceGuids`, `Messages`, `Templates`; emits `<provider>`, `<event>`, `<template>`, `<maps>`.
- **Dependencies:** `tracewpp -man` metadata model and schema namespaces for Windows event manifest format.
- **Integration role:** Generates installable instrumentation manifest consumed by MC/wevtutil/EventLog stack.
- **Risks/study notes:** Event/template ID stability is important for compatibility; malformed mapping/type metadata breaks decoder behavior.

### [mof.tpl](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/frontends/mediafoundation/wppconfig/rev1/mof.tpl)
- **Purpose:** Emits legacy MOF/TMF-style type/value metadata text.
- **Important symbols/config:** `#typev` entries per message, argument name + MOF type lines.
- **Dependencies:** Trace GUID/message model produced by tracewpp parsing.
- **Integration role:** Supports older trace decoding/tooling paths relying on MOF-like metadata.
- **Risks/study notes:** Legacy format; likely less relevant for modern manifest ETW but still required for backward compatibility workflows.

### [provider.tpl](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/frontends/mediafoundation/wppconfig/rev1/provider.tpl)
- **Purpose:** Header template for manifest-based provider logging using MC-generated `EventWrite*` APIs.
- **Important symbols/config:** `WPP_INIT/WPP_CLEANUP` macros, `WPP_ENABLED_<Provider>`, adapter macros (`WPP_ADAPTER_*`), `WPP_BINARY`, function remapping to `WPP_(CALL)`, per-message `WPP_CALL_*`.
- **Dependencies:** Generated MC header (`Manifest.HeaderFileName`), `MCGEN_EVENT_ENABLED`, EventRegister/EventUnregister symbols.
- **Integration role:** Modern path replacing TraceMessage marshalling with direct EventWrite wrappers while preserving WPP call style.
- **Risks/study notes:** Tight coupling to MC output naming and manifest prefix; mismatch breaks compilation or runtime event emission.

### [simple.tpl](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/frontends/mediafoundation/wppconfig/rev1/simple.tpl)
- **Purpose:** Lightweight non-init-heavy template for quick tracing setups.
- **Important symbols/config:** Includes `header.tpl`, `stdout.tpl`, `tracemacro.tpl`; defines no-op `WPP_INIT_TRACING`/`WPP_CLEANUP` if missing.
- **Dependencies:** Logger defaults from `stdout.tpl`.
- **Integration role:** Convenience path when projects do not manage explicit provider registration.
- **Risks/study notes:** Explicit warning in file: without overriding `WPP_ENABLED`/`WPP_LOGGER`, logs are effectively always-on to `stdout`.

### [stdout.tpl](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/frontends/mediafoundation/wppconfig/rev1/stdout.tpl)
- **Purpose:** Defines default logger accessor/enabled behavior for simple mode.
- **Important symbols/config:** `WPP_GET_LOGGER` -> `WppGetLogger()`, default `WPP_ENABLED()`/`WPP_LEVEL_ENABLED()` return `1`, per-function `WPP*_LOGGER` placeholders.
- **Dependencies:** `WppQueryLogger` from `header.tpl`.
- **Integration role:** Supplies fallback logger wiring so generated trace macros can compile/run without project customization.
- **Risks/study notes:** Aggressive defaults can create noisy logging and unexpected performance cost if not overridden.

### [tcharuniwpp.ini](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/frontends/mediafoundation/wppconfig/rev1/tcharuniwpp.ini)
- **Purpose:** Unicode/TCHAR variant of `defaultwpp.ini`.
- **Important symbols/config:** Swaps string flavor mappings: `%s`->wide (`WSTR`), `%S`->ANSI (`ASTR`), `%Z`->`PCUNICODE_STRING` (`USTR`), rest mirrors default catalog.
- **Dependencies:** Same tracewpp type system and adapter macros as default ini.
- **Integration role:** Lets TCHAR/UNICODE codebases keep expected printf-like semantics.
- **Risks/study notes:** Easy to misread if mixed with non-TCHAR config; format-string portability across modules becomes a review hotspot.

### [tracemacro.tpl](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/frontends/mediafoundation/wppconfig/rev1/tracemacro.tpl)
- **Purpose:** Main codegen engine for WPP call macros, marshalling helpers, annotations, and optional recorder dual-write logic.
- **Important symbols/config:** `WPP_SF_*` marshalling stubs, `WPP_CALL_*` per message, `WPP_ANNOTATE_*`, `WPP_LOG*` helpers, `WppBinary`, reorder macros, `ENABLE_WPP_RECORDER` branches.
- **Dependencies:** Expects `WPP_THIS_FILE`, logger/enabled macros, control structures from `control.tpl`, and type/message metadata from tracewpp parser.
- **Integration role:** Converts user trace invocations into concrete `TraceMessage`/recorder calls with argument packing and filtering checks.
- **Risks/study notes:** Densest macro surface in this set; debugging generated expansions can be difficult. Null-string handling toggles affect safety and message payload.

### [um-default.tpl](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/frontends/mediafoundation/wppconfig/rev1/um-default.tpl)
- **Purpose:** User-mode aggregate template.
- **Important symbols/config:** Includes `um-header.tpl`, `control.tpl`, `tracemacro.tpl`, optional `um-init.tpl`.
- **Dependencies:** UM support templates and Win32 ETW APIs.
- **Integration role:** Primary TMH scaffold for user-mode components.
- **Risks/study notes:** Dual behavior depends on whether initialization macros are discovered/generated.

### [um-header.tpl](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/frontends/mediafoundation/wppconfig/rev1/um-header.tpl)
- **Purpose:** User-mode tracing structures, legacy compatibility knobs, and API macro indirection.
- **Important symbols/config:** `WPP_TRACE_CONTROL_BLOCK` union (logger/forward ptr), `WPP_REGISTER_TRACE_GUIDS`, `WPP_GET_TRACE_ENABLE_LEVEL/FLAGS`, `WPP_CLEANUP` signature split via `WPP_MACRO_USE_KM_VERSION_FOR_UM`.
- **Dependencies:** `windows.h/windowscore.h`, `wmistr.h`, `evntrace.h`, optionally `sddl.h`.
- **Integration role:** Defines UM control state contract consumed by `um-init.tpl` and `tracemacro.tpl`.
- **Risks/study notes:** Contains legacy Win2K/Whistler forwarding semantics and macro-mode bifurcation for UMDF compatibility; easy integration footgun.

### [um-init.tpl](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/frontends/mediafoundation/wppconfig/rev1/um-init.tpl)
- **Purpose:** User-mode provider registration, callbacks, global logger support, and cleanup.
- **Important symbols/config:** `WPP_INIT_TRACING` overload machinery, `WppControlCallback`, `WppInitUm`, `WppCleanupUm`, `WPP_SET_FORWARD_PTR`, optional recorder start/stop.
- **Dependencies:** `RegisterTraceGuids`/`UnregisterTraceGuids` (legacy ETW APIs), registry APIs for global logger, optional UMDF KM-style compatibility.
- **Integration role:** Runtime backend for UM generated traces; initializes control blocks and hooks enable/disable callbacks.
- **Risks/study notes:** Uses legacy instrumentation APIs (explicitly suppressed warning); macro overload trick for deprecated signatures can confuse diagnostics.

### [um-w2k.tpl](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/frontends/mediafoundation/wppconfig/rev1/um-w2k.tpl)
- **Purpose:** Compatibility alias template for UM legacy naming.
- **Important symbols/config:** Sole include of `um-default.tpl`.
- **Dependencies:** `um-default.tpl`.
- **Integration role:** Keeps older build scripts/configs functioning without separate implementation.
- **Risks/study notes:** Despite `w2k` name, behavior is inherited from current UM default path, not a strict Win2K-only implementation.

