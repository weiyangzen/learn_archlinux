# Research: sources/base-system/systemd/src/nsresourced/io.systemd.namespace-resource.policy

Source group: `group-008754-eea1b0c86655`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/src/nsresourced/io.systemd.namespace-resource.policy`
- **Purpose:** Polkit policy definition for NamespaceResource actions (allocate/register user namespaces, delegate mount/cgroup/netif).
- **Important symbols/config:** Action IDs under `io.systemd.namespace-resource.*`; all defaults are `allow_any/inactive/active = yes`; `allocate-user-namespace` and `register-user-namespace` mutually imply each other.
- **Dependencies:** Polkit policy DTD and systemd gettext domain strings.
- **Integration role:** Authorization layer consumed by varlink handlers in `nsresourcework.c` via `varlink_verify_polkit_async_full(...)`.
- **Risks:** Very permissive defaults mean effective access control may rely heavily on caller-side checks and environment; policy changes can silently widen/narrow attack surface.
- **Study notes:** Map each `action id` to corresponding handler method and error path to verify least-privilege expectations.

## `sources/base-system/systemd/src/nsresourced/meson.build`
- **Purpose:** Build wiring for nsresourced daemon, worker, test binary, and policy installation.
- **Important symbols/config:** Guarded by `ENABLE_NSRESOURCED`; builds `systemd-nsresourced` and `systemd-nsresourcework`; links BPF program `userns-restrict`; test gated by `HAVE_VMLINUX_H`.
- **Dependencies:** Meson templates (`libexec_template`, `test_template`), extracted shared objects from `userns-restrict.c` / `userns-registry.c`.
- **Integration role:** Ensures manager and worker share code objects and BPF assets; installs Polkit policy into `polkitpolicydir`.
- **Risks:** Feature gating mismatch (`ENABLE_NSRESOURCED` vs runtime expectations) can produce binaries lacking expected API behavior.
- **Study notes:** Confirm generated build graph so worker has required symbols from extracted objects.

## `sources/base-system/systemd/src/nsresourced/nsresourced-manager.c`
- **Purpose:** Main daemon manager: event loop setup, worker lifecycle/scaling, startup reconciliation, socket + BPF ring-buffer orchestration.
- **Important symbols/config:** `LISTEN_TIMEOUT_USEC`, worker limits via header constants, rate-limit (`2s/250`), signals (`SIGUSR2` to scale up), stale-entry cleanup logic in `manager_startup`.
- **Dependencies:** `sd-event`, `sd-daemon` fdstore APIs, `userns-registry`, `userns-restrict` BPF, namespace probing (`namespace_open_by_id`), process utilities.
- **Integration role:** Coordinates persistent state across registry files, fdstore, and BPF maps; spawns `systemd-nsresourcework` workers with env contract (`NSRESOURCE_API`, `NSRESOURCE_FIXED_WORKER`, LISTEN_*).
- **Risks:** Complex multi-source consistency cleanup (registry vs fdstore vs kernel liveness) may race; worker churn protection can exit daemon if startup unstable; correctness depends on BPF support quality.
- **Study notes:** Trace startup sequence carefully: open registry → setup BPF → scan inherited fds/registry → stale cleanup → listen socket → worker bootstrap.

## `sources/base-system/systemd/src/nsresourced/nsresourced-manager.h`
- **Purpose:** Manager state definition and public lifecycle entry points.
- **Important symbols/config:** `NSRESOURCE_WORKERS_MIN=5`, `NSRESOURCE_WORKERS_MAX=4096`; `Manager` fields for worker sets, listen fd, ratelimit, optional BPF resources, registry fd.
- **Dependencies:** `sd_event`, `Set`, `RateLimit`, conditional BPF skeleton types.
- **Integration role:** Shared contract between daemon entrypoint (`nsresourced.c`) and manager implementation.
- **Risks:** Worker max is large; resource pressure depends on runtime scaling behavior.
- **Study notes:** Use as reference for ownership and cleanup expectations (`manager_free` trivial cleanup macro).

## `sources/base-system/systemd/src/nsresourced/nsresourced.c`
- **Purpose:** Daemon executable entrypoint.
- **Important symbols/config:** Requires no CLI args; sets `SYSTEMD_BYPASS_USERDB=io.systemd.NamespaceResource`; starts manager then `sd_event_loop`.
- **Dependencies:** `daemon-util` notify helpers, manager API.
- **Integration role:** Thin wrapper that initializes logging/process state and hands control to `Manager`.
- **Risks:** Minimal local validation; relies on manager for nearly all operational safety.
- **Study notes:** Good top-down starting point before deep-diving manager/worker split.

## `sources/base-system/systemd/src/nsresourced/nsresourcework.c`
- **Purpose:** Worker-side varlink server implementing NamespaceResource and UserDatabase methods.
- **Important symbols/config:** Lifecycle caps (`ITERATIONS_MAX=64`, `RUNTIME_MAX_USEC=5min`, idle timeout), per-userns cap `USERNS_PER_UID=256`; methods include allocate/register userns, delegate mount/cgroup/netif, and user/group record lookups.
- **Dependencies:** Varlink (`sd-varlink`), polkit bridge, userdb/groupdb, namespace/ioctl APIs (`NS_GET_*`), BPF helper (`userns-restrict`), registry (`userns-registry`), netlink/tun for interface creation.
- **Integration role:** Core control plane endpoint for clients over manager-provided AF_UNIX socket; persists metadata to registry, pins FDs in manager fdstore, updates BPF allowlists/deny rules, and serves synthetic user/group records.
- **Risks:** Large security-sensitive surface (FD passing, namespace validation, UID/GID mapping); correctness depends on strict validation paths and locking; partial failures can leave state divergence if cleanup misses edge cases.
- **Study notes:** Study by method family: validation helpers → allocation/register flow → delegation flows; pay attention to lock scope and explicit varlink error mapping.

## `sources/base-system/systemd/src/nsresourced/test-userns-restrict.c`
- **Purpose:** Tests BPF-LSM enforcement for mount allowlists and setgroups deny semantics.
- **Important symbols/config:** `intro()` installs BPF (skips on unsupported/privilege); `TEST(userns_restrict)` checks staged mount access; `TEST(setgroups_deny)` verifies deny inheritance vs managed-only allow path.
- **Dependencies:** privileged namespace operations, `userns_restrict_*` APIs, fork/sync via `eventfd`, filesystem mount APIs.
- **Integration role:** Regression safety net for policy behavior enforced by `userns-restrict.c` and runtime flows in worker.
- **Risks:** Environment-sensitive (kernel features, privileges); may be flaky outside controlled CI/kernel config.
- **Study notes:** Useful for understanding intended BPF semantics better than comments alone.

## `sources/base-system/systemd/src/nsresourced/userns-registry.c`
- **Purpose:** Persistent registry CRUD and indexing for user namespace metadata and delegated ranges.
- **Important symbols/config:** Registry path `/run/systemd/nsresource/registry`; lock file `lock`; file naming scheme `i*.userns`, `n*.userns`, `u*.userns`, `g*.userns`, owner dir `oUID.owns`, delegation files `*.delegate`; max delegation limits enforced.
- **Dependencies:** JSON parse/format (`sd-json`), atomic file writes, hardlink replacement, directory traversal, cgroup/netif cleanup helpers.
- **Integration role:** Source of truth used by manager startup reconciliation and worker method operations; also tracks delegation ownership chains (`ancestorUserns`) for restoration.
- **Risks:** Multi-link update/remove sequences are failure-prone; partial writes/cleanup paths are complex; delegation restoration logic is subtle and critical to ownership correctness.
- **Study notes:** Focus on invariants in `userns_registry_store/remove` and JSON validation in `userns_registry_load`.

## `sources/base-system/systemd/src/nsresourced/userns-registry.h`
- **Purpose:** Public types and APIs for registry and userns metadata.
- **Important symbols/config:** Limits: `USER_NAMESPACE_CGROUPS_DELEGATE_MAX=16`, `USER_NAMESPACE_NETIFS_DELEGATE_MAX=16`, `USER_NAMESPACE_DELEGATIONS_MAX=16`; structs `UserNamespaceInfo`, `DelegatedUserNamespaceInfo`.
- **Dependencies:** shared systemd typedefs/macros.
- **Integration role:** Central contract shared by manager, worker, and registry implementation.
- **Risks:** Struct evolution impacts on-disk JSON compatibility and loader validation.
- **Study notes:** Keep field semantics aligned with JSON keys in `userns-registry.c`.

## `sources/base-system/systemd/src/nsresourced/userns-restrict.c`
- **Purpose:** BPF-LSM integration layer for user namespace restrictions (mount allowlist map-of-maps + setgroups deny map + ringbuf signals).
- **Important symbols/config:** `USERNS_MAX`, `MOUNTS_MAX`; optional map/program pin paths under `/sys/fs/bpf/systemd/userns-restrict/*`; APIs to install, upsert/reset per-userns entries, and setgroups-deny.
- **Dependencies:** libbpf dynamic symbols, generated skeleton (`userns-restrict-skel.h`), LSM capability checks, mount ID helpers.
- **Integration role:** Security enforcement backend used by manager and worker; manager relies on it for lifecycle cleanup and API enablement gating.
- **Risks:** Kernel/libbpf feature coupling; map key-size assumption (32-bit inode) is explicit and may constrain future kernels; race handling for inner-map creation is best-effort.
- **Study notes:** Review `replace` vs incremental update behavior to understand delegation merge semantics.

## `sources/base-system/systemd/src/nsresourced/userns-restrict.h`
- **Purpose:** Public API surface for BPF restriction helper.
- **Important symbols/config:** install/free, put-by-fd/inode, reset-by-inode, setgroups-deny-by-fd/inode.
- **Dependencies:** opaque `struct userns_restrict_bpf`.
- **Integration role:** Boundary used across manager/worker/test code.
- **Risks:** Opaque handle lifecycle misuse can leak BPF resources if callers skip cleanup.
- **Study notes:** Minimal header; behavior details live entirely in implementation and tests.

