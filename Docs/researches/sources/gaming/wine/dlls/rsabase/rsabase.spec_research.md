# Research: sources/gaming/wine/dlls/rsabase/rsabase.spec

Source group: `group-019390-cba36070e1df`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/rsabase/Makefile.in`

**Purpose**
- Defines build metadata for Wine’s `rsabase.dll` module.
- Indicates this DLL is built as a separate module but relies on another crypto provider DLL.

**Important symbols/configuration**
- `MODULE = rsabase.dll`: output module identity.
- `IMPORTS = rsaenh`: hard import dependency on `rsaenh` (no local implementation shown here).
- `VER_PRODUCTVERSION = 5,1,2600,2180`: version stamp aligned with legacy Windows-era provider versioning.

**Dependencies**
- Direct runtime/build dependency: `rsaenh`.
- No additional imports or source file list shown in this snippet.

**Integration role**
- Build-system glue for a provider shim/forwarder DLL in Wine’s CryptoAPI stack.
- Ensures `rsabase.dll` exists with expected module/version identity while delegating behavior to `rsaenh`.

**Risks**
- Tight coupling to `rsaenh` ABI/export surface; any mismatch breaks provider calls.
- Version metadata drift could affect software that checks provider version identity.

**Study notes**
- Confirm whether this module contains any local code or is purely export-forwarding.
- Compare version and import patterns with other Wine CSP/provider DLL makefiles for consistency.

---

## `sources/gaming/wine/dlls/rsabase/rsabase.spec`

**Purpose**
- Declares exported entry points for `rsabase.dll`.
- Almost all exports are explicit forwarders to corresponding `rsaenh.*` functions.

**Important symbols/configuration**
- Crypto provider API exports: `CPAcquireContext`, `CPCreateHash`, `CPEncrypt`, `CPDecrypt`, `CPGenKey`, `CPGenRandom`, `CPSignHash`, `CPVerifySignature`, etc.
- Private COM-style registration exports:
  - `DllRegisterServer` (private) -> `rsaenh.DllRegisterServer`
  - `DllUnregisterServer` (private) -> `rsaenh.DllUnregisterServer`
- Calling convention and signatures are encoded (`stdcall`, argument shapes like `ptr`, `long`, `str`, `wstr`), so this file defines ABI contract.

**Dependencies**
- Functional dependency is entirely `rsaenh`; `rsabase` behavior is delegated.
- Signature compatibility depends on exact parameter layout matching forwarded targets.

**Integration role**
- Acts as an ABI façade: applications loading `rsabase.dll` still execute `rsaenh` implementations.
- Supports compatibility where software expects `rsabase` provider exports by name/ordinal contract.

**Risks**
- Forwarding-layer fragility: wrong signature or export metadata can cause stack/parameter corruption.
- If `rsaenh` lacks/changes an expected export, `rsabase` load or call path fails.
- Private registration forwards may have installer/registration side effects if assumptions differ.

**Study notes**
- Validate that every declared `CP*` export maps one-to-one with expected Windows provider API surface.
- Check whether ordinals are implicit/stable and whether any missing exports are intentional for Wine compatibility scope.
- Cross-check with `rsaenh.spec` to ensure target symbols and signatures remain synchronized.

