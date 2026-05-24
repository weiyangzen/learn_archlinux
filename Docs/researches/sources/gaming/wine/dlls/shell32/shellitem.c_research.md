# Research: sources/gaming/wine/dlls/shell32/shellitem.c

Source group: `group-019440-922c4145f87a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/shell32/shellitem.c`

- **Purpose:** Implements Wine’s `IShellItem2` object model, `IShellItemArray`/`IEnumShellItems`, and creation helpers (`SHCreateItemFromIDList`, parsing-name/relative-name helpers, data-object conversion). Also includes a minimal `ICustomDestinationList` class stub.
- **Important symbols/configuration:**  
  `struct shell_item` (shared state for `IShellItem2`, `IPersistIDList`, `IShellItemImageFactory`), `ShellItem2_Vtbl`, `ShellItem_IPersistIDList_Vtbl`, `ShellItem_IShellItemImageFactory_Vtbl`, `IShellItemArrayImpl`, `IEnumShellItemsImpl`, `CustomDestinationList`.
- **Dependencies:** PIDL helpers (`ILClone`, `ILCombine`, `ILFindLastID`, `ILRemoveLastID`), shell folder binding (`SHGetDesktopFolder`, `IShellFolder_BindToObject`, `GetUIObjectOf`), clipboard/data-object formats (`CFSTR_SHELLIDLISTW`, `CF_HDROP`), known-folder APIs.
- **Integration role:** Core bridge from PIDLs/data objects/known folders to COM shell items used by file dialogs, context-menu pipelines, and shell namespace consumers.
- **Risks/gaps:**  
  Many `IShellItem2` property APIs are `E_NOTIMPL`; `IShellItemImageFactory::GetImage` returns a dummy 1x1 bitmap; `CustomDestinationList` methods are all stubs; weak validation around some data-object parsing paths; `IEnumShellItems_fnSkip` can behave badly for empty arrays (`count-1` underflow case).
- **Study notes:** Focus first on `SHCreateItemFromIDList` and `ShellItem_BindToHandler` BHID flow (`SFObject`, `SFUIObject`, `DataObject`), then array/enumerator behavior and failure semantics (`S_OK` vs `S_FALSE`) for compatibility tests.

---

### `sources/gaming/wine/dlls/shell32/shelllink.c`

- **Purpose:** Main Shell Link (`.lnk`) implementation for Wine: load/save binary link format, `IShellLinkA/W`, `IPersistFile`, `IPersistStream`, `IShellLinkDataList`, `IShellExtInit`, `IContextMenu`, `IObjectWithSite`, `IPropertyStore`.
- **Important symbols/configuration:**  
  `LINK_HEADER`, `LOCATION_INFO`, `LOCAL_VOLUME_INFO`, `volume_info`, `IShellLinkImpl`; flags like `SLDF_HAS_*`, `SLDF_UNICODE`; MSI advertised shortcut GUIDs (`SHELL32_AdvtShortcutProduct/Component`).
- **Dependencies:** COM stream APIs, PIDL serialization (`ILLoadFromStream`, `ILSaveToStream`), path functions (`Path*`, `SearchPathW`), MSI/AppMgmt (`CommandLineFromMsiDescriptor`), process launch for `winemenubuilder.exe`, shell execute.
- **Integration role:** Central `.lnk` compatibility layer used by Recent Docs, shell context menu “Open”, shell extension init, and any app reading/writing Windows shortcuts.
- **Risks/gaps:**  
  Parsing/writing has partial validation only; many interfaces are partial/stub (`IPropertyStore`, DataList methods). Potential leak: `Stream_WriteAdvertiseInfo()` allocates with `LocalAlloc` and never frees buffer. `IPersistStream_Save` returns `S_OK` unconditionally at end, masking prior write failures. Some setters (`SetWorkingDirectory`, `SetRelativePath`) assume non-NULL input and can fault if callers pass `NULL`.
- **Study notes:** Trace end-to-end load/save path (`IPersistFile_Load` -> `IPersistStream_Load`; save inverse), then advertised-shortcut handling and `ShellLink_InvokeCommand` execution path for real-world behavior mismatches.

---

### `sources/gaming/wine/dlls/shell32/shellole.c`

- **Purpose:** OLE/COM glue layer for shell32: class registration/factory dispatch (`DllGetClassObject`, `SHCoCreateInstance`), memory/drag-drop/property-storage wrappers, plus `IShellImageData` and `IShellImageDataFactory`.
- **Important symbols/configuration:**  
  `InterfaceTable[]` maps CLSIDs to constructors; `IDefClFImpl` default class factory; `ShellImageData` (`path`, `GpImage *image`) and `ShellImageDataVtbl`; singleton `ShellImageDataFactory`.
- **Dependencies:** COM (`CoCreateInstance`, class factories), registry (`InprocServer32`, optional `LoadWithoutCOM`), GDI+ image decode/draw (`GdipLoadImageFromFile`, thumbnail and draw APIs), property-set storage APIs.
- **Integration role:** Entry point for creating many shell COM objects and for image decode services exposed via shell32 COM interfaces.
- **Risks/gaps:**  
  `IShellImageData` is mostly stubbed (animation/pages/properties/editing); factory refcount is fake/static (`AddRef` returns 2, `Release` returns 1); limited error checks in `create_shellimagedata_from_path`; several legacy wrappers are thin and assume underlying COM availability.
- **Study notes:** For behavior work, prioritize `SHCoCreateInstance` fallback logic and `ShellImageData_Decode/Draw/GetSize` since those are the actually implemented image paths.

---

### `sources/gaming/wine/dlls/shell32/shellord.c`

- **Purpose:** Large collection of ordinal/legacy shell32 exports, mixing compatibility shims, partial implementations, and stubs (Win9x/NT behavioral bridges).
- **Important symbols/configuration:**  
  `SHWFF_*`, `RSH_*`, MRU helper structs/flags (`CREATEMRULISTA`, `MRUF_*`), prop-sheet extension array structs (`PSXA`, `PSXA_CALL`), internal `InternalDropSource`.
- **Dependencies:** Registry-heavy behavior (`Explorer\\Advanced`, `Policies\\Explorer`, `RecentDocs`, `CabinetState`), COM/OLE (`CoCreateInstance`, drag-drop), common dialogs (`GetOpenFileName`), shell link creation via `IShellLinkW`.
- **Integration role:** Provides backward-compatible exported entry points used by older apps/installers/shell extensions, plus practical helpers like `SHAddToRecentDocs`, `SHGetNewLinkInfoW`, `DoEnvironmentSubst`, prop-sheet extension loading.
- **Risks/gaps:**  
  Many APIs are stubs returning placeholder success/failure (behavior drift risk). `SHAddToRecentDocs` is complex ANSI-centric logic with policy/MRU assumptions and fragile binary MRU format handling. Multiple functions log `FIXME` but still return success, which can hide unsupported behavior.
- **Study notes:** Treat this file as compatibility surface: identify which ordinals are actively used by target apps, then prioritize tests around implemented paths (`SHAddToRecentDocs`, prop-sheet array creation, `DoEnvironmentSubstW`, `IsUserAnAdmin`) and ignore pure stubs until demanded.

