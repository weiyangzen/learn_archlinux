# Research: sources/virtualization-containers/libvirt/src/security/security_selinux.c

Source group: `group-029647-e7fcadc66248`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/src/security/security_selinux.c`

- **Purpose:** Full SELinux security driver implementation for libvirt (`virSecurityDriverSELinux`), covering label generation, reservation/release, per-resource relabel/restore, process/socket labeling, and transaction semantics.
- **Important symbols/configuration:** `virSecuritySELinuxData` (domain/file/content contexts, alt context, MCS hash, `skipAllLabel`, `selabel_handle`), thread-local `contextList` transaction queue, `SECURITY_SELINUX_NAME`, `MAX_CONTEXT`, callbacks wired in `virSecurityDriverSELinux`.
- **Key mechanics:**  
  - MCS handling: `virSecuritySELinuxMCSGetProcessRange`, `virSecuritySELinuxMCSFind`, `virSecuritySELinuxMCSAdd/Remove`.  
  - Context synthesis: `virSecuritySELinuxGenNewContext`, `virSecuritySELinuxContextAddRange`, `virSecuritySELinuxContextSetFromFile`.  
  - Transaction model: `TransactionStart/Commit/Abort` + `TransactionRun` with rollback and optional metadata locking.  
  - Label remembering/restoring uses XATTR helpers via `virSecuritySELinuxRememberLabel/RecallLabel` (from `security_util.c`).
- **Dependencies:** libselinux (`setfilecon_raw`, `getpidcon_raw`, `context_*`, `selabel_lookup_raw`, `security_getenforce`), libvirt domain/storage/hostdev abstractions (`virStorageSource`, `virPCIDevice`, `virUSBDevice`, `virSCSIDevice`, TPM, sysinfo, memory, chardev).
- **Integration role:** Core MAC enforcement path for QEMU/LXC in libvirt; this file is where generic domain definitions are translated into concrete SELinux labels on files, FDs, sockets, and processes.
- **Risks/edge cases:**  
  - Very large rollback surface; partial failures can leave inconsistent remembered-label refcounts (explicit warnings in code).  
  - Shared/readonly/migrated storage intentionally skips some restores; correctness depends on policy and cluster behavior.  
  - Behavior differs in enforcing vs permissive mode; non-fatal relabel failures can be accepted.  
  - Namespace/fork transaction execution increases complexity and troubleshooting cost.
- **Study notes:** Start with `virSecuritySELinuxSetAllLabel`/`RestoreAllLabel`, then trace `virSecuritySELinuxSetFilecon` and `virSecuritySELinuxRestoreFileLabel`; finally study MCS lifecycle (`GenLabel`/`ReserveLabel`/`ReleaseLabel`) to understand domain label ownership.

---

### FILE: `sources/virtualization-containers/libvirt/src/security/security_selinux.h`

- **Purpose:** Public declaration of SELinux driver entrypoint.
- **Important symbols/configuration:** `extern virSecurityDriver virSecurityDriverSELinux;`
- **Dependencies:** `virSecurityDriver` type from security framework headers.
- **Integration role:** Lets driver registration/selection code link to SELinux implementation object.
- **Risks:** Minimal; mismatch risk is only compile/link-level if symbol changes.
- **Study notes:** Use as anchor when tracing where SELinux driver is selected.

---

### FILE: `sources/virtualization-containers/libvirt/src/security/security_stack.c`

- **Purpose:** Composite/stacked security driver that chains multiple `virSecurityManager` instances and applies operations across them.
- **Important symbols/configuration:** `virSecurityStackData` (linked list head), `virSecurityStackItem` (nested manager nodes), `virSecurityDriverStack`.
- **Key mechanics:**  
  - Ordered fan-out for set/restore operations.  
  - Rollback-on-failure for many “set” paths using reverse iteration (`item->prev`).  
  - Primary-only semantics for some operations (`GenLabel`, `ReserveLabel`, `ReleaseLabel`, `GetProcessLabel`, `GetBaseLabel`).
- **Dependencies:** Generic `virSecurityManager*` API; no SELinux/AppArmor specifics in logic.
- **Integration role:** Orchestrator when libvirt runs multiple security modules together; centralizes sequencing and rollback behavior.
- **Risks/edge cases:**  
  - `preFork` comment explicitly notes missing full transaction semantics across drivers.  
  - Rollback is best-effort; warnings indicate possible residual state when restore fails.  
  - Primary-only label generation can hide limitations for secondary drivers.
- **Study notes:** Read `virSecurityStackSetAllLabel`, `virSecurityStackTransactionCommit`, and rollback blocks to understand failure behavior contract.

---

### FILE: `sources/virtualization-containers/libvirt/src/security/security_stack.h`

- **Purpose:** Public API for stacked driver helpers.
- **Important symbols/configuration:** `virSecurityDriverStack`, `virSecurityStackAddNested`, `virSecurityStackGetPrimary`, `virSecurityStackGetNested`.
- **Dependencies:** `security_driver.h`.
- **Integration role:** Used by security-manager setup code to build and query stacked driver composition.
- **Risks:** API is small; misuse risk is mainly caller-side ordering/lifetime management.
- **Study notes:** Pair with `security_stack.c` to understand nesting lifecycle.

---

### FILE: `sources/virtualization-containers/libvirt/src/security/security_util.c`

- **Purpose:** Shared utility for remembering/restoring original security labels using XATTRs with refcounting and boot-time timestamp validation.
- **Important symbols/configuration:**  
  - Namespace macro (`XATTR_NAMESPACE`) differs by OS (`trusted` on Linux, `system` on FreeBSD).  
  - XATTR naming helpers: `...security.<name>`, `...security.ref_<name>`, `...security.timestamp_<name>`.
- **Key mechanics:**  
  - `virSecuritySetRememberedLabel`: increments refcount; on first use stores label + timestamp.  
  - `virSecurityGetRememberedLabel`: decrements refcount; on zero returns and removes stored label/timestamp.  
  - `virSecurityValidateTimestamp`: invalidates stale attributes after reboot via host boot-time comparison.  
  - `virSecurityMoveRememberedLabel`: move or purge all related XATTRs between paths.
- **Dependencies:** file/XATTR wrappers (`virFileGetXAttr*`, `virFileSetXAttr`, `virFileRemoveXAttr`), boot-time query (`virHostGetBootTime`), string/alloc/error helpers.
- **Integration role:** Underpins refcount-safe relabeling in SELinux (and potentially other MAC drivers) so shared resources are not restored too early.
- **Risks/edge cases:**  
  - Returns `-2` for unsupported XATTR FS; callers must handle degraded behavior.  
  - Multi-host/shared FS timestamp logic can incorrectly invalidate active labels (documented caveat).  
  - Attribute updates are multi-step and not transactional.
- **Study notes:** Understand `-2` semantics first, then follow how SELinux caller paths treat recall/set failures and fallback behavior.

---

### FILE: `sources/virtualization-containers/libvirt/src/security/security_util.h`

- **Purpose:** Header for security XATTR utility API.
- **Important symbols/configuration:** declarations for `virSecurityGetRememberedLabel`, `virSecuritySetRememberedLabel`, `virSecurityMoveRememberedLabel`, `virSecurityXATTRNamespaceDefined`.
- **Dependencies:** none beyond shared headers/types.
- **Integration role:** Contract used by security drivers for label lifecycle bookkeeping.
- **Risks:** Minimal; behavioral complexity is in `.c` implementation.
- **Study notes:** Keep function return conventions (`0`, `-1`, `-2`) in mind when reading callers.

---

### FILE: `sources/virtualization-containers/libvirt/src/security/virt-aa-helper.c`

- **Purpose:** Privileged helper CLI used by libvirt AppArmor driver to create/update/load/unload VM AppArmor profiles from domain XML plus optional extra file rules.
- **Important symbols/configuration:**  
  - `vahControl` runtime state (`cmd`, `uuid`, parsed `virDomainDef`, generated `files`, append mode).  
  - Modes: `-c` create, `-r` replace, `-a` load, `-R` remove, `-D` delete profile+include.  
  - Profile paths under `APPARMOR_DIR/libvirt`, include fragments `<uuid>.files`.
- **Key mechanics:**  
  - XML parsing pipeline (`caps_mockup` → `get_definition`) with minimal capabilities mockup to parse domain schema.  
  - Rule generation (`get_files`) walks disks/backing chains, hostdev, chardev, firmware, NVRAM, memory backends, TPM, graphics, smartcard, net/tap, shmem.  
  - Path hardening (`valid_path`) blocks dangerous system paths except explicit overrides.  
  - Profile templating (`create_profile`) and parser invocation (`/sbin/apparmor_parser` via `virCommand`).
- **Dependencies:** AppArmor tooling, libvirt domain/storage/hostdev/PCI/USB helpers, filesystem/path utilities, XML/XPath parser, localization and logging.
- **Integration role:** Bridge between libvirt internal domain model and concrete AppArmor profile artifacts consumed by kernel AppArmor.
- **Risks/edge cases:**  
  - Security-critical path filtering is denylist-style; correctness depends on maintaining restricted/override lists.  
  - Nonexistent paths are tolerated with warnings, which may hide misconfiguration until runtime.  
  - Manual profile/include file writing and parser reload paths can leave partial state on failures.  
  - Behavior varies by virt type (notably LXC bypasses include-file handling in some paths).
- **Study notes:** Start with `main` + `vahParseArgv`, then read `get_files` and `valid_path`; finally review `create_profile`/`update_include_file` and parser load/replace/remove flow for lifecycle guarantees.

