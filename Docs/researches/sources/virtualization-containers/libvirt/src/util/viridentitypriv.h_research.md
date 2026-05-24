# Research: sources/virtualization-containers/libvirt/src/util/viridentitypriv.h

Source group: `group-029658-9a0972f93958`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/src/util/virhash.c`
- **Purpose:** Wrapper utilities around `GHashTable` for string-keyed maps, plus a lockable `virHashAtomic` variant.
- **Important symbols/config:** `virHashTableSeed` (randomized hash seed via `virRandomBits`), `virHashTableStringKey()` (seeded hash), `virHashAtomic` object/class init/dispose, iteration helpers (`virHashForEach*`), comparison (`virHashEqual`).
- **Dependencies:** GLib hash APIs, `virhashcode` (Murmur3-based hash), `virobject` locking, libvirt error/reporting/logging.
- **Integration role:** Central utility used by older libvirt code paths; many APIs are marked deprecated in favor of direct GLib calls.
- **Risks/study notes:** Mixed semantics (some funcs fail on duplicate, some overwrite), iterator safety differences matter (`Safe` copies items first), returned key/value views from `virHashGetItems` are invalid after table mutation.

### `sources/virtualization-containers/libvirt/src/util/virhash.h`
- **Purpose:** Public interface for hash helpers and callbacks.
- **Important symbols/config:** `virHashIterator`, `virHashSearcher`, `virHashKeyValuePair`, `virHashValueComparator`, atomic update/steal entry points.
- **Dependencies:** GLib `GHashTable`, libvirt `internal.h` types.
- **Integration role:** Contract layer used across util/drivers; documents lifetime and mutation constraints for `virHashGetItems`.
- **Risks/study notes:** API still exposes deprecated patterns; callers must respect “do not mutate during iteration unless using safe pattern.”

### `sources/virtualization-containers/libvirt/src/util/virhashcode.c`
- **Purpose:** Architecture-stable 32-bit hash generation (`virHashCodeGen`) based on MurmurHash3.
- **Important symbols/config:** `rotl32`, `getblock` (alignment-safe), `fmix` finalizer; fixed 32-bit variant for deterministic cross-arch results.
- **Dependencies:** Standard integer/memory ops.
- **Integration role:** Used by `virhash.c` seeded key hashing.
- **Risks/study notes:** Non-cryptographic hash; seed randomization mitigates collision pre-crafting but not a security primitive.

### `sources/virtualization-containers/libvirt/src/util/virhashcode.h`
- **Purpose:** Declares hash code generator API.
- **Important symbols/config:** `virHashCodeGen(... ) ATTRIBUTE_MOCKABLE`.
- **Dependencies:** `internal.h` integer/size types.
- **Integration role:** Enables reuse and test mocking of hash function.
- **Risks/study notes:** Caller must provide stable `len` and seed policy.

### `sources/virtualization-containers/libvirt/src/util/virhook.c`
- **Purpose:** Synchronous external hook execution framework for libvirt subsystems.
- **Important symbols/config:** `LIBVIRT_HOOK_DIR` (`$SYSCONFDIR/libvirt/hooks`), enum string maps (`VIR_ENUM_IMPL`), cached availability bitmask `virHooksFound`, script chaining in `virHookCall`.
- **Dependencies:** Filesystem helpers, directory iteration, `virCommand`, string helpers, error/log framework.
- **Integration role:** Bridge from internal driver events (daemon/qemu/lxc/network/libxl/bhyve) to admin-provided scripts.
- **Risks/study notes:** Hook scripts are trusted code execution; synchronous calls can block driver operations; output chaining between `driver` script and `driver.d/*` scripts changes behavior order-sensitively.

### `sources/virtualization-containers/libvirt/src/util/virhook.h`
- **Purpose:** Hook subsystem API and event enums.
- **Important symbols/config:** Driver/op/subop enums; `virHookInitialize`, `virHookPresent`, `virHookCall`.
- **Dependencies:** `internal.h`.
- **Integration role:** Shared contract for driver modules emitting hook events.
- **Risks/study notes:** Enum-to-string mapping must remain in sync with `.c` implementations.

### `sources/virtualization-containers/libvirt/src/util/virhostcpu.c`
- **Purpose:** Cross-platform host CPU topology, stats, and capability probing.
- **Important symbols/config:** Linux paths (`/proc/cpuinfo`, `/proc/stat`, `/sys/devices/system`), topology parsers, subcore handling for PPC/KVM, KVM/MSR/CPUID/TSC probing helpers, signature and physical address size parsing.
- **Dependencies:** OS-specific syscalls (`sysctl`, `ioctl`, `open`, `pread`), KVM headers/caps, virBitmap, virFile, virArch utilities.
- **Integration role:** Backend for node info APIs, scheduler/accounting decisions, CPU feature/capability reporting.
- **Risks/study notes:** Heavy platform ifdef complexity; topology can be inconsistent on some hardware and code intentionally “lies” fallback topology; privileged device access (`/dev/kvm`, `/dev/cpu/0/msr`) may fail by permissions and changes output fidelity.

### `sources/virtualization-containers/libvirt/src/util/virhostcpu.h`
- **Purpose:** Public API for CPU stats/topology/feature queries.
- **Important symbols/config:** `virHostCPUTscInfo`, map/bitmap getters, KVM max vCPU, MSR/CPUID/TSC accessors, `ATTRIBUTE_MOCKABLE` hooks.
- **Dependencies:** `virarch`, `virbitmap`, enum types.
- **Integration role:** Header consumed by drivers and higher-level host capability logic.
- **Risks/study notes:** Some APIs are platform-limited; callers must handle `NO_SUPPORT` and partial data.

### `sources/virtualization-containers/libvirt/src/util/virhostcpupriv.h`
- **Purpose:** Private/test-only declarations for Linux parsing internals and signature parser.
- **Important symbols/config:** include guard gate `LIBVIRT_VIRHOSTCPUPRIV_H_ALLOW`.
- **Dependencies:** `virhostcpu.h`.
- **Integration role:** Enables targeted unit tests and internal reuse without public API expansion.
- **Risks/study notes:** Guard prevents accidental external inclusion.

### `sources/virtualization-containers/libvirt/src/util/virhostmem.c`
- **Purpose:** Host memory stats/info, NUMA memory info, KSM params, hugepage allocation, THP size detection.
- **Important symbols/config:** Linux meminfo/sysfs/KSM paths, typed parameter validation template, `virHostTHPPMDSize` cached via `virOnce`.
- **Dependencies:** virNuma, virTypedParam APIs, virFile, platform syscalls (`sysctl`, `sysconf`, Win32 memory APIs).
- **Integration role:** Supports node memory APIs and host memory tuning actions.
- **Risks/study notes:** Writes to KSM/hugepage sysfs are operationally sensitive; behavior differs with/without NUMA support; parameter support is kernel-dependent and checked dynamically.

### `sources/virtualization-containers/libvirt/src/util/virhostmem.h`
- **Purpose:** Host memory utility API surface.
- **Important symbols/config:** stats/info getters, KSM parameter get/set, hugepage free/alloc APIs, THP size getter.
- **Dependencies:** typed params and internal core types.
- **Integration role:** Shared interface for daemon and driver resource reporting/control.
- **Risks/study notes:** Callers must pre-size param arrays correctly per API conventions.

### `sources/virtualization-containers/libvirt/src/util/virhostuptime.c`
- **Purpose:** Host boot-time retrieval with one-time initialization.
- **Important symbols/config:** `bootTime`, `bootTimeErrno`, `virOnce` init; Linux fallback via `/proc/uptime`; optional `getutxid(BOOT_TIME)`.
- **Dependencies:** file/time/string helpers, thread once-control, math (`llround`).
- **Integration role:** Provides stable boot timestamp for telemetry/state decisions.
- **Risks/study notes:** One-time cached value means later clock/record changes won’t refresh until process restart.

### `sources/virtualization-containers/libvirt/src/util/virhostuptime.h`
- **Purpose:** Boot-time API declaration.
- **Important symbols/config:** `virHostGetBootTime` (`ATTRIBUTE_MOCKABLE`), `virHostBootTimeInit`.
- **Dependencies:** core internal types.
- **Integration role:** Thin contract for consumers needing host uptime anchor.
- **Risks/study notes:** Consumers must handle `-1` and `errno` propagation.

### `sources/virtualization-containers/libvirt/src/util/viridentity.c`
- **Purpose:** Thread-local identity model (`GObject`) for authn/authz context propagation and privilege elevation tagging.
- **Important symbols/config:** `virIdentity` typed-param storage, thread-local `virIdentityCurrent`, system token file lifecycle (`system.token` in runtime common dir), `virIdentityElevateCurrent`.
- **Dependencies:** GLib object model, typed params, thread-local infra, user/group/process helpers, file locking, optional SELinux context.
- **Integration role:** Core identity context plumbing across RPC/daemon paths.
- **Risks/study notes:** Security-sensitive token handling and file permissions/locking correctness are critical; setters are write-once per attribute; elevation semantics depend on trusted system token persistence.

### `sources/virtualization-containers/libvirt/src/util/viridentity.h`
- **Purpose:** Public identity object API.
- **Important symbols/config:** `G_DECLARE_FINAL_TYPE`, `VIR_IDENTITY_AUTORESTORE`, getters/setters for identity attributes, current/elevated identity controls.
- **Dependencies:** GLib object and typed params.
- **Integration role:** Contract used by callers to set/request execution identity metadata.
- **Risks/study notes:** API returns “present/missing/error” tri-state patterns; caller discipline needed for ownership/refcount.

### `sources/virtualization-containers/libvirt/src/util/viridentitypriv.h`
- **Purpose:** Private hook for system token creation/reading.
- **Important symbols/config:** `virIdentityEnsureSystemToken()` is mockable; private include guard.
- **Dependencies:** `viridentity.h`.
- **Integration role:** Testing seam and internal helper exposure only.
- **Risks/study notes:** Token generation/IO path is part of trust boundary.

### `sources/virtualization-containers/libvirt/src/util/virinhibitor.c`
- **Purpose:** Host action inhibition helper (sleep/shutdown/etc.) with refcounted hold/release and optional callback.
- **Important symbols/config:** `virInhibitor` struct (`count`, `fd`, metadata), DBus `org.freedesktop.login1.Manager.Inhibit`, mode enum mapping (`block`/`delay`).
- **Dependencies:** GDBus helpers, systemd/logind detection, mutex, UNIX fd passing.
- **Integration role:** Lets libvirt temporarily block host power actions during critical operations.
- **Risks/study notes:** `virInhibitorRelease` decrements blindly (underflow risk if mispaired by callers); behavior degrades silently when system bus/logind absent (returns no inhibitor but continues).

### `sources/virtualization-containers/libvirt/src/util/virinhibitor.h`
- **Purpose:** Inhibitor API and bitflag enums.
- **Important symbols/config:** `virInhibitorWhat` bitmask, `virInhibitorMode`, action callback signature, lifecycle calls.
- **Dependencies:** `internal.h`.
- **Integration role:** Public contract for components needing inhibition semantics.
- **Risks/study notes:** Callers must strictly pair `Hold`/`Release` and free object.

### `sources/virtualization-containers/libvirt/src/util/virinitctl.c`
- **Purpose:** Legacy initctl FIFO protocol helper to request runlevel changes.
- **Important symbols/config:** protocol magic/commands, `virInitctlRequest` layout assertions, default FIFO probes (`/run/initctl`, `/dev/initctl`, `/etc/.initctl`), async-signal-safe intent.
- **Dependencies:** low-level `open`/`write`, platform guards for Linux/FreeBSD-kernel.
- **Integration role:** Fallback/system-integration path for non-systemd init environments.
- **Risks/study notes:** Legacy interface; availability is distro/init dependent; requires careful post-fork usage as documented.

### `sources/virtualization-containers/libvirt/src/util/virinitctl.h`
- **Purpose:** Runlevel enum and initctl API declaration.
- **Important symbols/config:** `virInitctlRunLevel`, `virInitctlFifos`, `virInitctlSetRunLevel`.
- **Dependencies:** none heavy.
- **Integration role:** Shared entry point for runlevel requests.
- **Risks/study notes:** On unsupported platforms returns unsupported error path.

### `sources/virtualization-containers/libvirt/src/util/viriommufd.c`
- **Purpose:** Open/configure `/dev/iommu` and detect support.
- **Important symbols/config:** conditional local `iommu_option` fallback definitions if headers lack `IOMMU_OPTION`; `virIOMMUFDSetRLimitMode` toggles process/user memlock accounting.
- **Dependencies:** Linux ioctls, kernel iommufd ABI, virFile existence checks.
- **Integration role:** Utility for VFIO/iommu-backed device assignment flows.
- **Risks/study notes:** ABI drift handled partially by fallback struct/constants; privileged path changes accounting mode and can fail even after open.

### `sources/virtualization-containers/libvirt/src/util/viriommufd.h`
- **Purpose:** iommufd helper declarations and device path constant.
- **Important symbols/config:** `VIR_IOMMU_DEV_PATH`, open/support APIs.
- **Dependencies:** internal types.
- **Integration role:** Minimal interface for consumers to probe/open iommufd.
- **Risks/study notes:** Support check is existence-only, not capability verification.

### `sources/virtualization-containers/libvirt/src/util/viriscsi.c`
- **Purpose:** iSCSI helper layer around `iscsiadm` for discovery, login/logout, node config, session lookup, and LUN rescan.
- **Important symbols/config:** regex-based parsing of `iscsiadm` output, IQN-to-interface discovery/creation (`libvirt-iface-%08x`), persistent/nonpersistent discovery logic.
- **Dependencies:** `virCommand`, regex command runner, random bits, string/error utilities.
- **Integration role:** Storage backend integration for iSCSI pools/volumes.
- **Risks/study notes:** Reliant on `iscsiadm` output formats (fragile to upstream changes); some commands intentionally ignore non-zero status due to historical tool quirks; interface creation and discovery side effects persist on host.

### `sources/virtualization-containers/libvirt/src/util/viriscsi.h`
- **Purpose:** Public iSCSI utility API.
- **Important symbols/config:** session getter, login/logout, target scan, node new/update, nonnull and warn-unused attributes.
- **Dependencies:** internal core types.
- **Integration role:** Interface consumed by storage modules.
- **Risks/study notes:** Caller must free returned target arrays/session strings and handle command-environment prerequisites.

### `sources/virtualization-containers/libvirt/src/util/virjson.c`
- **Purpose:** In-memory JSON value model plus parsing/serialization, object/array manipulation, and deflattening utilities.
- **Important symbols/config:** `virJSONValue` tagged union, varargs object builder with typed key prefix syntax, json-c bridge (`WITH_JSON_C`), key-collision checks, deflattening of dotted keys and numeric-key arrays.
- **Dependencies:** GLib memory helpers, string/number conversion, buffer utils, optional json-c.
- **Integration role:** Core serialization utility heavily used by QMP/qemu-related and generic config flows.
- **Risks/study notes:** Internal representation stores numbers as strings (intentional, precision/format preserving); varargs format is powerful but error-prone; parser/formatter unavailable when built without json-c.

### `sources/virtualization-containers/libvirt/src/util/virjson.h`
- **Purpose:** JSON API declarations for creation, mutation, querying, parsing, formatting, and transformation.
- **Important symbols/config:** `virJSONType`, iterator callback typedefs, object/array accessors, conversion helpers, `virJSONValueObjectAdd` typed varargs contract.
- **Dependencies:** `virbuffer`, core types, stdarg.
- **Integration role:** Stable interface to util JSON subsystem.
- **Risks/study notes:** Many getters return `-1` on type/key mismatch; callers must type-check and handle ownership consistently.

### `sources/virtualization-containers/libvirt/src/util/virkeycode.c`
- **Purpose:** Keyboard scancode/keycode translation across multiple keycode sets.
- **Important symbols/config:** static table arrays for names/values, compile-time size assertions, enum-string mapping for keycode sets, translation functions by lookup index.
- **Dependencies:** generated/static key tables from included headers; `virenum`.
- **Integration role:** Input device/key event compatibility layer across host/guest/protocol keycode sets.
- **Risks/study notes:** Linear scans per lookup (small but not hashed); assumes aligned table indices across all sets (guarded by static asserts).

### `sources/virtualization-containers/libvirt/src/util/virkeycode.h`
- **Purpose:** Keycode set enum and translation API declarations.
- **Important symbols/config:** `VIR_ENUM_DECL(virKeycodeSet)`, name->value and set->set translation APIs.
- **Dependencies:** `virenum`.
- **Integration role:** Public entry for keymap conversion consumers.
- **Risks/study notes:** Caller must validate codeset/value inputs to avoid `-1` not-found results.

