# Research: sources/gaming/wine/dlls/sccbase/sccbase.spec

Source group: `group-019404-1025a74555e2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/sccbase/Makefile.in`

**Purpose**
Defines build metadata for Wine’s `sccbase.dll` module.

**Important symbols/configuration**
- `MODULE = sccbase.dll`: names the produced DLL.
- `EXTRADLLFLAGS = -Wb,--prefer-native`: instructs Wine build/wrapper tooling to prefer loading a native Windows implementation when available.

**Dependencies**
- Implicitly depends on Wine’s DLL build system and loader behavior for `--prefer-native`.
- No local source/object list is shown here, so functional exports are likely driven mainly by the `.spec` file.

**Integration role**
- Registers `sccbase` as a loadable Wine DLL while biasing runtime resolution toward native DLLs, which is common for partially implemented components.

**Risks**
- Prefer-native can create environment-dependent behavior: apps may work only when a matching native DLL exists.
- If native DLL is missing, fallback to Wine implementation may be incomplete (confirmed by stub-heavy spec).

**Study notes**
- Cross-check in Wine docs/source how `--prefer-native` affects load order and per-prefix override interactions.


## `sources/gaming/wine/dlls/sccbase/sccbase.spec`

**Purpose**
Declares exported entry points for `sccbase.dll`; almost all CryptoAPI provider-style functions are currently stubs.

**Important symbols/configuration**
- Stub exports include:
  - Context lifecycle: `CPAcquireContext`, `CPAcquireContextW`, `CPReleaseContext`
  - Key/hash ops: `CPCreateHash`, `CPDestroyHash`, `CPGenKey`, `CPDestroyKey`, `CPEncrypt`, `CPDecrypt`, `CPHashData`, `CPSignHash`, `CPVerifySignature`, etc.
  - Parameter/query ops: `CPGet*Param`, `CPSet*Param`
- Private COM-style registration exports:
  - `@ stdcall -private DllRegisterServer()`
  - `@ stdcall -private DllUnregisterServer()`

**Dependencies**
- Tied to Windows CryptoAPI CSP contract semantics (the `CP*` naming pattern).
- Registration hooks imply potential interaction with COM/registry setup paths, though implementation is not shown.

**Integration role**
- Provides ABI surface so binaries that import `sccbase.dll` symbols can load/link under Wine.
- Combined with Makefile prefer-native setting, this likely acts as a compatibility shim unless native DLL is present.

**Risks**
- Stubbed cryptographic provider APIs can cause hard runtime failures or silent feature loss in apps expecting real crypto behavior.
- Security-sensitive code paths may degrade unpredictably if apps continue after stub failures.
- Wide-char and ANSI context-acquire variants are both stubbed, so basic provider initialization is likely nonfunctional.

**Study notes**
- Next step is to locate corresponding C implementations (if any) to confirm exact stub return behavior (`STATUS_NOT_IMPLEMENTED`, `NTE_*`, etc.).
- Check callers/importers in Wine tests or app reports to prioritize which `CP*` functions would provide highest compatibility gains if implemented.

