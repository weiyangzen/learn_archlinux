# Research: sources/gaming/wine/dlls/samlib/Makefile.in

Source group: `group-019397-3e3d3c509990`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/samlib/Makefile.in`

### Purpose
Defines the Wine build metadata for `samlib.dll` (Security Account Manager client library shim).

### Important symbols / configuration
- `MODULE = samlib.dll`
  - Declares the DLL target name for Wine’s build system.
- `EXTRADLLFLAGS = -Wb,--prefer-native`
  - Requests Wine loader behavior that prefers a native Windows `samlib.dll` if available over Wine’s built-in one.

### Dependencies
- Implicit dependency on Wine’s DLL build infrastructure (`Makefile.in` conventions).
- Runtime dependency implication: if a native DLL exists in prefix/system paths, it may be loaded first due to `--prefer-native`.

### Integration role
- Provides module-level build/loader policy for SAMLIB.
- Pairs with `samlib.spec` export declarations to expose the DLL ABI surface.

### Risks
- Native-preference can mask missing/broken builtin behavior during testing.
- App behavior may vary by environment depending on whether native `samlib.dll` is present.

### Study notes
- This file contains only target identity and loader preference; no source list or implementation wiring is shown in this snippet.
- For behavior analysis, combine with `samlib.spec` and loader resolution docs in Wine.

---

## FILE: `sources/gaming/wine/dlls/samlib/samlib.spec`

### Purpose
Declares the exported SAM/SAMI API surface for `samlib.dll` in Wine, with all listed exports currently marked as stubs.

### Important symbols / configuration
- Every line is `@ stub <FunctionName>`, including:
  - Core SAM APIs: `SamConnect`, `SamOpenDomain`, `SamOpenUser`, `SamQueryInformationUser`, etc.
  - Membership/group APIs: `SamAddMemberToGroup`, `SamGetMembersInAlias`, etc.
  - Security/object APIs: `SamQuerySecurityObject`, `SamSetSecurityObject`.
  - Internal/extended SAMI APIs: `SamiChangePasswordUser*`, `SamiSetBootKeyInformation`, `SamiSetDSRMPassword*`.
- `stub` indicates export exists for linkage/ABI compatibility but has no real implementation here.

### Dependencies
- Depends on Wine spec-file tooling that generates export tables/thunks from `.spec`.
- Consumers are Windows binaries expecting SAMLIB exports by exact names.

### Integration role
- Establishes binary compatibility surface so applications can resolve symbols.
- Works with module build definition in `Makefile.in` to produce loadable `samlib.dll`.

### Risks
- Functional gap is large: all exported entry points are non-functional stubs.
- Software relying on real SAM operations (account/domain/group/security management) will fail at runtime or get unimplemented-status behavior.
- Security-sensitive workflows (password/domain/SID operations) are especially impacted.

### Study notes
- This is an ABI placeholder layer, not a feature-complete SAM implementation.
- Prioritization candidates for implementation can be inferred from commonly used entry points (`SamConnect`, `SamOpen*`, `SamQueryInformation*`, password-change APIs).

