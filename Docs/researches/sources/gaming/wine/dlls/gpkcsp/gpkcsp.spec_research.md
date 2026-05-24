# Research: sources/gaming/wine/dlls/gpkcsp/gpkcsp.spec

Source group: `group-018868-9f905f769f97`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/gpkcsp/Makefile.in`

**Purpose**
- Declares build metadata for Wine’s `gpkcsp.dll` module.

**Important symbols/configuration**
- `MODULE = gpkcsp.dll`: names the produced DLL.
- `EXTRADLLFLAGS = -Wb,--prefer-native`: sets Wine build flag to prefer loading a native Windows `gpkcsp.dll` when available, before Wine’s builtin implementation.

**Dependencies**
- Implicitly depends on Wine’s DLL build system (`Makefile.in` conventions and `-Wb` Wine build flags).
- No explicit source/object lists are shown in this snippet.

**Integration role**
- Controls loader behavior for this DLL at runtime; strongly suggests compatibility-oriented passthrough behavior rather than full builtin functionality.

**Risks**
- If native DLL is missing, behavior falls back to builtin; if builtin is incomplete, callers may fail.
- Native-preference can introduce environment-dependent behavior across systems.

**Study notes**
- To assess real behavior, pair this with the `.spec` exports and any C implementation files in the same directory.


## `sources/gaming/wine/dlls/gpkcsp/gpkcsp.spec`

**Purpose**
- Defines exported entry points for `gpkcsp.dll` and their implementation status in Wine.

**Important symbols/configuration**
- CryptoAPI provider-style exports are all marked `stub`:
  - `CPAcquireContext`, `CPCreateHash`, `CPEncrypt`, `CPDecrypt`, `CPSignHash`, `CPVerifySignature`, etc.
- Private stdcall exports:
  - `DllMain(ptr long ptr)`
  - `DllRegisterServer()`
  - `DllUnregisterServer()`
- `-private` indicates these exports are not public API surface for normal consumers.

**Dependencies**
- Depends on Wine spec/loader machinery for generating export tables.
- Functional dependency on unimplemented CryptoAPI provider logic (currently absent, indicated by stubs).

**Integration role**
- Presents the expected DLL export surface so apps can resolve symbols, but actual cryptographic provider operations are non-functional in builtin Wine due to stubs.
- Likely intended to satisfy loader/link expectations and defer to native DLL when available (`--prefer-native` from `Makefile.in`).

**Risks**
- Runtime failures or degraded functionality when software requires working CSP operations.
- Potentially silent compatibility gaps if apps only fail under specific crypto flows.

**Study notes**
- High-priority follow-up: check stub handlers/logging behavior (return codes like `NTE_BAD_*` vs generic failure).
- Compare against native Windows `gpkcsp.dll` export/behavior expectations for targeted app compatibility.

