# Research: sources/gaming/wine/dlls/sspicli/sspicli.spec

Source group: `group-019487-efcf93a708aa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/sspicli/Makefile.in`
- **Purpose**: Declares the `sspicli.dll` Wine module build with a single compilation unit (`main.c`).
- **Important symbols/config**: `MODULE = sspicli.dll`; `SOURCES = main.c`.
- **Dependencies**: Implicitly depends on Wine build system conventions for `Makefile.in` processing.
- **Integration role**: Minimal wrapper module: almost all API surface is exported via spec forwarding/stubs, while local implementation lives only in `main.c`.
- **Risks**: Single-source layout keeps maintenance simple, but any behavioral bug in `main.c` affects all non-forwarded SSPI helper paths.
- **Study notes**: Treat this file as module wiring only; behavior analysis should focus on `main.c` and `sspicli.spec`.

### `sources/gaming/wine/dlls/sspicli/main.c`
- **Purpose**: Implements a small subset of SSPI identity helper APIs for `sspicli.dll`: encode/decode/free/zero identity and prepare credential-write material.
- **Important symbols/config**:
  - `SspiEncodeStringsAsAuthIdentity`: packs username/domain/password into one allocated `SEC_WINNT_AUTH_IDENTITY_W` + trailing buffers.
  - `SspiZeroAuthIdentity`: zeroes sensitive fields and header.
  - `SspiEncodeAuthIdentityAsStrings`: duplicates fields back to standalone strings.
  - `SspiFreeAuthIdentity`, `SspiLocalFree`: `free()` wrappers.
  - `SspiPrepareForCredWrite`: produces `CRED_TYPE_DOMAIN_PASSWORD`, composed username (`domain\user`), target name, password blob.
  - `WINE_DEFAULT_DEBUG_CHANNEL(sspicli)` with `FIXME`/`TRACE` instrumentation.
- **Dependencies**:
  - Windows/Wine headers: `windef.h`, `winbase.h`, `rpc.h`, `sspi.h`, `wincred.h`, `wine/debug.h`.
  - CRT/memory/string APIs: `calloc`, `malloc`, `free`, `memcpy`, `memset`, `lstrlenW`, `wcsdup`.
- **Integration role**: Supplies concrete behavior for the few `sspicli` exports not forwarded to `secur32` in the spec; acts as glue between opaque SSPI identity representation and credential-manager input formats.
- **Risks**:
  - `SspiEncodeAuthIdentityAsStrings` dereferences output pointers and `id` fields without visible null checks; assumes valid caller contract.
  - `SspiPrepareForCredWrite` assumes `id->User`/`id->Password` are present and lengths coherent.
  - `SspiZeroAuthIdentity` zeroes only `Length` chars, not explicit terminators; acceptable for secret scrubbing intent but worth noting.
  - Several functions log `FIXME`, indicating potentially incomplete or compatibility-gap behavior.
- **Study notes**:
  - Allocation strategy in `SspiEncodeStringsAsAuthIdentity` is contiguous and pointer-offset based; verify this matches Windows ABI expectations.
  - Memory ownership model: caller frees identity with `SspiFreeAuthIdentity`; strings from `SspiEncodeAuthIdentityAsStrings` likely via `SspiLocalFree`.
  - Credential write prep is Unicode-centric and domain-password specific (`CRED_TYPE_DOMAIN_PASSWORD`).

### `sources/gaming/wine/dlls/sspicli/sspicli.spec`
- **Purpose**: Defines DLL export table and calling conventions for `sspicli`, mostly forwarding to `secur32` with some local/stubbed entries.
- **Important symbols/config**:
  - Large set of `@ stdcall ... secur32.<fn>` forwards (e.g., context init, credential/query ops, LSA ops).
  - Local exports (implemented in `main.c`): `SspiEncodeAuthIdentityAsStrings`, `SspiEncodeStringsAsAuthIdentity`, `SspiFreeAuthIdentity`, `SspiLocalFree`, `SspiPrepareForCredWrite`, `SspiZeroAuthIdentity`.
  - Many `@ stub` placeholders (e.g., `SspiCopyAuthIdentity`, `SspiMarshalAuthIdentity`, SASL helpers).
- **Dependencies**: Strong runtime/API dependency on `secur32` for forwarded behavior; ABI contract defined by `stdcall` signatures.
- **Integration role**: Primary compatibility surface for Windows SSPI consumers under Wine; dispatches most calls to `secur32` while preserving `sspicli` entrypoint names.
- **Risks**:
  - Stubbed exports can cause feature gaps or runtime failures in apps requiring those APIs.
  - Signature mismatch risk is centralized here; incorrect spec entry would break ABI despite correct C code.
- **Study notes**:
  - For behavior debugging, first classify failing API as `forwarded`, `local`, or `stub`.
  - Coverage assessment should prioritize frequently used stubbed SSPI identity/marshal paths for game launcher/auth workloads.

