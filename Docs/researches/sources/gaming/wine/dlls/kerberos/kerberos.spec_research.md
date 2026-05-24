# Research: sources/gaming/wine/dlls/kerberos/kerberos.spec

Source group: `group-018944-8eb3faa4c4c2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/kerberos/Makefile.in`
- **Purpose:** Build wiring for Wine’s Kerberos security package (`kerberos.dll`) plus its Unix sidecar (`kerberos.so`).
- **Important symbols/configuration:** `MODULE = kerberos.dll`, `UNIXLIB = kerberos.so`, `UNIX_CFLAGS = $(KRB5_CFLAGS) $(GSSAPI_CFLAGS)`, sources are `krb5_ap.c` and `unixlib.c`.
- **Dependencies:** Build-time Kerberos/GSSAPI flags injected from Wine build system.
- **Integration role:** Declares this DLL as a mixed PE/Unixlib component (Windows-facing SSPI package + Unix Kerberos backend).
- **Risks:** Misconfigured `KRB5_CFLAGS`/`GSSAPI_CFLAGS` will compile but disable runtime support paths.
- **Study notes:** Start here to confirm which compilation units define public behavior (`krb5_ap.c`) vs backend (`unixlib.c`).

### `sources/gaming/wine/dlls/kerberos/kerberos.spec`
- **Purpose:** Export table for the DLL’s entry points.
- **Important symbols/configuration:** Real exports: `SpLsaModeInitialize`, `SpUserModeInitialize`, private `DllMain`; many others are `stub` (`SpInitialize`, `KerbCreateTokenFromTicket`, etc.).
- **Dependencies:** Wine spec/loader mechanism, SSPI/LSA expected signatures.
- **Integration role:** Defines what Windows callers and LSA can invoke; maps to implementations in `krb5_ap.c`.
- **Risks:** Stubbed exports mean partial package compatibility; callers expecting full Microsoft Kerberos package behavior may fail.
- **Study notes:** Compare stubs here against `FIXME` paths in code to identify missing feature surface.

### `sources/gaming/wine/dlls/kerberos/krb5_ap.c`
- **Purpose:** PE-side SSPI/LSA Kerberos package implementation; marshals Windows structures and delegates crypto/protocol work to Unixlib via `KRB5_CALL(...)`.
- **Important symbols/configuration:**  
  - `KERBEROS_CAPS`, `infoW` advertise package capabilities/limits (`KERBEROS_MAX_BUF`, RPC auth ID).  
  - Function tables: `kerberos_table` (LSA mode) and `kerberos_user_table` (user mode).  
  - Core entry points: `SpLsaModeInitialize`, `SpUserModeInitialize`, `kerberos_SpAcquireCredentialsHandle`, `kerberos_SpInitLsaModeContext`, `kerberos_SpAcceptLsaModeContext`, message ops (`SpMakeSignature`, `SpSealMessage`, etc.).  
  - Ticket cache dispatch: `kerberos_LsaApCallPackageUntrusted` handles `KerbQueryTicketCacheMessage`/`Ex`.
- **Dependencies:** Windows SSPI/LSA headers/types, Wine Unix call bridge (`unixlib.h`), runtime `__wine_init_unix_call`.
- **Integration role:** Acts as ABI boundary between Windows callers and Unix Kerberos/GSSAPI implementation in `unixlib.c`.
- **Risks:**  
  - Many attributes/messages are stubbed or partially handled (`FIXME` paths).  
  - `kerberos_SpInitialize` returns `STATUS_UNSUCCESSFUL` whenever first-time unixlib init path is taken, even if init succeeds (behavioral risk).  
  - Some buffer handling assumes single token/data buffers and fixed layouts.
- **Study notes:** Trace one full handshake path: `SpInitLsaModeContext` -> `KRB5_CALL(initialize_context)` -> `unixlib.c::initialize_context`.

### `sources/gaming/wine/dlls/kerberos/unixlib.c`
- **Purpose:** Unix-side implementation using dynamically loaded `libkrb5` + `libgssapi_krb5`; performs ticket cache queries, credential acquisition, context init/accept, wrap/unwrap, sign/verify.
- **Important symbols/configuration:**  
  - Dynamic loaders: `load_krb5()`, `load_gssapi_krb5()`, `process_attach()`.  
  - Status translation: `status_gss_to_sspi()`, `krb5_error_to_status()`.  
  - Ticket cache pipeline: `kerberos_fill_ticket_list()` -> `copy_tickets_to_client()`.  
  - Handshake/data ops: `initialize_context`, `accept_context`, `seal_message`, `unseal_message`, `make_signature`, `verify_signature`.  
  - Dispatch arrays: `__wine_unix_call_funcs[]` and WoW64 variants `__wine_unix_call_wow64_funcs[]`.
- **Dependencies:** `dlopen/dlsym`, MIT/Heimdal Kerberos APIs, GSSAPI APIs (including IOV paths), Wine Unixlib call ABI.
- **Integration role:** Implements all `KRB5_CALL` targets declared in `unixlib.h`; this is the actual protocol/crypto engine behind the PE package.
- **Risks:**  
  - `krb5_error_to_status()` collapses most Kerberos failures to `STATUS_UNSUCCESSFUL`, reducing diagnosability.  
  - Multiple `FIXME` comments on buffer sizing and feature parity.  
  - WoW64 ticket-cache conversion path appears asymmetric (32-bit copy helper emphasizes server fields), worth deeper validation for EX responses.
- **Study notes:** Focus on flag mapping (`ISC_REQ_*` <-> `GSS_C_*`) and DCE-style split paths (`*_vector` vs non-vector), since these control interoperability quirks.

### `sources/gaming/wine/dlls/kerberos/unixlib.h`
- **Purpose:** Shared ABI contract for PE-to-Unix calls.
- **Important symbols/configuration:**  
  - `KERBEROS_MAX_BUF 48000`.  
  - Parameter structs for each call (`initialize_context_params`, `seal_message_params`, etc.).  
  - `enum unix_funcs` call IDs and `KRB5_CALL(func, params)` macro.
- **Dependencies:** `wine/unixlib.h`, SSPI/Kerberos data types (`KERB_QUERY_TKT_CACHE_EX_RESPONSE`, `UNICODE_STRING`, etc.).
- **Integration role:** Ensures `krb5_ap.c` and `unixlib.c` agree on call numbering, argument layout, and buffer contracts.
- **Risks:** ABI drift risk: enum order and struct layout must stay exactly synchronized with dispatch arrays.
- **Study notes:** When auditing bugs, verify three-way consistency: `enum unix_funcs` order, `__wine_unix_call_funcs[]` order, and call sites using `KRB5_CALL`.

