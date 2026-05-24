# Research: sources/virtualization-containers/libvirt/src/util/virtypedparam-public.c

Source group: `group-029664-90fcd46784f7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/src/util/virstring.c`
- **Purpose:** Central string utility implementation for parsing, normalization, matching, filtering, and formatting.
- **Important symbols/config:** `virStrToLong_*` family (strict numeric parsing with overflow/sign policies), locale helpers around `WITH_NEWLOCALE`, regex helpers (`virStringSearch`, `virStringMatch`), version/port parsers, control-char utilities.
- **Dependencies:** GLib (`g_ascii_strto*`, `GRegex`, `g_strdup_printf`), libvirt buffer/error/log/alloc/thread helpers (`virbuffer`, `virerror`, `virthread`).
- **Integration role:** Shared low-level utility used by many subsystems (e.g., typed params parsing, sysinfo parsing, env parsing, config validation).
- **Risks:** Subtle signed/unsigned conversion behavior (`-1` wraparound support in selected APIs), locale fallback behavior differs by platform, regex API requires exactly one capture group in `virStringSearch`.
- **Study notes:** Keep straight which parsers allow negative wrap (`_ui`, `_ul`, `_ull`) vs reject negatives (`_uip`, `_ulp`, `_ullp`); understand `end_ptr` contract and strict trailing-character checks.

### FILE: `sources/virtualization-containers/libvirt/src/util/virstring.h`
- **Purpose:** Public declarations for `virstring.c` helpers.
- **Important symbols/config:** Numeric parse APIs, string transform/search/filter APIs, parse helpers (`virStringParsePort`, `virStringParseVersion`), `VIR_INT64_STR_BUFLEN`.
- **Dependencies:** `internal.h` macro/types; GCC attributes for nonnull/warn-unused.
- **Integration role:** Contract layer used across util, drivers, and public/internal parameter conversion code.
- **Risks:** Caller must choose correct function variant for sign policy and memory ownership (`char *` returning functions allocate).
- **Study notes:** Header naming reflects behavior (`p` suffix means positive-only in numeric parsers).

### FILE: `sources/virtualization-containers/libvirt/src/util/virsysinfo.c`
- **Purpose:** Host SMBIOS/sysinfo acquisition, parsing, formatting to XML, and source/target compatibility checks.
- **Important symbols/config:** Arch-specific readers (`virSysinfoReadPPC/ARM/S390/DMI`), parser blocks for BIOS/system/baseboard/chassis/CPU/memory/OEM strings, formatter family (`virSysinfo*Format`), comparator family (`virSysinfo*IsEqual`), enum mapping `VIR_ENUM_IMPL(virSysinfo, ...)`.
- **Dependencies:** File IO (`virFileReadAll`), command execution (`virCommand` + `dmidecode`), string helpers (`virSkipSpaces*`, `virStrToLong_ui`), XML/buffer/error/log modules.
- **Integration role:** Supplies host hardware identity data for domain XML/sysinfo handling and validation workflows.
- **Risks:** Parsing depends on dmidecode/proc text stability, OEM string dot/newline ambiguity workaround is heuristic, platform coverage gated by compile-time arch macros, data may be incomplete.
- **Study notes:** Follow read path by arch first, then parser detail; equality checks currently compare SMBIOS core sections but not all possible lists beyond implemented checks.

### FILE: `sources/virtualization-containers/libvirt/src/util/virsysinfo.h`
- **Purpose:** Data model and API declarations for sysinfo.
- **Important symbols/config:** `virSysinfoType` (`SMBIOS`, `FWCFG`), struct definitions for BIOS/system/baseboard/chassis/processor/memory/OEM/FW cfg, format/read/equality APIs.
- **Dependencies:** `virbuffer.h`, `virenum.h`, `internal.h`.
- **Integration role:** Shared schema used by parser, formatter, and higher-level XML/domain code.
- **Risks:** Struct ownership is pointer-heavy; incorrect free patterns can leak unless `virSysinfoDefFree` and related helpers are used.
- **Study notes:** `type` determines valid struct subsets (`SMBIOS` vs `FWCFG`).

### FILE: `sources/virtualization-containers/libvirt/src/util/virsysinfopriv.h`
- **Purpose:** Private test-facing declarations for arch-specific sysinfo routines and input path override.
- **Important symbols/config:** Include guard enforcement via `LIBVIRT_VIRSYSINFOPRIV_H_ALLOW`, `virSysinfoSetup`, `virSysinfoRead*` internal readers.
- **Dependencies:** `virSysinfoDef` type from public header inclusion context.
- **Integration role:** Enables deterministic unit tests without exposing internals publicly.
- **Risks:** Misuse outside allowed compilation units is intentionally blocked.
- **Study notes:** `virSysinfoSetup` is key for redirecting `/proc` file inputs in tests.

### FILE: `sources/virtualization-containers/libvirt/src/util/virsystemd.c`
- **Purpose:** systemd integration layer: machined/logind/resolved DBus interactions, notify protocol, and socket activation handling.
- **Important symbols/config:** name escaping (`virSystemdEscapeName`), scope/slice generators, service-availability cache (`virSystemdHas*CachedValue`), machine lifecycle (`virSystemdCreateMachine`, `virSystemdTerminateMachine`), notify helpers, activation object/claim flow, resolved DNS registration.
- **Dependencies:** GLib DBus/variants, libvirt GDBus wrappers, hash/file/util/string/error/log modules, Unix socket APIs (`NOTIFY_SOCKET` path semantics).
- **Integration role:** Bridges libvirt daemons/drivers with systemd service management, PM capability queries, socket activation startup, and per-link DNS config.
- **Risks:** Runtime behavior depends on DBus services and method availability (`CreateMachineWithNetwork` fallback), env-based activation parsing can fail on malformed `LISTEN_*`, cached detection can hide dynamic service changes until reset.
- **Study notes:** Understand return tri-state conventions (`-2` unsupported, `-1` error, `0` success) and ownership transfer in activation claim APIs.

### FILE: `sources/virtualization-containers/libvirt/src/util/virsystemd.h`
- **Purpose:** Public/internal declarations for systemd helper APIs.
- **Important symbols/config:** machine create/terminate, notify functions, service probes, PM queries, activation APIs, resolved registration.
- **Dependencies:** `virsocketaddr.h`, `internal.h`.
- **Integration role:** Consumable interface for drivers/daemons needing systemd operations.
- **Risks:** Caller must honor lifecycle requirements of activation FDs and free returned allocations.
- **Study notes:** `virSystemdGetActivation` controls whether normal listener setup should be skipped.

### FILE: `sources/virtualization-containers/libvirt/src/util/virsystemdpriv.h`
- **Purpose:** Private test hooks for resetting cached service-detection state.
- **Important symbols/config:** `virSystemdHasMachinedResetCachedValue`, `virSystemdHasLogindResetCachedValue`, `virSystemdHasResolvedResetCachedValue`.
- **Dependencies:** Includes `virsystemd.h`.
- **Integration role:** Testability support for code paths otherwise memoized via atomics.
- **Risks:** Reset functions are intentionally private; external use would break cache assumptions.
- **Study notes:** Useful for forcing underlying DBus probe re-execution in unit tests.

### FILE: `sources/virtualization-containers/libvirt/src/util/virthread.c`
- **Purpose:** pthread-based abstraction for mutex/RWLock/cond/thread/TLS and one-time init helpers.
- **Important symbols/config:** `virOnce`, mutex init variants, `virThreadCreateFull`, thread naming per OS, thread IDs, TLS setters/getters.
- **Dependencies:** pthreads, optional syscall/gettid, `virthreadjob` integration for job labels, alloc helpers.
- **Integration role:** Core concurrency substrate used widely across util and drivers.
- **Risks:** Wrapper functions mostly do not report lock/unlock errors; detached threads are created with numeric detach state literal; debug thread IDs are not guaranteed globally unique.
- **Study notes:** `virThreadCreate` macro auto-uses function name; `worker` flag controls job tracking semantics.

### FILE: `sources/virtualization-containers/libvirt/src/util/virthread.h`
- **Purpose:** Type definitions/macros/API for thread and synchronization primitives.
- **Important symbols/config:** wrapper structs, static initializer macros, `VIR_ONCE_GLOBAL_INIT`, lock-guard macros (`VIR_LOCK_GUARD`, `VIR_WITH_MUTEX_LOCK_GUARD`).
- **Dependencies:** pthread, `virerror.h`, `internal.h`.
- **Integration role:** Uniform synchronization API and ergonomic RAII-like lock usage across C codebase.
- **Risks:** Some APIs are explicitly debugging-only (`virThreadSelfID`, `virThreadID`); misuse for identity semantics can be wrong.
- **Study notes:** `VIR_ONCE_GLOBAL_INIT` pattern is central for thread-safe module init + deferred error propagation.

### FILE: `sources/virtualization-containers/libvirt/src/util/virthreadjob.c`
- **Purpose:** Track current job/worker labels in thread-local storage for diagnostics/logging context.
- **Important symbols/config:** TLS globals `virThreadJobWorker`, `virThreadJobName`; init once via `VIR_ONCE_GLOBAL_INIT`; APIs `Get/SetWorker/Set/Clear`.
- **Dependencies:** `virthread` TLS primitives, error/logging modules.
- **Integration role:** Enhances debug logs with per-thread activity metadata; used by thread creation helper.
- **Risks:** Stores raw pointers to strings; caller lifetime assumptions matter (thread helper duplicates names to keep validity).
- **Study notes:** `virThreadJobGet` prefers explicit job name, then worker name fallback.

### FILE: `sources/virtualization-containers/libvirt/src/util/virthreadjob.h`
- **Purpose:** Declarations for thread-job tracking APIs.
- **Important symbols/config:** `virThreadJobGet`, `virThreadJobSetWorker`, `virThreadJobSet`, `virThreadJobClear`.
- **Dependencies:** none beyond standard inclusion context.
- **Integration role:** Lightweight interface consumed by threading/logging code.
- **Risks:** No type-level lifetime protection for passed strings.
- **Study notes:** Intended for observability, not scheduling/authorization logic.

### FILE: `sources/virtualization-containers/libvirt/src/util/virthreadpool.c`
- **Purpose:** Generic thread pool with dynamic worker scaling, optional priority workers, and queue management.
- **Important symbols/config:** `virThreadPool` state, doubly linked job list with `firstPrio` marker, worker loop/quit logic, pool parameter updates, drain/stop lifecycle.
- **Dependencies:** `virthread` locks/conds/threads, alloc/error helpers, optional `virIdentity` propagation.
- **Integration role:** Shared async execution engine for subsystems that need bounded concurrency and priority handling.
- **Risks:** Priority handling is partial (single marker + scan), queue ordering assumptions are manual; resizing logic has constraints (cannot flip maxWorkers between zero/non-zero); graceful stop depends on proper condition signaling.
- **Study notes:** Worker termination checks happen both before wait and after wake to support async downsizing.

### FILE: `sources/virtualization-containers/libvirt/src/util/virthreadpool.h`
- **Purpose:** Public interface for thread pool creation, introspection, job submission, tuning, and teardown.
- **Important symbols/config:** `virThreadPoolNewFull`, getters, `virThreadPoolSendJob`, `virThreadPoolSetParameters`, `Stop/Drain/Free`.
- **Dependencies:** `viridentity.h`, `internal.h`.
- **Integration role:** Stable API for consumers to run callback-based background jobs.
- **Risks:** Caller-owned `jobdata` lifetime must align with execution timing.
- **Study notes:** `priority` is per-job integer but behavior is effectively boolean in current queue logic.

### FILE: `sources/virtualization-containers/libvirt/src/util/virtime.c`
- **Purpose:** Time retrieval/formatting/backoff helpers with split between raw (errno-style, mostly async-signal-safe intent) and error-reporting APIs.
- **Important symbols/config:** millis/fields/string now+then functions, UTC field conversion (`virTimeFieldsThen`), local offset API, exponential backoff (`virTimeBackOffStart/Wait` with cap).
- **Dependencies:** GLib time/sleep/date APIs, libvirt error/log/alloc.
- **Integration role:** Common timestamp formatting and retry timing utility for logging and wait loops.
- **Risks:** “Raw” path still relies on GLib functions; comments note strict async-signal-safety is imperfect; backoff loop ignores read-time errors from `virTimeMillisNowRaw`.
- **Study notes:** All formatted timestamps are UTC with `+0000` suffix.

### FILE: `sources/virtualization-containers/libvirt/src/util/virtime.h`
- **Purpose:** Declarations/constants for `virtime.c`.
- **Important symbols/config:** `VIR_TIME_STRING_BUFLEN`, raw vs non-raw API split, `virTimeBackOffVar` structure.
- **Dependencies:** `time.h`, `internal.h`.
- **Integration role:** Shared contract for time formatting and retry logic.
- **Risks:** Caller must provide buffer length exactly as documented for raw string APIs.
- **Study notes:** Header documents async-signal-safe intent and limitations explicitly.

### FILE: `sources/virtualization-containers/libvirt/src/util/virtpm.c`
- **Purpose:** TPM utility layer focused on `swtpm` tool discovery and capability detection, plus TPM cancel-path derivation.
- **Important symbols/config:** `virTPMCreateCancelPath`, binary enum/cache (`swtpm`, `swtpm_setup`, `swtpm_ioctl`), feature enums via `VIR_ENUM_IMPL`, global cached binary info guarded by `swtpm_tools_lock`, JSON capability parsing from `--print-capabilities`.
- **Dependencies:** file/stat/path helpers, command runner, bitmap/json/log/error/thread mutex wrappers.
- **Integration role:** Supplies runtime checks and executable paths to TPM backend orchestration code.
- **Risks:** Capability parsing depends on tool JSON schema; older tools return non-zero and are treated as “no caps”; cache invalidation relies on `st_mtime`/stat checks.
- **Study notes:** `virTPMHasSwtpm` requires all three binaries; individual getters can still return single paths.

### FILE: `sources/virtualization-containers/libvirt/src/util/virtpm.h`
- **Purpose:** TPM utility API and feature enum declarations.
- **Important symbols/config:** path getters, capability queries, `virTPMSwtpmFeature` and `virTPMSwtpmSetupFeature`, enum declarations.
- **Dependencies:** macro environment (`ATTRIBUTE_MOCKABLE`, enum infra).
- **Integration role:** Interface used by TPM-emulator integration points.
- **Risks:** Capability checks are runtime/environment dependent; callers should branch safely.
- **Study notes:** Feature enums map directly to capability strings parsed from swtpm JSON.

### FILE: `sources/virtualization-containers/libvirt/src/util/virtypedparam-public.c`
- **Purpose:** Public-facing typed-parameter convenience APIs for add/get/parse/free operations.
- **Important symbols/config:** `virTypedParameterAssignFromStr` parser helper, `virTypedParamsGet*` typed getters, `virTypedParamsAdd*` builders, string-list pack/unpack, clear/free.
- **Dependencies:** `virtypedparam.h` core logic, `virstring` conversion helpers, alloc/error modules.
- **Integration role:** Stable API boundary used by public/libvirt API handlers and clients.
- **Risks:** Type mismatch produces dispatched libvirt errors; string params require explicit free via provided helpers.
- **Study notes:** Getter return convention is `1` found, `0` missing, `-1` error.

### FILE: `sources/virtualization-containers/libvirt/src/util/virtypedparam.c`
- **Purpose:** Core typed-parameter internals: validation, serialization/deserialization, conversion, mutable list builder, debug formatting.
- **Important symbols/config:** enum string map (`virTypedParameterTypeToString`), `virTypedParamsValidate*`, `virTypedParamValidateType`, RPC marshal/unmarshal helpers, `virTypedParamList` builder APIs, `VIR_TYPED_PARAMS_DEBUG`.
- **Dependencies:** stdarg, alloc/error/string helpers, protocol struct definitions via header.
- **Integration role:** Backbone for both internal config validation and remote API transport of typed parameters.
- **Risks:** Validation relies on sorted copies and strict name/type matching; serialization has compatibility filtering flags; improper ownership handling can leak/free borrowed pointers.
- **Study notes:** `VIR_TYPED_PARAM_UNSIGNED` and `VIR_TYPED_PARAM_MULTIPLE` are key semantic extensions during validation.

### FILE: `sources/virtualization-containers/libvirt/src/util/virtypedparam.h`
- **Purpose:** Declarations/types/macros for typed-parameter subsystem.
- **Important symbols/config:** special validation flags (`VIR_TYPED_PARAM_UNSIGNED`, `VIR_TYPED_PARAM_MULTIPLE`), remote representation structs, validate/serialize/filter/list APIs.
- **Dependencies:** `internal.h`, `virenum.h`.
- **Integration role:** Shared API contract for typed parameter handling across local and RPC paths.
- **Risks:** Remote struct handling must stay in sync with protocol expectations; misuse of borrowed arrays from filter/get-string-list can cause invalid frees.
- **Study notes:** The `virTypedParamList` API is the safer incremental-construction path compared with manual array management.

