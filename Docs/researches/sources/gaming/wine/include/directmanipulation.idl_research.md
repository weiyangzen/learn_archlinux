# Research: sources/gaming/wine/include/directmanipulation.idl

Source group: `group-019928-486290065912`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/include/devpropdef.h`
- **Purpose:** Core device-property type system and key structures (`DEVPROPTYPE`, `DEVPROPKEY`, `DEVPROPERTY`) used by newer device enumeration/query APIs.
- **Important symbols/configuration:** Type/modifier bitmasks (`DEVPROP_MASK_TYPE`, `DEVPROP_TYPEMOD_*`), canonical types (`DEVPROP_TYPE_STRING`, `..._BINARY`), key helpers (`DEFINE_DEVPROPKEY`, `IsEqualDevPropKey`, `IsEqualDevPropCompKey`), store/locale scoping via `DEVPROPCOMPKEY`.
- **Dependencies:** Relies on Win32 base types (`GUID`, `ULONG`, `PCWSTR`) and `IsEqualIID`, `wcsicmp`.
- **Integration role:** Shared contract layer for property lookup and transport; consumed directly by `devquery*` headers and likely SetupAPI/PnP-adjacent code.
- **Risks:** Bitmask misuse (type vs typemod), locale comparison pitfalls, and subtle include behavior because some macros/types are declared after the main include guard.
- **Study notes:** Verify how Wine maps buffer ownership and type validation for `DEVPROPERTY::Buffer` in implementation.

## `sources/gaming/wine/include/devquery.h`
- **Purpose:** Public API surface for creating/running device object queries and fetching properties/objects.
- **Important symbols/configuration:** Query handles (`HDEVQUERY`), async callback (`PDEV_QUERY_RESULT_CALLBACK`), sync helpers (`DevGetObjects*`, `DevGetObjectProperties*`), lifecycle (`DevCloseObjectQuery`, `DevFree*`), `Ex` overloads with `DEV_QUERY_PARAMETER`.
- **Dependencies:** Includes `devquerydef.h`; indirectly depends on `devpropdef.h` types (`DEVPROPCOMPKEY`, `DEVPROPERTY`).
- **Integration role:** High-level entry points that bridge caller query intent to backend object/property providers.
- **Risks:** Caller memory-lifetime errors (`const DEV_OBJECT **objs`, `const DEVPROPERTY **buf`), callback threading expectations not described here.
- **Study notes:** Check implementation for sync/async parity between non-`Ex` and `Ex` variants.

## `sources/gaming/wine/include/devquerydef.h`
- **Purpose:** Data model for device query subsystem (object types, states, actions, result payloads, query parameters).
- **Important symbols/configuration:** `DEV_OBJECT_TYPE`, `DEV_QUERY_FLAGS`, `DEV_QUERY_STATE`, `DEV_QUERY_RESULT_ACTION(_DATA)`, `DEV_OBJECT`.
- **Dependencies:** Requires property/key definitions (`DEVPROPERTY`, `DEVPROPKEY`, `DEVPROPTYPE`).
- **Integration role:** Shared ABI contract between query producer (backend) and consumer (API callers/callbacks).
- **Risks:** Union payload handling in `DEV_QUERY_RESULT_ACTION_DATA` requires action-discriminant discipline.
- **Study notes:** Map each `DEV_OBJECT_TYPE` to actual Wine providers to assess coverage gaps.

## `sources/gaming/wine/include/dhcpcsdk.h`
- **Purpose:** DHCP client SDK constants and request structures/API declarations.
- **Important symbols/configuration:** DHCP option IDs (`OPTION_*`), request flags (`DHCPCAPI_REQUEST_*`), parameter structs (`DHCPCAPI_PARAMS_ARRAY`, `DHCPCAPI_CLASSID`), APIs (`DhcpCApiInitialize`, `DhcpRequestParams`).
- **Dependencies:** Win32 scalar/string types (`DWORD`, `WCHAR`, `BYTE`, `BOOL`).
- **Integration role:** Enables querying lease options from DHCP client stack, typically for network config consumers.
- **Risks:** Typoed struct name `_DHCPCAPI_PARAMS_ARARAY` is ABI-significant; buffer sizing for `DhcpRequestParams` is caller-sensitive.
- **Study notes:** Confirm Wine’s runtime behavior for async vs sync request flags and unsupported option handling.

## `sources/gaming/wine/include/dhtmldid.h`
- **Purpose:** DISPID constant map for DHTML editor COM automation methods/properties/events.
- **Important symbols/configuration:** `DISPID_*` values for command methods, properties, and event callbacks.
- **Dependencies:** Consumed by `dhtmled.idl` include.
- **Integration role:** Keeps automation dispatch IDs stable for script/COM clients.
- **Risks:** Numeric overlap between method and event DISPIDs is expected across distinct dispatch interfaces but easy to misuse.
- **Study notes:** Cross-check IDs against native behavior for automation compatibility tests.

## `sources/gaming/wine/include/dhtmled.idl`
- **Purpose:** COM type library for DHTML editing controls (`DHTMLSafe`, `DHTMLEdit`) and event interfaces.
- **Important symbols/configuration:** Enums (`DHTMLEDITCMDID`, `DHTMLEDITCMDF`), interfaces (`IDHTMLSafe`, `IDHTMLEdit`), dispinterfaces (`_DHTMLSafeEvents`, `_DHTMLEditEvents`), coclasses and ProgIDs.
- **Dependencies:** Imports `oaidl.idl`, `ocidl.idl`, `docobj.idl`, `mshtml.idl`; includes `dhtmldid.h`.
- **Integration role:** Defines automation contract for hosted HTML editor controls (legacy IE-era component model).
- **Risks:** Dual interfaces + dispinterfaces require strict DISPID and marshaling compatibility; many optional `VARIANT*` params are error-prone.
- **Study notes:** Validate which methods are implemented vs stubbed in Wine ActiveX components.

## `sources/gaming/wine/include/difxapi.h`
- **Purpose:** Driver package install/uninstall API declarations (DIFxAPI-compatible).
- **Important symbols/configuration:** Custom error codes (`ERROR_DRIVER_PACKAGE_NOT_IN_STORE`, etc.), package flags (`DRIVER_PACKAGE_*`), installer metadata structs (`INSTALLERINFO_A/W`), log callbacks (`DIFXAPILOGCALLBACK_*`).
- **Dependencies:** Win32 setup/registry ecosystem types and calling conventions.
- **Integration role:** Interface for installer workflows that manage driver packages.
- **Risks:** Multiple callback typedef families (`DIFXAPILOGCALLBACK_*` vs `DIFXLOGCALLBACK_*`) can cause confusion; A/W mixing issues.
- **Study notes:** Check Wine implementation depth around driver store semantics and reboot-required behavior.

## `sources/gaming/wine/include/digitalv.h`
- **Purpose:** Legacy MCI Digital Video extension constants and parameter block structs.
- **Important symbols/configuration:** MCI message IDs (`MCI_CAPTURE`, `MCI_SETVIDEO`...), extensive flag namespaces (`MCI_DGV_*`), many `*_PARMSA/W` structs with `DECL_WINELIB_TYPE_AW`.
- **Dependencies:** MCI base types/headers (`MCI_GENERIC_PARMS`, `RECT`, `HWND`, etc.).
- **Integration role:** Compatibility layer for old multimedia apps using MCI command protocol.
- **Risks:** Large flag surface makes command/flag mismatches easy; structure packing/callback field expectations are strict.
- **Study notes:** Focus on which command subsets Wine actually supports at runtime.

## `sources/gaming/wine/include/dimm.idl`
- **Purpose:** COM interfaces for Active Input Method Manager (IMM) abstraction (`IActiveIMMApp`, enumerators, coclass `CActiveIMM`).
- **Important symbols/configuration:** Massive A/W method pairs mirroring IMM APIs, local-only interfaces (`IEnumInputContext`, `IActiveIMMApp`), message-pump owner interface.
- **Dependencies:** Imports `unknwn.idl`; uses many IMM/Win32 types via `#include <imm.h>` and `cpp_quote` workaround blocks.
- **Integration role:** Bridges COM consumers to IMM functionality for text input/IME management.
- **Risks:** `local` interfaces imply no standard marshaling; heavy pointer/buffer APIs are sensitive to length/type mismatches.
- **Study notes:** Verify which methods are implemented and whether threading/message-loop assumptions match Windows behavior.

## `sources/gaming/wine/include/dinput.h`
- **Purpose:** Primary DirectInput API contract across versions (DX3/5/7/8), including COM interfaces, GUIDs, constants, data formats, and effect/input structures.
- **Important symbols/configuration:** Version default `DIRECTINPUT_VERSION 0x0800`; core interfaces (`IDirectInput*`, `IDirectInputDevice*`, `IDirectInputEffect`), HRESULT mappings (`DIERR_*`), device/object/effect structs with `dwSize` fields, predefined data formats (`c_dfDI*`), large keycode/action semantic definitions.
- **Dependencies:** COM base (`objbase.h`), Win32 types/macros, `WINELIB_NAME_AW`/`DECL_WINELIB_TYPE_AW` machinery.
- **Integration role:** Central input abstraction for game controllers, keyboards, mice, and force feedback used by many Windows games.
- **Risks:** Very high ABI fragility: wrong `dwSize`, wrong A/W interface usage, incorrect cooperative level flags, versioned interface confusion, and force-feedback param complexity.
- **Study notes:** For implementation research, prioritize interface version fallthrough behavior and property/effect handling paths.

## `sources/gaming/wine/include/dinputd.h`
- **Purpose:** DirectInput joystick configuration/admin API definitions (`IDirectInputJoyConfig8`) and associated registry-backed config structs.
- **Important symbols/configuration:** `DIJOYTYPEINFO*`, `DIJOYCONFIG*`, `DIJOYUSERVALUES`, POV and calibration structures, `DIJC_*` flags, `DIERR_NOMOREITEMS`.
- **Dependencies:** COM base + Win32 registry/input types.
- **Integration role:** Used by joystick control/config tools rather than core gameplay input reads.
- **Risks:** Structure versioning (`DX5`, `DX6`, current) can break callers if `dwSize` not handled; registry key APIs are environment-sensitive.
- **Study notes:** Inspect Wine mapping of these calls to Linux joystick/HID stack and registry emulation.

## `sources/gaming/wine/include/directmanipulation.idl`
- **Purpose:** COM definitions for Direct Manipulation (touch/gesture panning/zooming/inertia) manager, viewport, content, compositor, and events.
- **Important symbols/configuration:** Flag enums with bitwise operators (`DIRECTMANIPULATION_*`), interfaces (`IDirectManipulationManager`, `...Viewport2`, `...PrimaryContent`, etc.), coclasses (`DirectManipulationManager`, `DCompManipulationCompositor`).
- **Dependencies:** Imports `oaidl.idl`, `ocidl.idl`; uses `HWND`, `MSG`, `RECT`, `HANDLE`.
- **Integration role:** Modern input-manipulation pipeline for fluent touch interactions, often composed with DirectComposition visuals.
- **Risks:** Many interfaces marked `local`; cross-process behavior and event ordering are subtle; matrix buffer sizes/count contracts are easy to violate.
- **Study notes:** Validate what subset Wine implements versus full Windows API surface, especially compositor integration.

## `sources/gaming/wine/include/dispatcherqueue.idl`
- **Purpose:** Minimal WinRT-adjacent dispatcher queue creation contract.
- **Important symbols/configuration:** `DispatcherQueueOptions` struct, thread/apartment enums, `CreateDispatcherQueueController`.
- **Dependencies:** Imports `windows.system.idl`; typedefs WinRT interfaces (`Windows.System.IDispatcherQueue*`).
- **Integration role:** Entry point to create a dispatcher queue controller for UI/task dispatch scenarios.
- **Risks:** `dwSize` correctness and apartment/thread model selection are critical; marked `[local]` so marshaling expectations differ.
- **Study notes:** Check interaction with Wine COM apartment initialization and WinRT activation support.

## `sources/gaming/wine/include/dispdib.h`
- **Purpose:** Legacy `DISPDIB.dll` API/flags for displaying DIBs.
- **Important symbols/configuration:** `DisplayDib()` plus mode/error/flag constants (`DISPLAYDIB_MODE_*`, `...INVALIDDIB`, `...NOWAIT`).
- **Dependencies:** GDI bitmap types (`LPBITMAPINFO`, raw bits pointer).
- **Integration role:** Backward compatibility for old 16/32-bit multimedia/graphics software.
- **Risks:** Legacy modes (e.g., `320x200x8`) and palette semantics may be partially emulated; synchronous/asynchronous behavior depends on flags.
- **Study notes:** Confirm which mode flags are accepted by Wine and whether return codes match Windows quirks.

## `sources/gaming/wine/include/dispex.idl`
- **Purpose:** Extended dispatch/automation interfaces beyond `IDispatch` (notably `IDispatchEx`) plus related error/context interfaces.
- **Important symbols/configuration:** `IDispatchEx` member management/invocation (`GetDispID`, `InvokeEx`, enumeration), flags (`fdex*`, `grfdex*`), support interfaces (`IDispError`, `IVariantChangeType`, `IProvideRuntimeContext`), service IDs (`SID_VariantConversion`, `SID_GetCaller`).
- **Dependencies:** Imports classic OLE/automation/service-provider IDLs.
- **Integration role:** Critical for dynamic scripting hosts/engines (JScript/VBScript-style dynamic properties and late binding).
- **Risks:** `RemoteInvokeEx` ref-arg marshaling is complex; dispatch flag/property semantics must match script-engine expectations closely.
- **Study notes:** Review Wine script engine consumers to verify `IDispatchEx` feature completeness.

## `sources/gaming/wine/include/dlgs.h`
- **Purpose:** Common-dialog control IDs and dialog template ordinals used by classic dialog resources.
- **Important symbols/configuration:** Control ID ranges (`psh*`, `chx*`, `rad*`, `stc*`, etc.), dialog ordinals (`FILEOPENORD`, `PRINTDLGEXORD`), `CRGB`.
- **Dependencies:** Generic Win32 resource/dialog system.
- **Integration role:** Shared constants to keep common dialog resources and message handling aligned.
- **Risks:** Hardcoded numeric IDs/ordinals are compatibility-sensitive; accidental reuse can break dialog behavior.
- **Study notes:** Cross-check against comdlg32 templates when debugging resource/control mapping issues.

## `sources/gaming/wine/include/dls1.h`
- **Purpose:** RIFF DLS1 (Downloadable Sounds) constants and on-disk structure definitions.
- **Important symbols/configuration:** DLS FOURCC chunk IDs (`FOURCC_DLS`, `FOURCC_RGNH`, ...), articulation/connection constants, instrument/region/sample structs (`RGNHEADER`, `WAVELINK`, `WSMPL`, `WLOOP`).
- **Dependencies:** Multimedia RIFF helpers (`mmioFOURCC`) and Win32 integer types.
- **Integration role:** Parsing/authoring DLS instrument collections for MIDI/synth subsystems.
- **Risks:** Binary layout/endianness/packing assumptions are strict; malformed chunk lengths can lead to parser bugs.
- **Study notes:** Confirm parser validation paths for cue offsets and loop metadata.

## `sources/gaming/wine/include/dls2.h`
- **Purpose:** DLS2 extensions over DLS1: additional GUID properties, chunk IDs, connection destinations/sources/transforms, and CDL opcodes.
- **Important symbols/configuration:** `DLSID_*` property GUIDs, extra FOURCCs (`RGN2`, `ART2`, `CDL`), expanded routing/effect constants and conditional-expression opcodes (`DLS_CDL_*`).
- **Dependencies:** `DEFINE_GUID`, RIFF FOURCC macros, expected coexistence with `dls1.h`.
- **Integration role:** Enables richer instrument articulation and hardware capability/property querying.
- **Risks:** Advanced CDL/interpolation features may be only partially implemented; capability GUID handling can be inconsistent across synth backends.
- **Study notes:** Validate which DLS2-specific opcodes/features are consumed in Wine’s MIDI synth pipeline.

