# Research: sources/gaming/wine/dlls/credui/credui_resources.h

Source group: `group-018560-eb3bde10fa4d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/credui/Makefile.in`
- **Purpose:** Build recipe for `credui.dll` in Wine.
- **Important symbols/configuration:**  
  - `MODULE = credui.dll`, `IMPORTLIB = credui`  
  - `EXTRADEFS = -D_CREDUI_` for conditional compilation  
  - `IMPORTS = comctl32 user32 advapi32`  
  - `EXTRADLLFLAGS = -Wb,--prefer-native` (prefer native DLL behavior if available)  
  - `SOURCES`: `banner.svg`, `credui.rc`, `credui_main.c`
- **Dependencies:** UI/common controls + Win32 user APIs + credential/security APIs.
- **Integration role:** Connects C code + resources into exported `credui` module.
- **Risks:** `--prefer-native` can change runtime behavior vs builtin implementation during testing.
- **Study notes:** Track how resource pipeline turns `banner.svg` into `banner.bmp` consumed by `.rc`.

## `sources/gaming/wine/dlls/credui/banner.bmp`
- **Purpose:** Embedded bitmap banner used by credential dialog resource.
- **Important symbols/configuration:** BMP header indicates a **320x60, 24-bit** image, matching dialog banner slot.
- **Dependencies:** Loaded via `IDB_BANNER` resource in `credui.rc`; displayed through `STM_SETIMAGE`.
- **Integration role:** Static visual branding in prompt UI.
- **Risks:** Binary asset is opaque in diffs; easy to desync from SVG source.
- **Study notes:** Prefer editing `banner.svg` and regenerating BMP rather than hand-editing binary.

## `sources/gaming/wine/dlls/credui/banner.svg`
- **Purpose:** Vector source for banner artwork.
- **Important symbols/configuration:**  
  - Canvas: `320x60`  
  - Background gradients (`radialGradient10097`, `linearGradient10083`)  
  - Decorative mirrored white wave overlays (`g10778`)  
  - Key/credential icon groups (`g7413`, `g6765`) with multiple gradient/shadow layers.
- **Dependencies:** Inkscape-authored SVG; indirectly feeds bitmap resource.
- **Integration role:** Source-of-truth design asset for `banner.bmp`.
- **Risks:** Complex transforms/gradients may render differently across SVG tools.
- **Study notes:** If visuals change unexpectedly, verify export path and color-stop IDs first.

## `sources/gaming/wine/dlls/credui/credui.rc`
- **Purpose:** Resource script for dialog layout, strings, and bitmap binding.
- **Important symbols/configuration:**  
  - String table includes title/message format and warning texts (incorrect password, Caps Lock).  
  - `IDD_CREDDIALOG` defines controls: banner, message label, username comboboxex, password edit, save checkbox, OK/Cancel.  
  - `IDB_BANNER BITMAP banner.bmp` with `/* @makedep: banner.bmp */`.
- **Dependencies:** `credui_resources.h` IDs; Win32 dialog/control classes.
- **Integration role:** UI contract consumed by `credui_main.c` (`DialogBoxParamW`, `GetDlgItem`, `LoadStringW`).
- **Risks:** Hard-coded dimensions/English defaults; localization and DPI behavior may diverge from native.
- **Study notes:** Control IDs align directly with command handling branches in `CredDialogProc`.

## `sources/gaming/wine/dlls/credui/credui.spec`
- **Purpose:** Export table definition for `credui.dll`.
- **Important symbols/configuration:**  
  - Implemented exports include `CredUIPromptForCredentialsW`, `CredUIConfirmCredentialsW`, `CredUIParseUserNameW`, `SspiPromptForCredentialsW`, etc.  
  - Many ANSI/legacy functions are `stub`.  
  - Some COM exports (`DllGetClassObject`) remain stub; registration exports marked `-private`.
- **Dependencies:** Must match function signatures/calling conventions used by callers.
- **Integration role:** ABI surface between Wine and Windows applications.
- **Risks:** Stubs returning partial behavior can break apps expecting full credential APIs.
- **Study notes:** Compare this file with `credui_main.c` to identify implemented vs missing surface area.

## `sources/gaming/wine/dlls/credui/credui_main.c`
- **Purpose:** Core implementation of credential UI flow, credential lookup/save, and selected API exports.
- **Important symbols/configuration:**  
  - Global state: `pending_credentials_list` + `csPendingCredentials` for deferred confirmation flow.  
  - `DllMain`: initializes common controls, cleans pending credentials securely on detach.  
  - `save_credentials()`: writes `CREDENTIALW` via `CredWriteW` (`CRED_TYPE_GENERIC` or `CRED_TYPE_DOMAIN_PASSWORD`).  
  - Dialog subsystem: `cred_dialog_params`, `CredDialogInit`, `CredDialogProc`, `CredDialogCommandOk`.  
  - UX helpers: username combo population from `CredEnumerateW`, Caps Lock / incorrect-password balloon tips via tooltip control and subclassed password edit proc.  
  - API implementations:  
    - `CredUIPromptForCredentialsW` (main path, including auto-fill and optional persistence/deferred confirm)  
    - `CredUIConfirmCredentialsW` (commit/discard pending creds)  
    - `CredUIParseUserNameW` (parses `domain\user` or `user@domain`)  
    - `SspiPromptForCredentialsW` (partial wrapper around prompt + identity packaging)  
  - Stubbed or incomplete: `CredUIStoreSSOCred*`, `CredUIReadSSOCred*`, `CredUIInitControls`, `CredUIPromptForWindowsCredentialsW`, `CredPackAuthenticationBufferW`, `CredUnPackAuthenticationBufferW`.
- **Dependencies:** Win32 UI (`user32`, `comctl32`), credential APIs (`wincred`), SSPI types (`sspi.h`), Wine list/debug utilities.
- **Integration role:** Main behavioral bridge for apps invoking CredUI APIs under Wine.
- **Risks:**  
  - Large API surface still stubbed (`ERROR_CALL_NOT_IMPLEMENTED`/placeholder success).  
  - Sensitive data handling is mostly careful (`SecureZeroMemory`) but not uniformly applied to all temporary buffers.  
  - Behavior differences vs native likely around flags, UI nuances, and marshaled credential handling (`FIXME` present).
- **Study notes:** Highest-value follow-ups are unimplemented pack/unpack APIs and deeper `SspiPromptForCredentialsW` parity.

## `sources/gaming/wine/dlls/credui/credui_resources.h`
- **Purpose:** Shared numeric IDs for dialog controls, bitmap, and string resources.
- **Important symbols/configuration:**  
  - Dialog/control IDs: `IDD_CREDDIALOG`, `IDC_USERNAME`, `IDC_PASSWORD`, `IDC_MESSAGE`, `IDC_SAVE`.  
  - Resource IDs: `IDB_BANNER`, `IDS_*` message/title constants.
- **Dependencies:** Included by both `.rc` and C implementation.
- **Integration role:** Prevents ID drift between UI resource definitions and runtime message handling.
- **Risks:** Any ID mismatch silently breaks control lookup or string loading.
- **Study notes:** Keep this as canonical ID mapping when modifying dialog controls or strings.

