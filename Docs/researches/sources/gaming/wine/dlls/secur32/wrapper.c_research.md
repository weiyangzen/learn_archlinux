# Research: sources/gaming/wine/dlls/secur32/wrapper.c

Source group: `group-019416-fb9605fe35d0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/secur32/thunks.h`

- **Purpose:** Declares SSPI thunk entry points that bridge ANSI (`A`) and Unicode (`W`) APIs for security providers (SSPs) that only implement one side.
- **Important symbols/configuration:** `thunk_AcquireCredentialsHandle[A/W]`, `thunk_InitializeSecurityContext[A/W]`, `thunk_ImportSecurityContext[A/W]`, `thunk_AddCredentials[A/W]`, `thunk_QueryCredentialsAttributes[A/W]`, `thunk_QueryContextAttributes[A/W]`, `thunk_SetContextAttributes[A/W]`.
- **Dependencies:** Relies on SSPI types/macros (`SECURITY_STATUS`, `SEC_ENTRY`, `SEC_CHAR`, `SEC_WCHAR`, `PCredHandle`, `PCtxtHandle`, `PSecBufferDesc`, etc.), likely from `sspi.h` and secur32 internal headers.
- **Integration role:** Header-only contract for conversion helpers used by secur32/provider dispatch setup; enables mixed capability providers without duplicating call-site logic.
- **Risks:** Actual conversion semantics are not visible here (code page choice, allocation/ownership, attribute buffer translation), so correctness depends entirely on thunk implementation.
- **Study notes:** Follow up with thunk implementation source (likely `thunks.c`) and provider function-table wiring to see when these wrappers are installed vs direct provider calls.

## `sources/gaming/wine/dlls/secur32/wrapper.c`

- **Purpose:** Implements exported secur32 SSPI APIs as wrappers that resolve a `SecurePackage` and forward to SSP function tables (`fnTableA`/`fnTableW`).
- **Important symbols/configuration:** `SECUR32_findPackageA/W`; `SecurePackage`; provider dispatch tables; handle tagging via `phCredential->dwUpper` / `phContext->dwUpper` storing `SecurePackage *`; extensive `TRACE` logging under `WINE_DEFAULT_DEBUG_CHANNEL(secur32)`.
- **Dependencies:** Win32/Wine runtime headers (`windef.h`, `winbase.h`, `winternl.h`, `winnls.h`, `sspi.h`), heap APIs (`RtlAllocateHeap`, `GetProcessHeap`), charset conversion (`WideCharToMultiByte`), internal `secur32_priv.h`.
- **Integration role:** Core routing layer between app-facing SSPI entry points and concrete SSP implementations; also normalizes error mapping (`SEC_E_INVALID_HANDLE`, `SEC_E_SECPKG_NOT_FOUND`, `SEC_E_UNSUPPORTED_FUNCTION`) and sets package association on successful acquire/init/import.
- **Risks:**
  - Trusts `dwUpper` as a raw pointer for package identity; stale/corrupted/forged handles can misroute calls if higher-layer validation is weak.
  - Capability gaps are runtime-only (`SEC_E_UNSUPPORTED_FUNCTION`), so behavior varies by provider completeness.
  - `QuerySecurityPackageInfoA` uses `CP_ACP` conversion from wide metadata, which can lose characters.
  - `QuerySecurityPackageInfoA/W` rely on packed heap allocation and caller freeing via `FreeContextBuffer`; misuse can leak.
  - Minor observability bug: `InitializeSecurityContext*` trace prints `Reserved1` twice (likely second should be `Reserved2`).
- **Study notes:**  
  - Non-string operations mostly dispatch through `fnTableW`; check provider registration/thunking path to confirm why W-table is canonical for those calls.  
  - Compare `AcceptSecurityContext` package selection logic with Windows semantics (it requires `phCredential` here).  
  - Review lifecycle cleanup paths (`FreeCredentialsHandle`, `DeleteSecurityContext`) for pointer invalidation guarantees.

