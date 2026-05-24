# Research: sources/virtualization-containers/libvirt/src/virtd.service.oomscoreadjust.extra.in

Source group: `group-029580-d0fafd758633`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/libvirt/src/remote_protocol-structs`

- **Purpose:** Core RPC schema for libvirt’s remote driver: object handles, request/response payloads, async event payloads, and the global procedure ID map.
- **Important symbols/configuration:** `remote_nonnull_*` handle structs (domain/network/pool/etc), `remote_typed_param` + `remote_typed_param_value` union (generic extensible key/value transport), `remote_error`, `remote_auth_type`, and large `enum remote_procedure` (numeric wire IDs).
- **Dependencies:** Built on XDR/RPC-style encoding conventions (`*_len` + `*_val` vectors, fixed integer widths), consumed by both client stubs and daemon dispatch code; couples to transport layer in `virnetprotocol-structs`.
- **Integration role:** This is effectively the wire ABI contract for nearly all libvirt remote APIs (lifecycle, migration, storage, networking, snapshots/checkpoints, events, auth, node device ops).
- **Risks:** Any field/order/type/procedure-ID drift breaks compatibility; nullable vs non-null string misuse can cause runtime marshalling errors; length/value array mismatches and large buffers are common safety/perf risk points; event/procedure growth must remain append-only and carefully versioned.
- **Study notes:** Read in bands: object identity structs -> generic param/error structs -> operation arg/ret pairs -> event callback payloads -> `remote_procedure` ID mapping; track how “*_flags” and “*_params” variants preserve backward compatibility.

## FILE: `sources/virtualization-containers/libvirt/src/virkeepaliveprotocol-structs`

- **Purpose:** Minimal keepalive RPC protocol definition.
- **Important symbols/configuration:** `enum keepalive_procedure` with `KEEPALIVE_PROC_PING=1`, `KEEPALIVE_PROC_PONG=2`.
- **Dependencies:** Used by connection liveness logic over the same message transport.
- **Integration role:** Heartbeat primitive to detect dead peers and trigger reconnect/cleanup.
- **Risks:** Procedure ID mismatch or asymmetric handling leads to false disconnects.
- **Study notes:** Verify timeout/retry policy in runtime code; this file defines only IDs, not policy.

## FILE: `sources/virtualization-containers/libvirt/src/virnetprotocol-structs`

- **Purpose:** Low-level network message framing/types shared by libvirt RPC transports.
- **Important symbols/configuration:** `virNetMessageHeader` (`prog`, `vers`, `proc`, `type`, `serial`, `status`), `virNetMessageType` (call/reply/stream/fd-carrying variants), `virNetMessageStatus`, shared error/domain/network structs, `virNetStreamHole`.
- **Dependencies:** Transport/backend code for sockets/TCP/TLS; higher-level protocols (remote/keepalive) rely on this framing.
- **Integration role:** Separates generic message transport semantics from higher-level RPC payload schemas.
- **Risks:** Header mismatch (program/version/serial) causes dispatch failures; fd-passing message types require strict sender/receiver coordination; stream-hole handling errors can corrupt sparse stream semantics.
- **Study notes:** Map `proc` in header to protocol enums (`remote_procedure`, keepalive) and inspect where `CALL_WITH_FDS` / `REPLY_WITH_FDS` are gated.

## FILE: `sources/virtualization-containers/libvirt/src/virtd-admin.socket.in`

- **Purpose:** Systemd socket template for the daemon’s admin UNIX socket.
- **Important symbols/configuration:** `ListenStream=@runstatedir@/libvirt/@sockprefix@-admin-sock`, `SocketMode=0600`, `BindsTo/After=@service@.socket`, conflict guards against legacy `libvirtd-admin.socket`.
- **Dependencies:** Templating substitution (`@service@`, `@runstatedir@`, etc.) and matching `@service@.service`.
- **Integration role:** Provides privileged administrative ingress with socket activation.
- **Risks:** Mis-substituted template vars or wrong file permissions can break admin access or overexpose control plane.
- **Study notes:** Compare with RW/RO socket units to confirm intended privilege split.

## FILE: `sources/virtualization-containers/libvirt/src/virtd-ro.socket.in`

- **Purpose:** Systemd socket template for read-only client access.
- **Important symbols/configuration:** `ListenStream=...@sockprefix@-sock-ro`, `SocketMode=0666`, binds to main socket/service and conflicts with legacy `libvirtd-ro.socket`.
- **Dependencies:** Same template variable pipeline and service coupling as other `virtd*.socket.in`.
- **Integration role:** Enables broad local read-only API access while daemon enforces operation permissions.
- **Risks:** World-accessible socket (`0666`) depends on strict server-side authorization; policy misconfig can widen attack surface.
- **Study notes:** Validate effective auth/polkit/sasl behavior for RO path in deployment.

## FILE: `sources/virtualization-containers/libvirt/src/virtd-tcp.socket.in`

- **Purpose:** Systemd socket template for non-TLS TCP endpoint.
- **Important symbols/configuration:** `ListenStream=16509`; no socket mode since TCP listener.
- **Dependencies:** Requires corresponding daemon service and network stack.
- **Integration role:** Exposes remote API over plaintext TCP when enabled.
- **Risks:** Cleartext transport if enabled without external protection; should be restricted by network policy/firewall.
- **Study notes:** Confirm distro defaults; many environments disable this in favor of TLS/unix sockets.

## FILE: `sources/virtualization-containers/libvirt/src/virtd-tls.socket.in`

- **Purpose:** Systemd socket template for TLS TCP endpoint.
- **Important symbols/configuration:** `ListenStream=16514`, bound to same daemon service.
- **Dependencies:** TLS certificate/key configuration in libvirt daemon config.
- **Integration role:** Secure remote management channel over IP.
- **Risks:** Misconfigured PKI or weak trust settings undermines expected security.
- **Study notes:** Pair with libvirt TLS/auth docs and verify cert lifecycle/hostname validation.

## FILE: `sources/virtualization-containers/libvirt/src/virtd.service.in`

- **Purpose:** Main systemd service template for modular libvirt daemon variants.
- **Important symbols/configuration:** `Type=notify-reload`, `Environment=@SERVICE@_ARGS="--timeout 120"`, optional `EnvironmentFile`, `ExecStart=@sbindir@/@service@ $@SERVICE@_ARGS`, socket-related `BindsTo/Wants/After`, `Restart=on-failure`.
- **Dependencies:** Systemd notify support in daemon, socket units (`@service@.socket`, `-ro`, `-admin`), build-time variable substitution.
- **Integration role:** Lifecycle owner for daemon process; coordinates socket activation and reload behavior.
- **Risks:** Timeout/env overrides can change shutdown semantics; unit conflicts with legacy `libvirtd.service` must be correct during migration.
- **Study notes:** Check generated unit after substitution for exact daemon name (e.g., `virtqemud`, `virtnetworkd`, etc.).

## FILE: `sources/virtualization-containers/libvirt/src/virtd.service.limitmemlock.extra.in`

- **Purpose:** Optional systemd drop-in template raising memlock for eBPF-based device access control.
- **Important symbols/configuration:** `LimitMEMLOCK=64M` with rationale tied to cgroups v2 and projected guest count.
- **Dependencies:** Kernel eBPF behavior and daemon paths that install BPF programs/maps.
- **Integration role:** Prevents failures when daemon pins BPF resources.
- **Risks:** Too-low limit can break device ACL setup; too-high limits broaden locked-memory footprint.
- **Study notes:** Validate against real guest density and distro defaults.

## FILE: `sources/virtualization-containers/libvirt/src/virtd.service.limitnofile.extra.in`

- **Purpose:** Optional drop-in template increasing fd limits.
- **Important symbols/configuration:** `LimitNOFILE=1024:524288` (soft:hard behavior note for newer systemd).
- **Dependencies:** Daemon startup logic that raises soft to hard.
- **Integration role:** Supports high connection/VM/device scale without fd exhaustion.
- **Risks:** If not applied, high-scale workloads can hit `EMFILE`; if applied inconsistently, behavior differs across hosts.
- **Study notes:** Correlate with expected max guests, storage/network backends, and monitoring fds.

## FILE: `sources/virtualization-containers/libvirt/src/virtd.service.oomscoreadjust.extra.in`

- **Purpose:** Optional drop-in template reducing OOM kill likelihood.
- **Important symbols/configuration:** `OOMScoreAdjust=-900`.
- **Dependencies:** Linux OOM killer policy.
- **Integration role:** Protects core virtualization control plane from memory-pressure termination.
- **Risks:** Shifts OOM pressure to other processes; can mask broader memory sizing issues.
- **Study notes:** Evaluate alongside host HA/fencing policy and cgroup memory controls.

## FILE: `sources/virtualization-containers/libvirt/src/virtd.service.tasksmax.extra.in`

- **Purpose:** Optional drop-in template increasing process/thread cap for daemon.
- **Important symbols/configuration:** `TasksMax=32768` with sizing rationale (8 tasks/guest for 4096 guests).
- **Dependencies:** systemd cgroup `pids` controller behavior.
- **Integration role:** Avoids artificial ceiling on domain scale due to task count limits.
- **Risks:** Too-low cap blocks scale; too-high cap can weaken runaway-task containment.
- **Study notes:** Tune based on hypervisor backend and observed per-domain thread model.

## FILE: `sources/virtualization-containers/libvirt/src/virtd.socket.in`

- **Purpose:** Primary systemd UNIX socket template for standard daemon API access.
- **Important symbols/configuration:** `ListenStream=@runstatedir@/libvirt/@sockprefix@-sock`, `SocketMode=@sockmode@`, `RemoveOnStop=yes`, installs with RO/admin companion sockets.
- **Dependencies:** Build-time `@sockmode@` policy and matching service template.
- **Integration role:** Main local control endpoint and socket-activation trigger.
- **Risks:** Incorrect socket mode is a direct privilege/exposure risk; mismatch with policy/auth expectations can create access failures or overexposure.
- **Study notes:** Inspect generated unit values in target distro/package to confirm intended local access model.

