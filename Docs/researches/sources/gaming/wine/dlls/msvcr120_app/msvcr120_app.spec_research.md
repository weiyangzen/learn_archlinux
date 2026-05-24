# Research: sources/gaming/wine/dlls/msvcr120_app/msvcr120_app.spec

Source group: `group-019166-4f5b90b3f351`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/msvcr120_app/Makefile.in`
- **Purpose:** Declares a Wine DLL module named `msvcr120_app.dll`.
- **Important symbols/configuration:** Single build variable: `MODULE = msvcr120_app.dll`.
- **Dependencies:** Implicitly depends on Wine’s DLL build pipeline and the matching `.spec` export file for symbol surface.
- **Integration role:** Acts as the build-system entry point that turns this directory into the `msvcr120_app` runtime shim.
- **Risks:** No explicit extra config here; behavior is entirely driven by `msvcr120_app.spec`, so mistakes there are not guarded at Makefile level.
- **Study notes:** Treat this file as identity metadata; all functional analysis belongs to the spec.

### `sources/gaming/wine/dlls/msvcr120_app/msvcr120_app.spec`
- **Purpose:** Defines the exported ABI for `msvcr120_app.dll`, largely as forwarders to `msvcr120.dll` plus many explicit stubs.
- **Important symbols/configuration:**  
- Export entries use Wine spec directives (`@ cdecl`, `thiscall`, `stdcall`, `varargs`, `extern`, `stub`) with `-arch=` filters (`arm`, `i386`, `win64`, etc.).
- Major export families include: Concurrency Runtime (`SchedulerPolicy`, `CurrentScheduler`, locks/events/task collections), C++ exception/RTTI (`exception`, `bad_cast`, `bad_typeid`, `type_info`, `__Cxx*`, `__RT*`), allocation operators (`??2`, `??3`, `_U`, `_V`), and broad C/C99 CRT (`stdio`, `string`, `wchar`, locale, math, time, file I/O).
- Flags like `-norelay` and `-private` indicate tracing/visibility behavior for selected exports.
- **Dependencies:** Heavy runtime dependency on `msvcr120` via forwarders (`... msvcr120.<symbol>`). Also depends on Wine loader honoring mangled C++ names and per-arch calling conventions.
- **Integration role:** Serves as an ABI-compatibility shim for apps expecting `msvcr120_app` exports, reusing `msvcr120` implementations where possible and preserving link/load compatibility even when behavior is stubbed.
- **Risks:**  
- Large `stub` surface means many APIs may load successfully but fail functionally at runtime.
- C++ mangled-name forwarders are fragile across ABI/signature mismatches.
- Architecture-conditional exports can diverge in behavior/coverage.
- Forwarding critical Concurrency/exception internals to another DLL can expose subtle semantic mismatches.
- **Study notes:**  
- For gap analysis, prioritize counting and categorizing `@ stub` entries by subsystem (Concurrency, CRT I/O, complex math, exception plumbing).
- Validate that high-usage app paths (I/O, threading, exceptions) are non-stubbed on the target architecture.
- If debugging app crashes, first confirm whether the called symbol is forwarded vs stubbed in this spec.

