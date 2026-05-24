# Research: sources/gaming/wine/include/wintrust.h

Source group: `group-019969-c1802901c811`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/include/wintrust.h`
- **Purpose:** Declares Wine’s WinTrust/Authenticode-facing ABI: trust input descriptors, provider pipeline structs, policy/action registration, and `WinVerifyTrust` entry points.
- **Important symbols/config:**
  - Core input types: `WINTRUST_FILE_INFO`, `WINTRUST_CATALOG_INFO`, `WINTRUST_BLOB_INFO`, `WINTRUST_SGNR_INFO`, `WINTRUST_CERT_INFO`.
  - Orchestrator type: `WINTRUST_DATA` (`dwUnionChoice`, `dwStateAction`, `dwProvFlags`, `pSignatureSettings`).
  - Provider internals: `CRYPT_PROVIDER_DATA`, `CRYPT_PROVIDER_FUNCTIONS`, `CRYPT_PROVIDER_SGNR`, `CRYPT_PROVIDER_CERT`, trust-step error constants.
  - Signature settings: `WINTRUST_SIGNATURE_SETTINGS` + `WSS_*` in/out flags.
  - API surface: `WinVerifyTrust`, `WinVerifyTrustEx`, action registration/load helpers, `WTHelper*` chain helpers.
  - Layout control: `#pragma pack(push,8)`.
- **Dependencies:** `wincrypt.h` types (cert stores, contexts, chain, message/signer structures), SIP-related forward declarations, Windows base types (`HWND`, `HANDLE`, `GUID`, etc.).
- **Integration role:** Contract between callers and Wine’s trust providers; also defines plugin-like provider callbacks used by the trust engine/policy chain.
- **Risks:** `cbStruct`/offset-sensitive ABI, union misuse (`dwUnionChoice` must match active pointer), `VERIFY`/`CLOSE` state lifecycle mistakes, many overlapping revocation/policy flags, and packing/alignment breakage if consumers diverge.
- **Study notes:** Trace runtime behavior in `WinVerifyTrust(Ex)` implementations and provider callback dispatch; verify how `TRUSTERROR_STEP_*` is populated and how multi-signature (`WSS_*`) paths are handled.

### `sources/gaming/wine/include/winusb.h`
- **Purpose:** Minimal WinUSB public header shim.
- **Important symbols/config:** `WINUSB_INTERFACE_HANDLE` typedef and `WinUsb_Free()` declaration.
- **Dependencies:** Base Windows typedefs/macros (`PVOID`, `BOOL`, `WINAPI`), plus C/C++ linkage guards.
- **Integration role:** Lets code compile/link against at least interface-handle cleanup API.
- **Risks:** Extremely incomplete surface (only free); callers expecting broader WinUSB APIs need other declarations/implementation support.
- **Study notes:** Check corresponding `dlls/winusb` exports to confirm whether this header is intentionally minimal or still under expansion.

### `sources/gaming/wine/include/winuser.h`
- **Purpose:** Primary User32 ABI header for Wine: windowing, messaging, input, hooks, menus, dialogs, DPI, touch/pointer, accessibility, and huge API prototype set.
- **Important symbols/config:**
  - Import/export switch: `WINUSERAPI` depends on `_USER32_` / `WINE_UNIX_LIB`.
  - Pulls constants from `winuser.rh`; defines callback types (`WNDPROC`, `DLGPROC`, hooks, timers, win-event callbacks).
  - Extensive structs (`MSG`, `WNDCLASS*`, `CREATESTRUCT*`, `RAWINPUT*`, `TOUCHINPUT`, `POINTER_*`, menu/dialog/UI structs).
  - A/W duality via `DECL_WINELIB_TYPE_AW` and `WINELIB_NAME_AW`.
  - Conditional blocks: `STRICT`, `_WINGDI_`, `_WIN64`, `_WIN32_WINNT`, `RC_INVOKED`, `__WINESRC__` (including inline RECT helpers and internal hook structs).
- **Dependencies:** `winuser.rh` plus foundational Windows headers/types (GDI, kernel/user types, security, DPI enums, etc. from broader include graph).
- **Integration role:** Core contract for app code and Wine’s user32 implementation; governs symbol names, struct layouts, constants, and compile-time feature visibility.
- **Risks:** Macro/typedef collisions, A/W misuse, 32/64-bit offset pitfalls (`GWL_*` vs `GWLP_*`), compile-time feature gates causing silent API absence, and ABI sensitivity for packed/size-tagged structs.
- **Study notes:** For behavior work, map this header’s declarations to user32 implementation files and conformance tests; pay special attention to newer pointer/DPI APIs and legacy alias macros.

### `sources/gaming/wine/include/winuser.rh`
- **Purpose:** Shared constant/resource header (messages, virtual keys, styles, control IDs, menu flags, syscommand values, etc.) used by both C and resource compilation paths.
- **Important symbols/config:**
  - `__MSABI_LONG(x)` portability macro for LP64 vs LLP64 constant typing.
  - `MAKEINTRESOURCE` handling under `RC_INVOKED`.
  - Large constant blocks gated by `NOWINMESSAGES`, `NOWINSTYLES`, `NOCLIPBOARD`, `NOMENUS`, `NOSYSCOMMANDS`, etc.
  - Defines canonical IDs (`WM_*`, `VK_*`, `WS_*`, `BS_*`, `ES_*`, `CF_*`, `SC_*`, OEM resource ordinals).
- **Dependencies:** Preprocessor environment and `MAKEINTRESOURCE`; consumed by `winuser.h` and `.rc` workflows.
- **Integration role:** Single-source numeric definitions to keep user32 API constants consistent across C code and resource scripts.
- **Risks:** Numeric drift from Windows SDK values, guard-macro-dependent omissions, and signed-width issues if `__MSABI_LONG` usage is bypassed.
- **Study notes:** When debugging mismatched behavior, verify message/style constants here first, then confirm parity with tests and any platform-specific conditional paths.

