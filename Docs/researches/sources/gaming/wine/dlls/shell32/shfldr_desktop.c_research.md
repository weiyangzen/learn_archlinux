# Research: sources/gaming/wine/dlls/shell32/shfldr_desktop.c

Source group: `group-019441-f010e048ae5d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/shell32/shellpath.c`

**Purpose**
- Central `shell32` path/folder layer: ANSI/Unicode thunks for many `Path*` APIs, CSIDL/known-folder resolution, folder registration/bootstrap, and COM implementations for `IKnownFolder*` plus app destination/list stubs.

**Important symbols / configuration**
- `CSIDL_Type` + huge `CSIDL_Data[]`: canonical mapping from CSIDL index to `KNOWNFOLDERID`, category, parent, relative path, parsing name, attributes, flags.
- Path thunk wrappers: `PathAppendAW`, `PathCombineAW`, `PathResolveAW`, etc.
- Core path/folder resolution:
  - `_SHGetDefaultValue()`
  - `_SHGetCurrentVersionPath()`
  - `_SHGetUserProfilePath()`
  - `_SHGetAllUsersProfilePath()`
  - `_SHExpandEnvironmentStrings()`
  - `SHGetFolderPathAndSubDirW()` (main dispatcher)
- Known-folder APIs/objects:
  - `SHGetKnownFolderPath`, `SHGetKnownFolderIDList`, `SHGetKnownFolderItem`
  - `knownfolder` (`IKnownFolder`) and `foldermanager` (`IKnownFolderManager`) implementations.
- Initialization/bootstrap:
  - `_SHRegisterUserShellFolders`, `_SHRegisterCommonShellFolders`
  - `create_extra_folders()`, `set_folder_attributes()`, `register_system_knownfolders()`
  - `SHELL_RegisterShellFolders()` orchestrates setup.
- Wine/Linux integration:
  - XDG parsing (`init_xdg_dirs`, `get_xdg_path`)
  - mountmgr link creation (`create_link`, `_SHCreateSymbolicLink`).

**Dependencies**
- Win32 registry/filesystem/security/token APIs (`Reg*`, `GetTokenInformation`, `ConvertSidToStringSidW`, `SHFileOperationW`, etc.).
- Shell/pidl helpers (`_ILCreate*`, `SHILCreateFromPathW`).
- COM (`IUnknown`, `CoTaskMemAlloc`).
- Wine-specific mount manager ioctl (`IOCTL_MOUNTMGR_DEFINE_SHELL_FOLDER`).

**Integration role**
- This file is the backbone for other shell folders and UI code needing canonical folder paths or PIDLs.
- Bridges legacy CSIDL and newer known-folder interfaces, plus persists resolved values into registry keys expected by Windows apps.

**Risks / gaps**
- Many stubs return success or `E_NOTIMPL` (`PathMakeUniqueName*`, `PathQualify*`, `PathProcessCommand*`, `IApplicationDestinations`, `IApplicationDocumentLists`, parts of known-folder manager).
- `PathGetShortPathAW()` unconditionally calls `PathGetShortPathA()` after possible `W` call (likely thunk bug).
- Heavy `MAX_PATH` fixed buffers throughout; potential truncation/edge overflow behavior differences.
- Resolution functions have side effects (creating registry keys, writing defaults, creating directories/symlinks) during “get path” flows.
- Token handling for non-current users is partial in some paths; behavior may diverge from Windows in multi-user scenarios.
- Known-folder redirection copy/move/delete path (`redirect_known_folder`) has limited transactional safety.

**Study notes**
- Read execution flow in this order: `SHGetKnownFolderPath` → `SHGetFolderPathAndSubDirW` → `_SHGet*Path` helpers → `_SHExpandEnvironmentStrings`.
- Use `CSIDL_Data[]` as the authoritative compatibility table when validating folder behavior.

---

## `sources/gaming/wine/dlls/shell32/shellreg.c`

**Purpose**
- Thin shell32 registry API surface (`SHReg*`) plus session-scoped explorer key creation.

**Important symbols**
- Wrapper exports: `SHRegOpenKeyA/W`, `SHRegQueryValueA/W`, `SHRegQueryValueExA/W`, `SHRegCloseKey`.
- `SHCreateSessionKey()` creates `HKCU\Software\Microsoft\Windows\CurrentVersion\Explorer\SessionInfo\<session>` as volatile key.

**Dependencies**
- Mostly direct `Reg*` Win32 registry APIs.
- `ProcessIdToSessionId` for per-session key naming.

**Integration role**
- Compatibility glue for callers expecting shell32 registry helper exports rather than calling advapi32 directly.

**Risks / gaps**
- `SHRegDeleteKeyW()` is a stub returning `0` (success-like), so callers may assume deletion happened when it did not.
- `SHRegQueryValueExW()` comment notes missing `REG_EXPAND_SZ` expansion behavior.
- Return typing is `HRESULT` but wrappers often pass raw Win32/LSTATUS values, which can be semantically inconsistent.

**Study notes**
- Treat this file as compatibility shims; correctness depends on exact Windows return-code semantics for each wrapper.

---

## `sources/gaming/wine/dlls/shell32/shellstring.c`

**Purpose**
- String conversion helpers between ANSI/Unicode/OLE forms and small shell formatting utility (`CheckEscapes*`).

**Important symbols**
- `StrRetToStrNAW()` bridges `STRRET` to A/W buffers via `StrRetToBufA/W`.
- `StrToOleStr*` and `OleStrToStrN*` conversion pairs.
- `CheckEscapesA/W()` adds quotes if path contains special chars (`space`, `"`, `,`, `;`, `^`).

**Dependencies**
- `MultiByteToWideChar`, `WideCharToMultiByte`, `StrPBrkW`, `lstr*` APIs.
- `SHELL_OsIsUnicode()` thunk routing model.

**Integration role**
- Utility layer used by shell parsing/display code paths that must preserve old A/W behavior.

**Risks / gaps**
- “BOOL” converters return conversion lengths/nonzero, not strict `TRUE/FALSE` semantics.
- `CheckEscapesA` allocates by `len`; correctness assumes caller-provided `len` is sensible and includes room.
- Minimal validation and many legacy API assumptions.

**Study notes**
- These functions are small but heavily compatibility-sensitive; tests should compare exact Win32 edge behavior (empty strings, short buffers, unterminated input).

---

## `sources/gaming/wine/dlls/shell32/shfldr.h`

**Purpose**
- Shared internal header for shell folder implementations (column metadata, parsing helpers, binding/comparison utilities, GUID formatting helpers).

**Important symbols**
- `shvheader` describes folder view columns (`fmtid`, property ID, display format/state).
- Helper APIs declared for folder implementations:
  - `SHELL32_GetColumnDetails`, `shellfolder_map_column_to_scid`, `shellfolder_get_file_details`
  - Parsing/binding helpers (`SHELL32_ParseNextElement`, `SHELL32_BindToChild`, etc.).
- Macros `GET_SHGDN_FOR`, `GET_SHGDN_RELATION` for display-name flag decoding.
- `SHELL32_GUIDToStringA/W` inline formatters.
- Wine-specific GUIDs: `CLSID_UnixFolder`, `CLSID_UnixDosFolder`.

**Dependencies**
- `stgprop.h` property IDs and shell COM interfaces.

**Integration role**
- Contract surface across shell virtual-folder source files; keeps behavior consistent across desktop/my-computer/fs-like folder objects.

**Risks / gaps**
- Inline GUID string formatting relies on fixed `CHARS_IN_GUID` sizing and caller buffer correctness.
- Header centrality means signature changes ripple broadly.

**Study notes**
- Use this header as the map of reusable folder-framework primitives before diving into per-folder `.c` files.

---

## `sources/gaming/wine/dlls/shell32/shfldr_desktop.c`

**Purpose**
- Implements Desktop virtual folder COM object (`IShellFolder2`, `IPersistFolder2`) and partial `IActiveDesktop`.

**Important symbols**
- `IDesktopFolderImpl` with cached singleton `cached_sf`.
- Core `IShellFolder2` methods:
  - `ParseDisplayName` handles CLSID paths (`::{...}`), drive/UNC/unix paths, shell URLs, bind-context PIDLs.
  - `EnumObjects` builds desktop list (`MyComputer`, namespace extensions, physical desktop directory).
  - `GetUIObjectOf`, `GetDisplayNameOf`, `GetAttributesOf`, column metadata methods.
- Namespace extension enumeration via registry:
  - `add_shell_namespace_extensions()` reads `...\Explorer\Desktop\Namespace` and skips `SFGAO_NONENUMERATED`.
- Constructor/lifecycle:
  - `ISF_Desktop_Constructor`, `release_desktop_folder`.
- `IActiveDesktop` is mostly stubbed (`E_NOTIMPL` for functional methods).

**Dependencies**
- PIDL constructors/helpers (`_ILCreate*`, `ILCombine`, `_ILSimpleGetTextW`).
- Shell helper utilities from `shfldr.h` and other shell32 modules.
- Registry and URL parsing (`ParseURLW`, `SHGetValueW`).
- External `IEParseDisplayNameWithBCW` from `shdocvw`.

**Integration role**
- Root namespace entry point for shell browsing/parsing; delegates child binding to filesystem/virtual folders and supplies desktop-specific enumeration/UI objects.

**Risks / gaps**
- Reference counting is intentionally nonstandard for cached singleton (`AddRef` returns 2, `Release` returns 1), which can surprise COM-lifetime assumptions.
- Several methods are stubs (`BindToStorage`, `SetNameOf`, many `IActiveDesktop` methods).
- Registry-driven namespace extension loading can expose behavior differences if attributes or keys are missing/malformed.
- Parsing logic has many branches; edge-case regressions likely in path/URL/CLSID crossover inputs.

**Study notes**
- For behavior debugging, trace `ISF_Desktop_fnParseDisplayName` and `ISF_Desktop_fnGetDisplayNameOf` first; they define most name-resolution compatibility behavior.

