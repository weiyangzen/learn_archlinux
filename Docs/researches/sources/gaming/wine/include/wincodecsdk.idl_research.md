# Research: sources/gaming/wine/include/wincodecsdk.idl

Source group: `group-019958-60f5b5ca0766`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/include/winbase.h`
- **Purpose**: Core Win32 base API contract for Wine. Defines fundamental constants, structs, typedefs, and a very large function prototype surface (process/thread, file I/O, memory, sync, security, resources, console-adjacent, etc.).
- **Important symbols/config**:
  - Handle/sentinel constants: `INVALID_HANDLE_VALUE`, `INFINITE`, `WAIT_*`, `STD_*_HANDLE`.
  - Core structs: `OVERLAPPED`, `STARTUPINFO[A/W]`, `PROCESS_INFORMATION`, `ACTCTX*`, `DCB`, `COMMTIMEOUTS`, `MEMORYSTATUS`, file info structs.
  - Flag families: `CreateProcess` flags, `CreateFile` flags, `LoadLibraryEx` flags, copy/move flags, `INIT_ONCE` flags, SRW/condition variable aliases.
  - A/W dispatch pattern via `WINELIB_NAME_AW(...)`, plus some inline wrappers (e.g., `CopyFile`, `DeleteFile`, `MoveFile`).
  - Wine-internal helpers: `wine_get_unix_file_name`, `wine_get_dos_file_name`.
- **Dependencies**: Pulls many API-set headers (`libloaderapi.h`, `processthreadsapi.h`, `memoryapi.h`, etc.), NT-style RTL types, and Win32 primitive types from broader Wine headers.
- **Integration role**: Acts as the central compatibility layer for user-mode Win32 ABI exposure; many other Wine headers and implementations rely on these exact signatures/layouts.
- **Risks**:
  - ABI/layout sensitivity for packed/bitfield structs and unions (`OVERLAPPED`, `DCB`, activation context types).
  - Macro aliasing/inline wrappers can create subtle call differences across build modes (`WINE_NO_UNICODE_MACROS`, `__WINESRC__`).
  - Legacy and modern APIs coexist; misuse of obsolete APIs (`OpenFile`, `_l*`) can cause portability/security issues.
  - Apparent naming inconsistency in `#define MoveFileTransacted WINELIB_NAME_AW(MoveFiletransacted)` (case mismatch looks suspicious).
- **Study notes**: Read this as a contract header, not behavior. For semantics, pair each API family with its implementation modules (`kernel32`, `ntdll`, `advapi32`) and check `__WINESRC__` conditional paths.

## `sources/gaming/wine/include/winber.h`
- **Purpose**: Declares BER (Basic Encoding Rules) helper API used by LDAP-style encoding/decoding flows.
- **Important symbols/config**:
  - Constants: `LBER_ERROR`, `LBER_DEFAULT`.
  - Types: `ber_int_t`, `ber_tag_t`, `ber_len_t`.
  - Lifecycle/API surface: `ber_alloc_t`, `ber_init`, `ber_free`, `ber_bvdup`, `ber_bvfree`, `ber_printf`, `ber_scanf`, tag/element walkers.
- **Dependencies**: Requires external definitions of `BerElement`, `BERVAL`, `ULONG`; this header is a thin declaration layer.
- **Integration role**: Provides interop-compatible BER function signatures for components that parse or emit LDAP/ASN.1 BER payloads.
- **Risks**:
  - Ownership discipline is critical (`__WINE_DEALLOC` annotations indicate required free routine pairs).
  - Variadic format APIs (`ber_printf`, `ber_scanf`) are format-string sensitive.
- **Study notes**: Map each allocator to its matching free call before touching parser code.

## `sources/gaming/wine/include/wincodec.idl`
- **Purpose**: Main WIC (Windows Imaging Component) IDL contract: enums, structs, pixel/container GUIDs, CLSIDs, and COM interfaces for image decode/encode/transform/metadata access.
- **Important symbols/config**:
  - Global constants/enums: `WINCODEC_SDK_VERSION`, decode/cache/dither/interpolation/palette/compression options.
  - Massive pixel format GUID catalog (`GUID_WICPixelFormat*`) and container GUIDs (`GUID_ContainerFormat*`).
  - Core interfaces: `IWICImagingFactory`, `IWICBitmapSource`, `IWICBitmapDecoder/Encoder`, `IWICFormatConverter`, `IWICStream`, metadata query interfaces, DDS interfaces, `IWICImagingFactory2`.
  - COM class IDs for built-in codecs/encoders/converters.
- **Dependencies**: Imports `wtypes.idl`, `propidl.idl`, `ocidl.idl`, `dxgiformat.idl`; references D2D types (`dcommon.h`, `ID2D1*`).
- **Integration role**: Defines ABI/interface boundary consumed by Wine’s WIC runtime and by Windows-compatible apps using COM imaging pipelines.
- **Risks**:
  - UUID/method-order correctness is non-negotiable for COM binary compatibility.
  - `[local]` interfaces/methods are not marshaled RPC contracts; misuse across process boundaries can fail.
  - Large GUID tables are typo-prone and hard to diff safely.
- **Study notes**: Trace from `IWICImagingFactory` creation methods outward to codec info/decoder/frame interfaces for practical call flow understanding.

## `sources/gaming/wine/include/wincodecsdk.idl`
- **Purpose**: WIC SDK extension IDL focused on metadata readers/writers, metadata block composition, persistence, and component factory extensions.
- **Important symbols/config**:
  - Options enums: `WICPersistOptions`, `WICMetadataCreationOptions`.
  - Metadata format GUID catalog (`GUID_MetadataFormat*`) and metadata reader/writer CLSIDs.
  - Structs: `WICMetadataPattern`, `WICMetadataHeader`.
  - Interfaces: `IWICMetadataReader/Writer`, `IWICMetadataHandlerInfo`, `IWICMetadataBlockReader/Writer`, `IWICPersistStream`, `IWICStreamProvider`, `IWICComponentFactory`.
- **Dependencies**: Imports `wtypes.idl` and `wincodec.idl`; builds directly on core WIC interfaces.
- **Integration role**: Enables pluggable metadata subsystem behavior (pattern matching, creation, enumeration, persistence) beyond baseline image decode/encode.
- **Risks**:
  - Metadata schema/value handling uses `PROPVARIANT`; type mismatches or ownership mistakes can corrupt metadata paths.
  - Pattern/header binary offsets are format-sensitive; easy place for parser bugs.
- **Study notes**: Pair this with container-specific metadata handlers to see how GUID-selected readers/writers are resolved.

## `sources/gaming/wine/include/wincon.h`
- **Purpose**: Win32 console API declarations and constants for console buffers, fonts, aliases, titles, attributes, and screen operations.
- **Important symbols/config**:
  - Color/attribute bitmasks (`FOREGROUND_*`, `BACKGROUND_*`, `COMMON_LVB_*`).
  - Console mode/selection/history constants.
  - Structs: `CONSOLE_CURSOR_INFO`, `CONSOLE_HISTORY_INFO`, `CONSOLE_SCREEN_BUFFER_INFO[EX]`, `CONSOLE_SELECTION_INFO`, optional `CONSOLE_FONT_INFOEX`.
  - A/W API declarations for console read/write, aliasing, buffer/window management.
  - i386 special wrappers for returning `COORD` (`GetConsoleFontSize`, `GetLargestConsoleWindowSize`) due to calling convention differences.
- **Dependencies**: Includes `consoleapi.h`; conditionally `wingdi.h` when `NOGDI` is not set.
- **Integration role**: Public console surface for Wine’s console host emulation; tightly tied to `wincontypes.h` record structures.
- **Risks**:
  - Architecture-specific ABI wrappers are fragile; wrong signature handling breaks 32-bit clients.
  - Extensive A/W macro indirection can hide encoding mistakes.
- **Study notes**: Review together with `wincontypes.h` to understand event record and buffer data layouts.

## `sources/gaming/wine/include/wincontypes.h`
- **Purpose**: Fundamental console data type definitions shared by console APIs.
- **Important symbols/config**:
  - Geometry: `COORD`, `SMALL_RECT`.
  - Input event structs/unions: `KEY_EVENT_RECORD`, `MOUSE_EVENT_RECORD`, `WINDOW_BUFFER_SIZE_RECORD`, `MENU_EVENT_RECORD`, `FOCUS_EVENT_RECORD`, wrapped by `INPUT_RECORD`.
  - Character cell: `CHAR_INFO`.
  - Supporting types/constants: control key flags, mouse flags, `KEY_EVENT`/`MOUSE_EVENT` type IDs, `CONSOLE_FONT_INFO`, `HPCON`.
- **Dependencies**: Relies on base Win32 scalar types (`DWORD`, `WORD`, `BOOL`, `WCHAR`, etc.) from surrounding headers.
- **Integration role**: Binary layout backbone for console input/output APIs in `wincon.h`.
- **Risks**:
  - Union/packing/layout must match Windows exactly; any mismatch breaks event parsing and screen buffer I/O.
  - `HPCON` is opaque (`void *`), so lifetime/ownership is external and easy to misuse.
- **Study notes**: Treat field offsets and event constants as ABI data protocol; changes are high risk.

## `sources/gaming/wine/include/wincred.h`
- **Purpose**: Credential Manager and CredUI API declarations for storing, reading, marshaling, and prompting for credentials.
- **Important symbols/config**:
  - Import/export macros: `WINADVAPI`, `CREDUIAPI`.
  - Core structs: `CREDENTIAL[A/W]`, `CREDENTIAL_ATTRIBUTE[A/W]`, `CREDENTIAL_TARGET_INFORMATION[A/W]`, `CREDUI_INFO[A/W]`.
  - Credential marshal structs/types: `CERT_CREDENTIAL_INFO`, `USERNAME_TARGET_CREDENTIAL_INFO`, `BINARY_BLOB_CREDENTIAL_INFO`, `CRED_MARSHAL_TYPE`.
  - Limits/flags: max lengths/sizes, `CRED_TYPE_*`, `CRED_PERSIST_*`, `CREDUI_FLAGS_*`, `CRED_FLAGS_*`.
  - API surface: `CredRead/Write/Delete/Enumerate`, marshal/unmarshal, and CredUI prompt/parse/confirm functions.
- **Dependencies**: Needs common Win32/UI/security types (`HWND`, `HBITMAP`, `FILETIME`, `SecHandle`, string pointer types).
- **Integration role**: Defines user-mode contract for auth credential storage and interactive credential prompts across `advapi32`/CredUI layers.
- **Risks**:
  - Sensitive data handling (credential blobs, passwords) requires strict buffer sizing and cleanup discipline.
  - A/W variants and size limits must be respected to avoid truncation or encoding bugs.
  - Optional APIs are uneven (not all `A` variants exist, as noted for SSO helpers).
- **Study notes**: Track memory ownership for returned pointers (`CredFree`) and validate all caller-provided length fields before use.

