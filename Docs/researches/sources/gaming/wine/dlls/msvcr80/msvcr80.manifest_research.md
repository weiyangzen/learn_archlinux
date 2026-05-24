# Research: sources/gaming/wine/dlls/msvcr80/msvcr80.manifest

Source group: `group-019171-263b1692cfea`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/msvcr80/Makefile.in`
- **Purpose:** Build recipe for Wine’s `msvcr80.dll` (MSVC 2005 CRT compatibility layer), reusing shared CRT sources from `../msvcrt`.
- **Important symbols/config:**
  - `MODULE = msvcr80.dll`, `IMPORTLIB = msvcr80`
  - `EXTRADEFS = -D_CRTIMP=`: neutralizes/controls CRT import decoration at compile time.
  - `IMPORTS = $(MUSL_PE_LIBS) ntdll`
  - `DELAYIMPORTS = advapi32 user32` (late-bound Windows deps)
  - `PARENTSRC = ../msvcrt` indicates heavy code sharing.
  - `SOURCES` spans CRT domains: startup (`crt_*main.c`), exceptions (`except_*`), locale, IO, heap, math, threading, etc.
- **Dependencies:** Wine build system macros, shared CRT implementation under `dlls/msvcrt`, and runtime linkage to ntdll + delayed user32/advapi32.
- **Integration role:** Declares how `msvcr80` is assembled from common CRT components and architecture-specific exception code.
- **Risks:** Broad source list means ABI/behavior regressions can arise from shared `msvcrt` changes; delayed imports can hide runtime failures until specific code paths execute.
- **Study notes:** Track which listed files are `msvcr80`-specific vs inherited behavior from `PARENTSRC`; exception files are split per architecture and likely critical for C++ EH correctness.

## `sources/gaming/wine/dlls/msvcr80/msvcr80.manifest`
- **Purpose:** Side-by-side (WinSxS-style) assembly manifest for VC80 CRT.
- **Important symbols/config:**
  - `assemblyIdentity`: `name="Microsoft.VC80.CRT"`, `version="8.0.50727.9672"`, `publicKeyToken="1fc8b3b9a1e18e3b"`.
  - Declares files: `msvcr80.dll`, `msvcp80.dll`, `msvcm80.dll`.
- **Dependencies:** Consumers expecting VC80 assembly identity and companion C++ runtime DLLs.
- **Integration role:** Enables loader/app compatibility checks tied to the VC80 CRT assembly name/version/token.
- **Risks:** Identity/version drift can break app binding expectations; manifest implies coupling with `msvcp80`/`msvcm80` presence.
- **Study notes:** `processorArchitecture=""` is intentionally generic in this file; confirm how Wine resolves architecture at packaging/load time.

## `sources/gaming/wine/dlls/msvcr80/msvcr80.rc`
- **Purpose:** Resource script embedding the manifest into the DLL resources.
- **Important symbols/config:**
  - `/* @makedep: msvcr80.manifest */` declares build dependency.
  - `WINE_MANIFEST 24 msvcr80.manifest` embeds manifest as resource type/id used by Wine tooling.
- **Dependencies:** `msvcr80.manifest` and Wine resource build pipeline.
- **Integration role:** Connects XML manifest to the produced PE resource section so runtime sees assembly metadata.
- **Risks:** Incorrect resource id/type or missing makedep would cause stale/missing manifest embedding.
- **Study notes:** Keep manifest/rc coupled during edits; this file is minimal but essential for SxS identity behavior.

## `sources/gaming/wine/dlls/msvcr80/msvcr80.spec`
- **Purpose:** Export definition surface for `msvcr80.dll`, mapping decorated/undecorated symbols to Wine implementations and marking stubs.
- **Important symbols/config:**
  - Massive ABI table with per-arch calling conventions (`cdecl`, `thiscall`, `stdcall`, `varargs`) and `-arch=` filters (`i386`, `win64`, `arm`, etc.).
  - C++ runtime/EH/RTTI exports: `__CxxFrameHandler*`, `type_info`, `exception`, `bad_cast`, `bad_typeid`, `operator new/delete`.
  - Standard CRT exports (stdio, string, locale, process, filesystem, math, wchar/mbcs families).
  - Forwarders/aliases to other modules or symbols (e.g., `kernel32.GetCurrentThreadId`, aliases like `_getc_nolock -> _fgetc_nolock`).
  - Many explicit `@ stub` entries indicate unimplemented/placeholder APIs.
  - `@ extern` entries expose global CRT state variables (`__argc`, `_environ`, `_timezone`, etc.).
- **Dependencies:** Underlying implementations in listed C sources (plus shared `msvcrt` code), Wine loader/export machinery, and some kernel32 forwarding.
- **Integration role:** Defines the compatibility contract apps link/load against; this is the central ABI truth for Wine’s VC80 CRT behavior.
- **Risks:**
  - Large stub surface can cause runtime failures in apps hitting unimplemented paths.
  - Arch-specific signature mismatches are high-risk (EH and C++ name-mangled symbols especially).
  - Global state exports must remain layout/semantics-compatible with Windows CRT expectations.
- **Study notes:**
  - Prioritize EH/RTTI, allocator, and startup exports when validating compatibility.
  - Separate “implemented alias/forwarded” vs “stub” symbols to estimate practical completeness.
  - Pay attention to duplicate-looking decorated names across architectures; they are intentional ABI variants.

