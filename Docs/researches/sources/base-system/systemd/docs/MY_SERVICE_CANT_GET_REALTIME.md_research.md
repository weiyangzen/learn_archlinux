# Research: sources/base-system/systemd/docs/MY_SERVICE_CANT_GET_REALTIME.md

Source group: `group-008416-33b6d3bba88a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/docs/CREDENTIALS.md`
- **Purpose:** Defines system/service credential model for securely passing sensitive or parameter data to services.
- **Important symbols/configuration:** `LoadCredential=`, `ImportCredential=`, `SetCredential=`, `LoadCredentialEncrypted=`, `SetCredentialEncrypted=`, `ConditionCredential=`, `AssertCredential=`, `%d`, `$CREDENTIALS_DIRECTORY`, `$ENCRYPTED_CREDENTIALS_DIRECTORY`.
- **Dependencies:** `systemd.exec(5)`, `systemd-creds(1)`, `systemd-stub(7)`, `systemd-imds*`, TPM2, credstore paths (`/etc|run|usr/lib/credstore{,.encrypted}`), optional hypervisor/container/initrd/UEFI/IMDS sources.
- **Integration role:** Core secret/config injection path across PID1, generators, services, portable services, containers/VMs/cloud metadata.
- **Risks:** `SetCredential=` leaks in world-readable units; kernel cmdline credential exposure; generator-time decryption constraints when `/var` unavailable; hardcoded credential paths; missing mount namespace isolation.
- **Study notes:** Size limit is currently 1MiB per service; plaintext/encrypted propagation model is explicit; many system components consume well-known credential names.

## `sources/base-system/systemd/docs/DAEMON_SOCKET_ACTIVATION.md`
- **Purpose:** Practical socket activation examples for nginx and PHP-FPM.
- **Important symbols/configuration:** nginx `Environment=NGINX=3:4;`, PHP-FPM `Environment="FPM_SOCKETS=...=3"`, matching `.socket` `ListenStream=...`.
- **Dependencies:** Daemons’ internal FD-passing behaviors, systemd `.socket` + `.service` pairing.
- **Integration role:** Shows how non-native daemons can still consume systemd-activated sockets.
- **Risks:** Uses undocumented/internal daemon mechanisms; descriptor numbering/config drift can break startup/reactivation.
- **Study notes:** Good migration pattern when daemon has hidden socket inheritance support.

## `sources/base-system/systemd/docs/DEBUGGING.md`
- **Purpose:** Boot/shutdown diagnosis workflow for systemd systems.
- **Important symbols/configuration:** Kernel args (`systemd.log_level=debug`, `systemd.unit=...`, `systemd.debug_shell=1`, `init=/bin/sh`), `journalctl -b`, `systemctl list-jobs`.
- **Dependencies:** Console availability (VT/serial), journald, systemctl, kernel config prerequisites (`CONFIG_DEVTMPFS*`, `CONFIG_CGROUPS`, `CONFIG_FANOTIFY`).
- **Integration role:** Operational runbook for field triage and bug reporting.
- **Risks:** Leaving debug shell enabled is a security exposure; forced reboot paths may lose evidence.
- **Study notes:** Includes high-value bug report artifact checklist and shutdown-specific logging method.

## `sources/base-system/systemd/docs/DESKTOP_ENVIRONMENTS.md`
- **Purpose:** WIP guidance for DE integration with systemd user/session units.
- **Important symbols/configuration:** `graphical-session.target`, `graphical-session-pre.target`, `session.slice`, `app.slice`, `background.slice`, app unit naming scheme, `systemd-xdg-autostart-generator`.
- **Dependencies:** logind sessions/seats, DBus session model, XDG autostart semantics.
- **Integration role:** Cross-desktop conventions for process grouping, startup semantics, and autostart translation.
- **Risks:** Document has unresolved TODOs; policy defaults not finalized; naming/slice conventions may evolve.
- **Study notes:** Useful as intent/spec direction, not strict stable contract yet.

## `sources/base-system/systemd/docs/DISCOVERABLE_PARTITIONS.md`
- **Purpose:** Redirect notice.
- **Important symbols/configuration:** Points to UAPI Discoverable Partitions Specification.
- **Dependencies:** External UAPI spec site.
- **Integration role:** Canonical source moved out of systemd docs tree.
- **Risks:** Local readers may miss that in-repo content is intentionally absent.
- **Study notes:** Treat as pointer, not implementation detail source.

## `sources/base-system/systemd/docs/DISK-QUOTAS-PROJECTIDS.md`
- **Purpose:** Defines Project ID range used for exec-directory disk quotas.
- **Important symbols/configuration:** `PROJ_ID_MIN`, `PROJ_ID_MAX` in `exec-invoke.c`; range `2147483648–4294967294`.
- **Dependencies:** Kernel/project-quota support.
- **Integration role:** Prevents collision by reserving a high unsigned 32-bit range.
- **Risks:** Misconfigured overlap with other project-id allocation systems.
- **Study notes:** Very short policy doc; code constants are authoritative.

## `sources/base-system/systemd/docs/DISTRO_PORTING.md`
- **Purpose:** Porting checklist for new distributions.
- **Important symbols/configuration:** Meson knobs (`-Dloadkeys-path`, `-Dsetfont-path`, `-Dtty-gid`, `-Dntp-servers`, `-Ddns-servers`, `-Dsupport-url`, `-Dpamconfdir=no`), compiler/linker hardening flags.
- **Dependencies:** Distro toolchain, PAM stack, timesyncd/resolved defaults.
- **Integration role:** Defines expected distro-level policy decisions vs upstream defaults.
- **Risks:** Shipping dev-grade build flags; relying on default NTP/DNS/PAM behavior without distro review.
- **Study notes:** Explicitly discourages distro-specific upstream patches unless generic.

## `sources/base-system/systemd/docs/ELF_DLOPEN_METADATA.md`
- **Purpose:** Redirect notice.
- **Important symbols/configuration:** Points to UAPI ELF dlopen metadata spec.
- **Dependencies:** External UAPI spec site.
- **Integration role:** Canonical definition moved out of tree.
- **Risks:** None beyond stale local assumptions.
- **Study notes:** Use UAPI link for normative details.

## `sources/base-system/systemd/docs/ELF_PACKAGE_METADATA.md`
- **Purpose:** Forward page metadata.
- **Important symbols/configuration:** `layout: forward`, `target: /PACKAGE_METADATA_FOR_EXECUTABLE_FILES`.
- **Dependencies:** Site/documentation routing layer.
- **Integration role:** Keeps old URL compatible while content lives elsewhere.
- **Risks:** None technical; discoverability only.
- **Study notes:** No functional content in file body.

## `sources/base-system/systemd/docs/ENVIRONMENT.md`
- **Purpose:** Catalog of known (often non-stable) environment variables across systemd components.
- **Important symbols/configuration:** Broad families: manager behavior (`SYSTEMD_OFFLINE`, `SYSTEMD_IN_CHROOT`), debug/testing overrides, tool-specific bypass flags (`*_BYPASS=1`), security/policy toggles (`SYSTEMD_SECCOMP`, verity/ESP checks), networking, homed, journald, nspawn/vmspawn, etc.
- **Dependencies:** Component-specific parsers (`systemctl`, `networkd`, `journald`, `homed`, generators, NSS modules, etc.).
- **Integration role:** Hidden/advanced control plane for packaging, testing, debugging, and special deployments.
- **Risks:** Many variables are intentionally not API-stable; some weaken security/integrity guarantees; secret-in-env anti-pattern explicitly called out (`PASSWORD`/`NEWPASSWORD`).
- **Study notes:** Treat as expert/debug interface; prefer documented CLI/unit settings for stable behavior.

## `sources/base-system/systemd/docs/FACTORY_RESET.md`
- **Purpose:** Defines systemd factory-reset orchestration (request now, execute on next boot).
- **Important symbols/configuration:** `factory-reset.target`, `factory-reset-now.target`, `systemd.factory_reset=1`, `FactoryResetRequest` EFI variable, `systemd-factory-reset-*` services, `systemd-tpm2-clear.service`.
- **Dependencies:** UEFI variables (or alternative mechanism on non-UEFI), `systemd-repart`, logind hotkey support, Varlink endpoint `/run/systemd/io.systemd.FactoryReset`.
- **Integration role:** Standard reset pipeline integrating partition wipe/re-provision and TPM clear.
- **Risks:** TPM clear requires user confirmation/reboot sequencing; non-UEFI needs custom request persistence.
- **Study notes:** Two modes: boot-menu kernel param reset vs full target-driven reset including TPM lifecycle.

## `sources/base-system/systemd/docs/FAQ.md`
- **Purpose:** User/admin FAQ for common operational tasks.
- **Important symbols/configuration:** Target/runlevel mapping, `default.target` symlink management, service enablement via wants/, serial getty instantiation.
- **Dependencies:** `systemctl`, unit file precedence (`/etc` over `/usr/lib`), journald.
- **Integration role:** Quick operational bridge from SysV mental model to systemd-native workflows.
- **Risks:** Historical examples may be distro/RPM-centric.
- **Study notes:** Good entry doc for classic admin questions, less so for deep internals.

## `sources/base-system/systemd/docs/FILE_DESCRIPTOR_STORE.md`
- **Purpose:** Specifies per-service fd store lifecycle and protocol for restart/state continuity.
- **Important symbols/configuration:** `FileDescriptorStoreMax=`, `FileDescriptorStorePreserve=`, `sd_pid_notify_with_fds()`, `FDSTORE=1`, `FDNAME=`, `FDPOLL=0`, `FDSTOREREMOVE=1`, `NotifyAccess=`.
- **Dependencies:** Socket activation protocol (`$LISTEN_FDS`/`$LISTEN_FDNAMES`), sd_notify channel, optional memfd/LUO support, manager hierarchy forwarding via `$NOTIFY_SOCKET`.
- **Integration role:** Enables seamless restarts, soft-reboot/kexec/initrd transition resource pass-through.
- **Risks:** Forgetting `FDSTOREREMOVE` can unintentionally keep resources pinned; stop/start vs restart semantics differ; preserve mode can retain stale fds if not cleaned.
- **Study notes:** Critical for zero-downtime daemons and cross-manager/container preservation behavior.

## `sources/base-system/systemd/docs/GOVERNANCE.md`
- **Purpose:** Project governance rules and maintainer roster.
- **Important symbols/configuration:** Merge/approval policy, disagreement resolution, maintainer-list change voting.
- **Dependencies:** Human process (no runtime deps).
- **Integration role:** Defines decision authority and contribution gatekeeping.
- **Risks:** Maintainer list can age; consult repo history for latest changes.
- **Study notes:** Useful context for contribution escalation paths.

## `sources/base-system/systemd/docs/GROUP_RECORD.md`
- **Purpose:** Schema for JSON Group Records (modernized `struct group`/`struct sgrp` model).
- **Important symbols/configuration:** Sections (`regular`, `privileged`, `perMachine`, `binding`, `status`, `signature`, `secret`), key fields (`groupName`, `gid`, `members`, `administrators`, `hashedPassword`, `uuid`, `realm`), struct mapping table.
- **Dependencies:** JSON user-record model, NSS/shadow semantics.
- **Integration role:** Portable/extensible group identity representation for systemd identity stack.
- **Risks:** Membership can be split across user/group records; consumers must merge carefully; legacy password field handling (`x`/shadow) nuance.
- **Study notes:** Mirrors user-record design patterns; signatures/binding semantics are central.

## `sources/base-system/systemd/docs/HACKING.md`
- **Purpose:** Contributor guide for developing, testing, and debugging systemd.
- **Important symbols/configuration:** `mkosi` workflows, meson/ninja commands, test expectations, developer vs release mode, sanitizer and IDE/debug recipes.
- **Dependencies:** mkosi, meson, distro package tools, optional VSCode/GDB/QEMU.
- **Integration role:** Standardized contributor workflow from local edits to PR.
- **Risks:** Host-packaged mkosi may be too old; debug conveniences (pkexec wrappers) need careful local security hygiene.
- **Study notes:** Strong emphasis on tests and reproducible dev environments.

## `sources/base-system/systemd/docs/HOME_DIRECTORY.md`
- **Purpose:** Format and activation rules for `systemd-homed` managed home directories.
- **Important symbols/configuration:** `~/.identity` JSON user record, storage backends (`directory`, `subvolume`, `fscrypt`, `cifs`, `luks`), naming (`*.homedir`, `*.home`), LUKS token `systemd-homed`.
- **Dependencies:** `systemd-homed`, `homectl`, fscrypt xattrs, LUKS2/GPT/filesystems, signing keys.
- **Integration role:** Portable, self-describing user account + storage abstraction.
- **Risks:** Record mismatch/signature invalidation blocks activation; kernel filesystem attack surface motivates header-level trust checks; password slot migration compatibility concerns.
- **Study notes:** Activation reconciles multiple record copies by freshest `lastChangeUSec`; always mount-based activation/deactivation semantics.

## `sources/base-system/systemd/docs/INCOMPATIBILITIES.md`
- **Purpose:** SysV compatibility status and historical incompatibility notes.
- **Important symbols/configuration:** Since v260 SysV support removed; optional build-time `-Dcompat-sysv-interfaces=true`.
- **Dependencies:** Legacy init script behavior assumptions.
- **Integration role:** Migration/expectation doc for SysV-era tooling.
- **Risks:** Historical section is reference-only; operational guidance may not apply to modern builds.
- **Study notes:** Useful for diagnosing old scripts or distro transition issues.

## `sources/base-system/systemd/docs/INHIBITOR_LOCKS.md`
- **Purpose:** Logind inhibitor lock model for shutdown/sleep/idle/key-handling coordination.
- **Important symbols/configuration:** D-Bus `Inhibit()`, `ListInhibitors()`, `PrepareForSleep/Shutdown` signals; lock types (`sleep`, `shutdown`, `idle`, `handle-*`); modes (`block`, `delay`, `block-weak`); `InhibitDelayMaxSec=`.
- **Dependencies:** `systemd-logind`, polkit permissions, D-Bus.
- **Integration role:** Synchronization mechanism for apps/system services to delay or block power transitions safely.
- **Risks:** Misuse can harm UX/battery; watching prepare signals without delay lock is racy; permission denial should be tolerated.
- **Study notes:** FD lifetime equals lock lifetime; delay locks should be released quickly on prepare=true.

## `sources/base-system/systemd/docs/INITRD_INTERFACE.md`
- **Purpose:** Contract between initrd environment and systemd for boot/shutdown transitions.
- **Important symbols/configuration:** `/run` tmpfs requirements, optional pre-mounted `/usr`, `/run/initramfs/shutdown`, `systemctl switch-root`, `/etc/initrd-release`, `rd.*` cmdline namespace.
- **Dependencies:** Initrd implementation (mkosi/dracut/Arch examples), storage daemons.
- **Integration role:** Ensures clean handoff initrd→host and host→initrd shutdown paths.
- **Risks:** Missing shutdown handback environment can break complex storage teardown; not mounting required trees early can cause duplicate work/cycles.
- **Study notes:** Emphasizes storage-daemon survival model across transitions.

## `sources/base-system/systemd/docs/JOURNAL_EXPORT_FORMATS.md`
- **Purpose:** Defines journal export stream format and journal JSON serialization rules.
- **Important symbols/configuration:** Export metadata fields (`__CURSOR`, timestamps, seqnums), binary-safe field encoding, JSON binary-as-byte-array/null-for-large/multi-value-array behavior.
- **Dependencies:** `journalctl -o export`, journal field model.
- **Integration role:** Interchange format for transport/parsing without direct journal-file parsing.
- **Risks:** Parsers must handle binary data and repeated fields correctly; field order is undefined.
- **Study notes:** Prefer this for custom ingestion over raw file-format parsing.

## `sources/base-system/systemd/docs/JOURNAL_FILE_FORMAT.md`
- **Purpose:** Low-level on-disk journal format specification and rationale.
- **Important symbols/configuration:** Header fields/flags/state, object types (`DATA`, `FIELD`, `ENTRY`, hash tables, arrays, `TAG`), compatible/incompatible feature flags, sealing, compact mode.
- **Dependencies:** `sd-journal` implementation, mmap-based IO model, hash/compression algorithms, optional FSS.
- **Integration role:** Internal storage/indexing contract enabling robust append-only logging with rich querying.
- **Risks:** Complex format; readers/writers must validate offsets/types carefully; code is authoritative over doc.
- **Study notes:** Document itself advises using C API or export/JSON formats for external consumers.

## `sources/base-system/systemd/docs/JOURNAL_NATIVE_PROTOCOL.md`
- **Purpose:** Client protocol for structured logging directly to journald socket.
- **Important symbols/configuration:** `/run/systemd/journal/socket` (`AF_UNIX`/`SOCK_DGRAM`), fallback to sealed `memfd` on `EMSGSIZE`, two serialization methods (inline `key=value\n` vs length-prefixed binary form).
- **Dependencies:** journald listener, optional `sd_journal_print(3)` helpers, `JOURNAL_STREAM` heuristic for stderr upgrade.
- **Integration role:** Language/runtime-agnostic structured log ingestion path.
- **Risks:** Invalid datagram/fd combinations ignored; incorrect newline/binary encoding can corrupt semantics; sending trusted `_` fields is ignored.
- **Study notes:** Supports repeated keys in one entry; best practice is single multiline `MESSAGE` per event.

## `sources/base-system/systemd/docs/MEMORY_PRESSURE.md`
- **Purpose:** Forward page metadata.
- **Important symbols/configuration:** `target: /PRESSURE`.
- **Dependencies:** Documentation routing.
- **Integration role:** Redirects old path to new pressure doc.
- **Risks:** None technical.
- **Study notes:** No substantive content here.

## `sources/base-system/systemd/docs/MINIMAL_BUILDS.md`
- **Purpose:** Guidance for minimal/partial artifact needs beyond standard configure toggles.
- **Important symbols/configuration:** Two strategies: full build + selective packaging output, or dummy `.pc` files + target-specific `make`.
- **Dependencies:** Build system, packaging toolchain, pkg-config.
- **Integration role:** Practical workaround for unsupported fine-grained modular builds.
- **Risks:** Dummy `.pc` approach can mask missing deps and produce fragile builds; core components remain mandatory.
- **Study notes:** Upstream open to optionalizing fringe components, not core (`systemd`, `journald`, `udevd`).

## `sources/base-system/systemd/docs/MOUNT_REQUIREMENTS.md`
- **Purpose:** Defines when key mount points must be available during boot.
- **Important symbols/configuration:** Timing classes: `initrd`, `early` (before `local-fs.target`), `regular`; mount table (`/`, `/usr`, `/etc`, `/var`, `/tmp`, `/home`, etc.).
- **Dependencies:** Initrd capability, storage/network stack availability, potentially `_netdev` networking in early phases.
- **Integration role:** Prevents ordering cycles and boot failures by clarifying mount readiness contracts.
- **Risks:** Late-mounting required early paths (especially writable `/var`/`/tmp`) can break boot; unsupported readonly-at-runtime scenarios for these trees.
- **Study notes:** Network-backed early mounts require initrd/early-capable network manager.

## `sources/base-system/systemd/docs/MY_SERVICE_CANT_GET_REALTIME.md`
- **Purpose:** Explains RT scheduling failures for services under cpu cgroup controller.
- **Important symbols/configuration:** `DefaultControllers=`, `ControlGroup=cpu:/`, `ControlGroupAttribute=cpu.rt_runtime_us ...`.
- **Dependencies:** Kernel cpu cgroup RT budget behavior.
- **Integration role:** Troubleshooting and mitigation guide for service-level realtime needs.
- **Risks:** Global controller disable changes system-wide resource behavior; service-level overrides need careful tuning.
- **Study notes:** Root privileges alone are insufficient when RT budget is zero in service cgroup.

## `sources/base-system/systemd/docs/NETWORK_ONLINE.md`
- **Purpose:** Clarifies semantics and intended usage of `network-pre.target`, `network.target`, `network-online.target`.
- **Important symbols/configuration:** `After=`/`Wants=` patterns; wait-online services (`NetworkManager-wait-online.service`, `systemd-networkd-wait-online.service`); timeout behavior.
- **Dependencies:** Chosen network manager and its “online” definition/config (`RequiredForOnline=`, etc.).
- **Integration role:** Boot ordering model for network-sensitive services and remote mounts.
- **Risks:** Overuse of `network-online.target` slows boot and still does not guarantee continuous connectivity; semantics vary by backend/config.
- **Study notes:** Preferred design is network-dynamic services (react to netlink changes) rather than hard startup gating.

