# Research: sources/gaming/wine/dlls/mapistub/mapistub.spec

Source group: `group-018992-77e7a31ba900`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/mapistub/Makefile.in`
- **Purpose:** Build definition for `mapistub.dll`, a very small DLL module configured in Wine’s `dlls/mapistub` tree.
- **Important configuration:** `MODULE = mapistub.dll` names the output binary; `EXTRADLLFLAGS = -Wb,--prefer-native` asks Wine’s build/wrapper layer to prefer a native Windows DLL when available.
- **Dependencies:** No direct source/object list is shown here; behavior is primarily driven by the `.spec` export table.
- **Integration role:** This file sets loader/build behavior for the module that exposes MAPI-related exports.
- **Risks:** `--prefer-native` can create environment-dependent behavior differences (native vs Wine implementation), making debugging/repro less deterministic.
- **Study notes:** Check how Wine’s `-Wb,--prefer-native` is handled in other stub/forwarder DLLs to understand fallback and override precedence.

### `sources/gaming/wine/dlls/mapistub/mapistub.spec`
- **Purpose:** Export map for `mapistub.dll`; mostly a compatibility surface that forwards many APIs to `mapi32` (plus a few to `kernel32`/`shlwapi`) and leaves many others as `stub`.
- **Important symbols/configuration:** 
  - Mixed export styles: ordinal exports, decorated stdcall names (e.g., `@20`), undecorated aliases, and a `-private` export (`DllCanUnloadNow`).
  - Large forwarder set to `mapi32.*` (Simple MAPI, utility/property helpers, FT time math wrappers, Unicode helpers).
  - Selected forwarders to `kernel32` (`MultiByteToWideChar`, `WideCharToMultiByte`, `IsBadStringPtrW`) and `shlwapi` (`StrChrA`, `StrRChrA`, `StrStrA`).
  - Many unimplemented `stub` entries across wizard/form/TNEF/RTF/IMsg/CMC/BMAPI/notification/provider functions.
- **Dependencies:** `mapi32`, `kernel32`, and `shlwapi` at runtime for forwarded entrypoints.
- **Integration role:** Defines ABI compatibility for apps expecting `mapistub.dll` exports while delegating implemented behavior to other DLLs.
- **Risks:** High functional gap from numerous stubs; callers may load successfully but fail at runtime on less-common MAPI paths. ABI correctness is sensitive due to dual decorated/undecorated exports and stdcall signatures.
- **Study notes:** Prioritize tracing which stubs are hit by target apps; categorize coverage by API family (Simple MAPI vs Extended/utility) to guide implementation/testing order.

