# Research: sources/gaming/wine/dlls/secur32/schannel_gnutls.c

Source group: `group-019415-76a2c7c43171`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/secur32/Makefile.in`
- **Purpose:** Build definition for Wine’s `secur32` DLL + Unix sidecar (`secur32.so`).
- **Important symbols/config:** `MODULE=secur32.dll`, `IMPORTLIB=secur32`, `UNIXLIB=secur32.so`, `IMPORTS=advapi32`, `DELAYIMPORTS=crypt32 ncrypt`, `UNIX_CFLAGS=$(GNUTLS_CFLAGS)`.
- **Dependencies:** Hard Win32 dependency on `advapi32`; delayed crypto provider loading (`crypt32`, `ncrypt`); Unix backend depends on GnuTLS headers/libs via `GNUTLS_CFLAGS`.
- **Integration role:** Ties together LSA/auth negotiation, Schannel, thunk layer, and wrappers into one provider DLL.
- **Risks:** Build/runtime behavior differs if GnuTLS toolchain is missing or mismatched; delayed imports push crypto failures to runtime.
- **Study notes:** This file is the top-level dependency map for the whole secur32 subsystem.

## `sources/gaming/wine/dlls/secur32/lsa.c`
- **Purpose:** LSA-facing core for auth packages and SSPI dispatch over loaded security packages.
- **Important symbols/config:**  
  `struct lsa_package`, `loaded_packages[]`; magic-tagged `struct lsa_handle` (`LSA_MAGIC_CONNECTION/CREDENTIALS/CONTEXT`); `lsa_dispatch` and `lsa_dll_dispatch`; built-in default auth package `"Negotiate"`.
- **Dependencies:** `ntsecapi/ntsecpkg/sspi`, registry (`HKLM\System\CurrentControlSet\Control\Lsa`), dynamic package entrypoints (`SpLsaModeInitialize`, `SpUserModeInitialize`), Wine provider registry (`SECUR32_addProvider`, `SECUR32_addPackages`).
- **Integration role:**  
  1) Loads built-in Negotiate (package id `0`) plus registry packages.  
  2) Exposes LSA APIs (`LsaConnectUntrusted`, `LsaCallAuthenticationPackage`, `LsaLookupAuthenticationPackage`, etc.).  
  3) Bridges package `SECPKG_FUNCTION_TABLE`/`SECPKG_USER_FUNCTION_TABLE` into SSPI-style calls.
- **Risks:** Many stubs/semi-stubs (`LsaLogonUser`, credential/session functions) return success or not-implemented; possible null-deref paths when `dwLower` is invalid in some context flows; broad `SEC_E_UNSUPPORTED_FUNCTION` surface.
- **Study notes:** This is the control-plane hub; follow `load_auth_packages()` and `initialize_package()` first, then credential/context lifecycle wrappers.

## `sources/gaming/wine/dlls/secur32/negotiate.c`
- **Purpose:** In-process “Negotiate” SSP that arbitrates Kerberos vs NTLM.
- **Important symbols/config:** `struct sec_handle` holds parallel krb/ntlm handles and user tables; `CAPS` flag set; `NEGO_MAX_TOKEN`; `WINE_NO_CACHED_CREDENTIALS`.
- **Dependencies:** `lsa_find_package("Kerberos"/"NTLM")` from LSA layer; package/user-mode function tables from those providers.
- **Integration role:**  
  - Acquire creds for both candidates.  
  - Prefer Kerberos context establishment; fallback to NTLM if Kerberos fails.  
  - Delegate sign/verify/seal/unseal/query/delete to whichever backend won.
- **Risks:** `CallPackageUntrusted` handles only one message type path; package list in auth identity is logged then ignored; behavior depends on availability/quality of separate Kerberos/NTLM providers.
- **Study notes:** Good file for understanding Wine’s negotiation semantics without full Windows SSP stack complexity.

## `sources/gaming/wine/dlls/secur32/schannel.c`
- **Purpose:** Win32-side Schannel provider implementation using Unix bridge calls to GnuTLS.
- **Important symbols/config:**  
  Handle table (`schan_handle_table`, free-list, SRW lock), `struct schan_context`, protocol policy globals (`config_enabled_protocols`, `config_default_disabled_protocols`), TLS/DTLS header sizing, `GNUTLS_CALL(...)`.
- **Dependencies:** Registry protocol policy (`...SecurityProviders\SCHANNEL\Protocols`), CryptoAPI/Ncrypt for cert/private key extraction, Unix call interface from `secur32_priv.h`.
- **Integration role:**  
  - Acquires credentials/certs and exports key material for backend.  
  - Creates/deletes TLS contexts and runs handshake logic.  
  - Exposes SSPI attrs (`STREAM_SIZES`, `CONNECTION_INFO`, bindings, ALPN, cipher info).  
  - Performs encrypt/decrypt record framing.
- **Risks:** Multiple partial implementations/FIXMEs; strict buffer-shape assumptions in decrypt path; protocol defaults intentionally differ from some Windows behaviors (noted in comments); key retrieval depends on Wine-specific registry key container paths.
- **Study notes:** Read in order: `read_config()` → `acquire_credentials_handle()` → `establish_context()` → query/encrypt/decrypt APIs.

## `sources/gaming/wine/dlls/secur32/schannel_gnutls.c`
- **Purpose:** Unix-side implementation of Schannel operations backed by dynamically loaded GnuTLS.
- **Important symbols/config:**  
  Dynamic function pointer table (`pgnutls_*`), compat shims for old GnuTLS, `supported_protocols`, protocol-priority mapping, `__wine_unix_call_funcs` and WOW64 variants.
- **Dependencies:** `dlopen`/`dlsym` of `SONAME_LIBGNUTLS`, Wine unixlib call ABI, GnuTLS X509/private-key APIs, environment `GNUTLS_SYSTEM_PRIORITY_FILE`.
- **Integration role:** Implements all backend primitives consumed by `schannel.c`: session create/dispose, handshake, send/recv, connection/cipher info, peer cert export, channel bindings, ALPN, DTLS settings.
- **Risks:**  
  - Many compat shims are stub-like fallbacks (reduced feature coverage on old GnuTLS).  
  - Several “unknown algorithm/protocol” fallback paths degrade metadata quality.  
  - ALPN set path has suspicious precedence (`ret = ... < 0`) and still returns success, so failures can be masked.
- **Study notes:** This is the data-plane engine; compare each `schan_*` unix call here with caller-side use in `schannel.c`.

## `sources/gaming/wine/dlls/secur32/secur32.c`
- **Purpose:** Main secur32 entrypoint layer: provider/package registry, SSPI dispatch tables, and selected name APIs.
- **Important symbols/config:**  
  Global critical section `cs`; `SecureProviderTable` / `SecurePackageTable`; exported `securityFunctionTableA/W`; lazy provider load via `SECUR32_findPackage*`; startup via `SECUR32_initializeProviders()`.
- **Dependencies:** Built-in initializers (`SECUR32_initSchannelSP`, `load_auth_packages`), registry `SecurityProviders` list, thunk helpers, LSA APIs for computer-object naming.
- **Integration role:**  
  - Initializes built-ins, discovers external providers, and materializes package catalog.  
  - Serves exported SSPI interface pointers (`InitSecurityInterfaceA/W`).  
  - Converts and enumerates package info (`EnumerateSecurityPackagesA/W`).
- **Risks:** Large stub surface (`Add/DeleteSecurityPackage`, `TranslateName*`, many name formats); provider loading/error paths are runtime-dependent; some string manipulation around domain/DN formatting is brittle.
- **Study notes:** Core orchestration file; pair with `secur32_priv.h` for object model and with `thunks.c` for charset bridging behavior.

## `sources/gaming/wine/dlls/secur32/secur32.spec`
- **Purpose:** Export table and ABI mapping for `secur32.dll`.
- **Important symbols/config:** Declares stdcall exports, aliases (`SealMessage`→`EncryptMessage`, `UnsealMessage`→`DecryptMessage`), stubs, and forwards to `sspicli` for selected helpers.
- **Dependencies:** Must match implemented signatures in C sources and external forwarded modules.
- **Integration role:** Defines what consumers can import and what remains unimplemented.
- **Risks:** Spec/function drift can create ABI breakage; many stubs expose “API present but not functional” behavior.
- **Study notes:** Use as authoritative exported-surface checklist during compatibility reviews.

## `sources/gaming/wine/dlls/secur32/secur32_priv.h`
- **Purpose:** Internal contract header shared by secur32 components and Unix bridge.
- **Important symbols/config:** `SecureProvider`, `SecurePackage`, schannel structs (`schan_credentials`, parameter structs), unix function enum (`enum schan_funcs`), init/deinit prototypes.
- **Dependencies:** `schannel.h`, SSPI/LSA headers, Wine list API.
- **Integration role:** Defines cross-file and cross-boundary ABI (especially Win32↔Unix call payloads).
- **Risks:** Any struct layout change is high-impact for both C side and unixlib side; enum order must stay aligned with function tables.
- **Study notes:** Treat this as the canonical interface spec before modifying schannel or provider plumbing.

## `sources/gaming/wine/dlls/secur32/thunks.c`
- **Purpose:** ANSI/Unicode thunk layer when a provider only supplies one character-set variant.
- **Important symbols/config:** `thunk_AcquireCredentialsHandle*`, `thunk_InitializeSecurityContext*`, `thunk_Query*Attributes*`, `thunk_AddCredentials*`, context/package-info conversion helpers.
- **Dependencies:** Calls back into exported secur32 APIs and provider function tables; uses heap/string conversion utilities.
- **Integration role:** Preserves API compatibility across mixed A/W provider implementations and normalizes some context output allocations.
- **Risks:** Complex attribute-specific conversion logic is fragile; several conversions rely on exact attribute semantics; potential direction/free-function mismatches in A↔W context attribute translation paths are a maintenance hotspot.
- **Study notes:** High bug-density candidate; focus review on buffer sizing, ownership transfer, and `FreeContextBuffer` provenance.

