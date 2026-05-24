# Research: sources/gaming/wine/dlls/slbcsp/Makefile.in

Source group: `group-019474-e8faa6a6e3d9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/slbcsp/Makefile.in`

**Purpose**
- Declares a Wine DLL build target for `slbcsp.dll`.
- Marks this DLL as “prefer native” at load time.

**Important symbols / configuration**
- `MODULE = slbcsp.dll`: output module name.
- `EXTRADLLFLAGS = -Wb,--prefer-native`: Wine build flag telling the loader to prefer the native (Windows) DLL over Wine’s builtin one when available.

**Dependencies**
- No explicit source/object deps shown in this snippet.
- Implicit dependency on Wine build system handling `MODULE`/`EXTRADLLFLAGS`.

**Integration role**
- This is packaging/loader-policy metadata, not functional logic.
- Works with the `.spec` file to expose a DLL shape while deferring real behavior (likely to native DLL if installed).

**Risks**
- If native DLL is absent, builtin implementation quality becomes critical.
- “Prefer native” can cause environment-dependent behavior differences across systems.

**Study notes**
- Check surrounding Wine build files to confirm whether any C sources exist for this module.
- Verify runtime fallback behavior when no native `slbcsp.dll` is present.

---

## `sources/gaming/wine/dlls/slbcsp/slbcsp.spec`

**Purpose**
- Defines exported entry points for `slbcsp.dll`.
- Most exports are currently declared as stubs (unimplemented placeholders).

**Important symbols / configuration**
- Stubbed Crypto Provider-style exports: `CPAcquireContext`, `CPCreateHash`, `CPEncrypt`, `CPDecrypt`, `CPGenKey`, `CPGenRandom`, `CPSignHash`, `CPVerifySignature`, etc.
- Private registration exports:
  - `@ stdcall -private DllRegisterServer()`
  - `@ stdcall -private DllUnregisterServer()`

**Dependencies**
- ABI contract depends on callers expecting these exact exported names/signatures.
- Functional crypto behavior would depend on implementation code that is not present in this snippet.

**Integration role**
- Provides DLL export surface so apps/loaders can resolve symbols.
- Current state suggests compatibility scaffolding rather than working CSP functionality.

**Risks**
- All key provider APIs are stubs, so crypto operations will likely fail at runtime.
- Apps relying on this CSP may crash, error, or disable features.
- Private register/unregister entry points exist, but no evidence here of meaningful registration logic.

**Study notes**
- Confirm how Wine stub handlers map to HRESULT/Win32 error returns for these exports.
- Search for tests or appcompat bug reports tied to `slbcsp` and specific `CP*` functions.
- If implementation work is planned, prioritize context/key/hash lifecycle paths (`CPAcquireContext`, key/hash create/destroy, sign/verify, import/export).

