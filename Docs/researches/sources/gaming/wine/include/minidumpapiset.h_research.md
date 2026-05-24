# Research: sources/gaming/wine/include/minidumpapiset.h

Source group: `group-019939-2cc302f1ca0b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/gaming/wine/include/minidumpapiset.h](/home/sansha/Github/learn_archlinux/sources/gaming/wine/include/minidumpapiset.h)
- Purpose: Declares Wine’s minidump ABI (types, stream formats, callback contract, and `MiniDumpWriteDump`/`MiniDumpReadDumpStream`) to match Windows DbgHelp-facing structures.
- Important symbols/config: `MINIDUMP_SIGNATURE`, `MINIDUMP_VERSION`, `MINIDUMP_TYPE` flags, `MINIDUMP_STREAM_TYPE`, large struct family (`MINIDUMP_HEADER`, thread/module/memory/misc/token/system-memory structs), callback enums and unions (`MINIDUMP_CALLBACK_INPUT/OUTPUT`), `#pragma pack(push,4)`.
- Dependencies: Core Win types (`DWORD`, `HANDLE`, `CONTEXT`, `TIME_ZONE_INFORMATION`, `VS_FIXEDFILEINFO`, `EXCEPTION_POINTERS`, `XSTATE_FEATURE`) from other Win headers.
- Integration role: Shared contract between dump producers/consumers in Wine; binary layout fidelity is critical for parsing dumps and interop with external tools.
- Risks: Flexible-array placeholders use `[1]` with comments about missing zero-sized arrays; heavy unions/packing/arch conditionals (`__aarch64__`) make ABI drift easy; wrong flag handling can silently degrade dump quality.
- Study notes: Track stream-specific structs against `MINIDUMP_STREAM_TYPE`; verify alignment-sensitive fields first when debugging parser mismatches.

## [sources/gaming/wine/include/minmax.h](/home/sansha/Github/learn_archlinux/sources/gaming/wine/include/minmax.h)
- Purpose: Minimal `min`/`max` macro definitions.
- Important symbols/config: Guarded `#define max(a,b)` and `#define min(a,b)`.
- Dependencies: None beyond C expressions.
- Integration role: Lightweight fallback where `min`/`max` are not already defined.
- Risks: Macro double-evaluation side effects; conflicts with C++ `std::min/std::max` and other headers.
- Study notes: Prefer function-style alternatives in new code when side effects are possible.

## [sources/gaming/wine/include/minschannel.h](/home/sansha/Github/learn_archlinux/sources/gaming/wine/include/minschannel.h)
- Purpose: Defines Schannel `SECPKG_ATTR_*` numeric attribute IDs.
- Important symbols/config: Constants from `SECPKG_ATTR_ISSUER_LIST` through `SECPKG_ATTR_CIPHER_INFO`.
- Dependencies: Used with SSPI/SChannel APIs elsewhere.
- Integration role: Keeps attribute IDs available without including larger Schannel headers.
- Risks: Pure constants; mismatch with consumer expectations would break query/set attribute calls.
- Study notes: Useful as a compatibility shim for code that only needs attribute numbers.

## [sources/gaming/wine/include/minwinbase.h](/home/sansha/Github/learn_archlinux/sources/gaming/wine/include/minwinbase.h)
- Purpose: Subset of WinBase foundational structs/constants (security/time/file find/debug events/heap/file info classes/local memory flags).
- Important symbols/config: `SECURITY_ATTRIBUTES`, `FILETIME`, `SYSTEMTIME`, `WIN32_FIND_DATA[A/W]`, debug event structs, `FILE_INFO_BY_HANDLE_CLASS`, exception aliases to NTSTATUS, `LMEM_*`.
- Dependencies: Requires types/macros from `winnt`/`minwindef` family (`RTL_CRITICAL_SECTION`, `EXCEPTION_RECORD`, `HANDLE`, `STATUS_*`).
- Integration role: Core ABI glue used by wide portions of Wine and applications expecting Win32 baseline definitions.
- Risks: Duplicate type guards (`_FILETIME_`, etc.) must stay synchronized with other headers; enum value drift affects API correctness.
- Study notes: Treat this as ABI surface, not behavior implementation.

## [sources/gaming/wine/include/minwindef.h](/home/sansha/Github/learn_archlinux/sources/gaming/wine/include/minwindef.h)
- Purpose: Fundamental Win32 type, calling convention, handle, macro, and portability definitions.
- Important symbols/config: `__stdcall/__cdecl` mapping logic by compiler/arch, `_WIN64` inference, `WINELIB_NAME_AW` and `DECL_WINELIB_TYPE_AW`, base types (`DWORD`, `BOOL`, etc.), `NULL/TRUE/FALSE`, `MAX_PATH`, `MAKE*`/`HI*`/`LO*` macros.
- Dependencies: Includes `<winnt.h>` and assumes many downstream headers build on these typedefs/macros.
- Integration role: One of the most central compatibility headers; controls ABI and name-mapping behavior across Wine headers.
- Risks: Calling-convention or type-width mistakes cause hard ABI bugs; `min/max` macro overlap with `minmax.h`; Unicode macro mode changes symbol resolution.
- Study notes: When debugging weird prototype/link issues, inspect this header’s preprocessor branches first.

## [sources/gaming/wine/include/mlang.idl](/home/sansha/Github/learn_archlinux/sources/gaming/wine/include/mlang.idl)
- Purpose: IDL for MultiLanguage COM APIs (charset conversion, codepage/script enumeration, language tag conversion, font linking).
- Important symbols/config: Interfaces `IMultiLanguage`, `IMultiLanguage2/3`, `IMLangConvertCharset`, `IMLangCodePages`, `IEnumCodePage`, `IEnumScript`, `IEnumRfc1766`; coclasses `CMultiLanguage`, `CMLangConvertCharset`; many enum/struct definitions for MIME/codepage/script metadata.
- Dependencies: Imports `unknwn.idl`; uses COM/BSTR/LCID/HDC/HFONT/IStream and Win32 types.
- Integration role: Generates COM proxy/stub/type library contracts used by mlang-related implementations.
- Risks: Interface evolution compatibility is strict (method order/signatures); ANSI/Unicode helpers via `cpp_quote` macros can diverge from implementation.
- Study notes: Separate “enumeration metadata APIs” from “conversion APIs” when mapping behavior coverage.

## [sources/gaming/wine/include/mmc.idl](/home/sansha/Github/learn_archlinux/sources/gaming/wine/include/mmc.idl)
- Purpose: Small IDL for MMC version COM object.
- Important symbols/config: `IMMCVersionInfo::GetMMCVersion`, `MMCVersionLib`, coclass `MMCVersionInfo`, UUID/progid metadata.
- Dependencies: Imports `basetsd.h`, `oaidl.idl`; standard COM automation type libs.
- Integration role: Defines registration/COM contract for querying MMC major/minor version.
- Risks: Mostly metadata-level; incorrect GUID/progid breaks COM activation.
- Study notes: Minimal surface, good candidate for conformance smoke tests.

## [sources/gaming/wine/include/mmddk.h](/home/sansha/Github/learn_archlinux/sources/gaming/wine/include/mmddk.h)
- Purpose: Multimedia DDK/driver-facing declarations beyond user-level `mmsystem`.
- Important symbols/config: Driver message IDs (`DRVM_*`, `WODM_*`, `MIDM_*`, etc.), joystick calibration/hardware structs, MCI command-table constants, open descriptor structs (`WAVEOPENDESC`, `MIDIOPENDESC`, `MIXEROPENDESC`), task/callback APIs, `#pragma pack(push,1)`.
- Dependencies: Includes `mmsystem.h` and `winbase.h`.
- Integration role: Contract for multimedia driver message dispatch and helper APIs in WinMM ecosystem.
- Risks: Message numeric compatibility is critical; packed structs and legacy fields can break old drivers if layout drifts.
- Study notes: Distinguish “user-mode API” (`mmsystem.h`) from “driver protocol” (`mmddk.h`) during debugging.

## [sources/gaming/wine/include/mmdeviceapi.idl](/home/sansha/Github/learn_archlinux/sources/gaming/wine/include/mmdeviceapi.idl)
- Purpose: Core MMDevice/endpoint COM API contract for modern Windows audio device enumeration and activation.
- Important symbols/config: `IMMDeviceEnumerator`, `IMMDevice`, `IMMNotificationClient`, `IMMEndpoint`, async activation interfaces, enums (`EDataFlow`, `ERole`, `EndpointFormFactor`), audio endpoint `PROPERTYKEY`s, `ActivateAudioInterfaceAsync`.
- Dependencies: Imports `unknwn.idl`, `propsys.idl`; relies on `PROPVARIANT`, `PROPERTYKEY`, COM local interfaces.
- Integration role: Primary boundary between clients (WASAPI stack callers) and device enumeration service.
- Risks: Property key or enum mismatches can cause subtle device-selection bugs; callback interfaces are threading-sensitive.
- Study notes: Map which APIs are sync (`IMMDevice::Activate`) vs async (`ActivateAudioInterfaceAsync`) for integration tests.

## [sources/gaming/wine/include/mmreg.h](/home/sansha/Github/learn_archlinux/sources/gaming/wine/include/mmreg.h)
- Purpose: Multimedia registration/audio format taxonomy header with massive codec tag and format-struct catalog.
- Important symbols/config: `WAVEFORMATEX`, `WAVE_FORMAT_*` IDs (very large set), codec-specific waveformat structs (ADPCM/MPEG/WMA/etc.), `WAVEFORMATEXTENSIBLE`, speaker mask constants, conditional WIDL branch.
- Dependencies: Depends on Win types/GUID/bitmap structs and compile context (`__WIDL__`).
- Integration role: Shared source of truth for format negotiation and codec identification across WinMM/DirectShow-style components.
- Risks: Constant-value drift breaks interoperability; many legacy/packed/variable-tail structs require careful size handling.
- Study notes: For format bugs, validate `wFormatTag`, `cbSize`, and struct-specific extra bytes against this header first.

## [sources/gaming/wine/include/mmstream.idl](/home/sansha/Github/learn_archlinux/sources/gaming/wine/include/mmstream.idl)
- Purpose: IDL for legacy DirectShow-era multimedia stream COM interfaces.
- Important symbols/config: `IMultiMediaStream`, `IMediaStream`, `IStreamSample`; stream/time/state enums; HRESULT code macros (`MS_E_*`, `MS_S_*`); primary purpose GUIDs (`MSPID_PrimaryVideo/Audio`).
- Dependencies: Imports `unknwn.idl`; uses `HANDLE`, `GUID`, `LONGLONG`-style time.
- Integration role: Defines stream abstraction contracts used by older media frameworks/components.
- Risks: Local vs non-local interface mix affects marshaling expectations; callback/APC parameters in `Update` are easy misuse points.
- Study notes: Useful for compatibility layers rather than new feature work.

## [sources/gaming/wine/include/mmsystem.h](/home/sansha/Github/learn_archlinux/sources/gaming/wine/include/mmsystem.h)
- Purpose: Large WinMM public API header (wave/midi/mixer/timer/joystick/mmio/mci and associated constants/structs).
- Important symbols/config: Device handles/types, callback/message constants, capability structs, `wave*`, `midi*`, `mixer*`, `joy*`, `mmio*`, `mci*` function prototypes, extensive MCI command/flag/param struct definitions, `WINELIB_NAME_AW` A/W mapping.
- Dependencies: Builds on core Win headers/types/macros and `__MSABI_LONG` constants; packed structs via `#pragma pack(push,1)`.
- Integration role: Central multimedia compatibility surface; many higher-level components and apps include this directly.
- Risks: Enormous ABI surface with many legacy quirks; wrong packing/type widths/flag values create high breakage risk.
- Study notes: Triage by subsystem (wave, midi, mci, mixer, mmio) to reduce cognitive load; verify A/W mapping when symbol mismatch occurs.

## [sources/gaming/wine/include/mpeg2bits.h](/home/sansha/Github/learn_archlinux/sources/gaming/wine/include/mpeg2bits.h)
- Purpose: Bitfield helpers for MPEG-2 section headers/PID representations with MIDL-safe alternatives.
- Important symbols/config: `PID_BITS`, `MPEG_HEADER_BITS`, `MPEG_HEADER_VERSION_BITS`; `_MIDL` fallback structs exposing raw `Bits`; `#pragma pack(1)`.
- Dependencies: Basic Win integer types and IDL compilation conditions (`__midl`, `__WIDL__`).
- Integration role: Shared low-level parsing layout used by MPEG-2 struct definitions.
- Risks: C bitfield ordering is compiler/endianness sensitive; raw-bit fallback is safer for marshaling consistency.
- Study notes: Prefer treating wire values as integers plus masks when portability matters.

## [sources/gaming/wine/include/mpeg2data.idl](/home/sansha/Github/learn_archlinux/sources/gaming/wine/include/mpeg2data.idl)
- Purpose: COM API for MPEG-2 PSI/SI section/table retrieval and streaming.
- Important symbols/config: `IMpeg2Data`, `ISectionList`, `IMpeg2Stream`, `IMpeg2TableFilter`; coclasses `Mpeg2Data`, `SectionList`, `Mpeg2Stream`, `Mpeg2TableFilter`; many broadcast-standard PID/TID constants (MPEG/ATSC/DVB/ISDB/SCTE).
- Dependencies: Imports `oaidl.idl`, `ocidl.idl`, `bdaiface.idl`, `mpeg2structs.idl`.
- Integration role: BDA/mpeg pipeline contract for requesting sections/tables and consuming filtered stream data.
- Risks: Timeout/event-driven APIs can deadlock or leak if cancellation paths are weak; correctness depends on precise PID/TID/filter semantics.
- Study notes: Separate one-shot retrieval (`GetSection`/`GetTable`) from streaming (`GetStreamOfSections`) in tests.

## [sources/gaming/wine/include/mpeg2structs.idl](/home/sansha/Github/learn_archlinux/sources/gaming/wine/include/mpeg2structs.idl)
- Purpose: Shared MPEG-2/BDA data model structs, enums, and filter definitions used by `mpeg2data` APIs.
- Important symbols/config: `SECTION`/`LONG_SECTION`/`DSMCC_SECTION`, `MPEG2_FILTER` and `MPEG2_FILTER2`, `MPEG_CONTEXT`, `MPEG_REQUEST_TYPE`, stream/request/response buffer structs.
- Dependencies: Imports `wtypes.idl`; includes `mpeg2bits.h`.
- Integration role: Binary contract for marshaled request/filter/result payloads across MPEG COM interfaces.
- Risks: Variable-length arrays and versioned filter layouts (`MPEG2_FILTER_VERSION_*_SIZE`) are easy to misuse; ABI must stay stable.
- Study notes: Pay attention to version-size constants and bool gating fields when extending filters.

## [sources/gaming/wine/include/mpegtype.idl](/home/sansha/Github/learn_archlinux/sources/gaming/wine/include/mpegtype.idl)
- Purpose: IDL for MPEG audio decoder property interface.
- Important symbols/config: `IMpegAudioDecoder` properties (`FrequencyDivider`, `DecoderAccuracy`, `Stereo`, `DecoderWordSize`, `IntegerDecode`, `DualMode`, `AudioFormat` returning `MPEG1WAVEFORMAT`).
- Dependencies: Imports `unknwn.idl`; includes `<mmreg.h>` for `MPEG1WAVEFORMAT`.
- Integration role: Exposes configurable decoder behavior via COM property get/put methods.
- Risks: UUID intentionally omitted due conflict note; interface identity/registration handling can be ambiguous across environments.
- Study notes: Property semantics likely implementation-defined; verify accepted ranges in implementation code.

## [sources/gaming/wine/include/mprapi.h](/home/sansha/Github/learn_archlinux/sources/gaming/wine/include/mprapi.h)
- Purpose: Minimal MPR API header fragment for routing/remote-access administration.
- Important symbols/config: Constant length limits (`MAX_*`) and `MprAdminIsServiceRunning(LPWSTR)`.
- Dependencies: Includes `lmcons.h`, `ras.h`, `in6addr.h`, `wincrypt.h`.
- Integration role: Lightweight declaration point for callers checking MPR admin service status.
- Risks: Very incomplete API surface; consumers may assume broader mprapi coverage not present here.
- Study notes: Treat as partial compatibility stub unless additional declarations exist elsewhere.

## [sources/gaming/wine/include/mprerror.h](/home/sansha/Github/learn_archlinux/sources/gaming/wine/include/mprerror.h)
- Purpose: Defines MPR/router-specific error codes in `ROUTEBASE` range.
- Important symbols/config: `ROUTEBASE`, `SUCCESS`, and `ERROR_*` constants through `ROUTEBASEEND`.
- Dependencies: None beyond integer macro usage.
- Integration role: Shared error namespace for MPR-related APIs and diagnostics.
- Risks: `SUCCESS` macro may clash with other headers; numeric overlap management depends on include order/conventions.
- Study notes: Useful for translating raw return codes from routing/admin paths into actionable categories.

