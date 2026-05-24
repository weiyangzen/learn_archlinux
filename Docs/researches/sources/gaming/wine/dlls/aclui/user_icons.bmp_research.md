# Research: sources/gaming/wine/dlls/aclui/user_icons.bmp

Source group: `group-018416-f6e9c94766ff`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/aclui/Makefile.in`
- **Purpose:** Build definition for Wine’s `aclui.dll` module.
- **Important symbols/config:** `MODULE=aclui.dll`, `IMPORTLIB=aclui`, `IMPORTS=comctl32 user32 advapi32 gdi32`, `EXTRADLLFLAGS=-Wb,--prefer-native`, `SOURCES=aclui.rc aclui_main.c`.
- **Dependencies:** Links against common controls/UI (`comctl32`, `user32`), security/account APIs (`advapi32`), and graphics (`gdi32`).
- **Integration role:** Declares this DLL as a loadable Wine component and controls link/import behavior.
- **Risks:** `--prefer-native` can change runtime behavior if native Windows `aclui` is present; debugging mismatches may be harder.
- **Study notes:** This file is the quickest map of module boundaries and external DLL dependencies.

### `sources/gaming/wine/dlls/aclui/aclui.rc`
- **Purpose:** UI/resource definition for the Security property page.
- **Important symbols/config:** Dialog `IDD_SECURITY_PROPERTIES`; controls `IDC_USERS`, `IDC_ACE_USER`, `IDC_ACE`; string `IDS_PERMISSION_FOR`; bitmap resource `IDB_USER_ICONS`.
- **Dependencies:** `resource.h`, `winresrc.h`; runtime consumers in `aclui_main.c`.
- **Integration role:** Supplies dialog layout, text, and icon assets used by `CreateSecurityPage`/`EditSecurity`.
- **Risks:** Hardcoded English strings and fixed dialog geometry may limit localization/resize behavior; control IDs must stay aligned with code.
- **Study notes:** The dialog is a two-list model: principals list (users/groups) and permission matrix (Allow/Deny columns).

### `sources/gaming/wine/dlls/aclui/aclui.spec`
- **Purpose:** Wine export specification for the DLL ABI.
- **Important symbols/config:** Exports `CreateSecurityPage(ptr)`, `EditSecurity(long ptr)`, and external symbol `IID_ISecurityInformation`.
- **Dependencies:** Must match function signatures/visibility in `aclui_main.c` and expected Windows ACLUI API surface.
- **Integration role:** Defines how other modules/app code call into this DLL.
- **Risks:** ABI/signature drift here will break callers even if C code compiles.
- **Study notes:** Treat this as the contract file; verify exports whenever function prototypes change.

### `sources/gaming/wine/dlls/aclui/aclui_main.c`
- **Purpose:** Core implementation of a simplified ACL editor property page and wrapper dialog (`EditSecurity`).
- **Important symbols/config:**
  - Data structures: `struct user`, `struct security_page`.
  - API entrypoints: `CreateSecurityPage`, `EditSecurity`, `DllMain`.
  - Core flows: `security_page_init_dlg`, `init_users`, `init_access_list`, `update_access_list`, `compute_access_masks`.
  - Resource usage: `IDS_PERMISSION_FOR`, `IDD_SECURITY_PROPERTIES`, `IDB_USER_ICONS`.
- **Dependencies:** Win32 UI APIs (property sheets, list views), ACL APIs (`GetSecurityDescriptorDacl`, `GetAce`, `LookupAccountSidW`, `EqualSid`), `ISecurityInformation` COM interface, common controls image lists.
- **Integration role:** Bridges caller-provided `ISecurityInformation` to a UI showing principals and effective Allow/Deny flags from DACL ACEs.
- **Risks:**
  - Partial ACE handling: only `ACCESS_ALLOWED_ACE_TYPE` and `ACCESS_DENIED_ACE_TYPE`; other ACE types logged as FIXME and ignored.
  - SID lifetime assumption: `user->sid` points into descriptor-owned memory (`page->sd`); safe only while `sd` stays alive.
  - `InitCommonControls()` is legacy/minimal; modern control class init can be stricter.
  - No editing/write-back path shown; this appears primarily read/display-oriented in this snippet.
- **Study notes:**
  - Permission display is mask aggregation per SID, then compared against `SI_ACCESS_GENERAL` entries.
  - String loading uses `FormatMessageW` from module resources (`load_formatstr`), requiring `LocalFree`.
  - Cleanup ownership is centralized in `security_page_free` via `PSPCB_RELEASE` callback.

### `sources/gaming/wine/dlls/aclui/resource.h`
- **Purpose:** Shared numeric resource/control ID definitions.
- **Important symbols/config:** `IDD_SECURITY_PROPERTIES=100`, `IDC_USERS=101`, `IDC_ACE_USER=110`, `IDC_ACE=111`, `IDS_PERMISSION_FOR=1000`, `IDB_USER_ICONS=2000`, `IDB_CHECKBOX=2001`.
- **Dependencies:** Included by `.rc` and `.c`; IDs are consumed by dialog/control lookup and resource loads.
- **Integration role:** Maintains stable ID mapping between resource compiler output and runtime code.
- **Risks:** ID collisions or renumbering without synchronized code changes will cause silent UI misbinding.
- **Study notes:** `IDB_CHECKBOX` is defined but not used in the provided C/RC paths, suggesting planned or legacy functionality.

### `sources/gaming/wine/dlls/aclui/user_icons.bmp`
- **Purpose:** Bitmap strip resource used for principal icons in the user/group list.
- **Important symbols/config:** Referenced as `IDB_USER_ICONS`; loaded into an image list (`18x18`, count `2`, magenta mask `RGB(255,0,255)` in code).
- **Dependencies:** Bound through `.rc` and consumed by `create_image_list()` in `aclui_main.c`.
- **Integration role:** Provides visual distinction for group vs user (`item.iImage` selection logic).
- **Risks:** Binary asset is opaque in text review; dimension/mask/color-format mismatches can cause broken icons at runtime.
- **Study notes:** Since this is binary data, semantic validation should be done by runtime rendering/tests, not text inspection.

