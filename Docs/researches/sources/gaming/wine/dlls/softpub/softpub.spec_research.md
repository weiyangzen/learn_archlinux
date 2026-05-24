# Research: sources/gaming/wine/dlls/softpub/softpub.spec

Source group: `group-019479-35cb22df3cd4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/softpub/Makefile.in`

**Purpose**
- Declares Wine build metadata for `softpub.dll`.
- Indicates this DLL is present as a module boundary, not an implementation-heavy unit here.

**Important symbols/configuration**
- `MODULE = softpub.dll`: names the produced PE module.
- `IMPORTS = wintrust`: hard link-time/runtime dependency on `wintrust` exports.

**Dependencies**
- Direct dependency: `wintrust` DLL in Wine tree.
- Implied dependency chain: any trust-policy behavior is delegated to `wintrust`, not implemented locally in this module descriptor.

**Integration role**
- Acts as a thin packaging/build node so callers can load `softpub.dll` while actual logic can reside in `wintrust`.
- Supports compatibility with Windows software expecting `softpub` entrypoints.

**Risks**
- Tight coupling to `wintrust` export stability; signature/ordinal drift can break forwarding behavior.
- If `wintrust` is incomplete, `softpub.dll` appears present but functionally weak.

**Study notes**
- Next useful file for behavior is the corresponding `.spec` and `wintrust` implementations of forwarded functions.
- Check build system handling of import resolution for forwarded/stubbed APIs.

---

### FILE: `sources/gaming/wine/dlls/softpub/softpub.spec`

**Purpose**
- Defines exported API surface of `softpub.dll` (ordinals 1–24), mostly as forwards into `wintrust`.
- Preserves Windows-compatible entrypoints for certificate/trust policy providers.

**Important symbols/configuration**
- Forwarded exports (examples):  
  - `GenericChainCertificateTrust`, `HTTPSCertificateTrust`, `SoftpubInitialize`, `SoftpubAuthenticode`, `Driver*Policy`, `Office*Policy`, etc.  
  - All mapped to `wintrust.<symbol>`.
- Private COM registration hooks:
  - `DllRegisterServer` -> `wintrust.SoftpubDllRegisterServer`
  - `DllUnregisterServer` -> `wintrust.SoftpubDllUnregisterServer`
- Unimplemented stubs:
  - `SoftpubFreeDefUsageCallData`
  - `SoftpubLoadDefUsageCallData`
  - `AddPersonalTrustDBPages`

**Dependencies**
- Strong runtime/export dependency on `wintrust` for nearly all non-stub functionality.
- Calling convention and prototypes (`stdcall`, parameter shapes) must match consumers and forwarded targets.

**Integration role**
- Serves as an ABI shim: programs call `softpub`, Wine routes work into `wintrust`.
- Central to Authenticode/certificate chain policy interoperability for apps/drivers/HTTPS flows that expect softpub provider APIs.

**Risks**
- Stubbed functions may cause partial feature failures in apps using personal trust DB UI/data paths.
- Forwarder correctness risk: mismatched signatures or behavior differences in `wintrust` can surface as `softpub` regressions.
- Ordinal-sensitive consumers depend on stable numbering; accidental reordering would be high-risk.

**Study notes**
- Validate which `wintrust` targets are fully implemented vs stubs to estimate real feature completeness.
- Prioritize testing call paths around `SoftpubAuthenticode`, `SoftpubCheckCert`, and `Driver*Policy` due to security/policy impact.
- For registration behavior, inspect `wintrust`’s `SoftpubDllRegisterServer`/`UnregisterServer` and corresponding registry expectations.

