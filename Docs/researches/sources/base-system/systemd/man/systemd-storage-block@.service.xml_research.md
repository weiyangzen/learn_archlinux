# Research: sources/base-system/systemd/man/systemd-storage-block@.service.xml

Source group: `group-008451-0ad8a09fdda0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/man/systemd-repart.xml`
- **Purpose:** Documents `systemd-repart`/`systemd-repart.service` for GPT partition creation/growth and DDI image generation, including boot-time auto-adjust in initrd.
- **Key symbols/config:** `repart.d/*.conf`, `--dry-run` (default yes), `--empty=*`, `--size=auto`, `--factory-reset`, `--seed=`, `--make-ddi=`, `--defer-partitions*`, `--split`, `--generate-fstab`, `--generate-crypttab`, `--offline`, El Torito options.
- **Dependencies/interfaces:** GPT metadata, kernel ioctls (`BLKDISCARD`), machine-id seed, LUKS/TPM2 options shared with `systemd-cryptenroll`, verity signing (OpenSSL/provider paths), related tools (`systemd-growfs`, `systemd-makefs`).
- **Integration role:** Core image build/deploy primitive; bridges static image definitions and runtime disk realities while preserving partition numbering and idempotence.
- **Risks:** `--empty=force`/factory-reset are destructive; default dry-run can surprise operators expecting writes; auto-sizing ignores fragmentation and `CopyFiles=` real payload growth.
- **Study notes:** The documented 9-step in-memory-first algorithm and “type UUID matching order” are key to predicting behavior and repeatability.

### `sources/base-system/systemd/man/systemd-report.xml`
- **Purpose:** Experimental CLI to query, describe, generate, and upload system metrics reports.
- **Key symbols/config:** Commands `metrics`, `describe`, `generate`, `upload`, `list-sources`; options `--system/--user`, `--url=`, `--key=`, `--cert=`, `--trust=`, `--network-timeout=`, `--extra-header=`.
- **Dependencies/interfaces:** Local metrics sources and D-Bus upload method (`io.systemd.Report.Upload()`), optional HTTP(S) POST target, TLS cert/key/trust material.
- **Integration role:** Aggregation/export surface for telemetry pipelines, both local introspection and remote report transport.
- **Risks:** `--trust=all` disables server verification; plain `http://` is unencrypted; command is explicitly experimental and interface may change.
- **Study notes:** Match expression behavior (family literal or dot-boundary prefix, OR semantics across multiple matches) matters for filtering correctness.

### `sources/base-system/systemd/man/systemd-resolved.service.xml`
- **Purpose:** Describes `systemd-resolved` as caching/validating DNS resolver plus LLMNR/mDNS resolver/responder.
- **Key symbols/config:** APIs via D-Bus/Varlink/NSS/stub listeners (`127.0.0.53`, `127.0.0.54`), synthetic names (`_gateway`, `_outbound`, `_localdnsstub`), routing/search-domain logic, signal handlers (`SIGUSR1`, `SIGUSR2`, `SIGRTMIN+1`, `SIGHUP`), credentials (`network.dns`, `network.search_domains`), kernel args (`nameserver=`, `domain=`).
- **Dependencies/interfaces:** `resolved.conf`, `systemd.network`, `resolvectl`, `nss-resolve`, `/etc/hosts`, `/etc/resolv.conf`, mDNS/LLMNR protocols and DNSSEC behavior.
- **Integration role:** Name-resolution policy and cache hub for local apps and system components, with compatibility paths for legacy stub consumers.
- **Risks:** `.local` DNS/mDNS interactions can misroute expectations; NSS ordering/search domains can leak or misresolve names; mixed upstream DNS servers must be functionally equivalent.
- **Study notes:** Distinguish 127.0.0.53 “full local resolver” vs 127.0.0.54 “proxy mode”; understand “best matching routing domain” selection.

### `sources/base-system/systemd/man/systemd-rfkill.service.xml`
- **Purpose:** Saves/restores RF kill state at boot/runtime changes.
- **Key symbols/config:** `systemd-rfkill.service`, `systemd-rfkill.socket`, persistent state in `/var/lib/systemd/rfkill/`, kernel arg `systemd.restore_state=`.
- **Dependencies/interfaces:** Kernel rfkill subsystem and early-boot systemd service activation.
- **Integration role:** Preserves radio device policy continuity across boots.
- **Risks:** Disabling restore can yield unexpected radio-on/off defaults after reboot.
- **Study notes:** Even with restore disabled, shutdown-time state persistence still occurs.

### `sources/base-system/systemd/man/systemd-run-generator.xml`
- **Purpose:** Generator that converts kernel cmdline `systemd.run=` directives into a booted oneshot service.
- **Key symbols/config:** `systemd.run=`, `systemd.run_success_action=`, `systemd.run_failure_action=`, generated `kernel-command-line.service`, multiple `ExecStart=` lines if repeated.
- **Dependencies/interfaces:** `systemd.generator` lifecycle, kernel command line parsing, unit semantics from `systemd.unit`/`systemd.service`.
- **Integration role:** Enables ad-hoc boot-time command execution (notably container workflows like `systemd-nspawn`).
- **Risks:** Quoting errors on kernel cmdline change executed argv; default success/failure action `exit` will terminate system session after command.
- **Study notes:** Two-level quoting in caller shell and kernel cmdline is critical for multi-word commands.

### `sources/base-system/systemd/man/systemd-run.xml`
- **Purpose:** CLI for transient `.service`/`.scope` execution and transient timer/path/socket-triggered services.
- **Key symbols/config:** `--scope`, `--property=`, `--service-type=`, `--pty`, `--pipe`, `--wait`, `--no-block`, timer options (`--on-*`, `--on-calendar=`), `--collect`, `--expand-environment=`.
- **Dependencies/interfaces:** System/user manager D-Bus APIs, unit property model (`systemd.unit`, `systemd.exec`, `systemd.timer`), TTY/FD behavior.
- **Integration role:** Primary operational tool for one-off managed jobs, cgroup/resource controls, and deferred execution.
- **Risks:** Default `Type=simple` can report start success before `execve`; env expansion of `$` surprises unless escaped/disabled; incompatible flag combinations (`--wait` vs `--no-block`, etc.).
- **Study notes:** Service vs scope execution model difference (detached async vs inherited sync) is the main conceptual split.

### `sources/base-system/systemd/man/systemd-sbsign.xml`
- **Purpose:** Signs PE binaries for EFI Secure Boot, including offline signing workflows.
- **Key symbols/config:** Command `sign`; key/cert options (`--private-key*`, `--certificate*`), `--prepare-offline-signing`, `--signed-data=`, `--signed-data-signature=`, `--output=`.
- **Dependencies/interfaces:** PE certificate table handling, OpenSSL engines/providers (e.g., PKCS#11), X.509 PEM certs.
- **Integration role:** Boot-chain hardening and release signing step for EFI artifacts.
- **Risks:** Mispaired signed-data/signature or wrong certificate source produces unusable binaries; key handling security is external and critical.
- **Study notes:** Supports additive signatures if cert table exists, rather than requiring replacement.

### `sources/base-system/systemd/man/systemd-sleep.conf.xml`
- **Purpose:** Configures suspend/hibernate behavior and mode selection used by systemd sleep units.
- **Key symbols/config:** `[Sleep]` options `Allow*`, `SuspendState=`, `HibernateMode=`, `MemorySleepMode=`, `HibernateDelaySec=`, `HibernateOnACPower=`, `SuspendEstimationSec=`.
- **Dependencies/interfaces:** Kernel sysfs power knobs (`/sys/power/state`, `/sys/power/disk`, `/sys/power/mem_sleep`), ACPI battery alarms, related units (`systemd-suspend-then-hibernate.service`).
- **Integration role:** Policy layer mapping high-level power actions to kernel-supported concrete states.
- **Risks:** Invalid/unavailable state strings cause operation abort; disabling base modes implicitly disables composite modes unless explicitly re-enabled.
- **Study notes:** Suspend-then-hibernate behavior is battery/ACPI-capability dependent; fallback estimation path is explicitly documented.

### `sources/base-system/systemd/man/systemd-socket-activate.xml`
- **Purpose:** Test harness for socket activation and per-connection daemon spawning.
- **Key symbols/config:** `--listen=`, `--accept`, `--inetd`, `--datagram`, `--seqpacket`, `--fdname=`, `--now`, `--setenv=`.
- **Dependencies/interfaces:** `sd_listen_fds` environment protocol (`LISTEN_FDS`, `LISTEN_PID`, etc.), inherited fd semantics.
- **Integration role:** Developer/operator tool to validate daemon activation contract without full unit files.
- **Risks:** Incorrect mode (`--inetd` vs LISTEN_FDS style) breaks daemon expectations; mutually exclusive flags can misconfigure tests.
- **Study notes:** Can forward pre-existing passed sockets and append additional `--listen=` sockets in descriptor order.

### `sources/base-system/systemd/man/systemd-socket-proxyd.xml`
- **Purpose:** Socket-activated bidirectional stream proxy from local listener to local/remote destination.
- **Key symbols/config:** `--connections-max`, `--exit-idle-time`, `--proxy-protocol=v1`; designed for `Accept=no` socket activation.
- **Dependencies/interfaces:** Stream sockets (IPv4/IPv6/UNIX), optional HAProxy PROXY protocol v1, systemd socket/service units.
- **Integration role:** Adapts non-socket-activation-aware servers and provides scalable forwarding primitive.
- **Risks:** Does not forward ancillary/peer credential side-channel metadata (`SCM_RIGHTS`, `SO_PEERCRED`, etc.); connection limit can refuse clients under load.
- **Study notes:** Examples show namespace-coupled deployments (`JoinsNamespaceOf=`) and nginx PROXY protocol interop.

### `sources/base-system/systemd/man/systemd-soft-reboot.service.xml`
- **Purpose:** Userspace-only reboot path (`soft-reboot.target`) without kernel/firmware/bootloader restart.
- **Key symbols/config:** `/run/nextroot/` pivot target, final kill sequence (`SIGTERM` then `SIGKILL`), resource survival knobs (`SurviveFinalKillSignal=`, `IgnoreOnIsolate=`, `DefaultDependencies=no`, FD store preservation).
- **Dependencies/interfaces:** systemd isolate/reexec mechanics, unit ordering/conflicts, optional D-Bus reconnection handling.
- **Integration role:** Fast userspace refresh/reset mechanism for low-downtime updates.
- **Risks:** Kernel/sysctl state persists (incomplete reset); surviving services/resources can create cross-version fragility and pinned old filesystems.
- **Study notes:** Explicit warning: use `systemctl soft-reboot`, not direct unit invocation; `/usr/lib/systemd/system-shutdown/` hooks are skipped.

### `sources/base-system/systemd/man/systemd-ssh-generator.xml`
- **Purpose:** Generator that auto-binds socket-activated SSH endpoints on `AF_VSOCK`/`AF_UNIX` depending on VM/container context.
- **Key symbols/config:** Kernel args `systemd.ssh_auto=`, `systemd.ssh_listen=`; credentials `ssh.listen`, `ssh.ephemeral-authorized_keys-all`; local socket `/run/ssh-unix-local/socket`.
- **Dependencies/interfaces:** Requires installed `sshd`; container interface path `/run/host/unix-export/`; generator framework.
- **Integration role:** Guest-side automation for host↔guest SSH channels beyond TCP/IP.
- **Risks:** Additional listen endpoints broaden access surface; auto mode behavior depends on environment detection and writable exported paths.
- **Study notes:** Can use packaged `sshd@.service` template or synthesize one if absent.

### `sources/base-system/systemd/man/systemd-ssh-issue.xml`
- **Purpose:** Creates/removes an issue drop-in advertising SSH-over-VSOCK login hint.
- **Key symbols/config:** Verbs `make-vsock`/`rm-vsock`; default output `/run/issue.d/50-ssh-vsock.issue`; `--issue-path=`.
- **Dependencies/interfaces:** VSOCK support detection; often displayed by `agetty`; used by generated SSH socket units.
- **Integration role:** Operator UX aid for discoverability of local VSOCK SSH endpoint/CID.
- **Risks:** If stale file remains or VSOCK assumptions change, login prompt guidance may mislead.
- **Study notes:** `--issue-path=-` emits content to stdout for scripting/inspection.

### `sources/base-system/systemd/man/systemd-ssh-proxy.xml`
- **Purpose:** `ssh` `ProxyCommand` helper to connect via `AF_UNIX`, `AF_VSOCK`, and vsock multiplexers.
- **Key symbols/config:** Host patterns `unix/*`, `vsock/*`, `vsock-mux/*`, `%` separator support, `.host` alias, `ProxyUseFdpass yes`.
- **Dependencies/interfaces:** OpenSSH client config, unix/vsock socket support, guest-side `systemd-ssh-generator` ecosystem.
- **Integration role:** Host-side companion for non-TCP SSH transport into VMs/containers or local host via unix socket.
- **Risks:** Misconfigured host patterns/proxy command can hijack or fail normal SSH flows; trust model depends on socket exposure controls.
- **Study notes:** `%` separator exists for tooling compatibility (`scp`, `rsync`) where `/` host syntax is awkward.

### `sources/base-system/systemd/man/systemd-stdio-bridge.xml`
- **Purpose:** Proxies one D-Bus connection from stdin/stdout (or passed fd) to another bus connection.
- **Key symbols/config:** `--system`, `--user`, `--machine=`, `--bus-path=`, `--quiet`.
- **Dependencies/interfaces:** `sd_listen_fds` fd-passing protocol, D-Bus system/user/remote bus addresses, used by `sd-bus`.
- **Integration role:** Plumbing utility for SSH-forwarded D-Bus and cross-user/machine bus access patterns.
- **Risks:** Wrong bus target/path can silently proxy to unintended bus; suppressing logs (`--quiet`) hampers debugging.
- **Study notes:** Default bus path is `unix:path=/run/dbus/system_bus_socket` unless overridden.

### `sources/base-system/systemd/man/systemd-storage-block@.service.xml`
- **Purpose:** Varlink storage provider exposing `/dev/*` block devices as acquirable storage volumes.
- **Key symbols/config:** Interface `io.systemd.StorageProvider`; socket `/run/systemd/io.systemd.StorageProvider/block`; strict volume-name normalization and `/dev/` prefix requirement.
- **Dependencies/interfaces:** Varlink transport, block device nodes, `storagectl` provider enumeration.
- **Integration role:** Backend for standardized storage-volume acquisition from local block layer.
- **Risks:** Rejects non-normalized/non-`/dev` names; consumers must handle raw block device semantics safely.
- **Study notes:** Complements `systemd-storage-fs@.service` (filesystem-backed provider).

### `sources/base-system/systemd/man/systemd-storage-fs@.service.xml`
- **Purpose:** Varlink storage provider exposing file/directory-backed volumes and supporting template-based creation.
- **Key symbols/config:** Storage roots `/var/lib/storage/` (system) and `$XDG_STATE_HOME/storage/` (user); `.volume` suffix; templates `sparse-file`, `allocated-file`, `directory`, `subvolume`; sockets for system/user modes.
- **Dependencies/interfaces:** Varlink, filesystem ownership model for directory volumes (`root/` subtree ownership constraints), optional btrfs subvolume capability.
- **Integration role:** Flexible volume provider for higher-level tools needing portable storage objects without direct block device management.
- **Risks:** Direct admin manipulation is allowed but must honor naming/ownership rules; symlink-follow on acquire can expose unintended targets if hygiene is poor.
- **Study notes:** Supports block nodes via symlink/bind into storage dir, making it a hybrid metadata layer over heterogeneous backends.

### `sources/base-system/systemd/man/systemd-storagetm.service.xml`
- **Purpose:** Exposes local block devices as NVMe-TCP targets, mainly for `storage-target-mode.target`.
- **Key symbols/config:** `--nqn=`, `--all` (double `--all` disables root-disk safety exclusion), `--list-devices`; recommends booting with `rd.systemd.unit=storage-target-mode.target` plus `ip=link-local`/`ip=dhcp`.
- **Dependencies/interfaces:** NVMe-TCP target functionality, networking configuration, machine-id-derived default NQN suffixing.
- **Integration role:** Target-mode export service for remote block access scenarios (especially local-link provisioning/recovery setups).
- **Risks:** Explicit warning: no auth/encryption and read-write exposure; major data integrity/security risk outside trusted local networks.
- **Study notes:** Default behavior excludes devices on root backing disk unless safety is explicitly overridden.

