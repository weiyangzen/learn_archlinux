# Research: sources/gaming/wine/dlls/sechost/sechost.spec

Source group: `group-019414-3eed2869f70f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: [sources/gaming/wine/dlls/sechost/Makefile.in](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/sechost/Makefile.in)
- Purpose: Build recipe for Wine’s `sechost.dll` module.
- Important symbols/configuration: `MODULE=sechost.dll`, `IMPORTLIB=sechost`, `IMPORTS=kernelbase`, `DELAYIMPORTS=rpcrt4`, sources are `plugplay.idl`, `svcctl.idl`, `security.c`, `service.c`, `trace.c`.
- Dependencies: hard link-time dependency on `kernelbase`; lazy runtime dependency on `rpcrt4` (RPC paths can fail at first call instead of load time).
- Integration role: ties together security descriptor helpers, service-control client/runtime glue, and ETW stubs into one DLL export surface.
- Risks: delay-imported RPC can shift failures to runtime; IDL-generated client code is required for many service/device-notify calls.
- Study notes: this file is the module composition map; use it to locate which C/IDL unit backs each export.

## FILE: [sources/gaming/wine/dlls/sechost/plugplay.idl](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/sechost/plugplay.idl)
- Purpose: generate client-side RPC bindings for Plug and Play calls used by `sechost`.
- Important symbols/configuration: `#pragma makedep client` and `#include "wine/plugplay.idl"`.
- Dependencies: depends on shared IDL contract in `wine/plugplay.idl`.
- Integration role: enables `service.c` device-notification thread to call `plugplay_register_listener`, `plugplay_get_event`, etc.
- Risks: ABI/protocol drift if included shared IDL changes; generated stubs must match plugplay server.
- Study notes: behavior lives in the included IDL/server side, not in this wrapper file.

## FILE: [sources/gaming/wine/dlls/sechost/sechost.spec](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/sechost/sechost.spec)
- Purpose: export table for `sechost.dll` (names, calling conventions, forwarding, stubs).
- Important symbols/configuration: large mix of `@ stdcall`, `@ stub`, and `advapi32.*` forwards; exports span services APIs, security conversion APIs, credentials/LSA, ETW.
- Dependencies: many functions are forwarded to `advapi32`; implemented entries map to local C units (`security.c`, `service.c`, `trace.c`).
- Integration role: compatibility contract for Windows apps expecting `sechost` exports.
- Risks: many stubs mean exported-but-unimplemented behavior; API consumers may pass load/link checks then fail at runtime.
- Study notes: treat this as authoritative coverage map; classify exported functions by local implementation, forwarder, or stub when auditing completeness.

## FILE: [sources/gaming/wine/dlls/sechost/security.c](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/sechost/security.c)
- Purpose: implement SID/SDDL conversion APIs and parsing/formatting of ACL/ACE/security descriptors.
- Important symbols/configuration: `ace_rights[]`, `well_known_sids[]`, `well_known_rids[]`; core APIs `ConvertSidToStringSidW`, `ConvertStringSidToSidW`, `ConvertSecurityDescriptorToStringSecurityDescriptorW`, `ConvertStringSecurityDescriptorToSecurityDescriptorW`; helpers `parse_sid`, `parse_acl`, `parse_sd`, `print_*`.
- Dependencies: Win32 security primitives (`IsValidSid`, `GetSecurityDescriptor*`, ACL APIs), `LocalAlloc/LocalFree`, SDDL constants, ADS rights constants.
- Integration role: backs string/binary security descriptor interop for service and security-facing APIs exported by `sechost`.
- Risks: partial support for object ACE fields (`*_OBJECT_ACE_TYPE` parsing/printing explicitly not implemented); compatibility quirks around SID numeric formatting/parsing are intentionally constrained; domain-relative SID shortcuts rely on synthetic computer SID template.
- Study notes: parsing is two-pass (size compute then fill), which is correct but sensitive to malformed token handling; good target for fuzz-style tests on SDDL edge cases.

## FILE: [sources/gaming/wine/dlls/sechost/service.c](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/sechost/service.c)
- Purpose: implement Service Control Manager client APIs plus in-process service dispatcher, service notifications, and plugplay-driven device notifications.
- Important symbols/configuration: structs `service_data`, `dispatcher_data`, `notify_data`, `device_notify`; global state `services`, `nb_services`, `service_cs`, `notify_list`, `device_notify_list`; RPC bind helpers and exception mapping (`rpc_filter`, `map_exception_code`).
- Dependencies: generated svcctl/plugplay RPC clients (`svcctl.h`, `plugplay.h`), RPCRT4 runtime, Win32 service/SCM APIs, internal NT calls (`NtSetInformationProcess`, `NtQueryObject`), Wine list/exception helpers.
- Integration role: main bridge from public `sechost` service APIs to `services.exe` RPC endpoints; also hosts `StartServiceCtrlDispatcher*` runtime path for service processes.
- Risks: several partial/stubbed behaviors (`EnumDependentServicesW`, `SetServiceObjectSecurity`, semi-stub `QueryServiceObjectSecurity`); complex multithreaded global state and APC callback path increase race/resource-leak risk; behavior-compatibility hacks (buffer length semantics/timeouts) may diverge on edge cases.
- Study notes: high-value follow-ups are RPC contract validation against `wine/svcctl.idl`, shutdown/control-path timing semantics, and notification thread lifecycle correctness.

## FILE: [sources/gaming/wine/dlls/sechost/svcctl.idl](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/sechost/svcctl.idl)
- Purpose: generate client-side RPC bindings for Service Control APIs.
- Important symbols/configuration: `#pragma makedep client` and `#include "wine/svcctl.idl"`.
- Dependencies: shared service RPC contract from `wine/svcctl.idl`.
- Integration role: provides the `svcctl_*` calls used heavily throughout `service.c`.
- Risks: client/server mismatch if IDL contract changes without synchronized regeneration/use.
- Study notes: this wrapper is thin; most protocol detail is in included IDL and services server implementation.

## FILE: [sources/gaming/wine/dlls/sechost/trace.c](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/sechost/trace.c)
- Purpose: ETW/Event Tracing API surface for `sechost`, currently mostly stubbed.
- Important symbols/configuration: exports include `ControlTrace*`, `EnableTraceEx2`, `QueryAllTraces*`, `StartTrace*`, `StopTraceW`, `OpenTraceW`, `ProcessTrace`, `CloseTrace`, `TraceSetInformation`; many return success placeholders, some return explicit failure/not-implemented.
- Dependencies: tracing headers (`wmistr.h`, `evntrace.h`) and Wine debug logging.
- Integration role: satisfies symbol availability for apps that probe ETW APIs, with limited/no functional tracing backend.
- Risks: success-returning stubs can mislead callers into assuming tracing is active; fake handle usage (`0xcafe4242`) is compatibility scaffolding, not real session state.
- Study notes: prioritize which ETW calls need real semantics based on app breakage; current implementation is intentionally compatibility-minimal.

