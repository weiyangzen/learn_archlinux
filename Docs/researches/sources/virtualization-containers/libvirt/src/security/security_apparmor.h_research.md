# Research: sources/virtualization-containers/libvirt/src/security/security_apparmor.h

Source group: `group-029646-5a239ce85fed`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/libvirt/src/security/meson.build`
- **Purpose:** Defines how libvirt’s security subsystem is built, including core security manager library objects and optional AppArmor helper binary.
- **Important symbols/configuration:** `security_driver_sources`; `WITH_SECDRIVER_APPARMOR`; `WITH_SECDRIVER_SELINUX`; `WITH_LIBVIRTD`; `WITH_APPARMOR`; `WITH_APPARMOR_PROFILES`; `virt-aa-helper`.
- **Dependencies:** Build deps on `apparmor_dep`, `selinux_dep`, `src_dep`; include dirs from `conf_inc_dir`, hypervisor/storage headers.
- **Integration role:** Produces static lib `virt_security_manager` consumed by broader libvirt; conditionally registers helper and profile subdir for runtime AppArmor operations.
- **Risks:** Build-time feature mismatches can silently exclude drivers/helper; runtime assumptions may fail if helper/profile packaging is inconsistent with config flags.
- **Study notes:** Trace feature matrix from Meson options to installed artifacts (`virt-aa-helper`, profile files) to understand runtime behavior differences.

## `sources/virtualization-containers/libvirt/src/security/security_apparmor.c`
- **Purpose:** Implements AppArmor security driver lifecycle and per-resource profile updates for VM start, runtime hotplug, and teardown.
- **Important symbols/configuration:** `virAppArmorSecurityDriver`; `SECURITY_APPARMOR_NAME`; `AA_PREFIX`; `VIRT_AA_HELPER`; `use_apparmor()`, `load_profile()`, `reload_profile()`, `remove_profile()`, `AppArmorGenSecurityLabel()`.
- **Dependencies:** Kernel AppArmor API (`aa_change_profile`), `virt-aa-helper` executable, libvirt domain/storage/hostdev abstractions (`virStorageSource`, `virPCIDevice`, `virUSBDevice`, `virSCSI*`, `virCommand`).
- **Integration role:** Fills `virSecurityDriver` vtable callbacks used by `security_manager.c` for process labels, image/device access, hostdev hotplug, path/FD grants, and validation.
- **Risks:** Profile reload frequency and broad path grants (`allowSubtree`) can increase attack surface; missing files/path resolution failures can block VM operations; behavior depends on daemon confinement state.
- **Study notes:** Follow control flow: `probe -> gen label -> set all labels/hotplug updates -> set process label -> restore/remove profile`; compare hotplug callbacks to DAC equivalents for symmetry.

## `sources/virtualization-containers/libvirt/src/security/security_apparmor.h`
- **Purpose:** Public header for AppArmor driver export and constants.
- **Important symbols/configuration:** `virAppArmorSecurityDriver`; `AA_PREFIX`; `PROFILE_NAME_SIZE`; `MAX_FILE_LEN`.
- **Dependencies:** `security_driver.h`, UUID buffer sizing from libvirt headers.
- **Integration role:** Enables driver registration and consistent profile naming/limits across AppArmor code.
- **Risks:** Constant misuse (size limits/prefix assumptions) can cause truncation or profile lookup mismatch.
- **Study notes:** Verify all profile string operations align with `PROFILE_NAME_SIZE` and `AA_PREFIX` format.

## `sources/virtualization-containers/libvirt/src/security/security_dac.c`
- **Purpose:** Implements POSIX DAC security driver (UID/GID ownership changes) with transactional relabeling, rollback, and remembered-label metadata.
- **Important symbols/configuration:** `virSecurityDriverDAC`; `virSecurityDACData`; thread-local `chownList`; transaction APIs (`TransactionStart/Commit/Abort`); ownership core (`virSecurityDACSetOwnership*`, `RestoreFileLabel*`); metadata lock integration.
- **Dependencies:** Filesystem ops (`stat`, `chown`), mount-namespace helpers (`virProcessRunInMountNamespace`), metadata locking from `security_manager.c`, XATTR-based remember/recall helpers, hostdev/storage/domain device iterators.
- **Integration role:** Primary non-MAC confinement path; applies ownership across disks/backing chains, hostdevs, chardevs, memory, firmware files, and process credentials.
- **Risks:** Partial failure can leave ownership drift despite rollback attempts; shared-resource logic is subtle (readonly/shared/migration); namespace and lock behavior affect correctness under concurrency.
- **Study notes:** Key to understand: transaction buffering + metadata lock + remember/recall refcount behavior; inspect all `remember` decisions (`isChainTop`, shared, readonly) for safety rationale.

## `sources/virtualization-containers/libvirt/src/security/security_dac.h`
- **Purpose:** Exposes DAC driver object and runtime configuration setters.
- **Important symbols/configuration:** `virSecurityDriverDAC`; `virSecurityDACSetUserAndGroup`; `virSecurityDACSetDynamicOwnership`; `virSecurityDACSetMountNamespace`; `virSecurityDACSetChownCallback`.
- **Dependencies:** `security_driver.h`, callback type from security manager headers.
- **Integration role:** Used by `virSecurityManagerNewDAC()` to initialize DAC mode policy.
- **Risks:** Misconfigured UID/GID or callback semantics can break startup permissions or ownership restoration guarantees.
- **Study notes:** Map these setters to `virSecurityDACData` fields and behavior toggles in `security_dac.c`.

## `sources/virtualization-containers/libvirt/src/security/security_driver.c`
- **Purpose:** Driver registry/selection logic for security backends.
- **Important symbols/configuration:** `security_drivers[]` ordering (SELinux, AppArmor, then `none`); `virSecurityDriverLookup()`.
- **Dependencies:** Compile-time flags `WITH_SECDRIVER_SELINUX` / `WITH_SECDRIVER_APPARMOR`; relies on each driver’s `probe()`.
- **Integration role:** Central dispatch used by manager creation to bind a concrete backend.
- **Risks:** Ordering matters; fallback to `none` can mask missing confinement if caller doesn’t enforce policy flags.
- **Study notes:** Review probe return handling (`ENABLE/DISABLE/ERROR`) and explicit-name behavior for expected failure paths.

## `sources/virtualization-containers/libvirt/src/security/security_driver.h`
- **Purpose:** Defines security driver interface contract (function pointer vtable + status enums).
- **Important symbols/configuration:** `virSecurityDriverStatus`; `struct _virSecurityDriver`; callback typedefs for domain/image/memory/input/path/chardev/netdev/TPM/transactions.
- **Dependencies:** Domain model types (`domain_conf.h`), command execution (`virCommand`), manager API.
- **Integration role:** ABI-like internal contract tying concrete drivers (`dac`, `apparmor`, `selinux`, `none`, `stack`) to manager wrappers.
- **Risks:** Interface expansion requires updating all drivers; unimplemented callbacks must be checked by manager wrappers to avoid unsupported crashes.
- **Study notes:** Use this as the canonical checklist when auditing any security backend implementation completeness.

## `sources/virtualization-containers/libvirt/src/security/security_manager.c`
- **Purpose:** Thread-safe orchestration layer around a selected security driver, plus stack composition and metadata-lock utilities.
- **Important symbols/configuration:** `virSecurityManager` object; constructors (`New`, `NewDAC`, `NewStack`); lock-guarded wrappers for all driver ops; `virSecurityManagerMetadataLock/Unlock`.
- **Dependencies:** Driver registry, DAC setup helpers, stack helper module, object/lock framework (`virObjectLockable`), filesystem lock helpers.
- **Integration role:** Main internal API used by hypervisor drivers; normalizes capability checks, locking, and policy flag semantics across backends.
- **Risks:** Lock ordering and mixed stack/nested locking are subtle; metadata lock path sorting and exception rules can impact deadlock/safety; unsupported callback paths must be handled consistently.
- **Study notes:** Focus on three flows: manager creation/probe, domain label lifecycle wrappers, and metadata lock algorithm (sorting, duplicate skip, lock-file exception).

## `sources/virtualization-containers/libvirt/src/security/security_manager.h`
- **Purpose:** Declares internal security manager API, flags, and utility structs/constants.
- **Important symbols/configuration:** manager flags (`DEFAULT_CONFINED`, `REQUIRE_CONFINED`, `PRIVILEGED`, `DYNAMIC_OWNERSHIP`, `MOUNT_NAMESPACE`); `virSecurityDomainImageLabelFlags`; metadata lock state struct; `/dev/sev` and SGX device constants.
- **Dependencies:** `domain_conf.h`, `vircommand.h`, driver-facing type graph.
- **Integration role:** Shared contract consumed by hypervisor code and security backends for all label operations.
- **Risks:** Flag misuse can materially weaken isolation (e.g., default/require confined behavior); API breadth increases risk of partial backend implementations.
- **Study notes:** Treat as index of all supported labeling operations; cross-reference each declaration with `security_manager.c` wrapper and driver vtable slot.

## `sources/virtualization-containers/libvirt/src/security/security_nop.c`
- **Purpose:** Implements no-op (`none`) security driver with successful probes and inert callbacks.
- **Important symbols/configuration:** `virSecurityDriverNop`; model `"none"`; mostly returns `0`, mount options returns empty string.
- **Dependencies:** Only core driver types; no MAC/DAC subsystem dependencies.
- **Integration role:** Guaranteed fallback backend and explicit unconfined mode.
- **Risks:** If selected unintentionally, guests run without security labeling enforcement; can hide missing SELinux/AppArmor runtime support.
- **Study notes:** Compare with manager policy checks that prevent/flag unsafe use when confinement is required.

## `sources/virtualization-containers/libvirt/src/security/security_nop.h`
- **Purpose:** Header exporting no-op driver symbol.
- **Important symbols/configuration:** `extern virSecurityDriver virSecurityDriverNop`.
- **Dependencies:** `security_driver.h`.
- **Integration role:** Allows `security_driver.c` to include no-op backend in registry.
- **Risks:** None beyond registry-level fallback implications.
- **Study notes:** Minimal file; relevant mainly for compile/link wiring.

