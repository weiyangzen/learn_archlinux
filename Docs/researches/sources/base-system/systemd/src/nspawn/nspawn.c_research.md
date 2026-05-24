# Research: sources/base-system/systemd/src/nspawn/nspawn.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/systemd/src/nspawn/nspawn.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/systemd/src/nspawn/nspawn.c/chunk-b1512530dd0c-00001-of-00002_research.md` |
| 2 | 262144-296891 | `Docs/researches/chunks/sources/base-system/systemd/src/nspawn/nspawn.c/chunk-b1512530dd0c-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-b1512530dd0c-00001-of-00002`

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

### Chunk 2: `chunk-b1512530dd0c-00002-of-00002`

**Chunk Notes: [sources/base-system/systemd/src/nspawn/nspawn.c](/home/sansha/Github/learn_archlinux/sources/base-system/systemd/src/nspawn/nspawn.c) (bytes 262144-296891)**

- **Purpose in this chunk:** Implements late-stage lifecycle around `systemd-nspawn` startup/teardown, centered on `run()` (main execution path), `do_cleanup()`, and runtime artifact cleanup.
- **Main symbols and behavior:**
- `cleanup_propagation_and_export_directories(runtime_dir)`: removes `/run/systemd/nspawn/propagate/<machine>` and unmounts/removes `runtime_dir/unix-export` (skipped for managed userns).
- `do_cleanup()`: validates flags (`--cleanup` incompatible with `--ephemeral`), resolves machine/runtime names, then calls cleanup helper.
- `run(argc, argv)`: high-level orchestrator; parses args, validates host/runtime constraints, prepares namespaces/networking/image/directory/mstack source, creates runtime and temp root dirs, sets up journaling/port exposure, runs container loop, then performs shutdown and resource cleanup.
- `DEFINE_MAIN_FUNCTION_WITH_POSITIVE_FAILURE(run)`: wires `run()` as program entry.
- **Important configuration/state touched:**
- Extensive `arg_*` globals gate behavior: source mode (`arg_directory`/`arg_image`/`arg_mstack`), userns mode, ephemeral/template/readonly, start mode, networking/console, verity/image policy, journal forwarding, runtime scope.
- Explicit policy guardrails: rejects legacy cgroup v1 hosts; blocks some image usage outside expected netns; root-directory boot restriction unless volatile/ephemeral modes; OS-tree validation before boot.
- Managed userns path allocates 64K UID namespace via `nsresourced` and uses `mountfsd` for mounts.
- **Dependencies and external integration:**
- systemd internals: varlink services (`nsresourced`, `mountfsd`), logging, pidref/fdset helpers, custom mount machinery.
- Kernel/runtime features: namespaces, loop devices, btrfs snapshots, verity, nftables netlink, AF_UNIX sockets, cgroups, signals/subreaper behavior.
- Optional dynamic libs loaded at runtime: `libmount`, `libseccomp`, `libselinux`.
- **Integration role:** This is the core control-plane segment that bridges CLI/config inputs to concrete container preparation, launch (`run_container` loop), and deterministic teardown, including network/journal sidecar setup.
- **Risks and edge cases visible here:**
- Heavy branching by mode and privilege context increases regression risk for uncommon combinations (managed userns + image/mstack + forwarding).
- Cleanup is partly best-effort (`rm_rf`, `umount2`, bridge/veth removal warnings), so stale artifacts are possible after abnormal exits.
- Security posture depends on argument defaults and host services availability; behavior changes if helper daemons (`mountfsd`/`nsresourced`) are unavailable.
- Ephemeral image copy/remove path has interruption/error branches; failed unlink can leave temporary images behind.
- **Study notes for follow-up:**
- Trace earlier definitions for `verify_arguments()`, `determine_dissect_image_flags()`, `run_container()`, and `cant_be_in_netns()` to map full preconditions.
- Cross-check how `arg_settings_mask` and `.nspawn` file loading influence defaults, especially networking/capabilities/address families.
- Review corresponding unit/integration tests for matrix coverage across `--directory`, `--image`, and `--mstack` in both managed and unmanaged userns modes.
