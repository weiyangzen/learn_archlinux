## `sources/base-system/systemd/src/nspawn/nspawn.c` (chunk `b1512530dd0c-00001-of-00002`)

**Purpose**
- Core implementation of `systemd-nspawn` container startup orchestration: argument/env parsing, settings merge, validation, namespace/mount/network setup, child process lifecycle, and host integration (machined, sd_notify, cgroups, journald, credentials).

**Important symbols and configuration**
- Global `arg_*` state: nearly all runtime behavior is configured via static globals (image/root choice, userns mode, networking, capabilities, seccomp, mounts, console, credentials, journaling, etc.).
- `parse_argv()`: large option parser mapping CLI options into `arg_*` and `arg_settings_mask`.
- `parse_environment()`: env overrides such as `SYSTEMD_NSPAWN_SHARE_NS_*`, `SYSTEMD_NSPAWN_USE_CGNS`, `SYSTEMD_NSPAWN_API_VFS_WRITABLE`, `SYSTEMD_NSPAWN_NETWORK_MAC`, `SYSTEMD_SUPPRESS_SYNC`.
- `verify_arguments()`: compatibility/constraint gate (userns + networking + mount mode + journal + bind-user constraints).
- `merge_settings()` / `load_settings()` / `load_oci_bundle()`: merges `.nspawn` or OCI settings with trust-aware masking.
- User namespace helpers: `parse_private_users()`, `determine_uid_shift()`, `uid_shift_pick()`, `setup_uid_map()`, `userns_*chown/mkdir`.
- Two-stage container process model:
  - `outer_child()`: prepares filesystem/mount tree and host-visible plumbing.
  - `inner_child()`: enters final namespaces, applies runtime restrictions, then `execve()`.
  - Parent `run_container()`: coordinates via barriers/socketpairs, lifecycle/event loop, registration, teardown/reboot loop.
- Synchronization protocol uses `Barrier` checkpoints (`#1`..`#5.x`) and fd passing (`send_one_fd`/`receive_one_fd`) for netns, pty master, kmsg fifo, notify socket.

**Dependencies**
- Heavy internal systemd subsystems: mount/image (`dissect-image`, `mstack`, `nspawn-mount`), network (`nspawn-network`, netlink), security (`seccomp`, capabilities, SELinux), identity/settings (`nspawn-settings`, OCI loader), machine registration (`machine-register`, `nspawn-register`), event/bus (`sd-event`, `sd-bus`), namespace resources (`nsresource`, varlink sockets).
- Linux kernel primitives: clone/unshare/setns, mount propagation/idmapped mounts, uid/gid maps, keyrings, prctl, seccomp, devnode creation, cgroup namespace.

**Integration role in systemd**
- Acts as the high-level “container runtime” entrypoint for nspawn: converts policy (CLI/settings/env) into concrete kernel namespace/mount/cgroup setup, then coordinates with host systemd units/machined and notification channels.
- Bridges payload and host control plane:
  - `sd_notify` proxying (`nspawn_dispatch_notify_fd`)
  - FDSTORE forwarding (`forward_fd_store`)
  - machine registration and scope allocation
  - port exposure updates via rtnetlink callbacks.

**Risks / sharp edges**
- Very high complexity and mutable global state increase regression risk.
- Correctness depends on strict barrier ordering and fd-passing; small sequencing errors can deadlock or misconfigure namespaces.
- Security-sensitive paths are broad (capabilities, seccomp, userns ownership mapping/chown fallback, bind mounts, sysctl allowlist); option interaction bugs can weaken isolation.
- Many fallback paths intentionally degrade (bind vs copy, idmap vs recursive chown, try-modes for journal/timezone/resolv.conf), which can obscure operational failures.
- Mixed trust model for settings files is subtle; incorrect masking/trust handling could unintentionally apply privileged settings.

**Study notes (for next chunk pass)**
- Continue from `cant_be_in_netns()` onward to capture preflight checks, top-level main/dispatch flow, and cleanup/restart policy end-to-end.
- Track call graph entrypoints (`DEFINE_MAIN_FUNCTION`/main wrapper) and how `run_container()` loop integrates reboot handling and exit-code mapping.
- Verify where `arg_property_message` and OCI capability quintet are finalized/applied to scope/unit properties.
