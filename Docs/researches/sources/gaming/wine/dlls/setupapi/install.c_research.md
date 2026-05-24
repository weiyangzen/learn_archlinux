# Research: sources/gaming/wine/dlls/setupapi/install.c

Source group: `group-019423-3cd2c4228b4f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/setupapi/fakedll.c`

- **Purpose:** Implements Wine “fake DLL” lifecycle: discover/load prebuilt fake/builtin PE files, synthesize minimal placeholder PE binaries when needed, copy/install them to target paths, and register manifest/registry resources embedded in those binaries.
- **Important symbols/configuration:**  
  `create_fake_dll()`, `cleanup_fake_dlls()`, `build_fake_dll()`, `load_fake_dll()`, `install_lib_dir()`, `create_wildcard_dlls()`, `register_fake_dll()`, `register_manifest()`.  
  Arch-specific `pe_dir` and `current_arch`; signatures `builtin_signature` / `fakedll_signature`; `WINEBUILDDIR` and `WINEDLLDIR%u`; special source markers `"*"` (synthesize) and `"-"` (delete).
- **Dependencies:** Win32 file/process APIs, PE structs/helpers (`RtlImage*`, `IMAGE_NT_HEADERS`), ATL registrar (`atl100.dll`, `IRegistrar`), Wine list/debug infrastructure, resource APIs (`EnumResourceNamesW`, `FindResourceW`), and lightweight in-file XML parsing utilities.
- **Integration role:** Called from setup install flow (`WineFakeDlls` INF key) to ensure filesystem-visible DLL placeholders exist for installers/apps that open DLL files directly. Also performs WinSxS manifest placement and deferred copy scheduling for side-by-side file entries.
- **Risks/edge cases:**  
  Global mutable state (`file_buffer`, handled DLL list, `registrar`) is process-wide and not synchronized.  
  Hand-rolled XML parser is minimal and may be brittle with unusual manifests.  
  PE synthesis is intentionally minimal; compatibility depends on consumer expectations.  
  Architecture mismatch in `read_file()` intentionally treats candidate as non-existent.
- **Study notes:** Trace path assembly carefully (`prepend_build_dir_path`, `enum_load_path`) and source semantics (`*`, `-`, wildcard expansion). Manifest flow is: parse `WINE_MANIFEST` -> build winsxs path/name -> write manifest -> queue delayed file copies.

## FILE: `sources/gaming/wine/dlls/setupapi/install.c`

- **Purpose:** Core INF-driven installer execution engine for setupapi: file copy/delete/rename queues, registry AddReg/DelReg, DLL registration/unregistration, profile items, INI updates, include/needs section chaining, and service install/remove.
- **Important symbols/configuration:**  
  Main entrypoints: `SetupInstallFromInfSectionW/A`, `SetupInstallFilesFromInfSectionW/A`, `InstallHinfSectionW/A`, `SetupInstallServicesFromInfSectionW/A`.  
  Key callbacks: `copy_files_callback`, `registry_callback`, `register_dlls_callback`, `fake_dlls_callback`, `profile_items_callback`.  
  Registry op core: `do_reg_operation()`.  
  Service helpers: `add_service()`, `del_service()`.
- **Dependencies:** INF parser/query APIs (`SetupFindFirstLineW`, `SetupGetStringFieldW`, `PARSER_get_dest_dir`), Setup file queue APIs, registry APIs, SCM APIs, COM (ShellLink, registrar-related registration paths), and fake DLL module (`create_fake_dll`, `cleanup_fake_dlls`).
- **Integration role:** Orchestrator that maps INF directives to concrete subsystem operations; this is the main bridge from declarative INF sections to file/registry/service/runtime registration effects.
- **Risks/edge cases:**  
  Several directives are stubbed/`FIXME` (`UpdateIniFields`, `Ini2Reg`, `LogConf`, `BitReg`, `CopyINF`), so behavior is incomplete vs Windows.  
  `do_register_dll()` can execute EXEs for registration and may terminate on timeout.  
  Complex flag logic (AddReg/DelReg, no-clobber, append multi-sz) is correctness-sensitive.  
  Service handling has a potential line-iteration typo in DelService loop (`FindNextMatchLineW(..., L"AddService", ...)`).
- **Study notes:** Best reading path is `SetupInstallFromInfSectionW()` top-down by `SPINST_*` flags, then callback helpers. Pay extra attention to callback-aware registration notifications and registry flag decoding.

## FILE: `sources/gaming/wine/dlls/setupapi/misc.c`

- **Purpose:** Misc helper API surface for setupapi: memory/string wrappers, privilege/security helpers, file mapping/security operations, compression detection/decompression/copy, non-interactive mode, and setup logging.
- **Important symbols/configuration:**  
  Alloc helpers: `MyMalloc/MyFree/MyRealloc`, conversion helpers: `MultiByteToUnicode/UnicodeToMultiByte`.  
  File compression: `SetupGetFileCompressionInfo*`, `SetupDecompressOrCopyFile*`, internal `detect_compression_type()`, CAB/LZ handlers.  
  Logging: `SetupOpenLog`, `SetupCloseLog`, `SetupLogErrorA/W`, guarded by `setupapi_cs`.
- **Dependencies:** Win32 file/security/token APIs, `lzexpand`, cabinet iteration (`SetupIterateCabinetW`), catalog APIs (`CryptCATAdmin*`), shell admin check (`IsUserAnAdmin`), and setupapi private defs.
- **Integration role:** Utility layer used by setupapi callers and possibly other setupapi modules; especially important for installation file handling and legacy exported helper behavior compatibility.
- **Risks/edge cases:**  
  Multiple stubs/partial implementations (`AssertFail`, `InstallCatalog`, `SetupGet/SetNonInteractiveMode` marked FIXME semantics).  
  `EnablePrivilege()` opens token with `TOKEN_QUERY` yet calls `AdjustTokenPrivileges` (may fail depending on token rights).  
  Compression detection maps NTCAB magic to `FILE_COMPRESSION_MSZIP` internally (comment says intentional), which can confuse expectations.
- **Study notes:** Compression path is straightforward decision tree: detect magic -> size query/decompress via none/LZ/CAB branch. Logging functions are ANSI-file based with W-path conversion through A variant.

## FILE: `sources/gaming/wine/dlls/setupapi/parser.c`

- **Purpose:** Implements INF parsing/storage/query backbone: parse INF text into in-memory sections/lines/fields with substitutions, then provide exported SetupAPI line/field enumeration and retrieval APIs.
- **Important symbols/configuration:**  
  Core structs: `inf_file`, `section`, `line`, `field`, `parser`.  
  State machine handlers (`LINE_START`, `SECTION_NAME`, `KEY_NAME`, etc.) and `parse_buffer()`.  
  String substitution: `PARSER_string_substW/A()`, `%...%` resolution via `[Strings]` and DIRIDs.  
  Exported APIs include `SetupOpenInfFile*`, `SetupFindFirstLine*`, `SetupGetStringField*`, `SetupGetBinaryField`, `SetupGetMultiSzField*`, `PARSER_get_dest_dir()`.
- **Dependencies:** Win32 file/mapping APIs, NTDLL charset helpers, setupapi private DIRID helpers, and general setupapi consumers (`install.c`, `query.c`).
- **Integration role:** Foundational data provider for most setupapi operations; install/query modules rely on its context iteration and substitution semantics.
- **Risks/edge cases:**  
  Hard truncation limits (`MAX_FIELD_LEN`, `MAX_STRING_LEN`) can silently clip oversized fields.  
  Parser is permissive in some malformed cases and tracks `broken_line`; behavior can diverge from strict parsers.  
  Appended INF linked list is lock-free append only; lifecycle assumes orderly close.
- **Study notes:** To understand higher-level behavior, first understand field indexing conventions (`index 0` key, then values), substitution timing (on retrieval, not parse-time), and appended-INF search order rules.

## FILE: `sources/gaming/wine/dlls/setupapi/query.c`

- **Purpose:** Implements setupapi query/info APIs around INF metadata, source disk lookup, destination paths, and original file info extraction.
- **Important symbols/configuration:**  
  `SetupGetInfInformation*`, `SetupQueryInfFileInformation*`, `SetupGetSourceFileLocation*`, `SetupGetSourceInfo*`, `SetupGetTargetPath*`, `SetupQueryInfOriginalFileInformation*`.  
  Platform section names (`SourceDisksNames.<arch>`, `SourceDisksFiles.<arch>`) with generic fallbacks.
- **Dependencies:** Parser APIs (`PARSER_get_inf_filename`, `PARSER_get_dest_dir`), standard SetupFind/SetupGet line-field APIs, and advpub/setupapi headers.
- **Integration role:** Read-only companion to parser/install: used by installers/tools to resolve where files come from/go to and to inspect INF identity/path metadata.
- **Risks/edge cases:**  
  Several functions are partial/semi-stub (`INF_PATH_LIST_SEARCH`, driver store location, version info queries, appended-INF limitations).  
  `SetupQueryInfFileInformationW` buffer length check appears off-by-one-prone (`ReturnBufferSize < len` while copying NUL-terminated string).  
  Reverse default search path handling is simplistic and easy to misread.
- **Study notes:** Most logic is “lookup section/field with arch fallback, then convert/return.” Validate behavior against Windows when relying on less-used query flags or original file metadata semantics.

