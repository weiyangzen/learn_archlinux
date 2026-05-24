# Research: sources/virtualization-containers/qemu/contrib/vhost-user-scsi/vhost-user-scsi.c

Source group: `group-036150-259b7a5bc5b3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/virtualization-containers/qemu/contrib/vhost-user-scsi/meson.build](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/contrib/vhost-user-scsi/meson.build)

**Purpose**
- Conditionally builds the `vhost-user-scsi` sample binary only when `libiscsi` is available.

**Important symbols/config**
- `if libiscsi.found()`: hard gate for this contrib tool.
- `dependencies: [qemuutil, libiscsi, vhost_user]`: ties it to QEMU utility code, iSCSI client library, and vhost-user support.
- `build_by_default: host_os == 'linux'`: default-enabled only on Linux hosts.
- `install: false`: not installed system-wide; intended as a development/contrib artifact.

**Integration role**
- Build-system hook that exposes this userspace backend alongside QEMU contrib tools without making it a mandatory/runtime-installed component.

**Risks**
- Easy to miss in packaging/deployment because it is never installed.
- Non-Linux environments may compile only when explicitly requested, causing test coverage gaps.

**Study notes**
- This file defines policy (when/how to build), while runtime behavior lives entirely in `vhost-user-scsi.c`.

---

### [sources/virtualization-containers/qemu/contrib/vhost-user-scsi/vhost-user-scsi.c](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/contrib/vhost-user-scsi/vhost-user-scsi.c)

**Purpose**
- Sample vhost-user SCSI backend that forwards virtio-scsi commands to an iSCSI LUN via `libiscsi`.

**Important symbols/configuration**
- `VUS_ISCSI_INITIATOR`: fixed iSCSI initiator IQN.
- `VHOST_USER_SCSI_MAX_QUEUES = 8`: queue capacity passed to `vug_init`.
- `VusIscsiLun`, `VusDev`: main state (iSCSI context + GLib event loop + vhost-user device wrapper).
- CLI options:
  - `--print-capabilities` outputs `{ "type": "scsi" }`.
  - `--iscsi-uri` required for actual serving.
  - `--socket-path` or `--fd` for vhost-user connection endpoint.

**Dependencies**
- QEMU headers/utilities (`qemu/osdep.h`, virtio-scsi structs, `libvhost-user-glib`).
- `libiscsi` APIs (`iscsi_create_context`, URL parse, sync command path).
- GLib (`GMainLoop`, option parsing, memory/log helpers).
- POSIX sockets (`AF_UNIX`, `bind/listen/accept`).

**Integration role**
- Accepts one vhost-user socket connection, initializes vhost-user queues, and processes request queue kicks via `vus_proc_req`.
- Converts virtio-scsi request/response buffers into `libiscsi` `scsi_task` operations in `handle_cmd_sync`.
- Handles only target 0 / LUN 0 semantics; other LUNs get CHECK CONDITION (illegal request).

**Key risks**
- Synchronous I/O path (`iscsi_scsi_command_sync`) can block queue handling and hurt latency/throughput.
- Strict `assert` usage on queue shape/inputs can terminate process on malformed/unexpected guest behavior.
- Very narrow device model (single connected LUN); multi-LUN/multi-target scenarios are intentionally unsupported.
- Potential response-sense copy safety concern: `sense_len` derived from task data without explicit clamp to response buffer size.
- iSCSI context lifecycle appears incomplete on shutdown path (no explicit context destroy/logout visible after successful connect).

**Study notes**
- Control flow to focus on: `main` -> socket accept -> `vug_init` -> queue handler `vus_proc_req` -> `handle_cmd_sync`.
- Error model is “panic and quit main loop” (`vus_panic_cb`) rather than fine-grained recovery.
- Good reference for minimal vhost-user backend wiring, but not production-hardened transport/storage behavior.

