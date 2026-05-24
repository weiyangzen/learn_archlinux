# Research: sources/gaming/wine/dlls/adsldpc/adsldpc.spec

Source group: `group-018423-25ed870d75a5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/adsldpc/Makefile.in`
- **Purpose**: Declares Wine build metadata for `adsldpc.dll`, the ADSI/LDAP client helper DLL surface.
- **Important symbols/configuration**:
  - `MODULE = adsldpc.dll`: names the produced PE module.
  - `EXTRADLLFLAGS = -Wb,--prefer-native`: instructs Wine loader/build tooling to prefer a native Windows `adsldpc.dll` when available.
- **Dependencies**: No direct compile/link deps shown here; this file only sets module-level build/loader behavior.
- **Integration role**: Acts as the build-system entry for this DLL and signals compatibility strategy (fallback or pass-through to native implementation).
- **Risks**:
  - `--prefer-native` can mask Wine stub limitations but introduces behavior variance across environments depending on whether native DLLs are installed.
  - Debugging may be harder because execution can leave Wine’s implementation path.
- **Study notes**:
  - Verify how this flag interacts with per-prefix DLL override settings.
  - Cross-check with neighboring ADSI/LDAP Wine DLLs (`activeds`, `adsi*`, `wldap32`) to understand fallback chains.

### `sources/gaming/wine/dlls/adsldpc/adsldpc.spec`
- **Purpose**: Exports the full `adsldpc.dll` API surface as Wine spec entries, currently almost entirely `stub` implementations.
- **Important symbols/configuration**:
  - Large set of ADSI/LDAP operations: `ADs*`, `ADSI*`, `Ldap*`, schema helpers, memory/string helpers (`AllocADsMem`, `FreeADsMem`, etc.).
  - Architecture-specific C++ mangled `CLexer` methods for `arm`, `i386`, and `win64` (`??0CLexer...`, `GetNextToken`, `InitializePath`, setters).
  - `@ stub` on each export means symbol is present for linking/loading but not functionally implemented.
- **Dependencies**:
  - API naming indicates coupling to Windows ADSI stack and LDAP semantics.
  - Runtime callers are likely higher-level AD/LDAP consumers expecting Win32-compatible behavior.
- **Integration role**:
  - Provides ABI compatibility so applications can resolve `adsldpc.dll` exports.
  - Serves as a placeholder layer in Wine until real implementations are added, often paired with native override via `--prefer-native`.
- **Risks**:
  - High functional gap: callers reaching these stubs may fail at runtime (typically `FIXME`/`E_NOTIMPL` paths).
  - Broad exported surface increases chance of app-specific breakage in enterprise/AD-integrated software.
  - Mangled C++ exports are ABI-sensitive; incorrect signatures or calling conventions can cause subtle crashes.
- **Study notes**:
  - Prioritize which stubs are actually exercised by target apps (trace import tables / runtime logs).
  - Map exports to Windows docs or reverse-tested behavior to stage implementation in dependency order (memory helpers and basic LDAP flows first).
  - Confirm whether some functions are expected to forward to other Wine DLLs vs. be implemented locally.

