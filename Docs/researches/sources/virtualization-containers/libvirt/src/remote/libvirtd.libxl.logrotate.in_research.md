# Research: sources/virtualization-containers/libvirt/src/remote/libvirtd.libxl.logrotate.in

Source group: `group-029639-b55362e8b82b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [libvirt.sysusers.conf](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/src/remote/libvirt.sysusers.conf)
- Purpose: systemd-sysusers entry to ensure the `libvirt` group exists.
- Important symbols/configuration: `g libvirt -` (`g` = group creation).
- Dependencies: consumed by sysusers tooling during package install/boot.
- Integration role: supports polkit rule/use cases that rely on a `libvirt` Unix group.
- Risks: missing/incorrect install can break group-based authorization paths.
- Study notes: paired in build/install logic with `libvirtd.rules` installation.

### [libvirtd-admin.socket.in](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/src/remote/libvirtd-admin.socket.in)
- Purpose: systemd admin Unix socket unit for monolithic `libvirtd`.
- Important symbols/configuration: `ListenStream=@runstatedir@/libvirt/libvirt-admin-sock`, `SocketMode=0600`, `BindsTo=libvirtd.socket`.
- Dependencies: `libvirtd.service`, base socket unit, systemd socket activation.
- Integration role: exposes admin RPC channel with strict owner-only permissions.
- Risks: permission relaxation would expose sensitive admin APIs.
- Study notes: installed/enabled together with main and RO sockets via `Also=`.

### [libvirtd-ro.socket.in](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/src/remote/libvirtd-ro.socket.in)
- Purpose: read-only Unix socket unit.
- Important symbols/configuration: `libvirt-sock-ro`, `SocketMode=0666`, binds/after main socket.
- Dependencies: `libvirtd.service`, systemd socket activation.
- Integration role: monitoring-oriented endpoint distinct from RW/admin sockets.
- Risks: world-writable connect permission depends on auth policy for safety.
- Study notes: complements `auth_unix_ro` behavior in daemon config/runtime.

### [libvirtd-secret.conf.in](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/src/remote/libvirtd-secret.conf.in)
- Purpose: systemd drop-in for secret encryption credential wiring.
- Important symbols/configuration: `Requires/After=virt-secret-init-encryption.service`, `LoadCredentialEncrypted=.../secrets-encryption-key`, env `SECRETS_ENCRYPTION_KEY=%d/...`.
- Dependencies: systemd credential loading and secret init service.
- Integration role: injects encrypted secret key material into daemon startup context.
- Risks: missing key file/service ordering failure can disable encrypted secret workflows.
- Study notes: only installed conditionally (WITH_SECRETS + systemd).

### [libvirtd-tcp.socket.in](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/src/remote/libvirtd-tcp.socket.in)
- Purpose: non-TLS TCP listener unit.
- Important symbols/configuration: `ListenStream=16509`, bound to `libvirtd.service`.
- Dependencies: systemd sockets + daemon auth config (`auth_tcp`, SASL expectations).
- Integration role: remote API endpoint for insecure transport (security relies on auth/SSF).
- Risks: cleartext transport if enabled without robust SASL/encryption.
- Study notes: TCP listening logic is also gated in daemon runtime code.

### [libvirtd-tls.socket.in](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/src/remote/libvirtd-tls.socket.in)
- Purpose: TLS TCP listener unit.
- Important symbols/configuration: `ListenStream=16514`.
- Dependencies: systemd activation plus TLS material/config in daemon.
- Integration role: secure remote API endpoint for certificate-based transport.
- Risks: bad cert/key/CA setup or relaxed verification weakens remote security.
- Study notes: daemon validates key/cert/CA consistency before binding TLS service.

### [libvirtd.aug.in](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/src/remote/libvirtd.aug.in)
- Purpose: Augeas lens template for parsing/editing `@DAEMON_NAME@.conf`.
- Important symbols/configuration: parsers for bool/int/string/array entries; grouped entry sets (network/auth/tls/logging/keepalive/etc.); `@CUT_ENABLE_IP@`/`@END@` blocks.
- Dependencies: Augeas (`autoload xfm`, `Util.stdexcl`), template substitution.
- Integration role: enables structured config management tooling for daemon config files.
- Risks: parser drift from real config keys can break automation/edit tooling.
- Study notes: build generates IP-enabled and IP-cut variants via `sed` in Meson.

### [libvirtd.conf.in](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/src/remote/libvirtd.conf.in)
- Purpose: master daemon config template with extensive documentation/defaults.
- Important symbols/configuration: socket perms/auth (`auth_unix_*`), IP listen/auth (`listen_*`, `auth_tcp/tls`), TLS files/ACLs, worker limits, logging/audit, host UUID source, keepalive, OVS timeout.
- Dependencies: parsed by `remote_daemon_config.c`; template macros (`@...@`, cut markers).
- Integration role: primary operator-facing config contract for daemon behavior/security/performance.
- Risks: insecure combinations (e.g., permissive socket modes + disabled auth; TCP without strong SASL; disabling cert verification).
- Study notes: many network comments note settings are ignored under systemd socket activation.

### [libvirtd.confd](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/src/remote/libvirtd.confd)
- Purpose: OpenRC `/etc/conf.d` defaults for service startup.
- Important symbols/configuration: `rc_need="net"`, optional `LIBVIRTD_TERMTIMEOUT`, optional `LIBVIRTD_OPTS="--listen"`.
- Dependencies: consumed by OpenRC init script.
- Integration role: distro/runtime override layer for daemon flags/dependencies.
- Risks: mis-set opts (especially `--listen`) may unexpectedly expose network services.
- Study notes: comments align with legacy non-systemd startup model.

### [libvirtd.init.in](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/src/remote/libvirtd.init.in)
- Purpose: OpenRC service script for `libvirtd`.
- Important symbols/configuration: `command=@sbindir@/libvirtd`, daemon mode `-d`, `pidfile`, `retry`, `reload` via `SIGHUP`.
- Dependencies: `openrc-run`, `start-stop-daemon`, dependencies like `virtlogd`, optional firewall macro, optional subsystems (`ceph`, `iscsid`, `virtlockd`, etc.).
- Integration role: non-systemd lifecycle management path.
- Risks: dependency mismatch/order issues can delay startup or leave partial functionality.
- Study notes: `reload` re-exec semantics match daemon SIGHUP handler path.

### [libvirtd.libxl.logrotate.in](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/src/remote/libvirtd.libxl.logrotate.in)
- Purpose: rotate `libxl` driver logs.
- Important symbols/configuration: size-triggered (`2097153`), `rotate 4`, `compress`, `copytruncate`.
- Dependencies: logrotate.
- Integration role: bounds on-disk growth for libxl logs.
- Risks: `copytruncate` can lose lines during rotation window.
- Study notes: installed by Meson loop over `logrotate_files`.

### [libvirtd.logrotate.in](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/src/remote/libvirtd.logrotate.in)
- Purpose: rotate main `libvirtd.log`.
- Important symbols/configuration: `weekly`, `minsize 100k`, `rotate 4`, compression + `copytruncate`.
- Dependencies: logrotate.
- Integration role: operational log retention for monolithic daemon.
- Risks: weekly cadence may still overgrow if debug logging enabled heavily.
- Study notes: filename gets installed as `logrotate.d/libvirtd`.

### [libvirtd.lxc.logrotate.in](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/src/remote/libvirtd.lxc.logrotate.in)
- Purpose: rotate LXC driver logs.
- Important symbols/configuration: size-based rotation, `rotate 4`, compression, `copytruncate`.
- Dependencies: logrotate.
- Integration role: keeps per-container logs bounded.
- Risks: same `copytruncate` race considerations.
- Study notes: parallels libxl/qemu logrotate patterns.

### [libvirtd.policy.in](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/src/remote/libvirtd.policy.in)
- Purpose: Polkit action policy definitions for Unix monitor/manage permissions.
- Important symbols/configuration: `org.libvirt.unix.monitor` (allow yes), `org.libvirt.unix.manage` (default `auth_admin_keep`).
- Dependencies: polkit action framework + translation merge.
- Integration role: default local authorization policy when `auth_unix_*` uses polkit.
- Risks: policy changes directly alter privilege requirements for VM management.
- Study notes: installed conditionally when `WITH_POLKIT`.

### [libvirtd.qemu.logrotate.in](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/src/remote/libvirtd.qemu.logrotate.in)
- Purpose: fallback rotation for QEMU logs when `virtlogd` is disabled.
- Important symbols/configuration: size > virtlogd `max_size` recommendation, standard compression/rotate settings.
- Dependencies: logrotate, interaction with virtlogd behavior.
- Integration role: compatibility path for non-default logging setups.
- Risks: double-rotation conflicts if thresholds misaligned with virtlogd.
- Study notes: explicit comments document intended no-op under active virtlogd.

### [libvirtd.rules](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/src/remote/libvirtd.rules)
- Purpose: Polkit JavaScript rule granting passwordless manage access to `libvirt` group.
- Important symbols/configuration: checks `action.id == "org.libvirt.unix.manage"` and `subject.isInGroup("libvirt")`, returns `YES`.
- Dependencies: polkit rules engine; `libvirt` group presence.
- Integration role: practical admin UX path for local trusted group members.
- Risks: group membership becomes high-impact privilege boundary.
- Study notes: ties directly to `libvirt.sysusers.conf` group creation.

### [libvirtd.sasl](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/src/remote/libvirtd.sasl)
- Purpose: SASL server config template for libvirt TCP/TLS auth.
- Important symbols/configuration: default `mech_list: gssapi`, `keytab: /etc/libvirt/krb5.tab`, optional `scram-sha-256` and `sasldb_path`.
- Dependencies: Cyrus SASL plugins, Kerberos infra for GSSAPI.
- Integration role: authentication backend for `auth_tcp/auth_tls = sasl`.
- Risks: weak or misfit mech choices can degrade security/interoperability; commented note warns about DIGEST-MD5.
- Study notes: installed as `/etc/sasl2/libvirt.conf` when `WITH_SASL`.

### [libvirtd.service.extra.in](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/src/remote/libvirtd.service.extra.in)
- Purpose: placeholder fragment merged into base systemd service template.
- Important symbols/configuration: no active directives; comment-only.
- Dependencies: Meson unit-merge logic.
- Integration role: extension hook for platform-specific service additions.
- Risks: none in current form; risk is hidden complexity in merge chain.
- Study notes: meson adds additional extra fragments (limits/tasks/memlock).

### [libvirtd.service.in](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/src/remote/libvirtd.service.in)
- Purpose: primary systemd service unit for legacy monolithic daemon.
- Important symbols/configuration: `Type=notify-reload`, `ExecStart=.../libvirtd $LIBVIRTD_ARGS`, default `--timeout 120`, `Restart=on-failure`, socket Wants/After, dependencies on `virtlogd`/`virtlockd`.
- Dependencies: systemd, environment file `@initconfdir@/libvirtd`, related socket units.
- Integration role: central process manager and boot target integration.
- Risks: misconfigured env args can alter exposure/listeners; dependency disabling changes startup graph.
- Study notes: intentionally uses `Wants` (not `Requires`) for sockets to allow non-activation mode.

### [libvirtd.socket.extra.in](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/src/remote/libvirtd.socket.extra.in)
- Purpose: placeholder merge fragment for socket unit customization.
- Important symbols/configuration: comment-only.
- Dependencies: Meson unit merge.
- Integration role: extension point for downstream adjustments.
- Risks: none currently.
- Study notes: similar pattern to `service.extra.in`.

### [libvirtd.socket.in](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/src/remote/libvirtd.socket.in)
- Purpose: main RW Unix socket unit.
- Important symbols/configuration: `ListenStream=@runstatedir@/libvirt/libvirt-sock`, `SocketMode=@sockmode@`, `RemoveOnStop=yes`.
- Dependencies: `libvirtd.service`, systemd socket activation, compile-time `@sockmode@`.
- Integration role: primary local client entrypoint.
- Risks: unsafe socket mode if auth/polkit settings do not match.
- Study notes: install links also pull in RO/admin sockets.

### [libvirtd.sysctl](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/src/remote/libvirtd.sysctl)
- Purpose: kernel tuning recommendation for async I/O request ceiling.
- Important symbols/configuration: `fs.aio-max-nr = 1048576`.
- Dependencies: sysctl.d.
- Integration role: avoids low aio limits impacting many-disk VM hosts.
- Risks: larger limit can increase potential kernel memory reservation under abuse.
- Study notes: installed as `60-libvirtd.conf` when `WITH_SYSCTL`.

### [lxc_protocol.x](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/src/remote/lxc_protocol.x)
- Purpose: XDR RPC protocol definition for LXC-specific remote operations.
- Important symbols/configuration: `LXC_PROGRAM=0x00068000`, protocol v1, `LXC_PROC_DOMAIN_OPEN_NAMESPACE` with ACL `domain:open_namespace`.
- Dependencies: `rpcgen`/dispatch codegen, includes `remote_protocol.h`.
- Integration role: feeds generated client/server stubs used by remote daemon/driver.
- Risks: marked private/internal; compatibility can change across versions.
- Study notes: enum annotation comments define generation, stream, and priority semantics.

### [meson.build](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/src/remote/meson.build)
- Purpose: build/install orchestration for remote driver, protocols, daemon units/configs.
- Important symbols/configuration: codegen loops for `remote/qemu/lxc` (`gendispatch`, `rpcgen`), dual config-template generation via `@CUT_ENABLE_IP@` filtering, conditional installs (`WITH_REMOTE`, `WITH_LIBVIRTD`, `WITH_POLKIT`, `WITH_SASL`, `WITH_SECRETS`, `WITH_SYSCTL`).
- Dependencies: Meson, generator tools, feature flags, systemd/openrc packaging paths.
- Integration role: single integration hub connecting source templates to installed runtime artifacts.
- Risks: feature-flag matrix complexity can cause packaging drift or missing runtime pieces.
- Study notes: also wires `virt-ssh-helper` and sysusers/polkit/logrotate installation.

### [qemu_protocol.x](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/src/remote/qemu_protocol.x)
- Purpose: XDR RPC protocol for QEMU-specific remote operations/events.
- Important symbols/configuration: program id `0x20008087`, procedures for monitor command, attach, guest-agent command, monitor event register/deregister, monitor command with files; ACL/priority annotations per proc.
- Dependencies: shared remote protocol types, code generation pipeline.
- Integration role: transport contract between remote client layer and daemon-side QEMU dispatch.
- Risks: monitor/agent command surfaces are powerful; ACL correctness is critical.
- Study notes: `@generate` annotations indicate which procedures get auto client/server stubs.

### [remote_daemon.c](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/src/remote/remote_daemon.c)
- Purpose: main entrypoint and lifecycle orchestration for libvirt remote daemon (`libvirtd`/`virtproxyd`-style builds).
- Important symbols/configuration: global programs (`remoteProgram`, `qemuProgram`), `driversInitialized` atomic guard, startup flow (`daemonInitialize`, config load, logging, access manager, socket setup), signal handlers (`SIGTERM/SIGHUP`), asynchronous driver init/reload threads.
- Dependencies: broad internal stack (`virNetDaemon`, `virNetServer`, driver modules, systemd activation, TLS/SASL, hooks, audit, netlink, GDBus).
- Integration role: assembles protocol programs (remote/lxc/qemu/admin), binds UNIX/TCP/TLS services, mediates auth/TLS policy, then runs event loop.
- Risks: security-sensitive listener/auth combinations; config mismatch checks (cert/key/CA, perms) are critical; reload/state init concurrency guarded but timing windows are noted in comments.
- Study notes: systemd activation changes semantics of `--listen`; network services are only fully enabled after driver state init completes.

### [remote_daemon.h](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/src/remote/remote_daemon.h)
- Purpose: shared daemon-side types/globals for client connection state.
- Important symbols/configuration: `daemonClientPrivate` (mutex, event callback arrays, per-driver secondary connections, readonly flag, stream list, optional SASL session), extern program/context globals.
- Dependencies: protocol headers, threading, SASL context types, server program API.
- Integration role: core per-client context model used by dispatch paths.
- Risks: multi-connection and callback lifecycle complexity can cause leaks/races if lock discipline is broken.
- Study notes: comments clarify monolithic vs proxied secondary connection behavior.

### [remote_daemon_config.c](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/src/remote/remote_daemon_config.c)
- Purpose: parse, validate, and manage daemon config state.
- Important symbols/configuration: defaults in `daemonConfigNew` (auth modes, socket perms, worker/audit/keepalive limits), parser `daemonConfigLoadOptions`, auth string mapping (`none/sasl/polkit`), TLS key/cert list validation, `tcp_min_ssf` floor enforcement.
- Dependencies: `virConf` parser, compile-time feature macros (`WITH_IP`, `WITH_POLKIT`, `WITH_SASL`), remote protocol auth constants.
- Integration role: authoritative bridge from `libvirtd.conf` text to runtime `daemonConfig` used by `remote_daemon.c`.
- Risks: invalid/mixed TLS options or weak SSF explicitly rejected; defaults vary by privilege/build flags and can surprise operators.
- Study notes: `daemonConfigLoadFile` supports missing implicit config files without failing.

### [remote_daemon_config.h](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/src/remote/remote_daemon_config.h)
- Purpose: definition of `daemonConfig` schema and config API.
- Important symbols/configuration: full struct fields for socket/auth/TLS/SASL/perf/log/audit/keepalive/OVS; function prototypes for path/default/load/free.
- Dependencies: `internal.h`, compile-time feature guards.
- Integration role: contract between config loader and daemon runtime.
- Risks: any schema/config-template divergence can create silent unsupported settings.
- Study notes: field layout mirrors keys documented in `libvirtd.conf.in` and parsed in `remote_daemon_config.c`.

