# Research: sources/virtualization-containers/libvirt/tools/virt-host-validate-common.c

Source group: `group-032289-fc6598e03cbb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/libvirt/tools/virsh-volume.c`
- **Purpose:** Implements `virsh` storage volume subcommands (create/clone/upload/download/info/list/delete/wipe/resize/path/key/pool/name/dumpxml).
- **Important symbols/configuration:** `virshCommandOptVolBy()` lookup logic (name/key/path with optional pool constraint), command option macros (`VIRSH_COMMON_OPT_*`), `storageVolCmds[]` registration table, enum mappings for wipe algorithms and volume types.
- **Dependencies:** Libvirt storage APIs (`virStorageVol*`, `virStoragePool*`), stream APIs (`virStream*`), XML helpers (`virBuffer`, libxml/XPath, `virXML*`), virsh option parser/table printer helpers.
- **Integration role:** Core of volume UX in `virsh`; exported via `storageVolCmds[]` and consumed by command-group wiring in `virsh.c`.
- **Risks:** Large command surface with many flag combinations; path/key/name ambiguity can select unintended objects without `--pool`; stream operations are error-prone (partial send/recv, file cleanup, sparse behavior differences).
- **Study notes:** Focus first on `virshCommandOptVolBy`, then create flows (`cmdVolCreate*`), then streaming flows (`cmdVolUpload`/`cmdVolDownload`), then listing fallback (`virshStorageVolListCollect` old/new API compatibility path).

## FILE: `sources/virtualization-containers/libvirt/tools/virsh-volume.h`
- **Purpose:** Public interface for volume command module.
- **Important symbols/configuration:** `virshCommandOptVolBy(...)`, convenience macro `virshCommandOptVol(...)` (default `VIRSH_BYUUID | VIRSH_BYNAME`), `storageVolCmds[]`, `VIR_ENUM_DECL(virshStorageVolWipeAlgorithm)`.
- **Dependencies:** `virsh.h` types and lookup flags.
- **Integration role:** Header contract used by `virsh-volume.c` and top-level `virsh` command registration.
- **Risks:** Macro-based defaults can hide lookup behavior differences versus explicit-by-key commands.
- **Study notes:** Track where callers require strict key/path lookup (`VIRSH_BYUUID`) versus mixed lookup.

## FILE: `sources/virtualization-containers/libvirt/tools/virsh.c`
- **Purpose:** Main executable for `virsh`; parses CLI, manages connection lifecycle, event loop, interactive/non-interactive command execution.
- **Important symbols/configuration:** `virshConnect`, `virshReconnect`, disconnect callback `virshCatchDisconnect`, `virshParseArgv`, `cmdGroups[]`, `hooks.connHandler`.
- **Dependencies:** Libvirt connection/auth/keepalive/event APIs, `vsh` framework, all command modules (`virsh-domain*`, `virsh-pool`, `virsh-volume`, etc.).
- **Integration role:** Central dispatcher that binds all subcommand arrays (including `storageVolCmds`) into one CLI.
- **Risks:** Reconnect/close-callback state (`disconnected` global) and keepalive override behavior are subtle; error-path consistency matters for automation scripts.
- **Study notes:** Read control flow in order: `main` -> `vshInit` -> `virshParseArgv` -> `virshInit` -> `vshCommandRun`/interactive loop.

## FILE: `sources/virtualization-containers/libvirt/tools/virsh.h`
- **Purpose:** Shared `virsh` declarations/macros for command modules.
- **Important symbols/configuration:** Prompt constants, command group labels, common option macros (`VIRSH_COMMON_OPT_*`), `virshControl` state struct, lookup flag enum (`VIRSH_BY*`), `virshConnect` prototype.
- **Dependencies:** `vsh`, libvirt internal headers, completer interfaces.
- **Integration role:** Defines common command-option vocabulary and per-session state shared across virsh modules.
- **Risks:** Macro-heavy option definitions can propagate inconsistent behavior if modified centrally.
- **Study notes:** Map each common option macro to its completer and requiredness semantics.

## FILE: `sources/virtualization-containers/libvirt/tools/virsh_win_icon.rc`
- **Purpose:** Windows resource file mapping icon sizes for virsh binary resources.
- **Important symbols/configuration:** `xlarge/large/medium/small ICON ...`.
- **Dependencies:** Windows resource compiler and `.ico` assets.
- **Integration role:** Packaging/UI polish on Windows builds only.
- **Risks:** Missing icon files break Windows resource step.
- **Study notes:** No runtime logic; verify asset paths in build system if Windows packaging fails.

## FILE: `sources/virtualization-containers/libvirt/tools/virt-admin-completer.c`
- **Purpose:** Command-line completion callback for virt-admin server names.
- **Important symbols/configuration:** `vshAdmServerCompleter(...)`.
- **Dependencies:** Admin API (`virAdmConnectListServers`, `virAdmServerGetName`), `vsh` completion contract.
- **Integration role:** Used by multiple `virt-admin` command opts (`--server`) to provide dynamic tab completion.
- **Risks:** Completion returns `NULL` silently on disconnected/failed admin connection.
- **Study notes:** Straightforward allocation/free pattern; verify ownership rules when extending completers.

## FILE: `sources/virtualization-containers/libvirt/tools/virt-admin-completer.h`
- **Purpose:** Header for virt-admin completion callback declarations.
- **Important symbols/configuration:** `vshAdmServerCompleter` prototype.
- **Dependencies:** `vsh.h`.
- **Integration role:** Imported by `virt-admin.c` option definitions.
- **Risks:** Minimal; interface drift if signature changes.
- **Study notes:** Keep in sync with `vsh` completer callback ABI.

## FILE: `sources/virtualization-containers/libvirt/tools/virt-admin.c`
- **Purpose:** Main `virt-admin` CLI for daemon admin APIs (server/client/threadpool/logging/daemon lifecycle).
- **Important symbols/configuration:** Connection management (`vshAdmConnect/Disconnect/Reconnect`), command handlers (`cmdSrv*`, `cmdClient*`, `cmdDaemon*`), command groups (`monitoringCmds`, `managementCmds`), typed-parameter build macros.
- **Dependencies:** Libvirt admin API (`virAdm*`), typed params, `vsh` table/output framework, completer module.
- **Integration role:** Administrative counterpart to `virsh`; manages libvirt daemon-side runtime controls unavailable in regular hypervisor client CLI.
- **Risks:** Runtime tuning commands can misconfigure daemon limits; typed param validation is manual and duplicated (min/max constraints).
- **Study notes:** Start with command registration arrays, then inspect each setter/getter pair (`threadpool`, `clients`, `logging`) for symmetry and validation gaps.

## FILE: `sources/virtualization-containers/libvirt/tools/virt-admin.h`
- **Purpose:** Shared types for virt-admin program state.
- **Important symbols/configuration:** `vshAdmControl` with `virAdmConnectPtr conn` and `wantReconnect`.
- **Dependencies:** `vsh.h`, libvirt internal types.
- **Integration role:** Stored in `ctl->privData` by `virt-admin.c`.
- **Risks:** Small state object; reconnect flag correctness affects user messaging.
- **Study notes:** Useful anchor when tracing reconnection behavior.

## FILE: `sources/virtualization-containers/libvirt/tools/virt-host-validate-bhyve.c`
- **Purpose:** Host capability checks for bhyve on FreeBSD.
- **Important symbols/configuration:** `virHostValidateBhyve()`, `MODULE_STATUS_*` macros, kernel module names `vmm.ko`, `if_tap.ko`, `if_bridge.ko`, `nmdm.ko`.
- **Dependencies:** FreeBSD linker APIs (`kldnext`, `kldstat`), common validation output helpers.
- **Integration role:** Called by `virt-host-validate` when built with `WITH_BHYVE`.
- **Risks:** Module-name hardcoding; partial module availability returns warnings/failures that affect exit status.
- **Study notes:** Distinguish fail (`vmm`) vs warn (`network/console` modules).

## FILE: `sources/virtualization-containers/libvirt/tools/virt-host-validate-bhyve.h`
- **Purpose:** Declaration for bhyve host validator.
- **Important symbols/configuration:** `int virHostValidateBhyve(void);`
- **Dependencies:** None beyond C headers.
- **Integration role:** Included conditionally by `virt-host-validate.c`.
- **Risks:** Minimal.
- **Study notes:** Pure interface file.

## FILE: `sources/virtualization-containers/libvirt/tools/virt-host-validate-ch.c`
- **Purpose:** Host validation for Cloud Hypervisor (`ch`).
- **Important symbols/configuration:** `virHostValidateCh()`, architecture switch (`x86_64`, `aarch64`), `/dev/kvm` existence/access checks, architecture-specific virtualization hints.
- **Dependencies:** `virarch`, CPU-flag bitmap helpers, common validation helpers.
- **Integration role:** Hypervisor-specific checker called by `virt-host-validate`.
- **Risks:** Assumes aarch64 has virt flag semantics without per-CPU-bit check; failure modes merged into generic “only emulated CPUs” message.
- **Study notes:** Compare logic with QEMU validator to understand where CH is stricter/simpler.

## FILE: `sources/virtualization-containers/libvirt/tools/virt-host-validate-ch.h`
- **Purpose:** Declaration for Cloud Hypervisor host validator.
- **Important symbols/configuration:** `int virHostValidateCh(void);`
- **Dependencies:** None special.
- **Integration role:** Conditional include target from dispatcher.
- **Risks:** Minimal.
- **Study notes:** Interface only.

## FILE: `sources/virtualization-containers/libvirt/tools/virt-host-validate-common.c`
- **Purpose:** Shared validation primitives for host checks (device/filesystem/cgroup/cpu/IOMMU/secure-guest support).
- **Important symbols/configuration:** `virHostValidateGetCPUFlags`, `virHostValidateLinuxKernel`, `virHostValidateCGroupControllers`, `virHostValidateIOMMU`, `virHostValidateSecureGuests`, enum impl for CPU flags (`vmx/svm/sie/158/sev/tdx_host_platform`).
- **Dependencies:** `/proc` and `/sys` filesystem introspection, cgroup abstraction, ACPI helpers, CPU CPUID helper, kernel-cmdline parsing.
- **Integration role:** Utility backend used by `virt-host-validate-{qemu,lxc,ch,...}` modules.
- **Risks:** Platform heuristics are inherently brittle (firmware table presence, kernel-module parameter semantics, architecture branching); secure-guest logic mixes warn/fail semantics by caller-chosen level.
- **Study notes:** This file defines most policy. Track return convention: many helpers return `VIR_VALIDATE_FAILURE(level)` not just `-1`, so caller interpretation matters.

## FILE: `sources/virtualization-containers/libvirt/tools/virt-host-validate-common.h`
- **Purpose:** Public declarations and CPU-flag enum for host-validate helpers.
- **Important symbols/configuration:** `virHostValidateCPUFlag` enum, helper prototypes, `VIR_ENUM_DECL(virHostValidateCPUFlag)`.
- **Dependencies:** `virbitmap`, `virenum`, `virt-validate-common`.
- **Integration role:** Shared contract across all hypervisor validators and dispatcher.
- **Risks:** Enum ordering must stay aligned with string table in `.c`.
- **Study notes:** Check enum-string alignment whenever adding flags.

## FILE: `sources/virtualization-containers/libvirt/tools/virt-host-validate-lxc.c`
- **Purpose:** Host validation for LXC requirements.
- **Important symbols/configuration:** `virHostValidateLXC()`, minimum kernel `2.6.26`, required namespaces (`ipc/mnt/pid/uts`), recommended namespaces (`net/user`), cgroup controller mask, optional FUSE check (`WITH_FUSE`).
- **Dependencies:** Common validators and cgroup controller enum.
- **Integration role:** LXC branch in `virt-host-validate`.
- **Risks:** Kernel/version and namespace checks are Linux-centric; warnings currently still set `ret=-1` in caller, which may surprise users expecting non-fatal warnings.
- **Study notes:** Verify intended exit semantics around warning-level failures.

## FILE: `sources/virtualization-containers/libvirt/tools/virt-host-validate-lxc.h`
- **Purpose:** Declaration for LXC host validator.
- **Important symbols/configuration:** `int virHostValidateLXC(void);`
- **Dependencies:** None special.
- **Integration role:** Included by dispatcher when `WITH_LXC`.
- **Risks:** Minimal.
- **Study notes:** Interface only.

## FILE: `sources/virtualization-containers/libvirt/tools/virt-host-validate-qemu.c`
- **Purpose:** Host validation for QEMU/KVM readiness and performance/security features.
- **Important symbols/configuration:** `virHostValidateQEMU()`, per-arch virt capability detection (VMX/SVM/SIE/LPCR), `/dev/kvm`, `/dev/vhost-net`, `/dev/net/tun`, cgroup controllers, IOMMU and secure-guest checks.
- **Dependencies:** Common validator helpers, cgroup/arch/bitmap modules.
- **Integration role:** Primary validator path in `virt-host-validate`.
- **Risks:** Warning checks still often contribute to non-zero return in this implementation; platform heuristics may under/over-report capability on atypical kernels.
- **Study notes:** Compare severity levels passed into shared helpers to understand expected user output vs actual exit code.

## FILE: `sources/virtualization-containers/libvirt/tools/virt-host-validate-qemu.h`
- **Purpose:** Declaration for QEMU host validator.
- **Important symbols/configuration:** `int virHostValidateQEMU(void);`
- **Dependencies:** None special.
- **Integration role:** Conditional include from dispatcher.
- **Risks:** Minimal.
- **Study notes:** Interface only.

## FILE: `sources/virtualization-containers/libvirt/tools/virt-host-validate.c`
- **Purpose:** `virt-host-validate` CLI entrypoint; parses options and dispatches per-hypervisor checks.
- **Important symbols/configuration:** `show_help`, `show_version`, `argOptions`, `main` dispatch gates (`WITH_QEMU`, `WITH_LXC`, `WITH_BHYVE`, `WITH_CH`), `virValidateSetQuiet`.
- **Dependencies:** gettext/error init, per-hypervisor validator modules, compile-time feature macros.
- **Integration role:** Top-level validator executable coordinating all host checks.
- **Risks:** Argument handling sets `hvname` when `argc > 1` rather than `(argc-optind)>0`, which may be fragile after option parsing; supported hypervisor list is compile-time dependent.
- **Study notes:** Good map for feature-macro-driven behavior and binary capabilities.

## FILE: `sources/virtualization-containers/libvirt/tools/virt-login-shell-helper.c`
- **Purpose:** Privileged helper that enters an LXC container context and execs login shell for a user.
- **Important symbols/configuration:** Config path `SYSCONFDIR/libvirt/virt-login-shell.conf`, ACL check `virLoginShellAllowedUser`, shell selection `virLoginShellGetShellArgv`, `auto_shell`, namespace/cgroup/security-label entry sequence, `-c CMD` support.
- **Dependencies:** libvirt domain/LXC APIs, config parser, uid/gid/group helpers, process/wait helpers, security model APIs.
- **Integration role:** Security-critical backend invoked by setuid front-end `virt-login-shell`.
- **Risks:** High-privilege code path; correctness depends on config ACLs and careful env/fd sanitization. Any bug in namespace/credential transitions can become privilege boundary risk.
- **Study notes:** Trace privilege transitions step-by-step (`setuid`/`virSetUIDGID`, namespace enter, exec). Review cleanup and saved-error reporting paths closely.

## FILE: `sources/virtualization-containers/libvirt/tools/virt-login-shell.c`
- **Purpose:** Small setuid-root wrapper that validates invocation, forwards user IDs and optional command to helper.
- **Important symbols/configuration:** Enforces non-root real uid and root effective uid, constructs argv to `LIBEXECDIR/virt-login-shell-helper`, preserves `TERM` only, calls `setuid(0)` then `execve`.
- **Dependencies:** libc/syscalls, `configmake.h` for helper path.
- **Integration role:** Privilege-transition entrypoint; isolates minimal setuid surface from complex helper logic.
- **Risks:** Setuid wrapper must stay minimal; use of `assert` for UID/GID string formatting can abort hard on unexpected conditions.
- **Study notes:** Security review should verify environment sanitation and argument forwarding invariants.

## FILE: `sources/virtualization-containers/libvirt/tools/virt-login-shell.conf`
- **Purpose:** Default/sample configuration for virt-login-shell behavior.
- **Important symbols/configuration:** `shell`, `auto_shell`, `allowed_users` (supports glob and `%group` prefixes).
- **Dependencies:** Parsed by `virConf` in helper.
- **Integration role:** Policy source controlling who may enter containers and what shell command runs.
- **Risks:** Misconfigured `allowed_users` can unintentionally open or block access; `auto_shell` warning about shared `/etc` recursion is critical.
- **Study notes:** Treat this as security policy document, not just example text.

## FILE: `sources/virtualization-containers/libvirt/tools/virt-pki-query-dn.c`
- **Purpose:** Utility to extract certificate Distinguished Name from PEM cert for libvirt TLS allowlists.
- **Important symbols/configuration:** `gnutls_x509_crt_import`, `gnutls_x509_crt_get_dn`, dynamic buffer grow on `GNUTLS_E_SHORT_MEMORY_BUFFER`, `-h/-v` CLI.
- **Dependencies:** GnuTLS X.509 API, GLib file helpers, gettext.
- **Integration role:** Support tool for TLS configuration workflows (`tls_allowed_dn_list`).
- **Risks:** Only PEM input supported; large-file and parse errors are surfaced but no advanced cert validation.
- **Study notes:** Simple one-shot parser; useful reference for lightweight cert metadata extraction patterns.

## FILE: `sources/virtualization-containers/libvirt/tools/virt-pki-validate.c`
- **Purpose:** TLS PKI layout/permission/sanity validator for trust and client/server identity material.
- **Important symbols/configuration:** `virPKIValidateTrust`, `virPKIValidateIdentity`, file-check macros `FILE_REQUIRE_EXISTS/ACCESS`, CLI mode flags `--system/--user/--path` and optional scope (`trust|server|client`).
- **Dependencies:** TLS path resolvers (`virNetTLSConfig*`), cert sanity checks (`virNetTLSCertSanityCheck`), GnuTLS hostname check, validate-common output API.
- **Integration role:** Operational diagnostics tool for libvirt TLS setups.
- **Risks:** Permissions policy is strict and mode-dependent; system vs user path confusion can cause misleading failures. Also, code contains `case 'q'` handling but getopt option string lacks `q`, suggesting dead/latent quiet-option bug.
- **Study notes:** Follow macro-generated checks carefully; early `goto done` means first hard-missing prerequisite short-circuits later diagnostics.

## FILE: `sources/virtualization-containers/libvirt/tools/virt-qemu-qmp-proxy`
- **Purpose:** Python proxy exposing QMP-like socket interface backed by libvirt QEMU monitor APIs.
- **Important symbols/configuration:** `get_domain` lookup by id/uuid/name, `QMPProxy` class, one-client-at-a-time model, fd-passing (`recvmsg/sendmsg`), event forwarding via `qemuMonitorEventRegister`, verbose/debug flags.
- **Dependencies:** `libvirt`, `libvirt_qemu`, Python sockets/fcntl/json/event loop via libvirt event APIs.
- **Integration role:** Bridges tooling expecting raw QMP socket to libvirt-mediated monitor commands/events.
- **Risks:** No auth on UNIX socket path itself; pipeline intentionally unsupported (single in-flight command), so client behavior assumptions matter. Fd-passing support depends on runtime API availability.
- **Study notes:** Read `try_command`, `update_client_events`, and watcher callbacks together to understand flow-control and why command pipelining is disabled.

