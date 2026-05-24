# Research: sources/virtualization-containers/qemu/contrib/vhost-user-input/meson.build

Source group: `group-036149-cb8a118eb110`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/qemu/contrib/vhost-user-input/main.c`

**Purpose**
Bridges a Linux `evdev` device to a virtio-input vhost-user backend. It exposes host input capabilities/config to a guest and forwards input events both directions:
- host `evdev` -> guest virtio input queue
- guest status/output queue -> host `evdev`

**Important symbols and configuration**
- `VuInput`: central state (`VugDev`, evdev fd, config table, queued events, queue bookkeeping).
- `VHOST_USER_INPUT_MAX_QUEUES = 2`: queue 0 for input events, queue 1 for status/output.
- `vi_input_send()`: batches events until `EV_SYN/SYN_REPORT`, then pushes them to queue 0 and notifies guest.
- `vi_evdev_watch()`: GLib IO callback that reads `struct input_event` and converts to `virtio_input_event`.
- `vi_handle_sts()` / `vi_handle_status()`: consumes guest output events and writes them to `evdev`.
- Config path:
  - `vi_bits_config()` gathers capabilities via `EVIOCGBIT`.
  - `vi_find_config()`, `vi_set_config()`, `vi_get_config()` implement virtio config select/subsel behavior.
- CLI options (`GOptionEntry`):
  - `--evdev-path` (required)
  - exactly one of `--fd` or `--socket-path`
  - `--no-grab`
  - `--print-capabilities`

**Dependencies**
- QEMU core helpers: `qemu/iov.h`, `qemu/sockets.h`, `qapi/error.h`, endian helpers.
- `libvhost-user-glib` (`VugDev`, queue operations, source integration).
- Linux input/virtio headers (`linux/input.h`, `linux/virtio_input.h`).
- GLib (`GMainLoop`, `GArray`, `GOption`).

**Integration role**
This is a contrib userspace backend process that QEMU can connect to via vhost-user socket/FD. It turns a physical/host `evdev` endpoint into a virtio-input device model for guests, with capability advertisement and runtime event transport.

**Risks / caveats**
- `vi_set_config()` ignores `offset/size/flags` and assumes full struct-style write; partial/offset config writes may be under-handled.
- Event batching depends on receiving `SYN_REPORT`; if stream is malformed/unexpected, queued events can grow until sync appears.
- Blocking `accept()` when using `--socket-path`; no timeout/retry policy.
- Requires `O_RDWR` evdev access; permission failures are common in non-root/non-input-group contexts.
- Error paths are mostly fail-fast (`exit`), suitable for sample/contrib tooling but limited resilience.

**Study notes**
- Good reference for minimal vhost-user device wiring with GLib event loop.
- Queue semantics to review: `vu_queue_pop/unpop/push/notify` lifecycle and ownership (`free(elem)` after push).
- Config model demonstrates how host ioctl-derived capabilities map into `virtio_input_config` entries.

---

### FILE: `sources/virtualization-containers/qemu/contrib/vhost-user-input/meson.build`

**Purpose**
Defines build rule for the `vhost-user-input` contrib executable.

**Important symbols/configuration**
- `executable('vhost-user-input', files('main.c'), ...)`
- `dependencies: [qemuutil, vhost_user]`
- `build_by_default: host_os == 'linux'`
- `install: false` (not installed system-wide by default)

**Dependencies**
Build-time linkage to QEMU utility and vhost-user components.

**Integration role**
Registers this backend as a Linux-only contrib binary in QEMU’s Meson build graph.

**Risks / caveats**
- Non-installed target may be overlooked by packaging/runtime workflows.
- Linux-only default build gate means cross-platform CI might not exercise it unless explicitly enabled.

**Study notes**
- Confirms this is a contrib/example-style utility, not a core installed runtime daemon by default.

