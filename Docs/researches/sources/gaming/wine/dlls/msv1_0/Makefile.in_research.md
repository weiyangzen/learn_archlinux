# Research: sources/gaming/wine/dlls/msv1_0/Makefile.in

Source group: `group-019130-12589e3bbae4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/msv1_0/Makefile.in`
- **Purpose**: Build definition for Wine’s `msv1_0` security package as both Windows DLL (`msv1_0.dll`) and Unix sidecar (`msv1_0.so`).
- **Important symbols/config**:
  - `MODULE = msv1_0.dll`
  - `UNIXLIB = msv1_0.so`
  - `IMPORTS = netapi32 advapi32`
  - `SOURCES = main.c unixlib.c`
- **Dependencies**: Links against Wine-imported Windows APIs in `netapi32` and `advapi32`; Unix bridge code is split into `unixlib.c`.
- **Integration role**: Declares mixed Win/Unix build pattern used by Wine unixlib calls (`WINE_UNIX_CALL`) from `main.c`.
- **Risks**: If imports drift from actual code usage, build/link failures or runtime unresolved imports occur.
- **Study notes**: Start here to understand module boundaries before tracing `main.c` ↔ `unixlib.c` call flow.

---

## FILE: `sources/gaming/wine/dlls/msv1_0/main.c`
- **Purpose**: Core NTLM SSP/LSA package implementation for Wine’s `msv1_0`, including credential acquisition, client/server handshake orchestration, context lifecycle, and message sign/seal operations.
- **Important symbols/config**:
  - Package metadata: `NTLM_CAPS`, `NTLM_MAX_BUF`, `ntlm_package_info`.
  - Entry points: `SpLsaModeInitialize`, `SpUserModeInitialize`, `DllMain`.
  - Credential/context APIs: `ntlm_SpAcquireCredentialsHandle`, `ntlm_SpInitLsaModeContext`, `ntlm_SpAcceptLsaModeContext`, `ntlm_SpDeleteContext`, `ntlm_SpQueryContextAttributes`.
  - Unix bridge wrappers: `ntlm_chat`, `ntlm_fork`, `ntlm_cleanup` using `WINE_UNIX_CALL`.
  - Protocol helpers: base64 encode/decode, auth identity mapping, cached credential lookup.
  - Crypto/signing: MD4/MD5/HMAC-MD5 helpers, RC4 state (`arc4_*`), `create_signature`, `verify_signature`, `SpMakeSignature`, `SpSealMessage`, `SpUnsealMessage`.
- **Dependencies**:
  - Windows APIs/types: SSPI/LSA (`sspi.h`, `ntsecpkg.h`, `ntsecapi.h`), creds (`wincred.h`), workstation/user APIs (`lmwksta.h`, `lmapibuf.h`), crypto helpers from imported libs.
  - External runtime dependency via unixlib: Samba `ntlm_auth` helper protocol (`ntlmssp-client-1`, `squid-2.5-ntlmssp`).
- **Integration role**:
  - Acts as SSP adapter between Windows-facing callers and Unix `ntlm_auth`.
  - Manages negotiated flags/session keys and exposes SSPI-compatible sign/seal/query behaviors.
  - Supplies function tables (`SECPKG_FUNCTION_TABLE`, `SECPKG_USER_FUNCTION_TABLE`) used by LSA/security runtime.
- **Risks**:
  - Heavy reliance on external `ntlm_auth`/winbind availability and protocol behavior.
  - Several `FIXME`/stubbed attribute paths reduce feature completeness.
  - Security-sensitive manual memory/crypto handling; correctness depends on exact flag/state transitions.
  - Some fallback behavior (e.g., failed helper/winbind paths) maps to coarse statuses.
- **Study notes**:
  - Read handshake paths in order: `AcquireCredentials` → `SpInitLsaModeContext` (client) / `SpAcceptLsaModeContext` (server).
  - Track `ctx->flags`, `session_key`, and `crypt` sub-struct evolution to understand message protection.
  - Compare NTLMv1-style vs NTLM2 branches in `create_signature`/seal logic.

---

## FILE: `sources/gaming/wine/dlls/msv1_0/msv1_0.spec`
- **Purpose**: Export map for `msv1_0.dll`, declaring callable symbols and stubs.
- **Important symbols/config**:
  - Implemented exports: `SpLsaModeInitialize`, `SpUserModeInitialize`, private `DllMain`.
  - Many `@ stub` exports for unimplemented LSA/MSV routines.
- **Dependencies**: Must align with functions actually provided in `main.c`; Wine loader uses this spec for symbol resolution.
- **Integration role**: Defines ABI surface expected by consumers of `msv1_0` in Wine.
- **Risks**:
  - Stubbed functions may cause runtime feature gaps when apps/services expect full MSV1_0 behavior.
  - Signature mismatches between spec and C implementation would break dispatch.
- **Study notes**: Use as quick completeness checklist versus native Windows `msv1_0` API surface.

---

## FILE: `sources/gaming/wine/dlls/msv1_0/unixlib.c`
- **Purpose**: Unix-side implementation for helper process management and line-based IPC with `ntlm_auth`.
- **Important symbols/config**:
  - IPC buffer struct: `struct com_buf`, `INITIAL_BUFFER_SIZE`.
  - Core unixlib entries: `ntlm_chat`, `ntlm_cleanup`, `ntlm_fork`.
  - Exported dispatch arrays: `__wine_unix_call_funcs` and WoW64 variant `__wine_unix_call_wow64_funcs`.
- **Dependencies**:
  - POSIX process/IO APIs: `pipe/pipe2`, `fcntl`, `read/write`, `posix_spawnp`, `waitpid`.
  - Environment handling (`environ`, Apple `_NSGetEnviron`).
  - Wine unixlib ABI (`wine/unixlib.h`) and shared structs from `unixlib.h`.
- **Integration role**:
  - Backend transport for `WINE_UNIX_CALL` invocations from `main.c`.
  - Spawns `ntlm_auth`, wires stdin/stdout pipes, and converts protocol lines into SSPI statuses.
- **Risks**:
  - Blocking line reads and protocol framing assumptions can deadlock or mis-handle malformed output.
  - Error path writes synthetic `"BH\n"` and maps failures broadly; diagnosis depends on logs.
  - Process lifecycle/FD handling is delicate; leaks or orphaned child risks if cleanup paths regress.
- **Study notes**:
  - Verify pipe direction carefully (`pipe_out[0]` duped to child stdin, `pipe_in[1]` to child stdout).
  - Follow `com_buf->offset` logic for partial/multi-line reads.

---

## FILE: `sources/gaming/wine/dlls/msv1_0/unixlib.h`
- **Purpose**: Shared contract between Windows-side NTLM package code and Unix helper backend.
- **Important symbols/config**:
  - Modes: `MODE_CLIENT`, `MODE_SERVER`, `MODE_BOTH`.
  - Negotiation flags: `FLAG_NEGOTIATE_SIGN`, `FLAG_NEGOTIATE_SEAL`, `FLAG_NEGOTIATE_NTLM2`, etc.
  - State structs: `ntlm_cred`, `arc4_info`, `ntlm_ctx` (pipes, pid, session key, crypto state), call parameter structs.
  - Unix function enum: `unix_chat`, `unix_cleanup`, `unix_fork`, `unix_funcs_count`.
- **Dependencies**: Includes Wine unixlib interface and SSPI types; consumed by both `main.c` and `unixlib.c`.
- **Integration role**: Defines the stable memory layout and function-index contract for cross-boundary calls.
- **Risks**:
  - Any struct layout drift can break 32/64-bit or WoW64 interoperability.
  - `com_buf_ptr`/pointer-casting choices are ABI-sensitive.
- **Study notes**:
  - Treat this as the canonical state model when tracing lifecycle and cryptographic sequence counters.

