# Research: sources/gaming/wine/dlls/crtdll/Makefile.in

Source group: `group-018562-66770f320a98`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: [sources/gaming/wine/dlls/crtdll/Makefile.in](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/crtdll/Makefile.in)
- **Purpose:** Build definition for `crtdll.dll`, wiring this legacy CRT DLL to shared runtime sources under `../msvcrt`.
- **Important symbols/config:** `MODULE=crtdll.dll`; `EXTRADEFS=-D_CRTDLL -D_CRTIMP=`; `PARENTSRC=../msvcrt`; `IMPORTS=$(MUSL_PE_LIBS) ntdll`; `DELAYIMPORTS=advapi32 user32`.
- **Source surface:** Broad CRT coverage via modules like `file.c`, `heap.c`, `math.c`, `process.c`, `thread.c`, `time.c`, plus per-arch exception files (`except_arm*`, `except_i386.c`, `except_x86_64.c`).
- **Dependencies:** Hard dependency on `ntdll` and build-time/runtime coupling to `MUSL_PE_LIBS`; delayed dependency on `advapi32`/`user32`.
- **Integration role:** Acts as a compatibility-facing CRT build target while reusing msvcrt implementation code; likely keeps `crtdll` ABI while minimizing duplicated runtime logic.
- **Risks / study notes:** Cross-arch exception handling consistency is a key risk area; macro differences (`_CRTDLL`, empty `_CRTIMP`) can alter symbol visibility/behavior vs msvcrt; delayed imports imply late-failure paths worth tracing.

### FILE: [sources/gaming/wine/dlls/crtdll/crtdll.spec](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/crtdll/crtdll.spec)
- **Purpose:** Export map for `crtdll` ABI, with explicit note that this is an old CRT and functions are provided by `msvcrt`.
- **Important symbols/config:** Large export table with calling conventions (`cdecl`, `varargs`, `extern`, `stub`), architecture gates (`-arch=win32/win64/i386`), and return modifiers (`-ret64`), plus alias/forward entries (e.g., to `MSVCRT_*` or kernel32 APIs).
- **Dependency shape:** Heavy forwarding to `MSVCRT_*` data/functions; selective direct OS bindings (`kernel32.GetCurrentThread`, `GetCurrentThreadId`, `GetLogicalDrives`).
- **Integration role:** Primary ABI contract layer for legacy apps expecting `crtdll`; normalizes name decoration and architecture-specific signatures while reusing modern backend implementations.
- **Risks:** Stubbed exports (`@ stub ...`) indicate intentionally unimplemented behavior; signature/arch mismatches in spec can cause subtle ABI breakage; extensive forwarders increase coupling to msvcrt symbol stability.
- **Study notes:** Prioritize reviewing stubs and arch-conditional entries first; map `extern` data exports (e.g., `__argc`, `_timezone`, `_iob`) because CRT globals are common compatibility hotspots; verify varargs and alias targets for correctness during regression triage.

