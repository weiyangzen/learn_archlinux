# Research: sources/base-system/systemd/src/mountfsd/io.systemd.mount-file-system.policy

Source group: `group-008733-d6760176deba`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/systemd/src/mountfsd/io.systemd.mount-file-system.policy`

- **Purpose**: Polkit policy definitions for `io.systemd.MountFileSystem` operations (mount image, mount directory, make directory), split into trusted/untrusted and host-namespace/private-namespace variants.
- **Important actions/config**:
  - Image actions: `mount-image`, `mount-untrusted-image`, plus `*-privately`.
  - Directory actions: `mount-directory`, `mount-untrusted-directory`, plus `*-privately`.
  - Directory creation actions: `make-directory`, `make-directory-untrusted`.
  - `org.freedesktop.policykit.imply` links untrusted actions to trusted counterparts.
- **Authorization model**:
  - Host namespace trusted operations often allow active users (`allow_active=yes`) or `auth_admin_keep`.
  - Untrusted operations consistently require admin auth (`auth_admin`).
  - Private namespace trusted operations are broadly allowed (`yes`), with stricter checks only for untrusted cases.
- **Dependencies**: Consumed by Polkit and referenced by `mountwork.c` via action IDs in async polkit checks.
- **Integration role**: Acts as the external security contract that runtime code maps to based on trust determination and namespace mode.
- **Risks/notes**:
  - Security posture depends on correct trusted/untrusted classification in code.
  - `allow_active=yes` for some trusted host mounts is permissive; local policy overrides may be needed in hardened environments.
  - Message templates include `$(directory)`, so caller-provided metadata quality matters for auditability.

## FILE: `sources/base-system/systemd/src/mountfsd/meson.build`

- **Purpose**: Build/install wiring for mountfsd components.
- **Important symbols/config**:
  - Guarded by `conf.get('ENABLE_MOUNTFSD') != 1`.
  - Builds two libexec binaries: `systemd-mountfsd` (manager daemon) and `systemd-mountwork` (worker).
  - Installs Polkit policy file to `polkitpolicydir`.
- **Dependencies**: Relies on project-wide `libexec_template` and Meson config flag `ENABLE_MOUNTFSD`.
- **Integration role**: Ensures runtime binaries and authorization policy are deployed together.
- **Risks/notes**:
  - If feature flag off, no binaries/policy installed.
  - Packaging must preserve both executables; manager depends on worker path resolution (`SYSTEMD_MOUNTWORK_PATH` in code).

## FILE: `sources/base-system/systemd/src/mountfsd/mountfsd-manager.c`

- **Purpose**: Supervisor for worker lifecycle, socket setup, scaling, and event-loop orchestration.
- **Important symbols/config**:
  - `LISTEN_TIMEOUT_USEC=25s` on listening socket receive timeout.
  - Worker pools tracked in `workers_fixed` and `workers_dynamic`.
  - Scaling logic in `start_workers()` with min/max watermarks (`MOUNTFS_WORKERS_MIN/MAX`) and rate limiting.
  - SIGUSR2 handler (`on_sigusr2`) triggers opportunistic scale-up.
- **Key behavior**:
  - Accepts inherited socket (`sd_listen_fds`) or creates `/run/systemd/io.systemd.MountFileSystem` UNIX socket.
  - Forks workers with controlled FD/env (`LISTEN_PID`, `LISTEN_FDS`, `MOUNTFS_FIXED_WORKER`), then `invoke_callout_binary(SYSTEMD_MOUNTWORK_PATH, ...)`.
  - Watches child exits and replenishes workers.
- **Dependencies**: `sd-event`, pidref/pidfd helpers, socket/umask utilities, and systemd process helpers.
- **Integration role**: Central runtime control plane between socket activation and per-connection worker execution.
- **Risks/notes**:
  - Worker-thrash protection exits daemon on bursty worker creation (`EUCLEAN` path).
  - Socket path ownership/permissions depend on runtime umask handling.
  - Reliance on `PR_DEATHSIG` for worker cleanup if manager dies.

## FILE: `sources/base-system/systemd/src/mountfsd/mountfsd-manager.h`

- **Purpose**: Public manager struct/API for mountfsd daemon startup and teardown.
- **Important symbols/config**:
  - `MOUNTFS_WORKERS_MIN 3`, `MOUNTFS_WORKERS_MAX 4096`.
  - `Manager` holds event loop, fixed/dynamic worker sets, listening FD, and worker `RateLimit`.
  - Exposes `manager_new`, `manager_startup`, `manager_free`.
- **Dependencies**: `shared-forward.h` types and `ratelimit.h`.
- **Integration role**: Contract between `mountfsd.c` main entry and manager implementation.
- **Risks/notes**:
  - Very high max worker cap may stress resources under pathological load unless other guards hold.
  - Correctness depends on consistent set bookkeeping in manager implementation.

## FILE: `sources/base-system/systemd/src/mountfsd/mountfsd.c`

- **Purpose**: Thin daemon entrypoint for `systemd-mountfsd`.
- **Important flow**:
  - Initializes logging and umask.
  - Enforces zero-argument invocation.
  - Creates/starts manager, emits `READY=1`/stopping notifications, runs `sd_event_loop`.
- **Dependencies**: `mountfsd-manager`, `daemon-util` notify helpers, `sd-event`.
- **Integration role**: Bootstraps supervisor process used by workers and varlink mount operations.
- **Risks/notes**:
  - Minimal logic by design; failures bubble from manager startup/event loop.
  - Service behavior strongly tied to systemd notification/supervision expectations.

## FILE: `sources/base-system/systemd/src/mountfsd/mountwork.c`

- **Purpose**: Worker implementation serving varlink API `io.systemd.MountFileSystem` with three methods: image mount, directory mount, and foreign-range directory creation.
- **Important symbols/config**:
  - Worker lifetime controls: `ITERATIONS_MAX=64`, `RUNTIME_MAX_USEC=5min`, idle timeout `LISTEN_IDLE_USEC=90s`, pressure probe window `PRESSURE_SLEEP_TIME_USEC=50ms`.
  - Untrusted default image policy (`image_policy_untrusted`) requires signed/absent `root` and `usr`.
  - Mapping modes: `auto`, `root`, `foreign`, `identity`.
- **Key method behavior**:
  - `MountImage`: validates FDs/userns, computes trust, performs staged polkit checks, loops through image policy/dissection/decrypt retries, handles verity-specific errors, returns mount FDs and partition metadata.
  - `MountDirectory`: validates directory ownership and flags, chooses/validates ID mapping strategy, applies read-only/idmap attributes, optionally registers mount in target user namespace.
  - `MakeDirectory`: guarded creation under parent FD, sets mode (masked to non-world-writable), chowns to foreign UID base, atomically renames temp dir.
- **Dependencies**:
  - Heavy integration with systemd internals: varlink JSON dispatch, polkit bridge, loop/dissect/verity stack, namespace/idmap helpers, `nsresource` mount tracking, UID range utilities.
- **Integration role**:
  - Execution engine behind manager-spawned workers.
  - Connects authorization policy IDs (from `.policy`) to concrete mount operations and trust transitions.
  - Sends `SIGUSR2` to manager when backlog suggests scale-up.
- **Risks/notes**:
  - Security-critical trust boundaries: path-based trust, mount options escalating to untrusted policy, and userns mapping validation.
  - Complex retry/error translation paths (`-ERFKILL`, `-EDESTADDRREQ`, `-EBUSY`) can be hard to reason about and test.
  - Cross-namespace `open_tree()` fallback forks helper process; mount-namespace races are explicitly mitigated but still subtle.
  - Potential configuration typo risk: worker reads env var `MOUNTFS_FIXED_WORKER` but parse-error log references `MOUNTFSD_FIXED_WORKER`, which can mislead troubleshooting.
  - Directory ownership inference is bounded (16 parent levels) and mount-boundary constrained; edge layouts may classify as untrusted unexpectedly.

- **Study notes**:
  - Trace end-to-end with focus on: `varlink_verify_polkit_async_full()` call order, `determine_image_policy()` intersections, and idmap constraints for user namespace ranges.
  - For audits, prioritize negative-test cases around FD flag validation, foreign UID ancestry checks, and policy escalation triggers (`mountOptions`, untrusted images/directories).

