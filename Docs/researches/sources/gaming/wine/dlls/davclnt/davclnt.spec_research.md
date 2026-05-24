# Research: sources/gaming/wine/dlls/davclnt/davclnt.spec

Source group: `group-018708-f53e507ca2ed`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/davclnt/Makefile.in`
- **Purpose:** Defines the Wine build unit for `davclnt.dll`.
- **Important config/symbols:**
  - `MODULE = davclnt.dll`
  - `EXTRADLLFLAGS = -Wb,--prefer-native`
  - `SOURCES = main.c`
- **Dependencies:** Wine build system (`Makefile.in` conventions, winebuild flags).
- **Integration role:** Registers this DLL as a Wine module with a single C implementation file.
- **Risks/implications:** `--prefer-native` means deployments may prioritize native Windows `davclnt.dll`, so builtin behavior may be bypassed in mixed setups.
- **Study notes:** Verify how `--prefer-native` affects runtime selection in this repo’s Wine config paths.

### FILE: `sources/gaming/wine/dlls/davclnt/davclnt.spec`
- **Purpose:** Declares exported entry points and calling conventions for `davclnt.dll`.
- **Important symbols/configuration:**
  - Many exports are `stub` (unimplemented), including `DavCancelConnectionsToServer`, `DavGetDiskSpaceUsage`, and all `NP*` provider APIs.
  - Implemented/declared callable exports:  
    - `DavRegisterAuthCallback(ptr long)`  
    - `DavUnregisterAuthCallback(long)`
  - Private exports: `DllCanUnloadNow`, `DllMain`; plus stubbed `DllGetClassObject`.
- **Dependencies:** Wine spec/PE export generation pipeline; ABI contract with callers expecting Win32 WebDAV and network provider APIs.
- **Integration role:** Defines ABI surface even when implementation is partial; allows binaries to link/load against expected function names.
- **Risks/implications:** Heavy stub coverage means broad functional gaps; callers may load successfully but fail at runtime with unimplemented paths.
- **Study notes:** Map which stubbed exports are actually invoked by target apps/games to prioritize implementation.

### FILE: `sources/gaming/wine/dlls/davclnt/main.c`
- **Purpose:** Minimal implementation of WebDAV auth callback registration API.
- **Important symbols/configuration:**
  - `WINE_DEFAULT_DEBUG_CHANNEL(davclnt)`
  - `DavRegisterAuthCallback(PFNDAVAUTHCALLBACK cb, ULONG version)` logs `FIXME`, returns constant `0xdeadbeef`.
  - `DavUnregisterAuthCallback(OPAQUE_HANDLE handle)` logs `FIXME`, no state/action.
- **Dependencies:**
  - Headers: `windef.h`, `winbase.h`, `davclnt.h`, `wine/debug.h`
  - Types: `OPAQUE_HANDLE`, `PFNDAVAUTHCALLBACK`, `ULONG`
- **Integration role:** Provides concrete bodies for the two non-stub auth callback exports from `.spec`, enough for load/link compatibility.
- **Risks/implications:**
  - Fake constant handle is non-unique and not tied to callback lifecycle.
  - Callback pointer/version are ignored; no real auth callback mechanism exists.
  - Can mask missing behavior until deeper runtime paths fail.
- **Study notes:** Next useful checks are callsites for `DavRegisterAuthCallback` and expectations around handle validity/unregister semantics.

