# Research: sources/base-system/systemd/src/userdb/20-systemd-userdb.conf.in

Source group: `group-008885-128a1395dfe2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/src/userdb/20-systemd-userdb.conf.in`
- Purpose: OpenSSH drop-in template that makes `sshd` fetch authorized keys from systemd user records via `userdbctl`.
- Important symbols/configuration: `AuthorizedKeysCommand {{BINDIR}}/userdbctl ssh-authorized-keys %u`; `AuthorizedKeysCommandUser root`.
- Dependencies: OpenSSH `AuthorizedKeysCommand` support; installed `userdbctl` binary path substitution by build system (`jinja2` templating).
- Integration role: Bridge between SSH login key lookup and systemd userdb backend.
- Risks: Runs command as root; correctness/safety depends on `userdbctl ssh-authorized-keys` argument validation and output hygiene.
- Study notes: Confirm where this drop-in lands on target distro and whether sshd includes that directory.

## `sources/base-system/systemd/src/userdb/meson.build`
- Purpose: Build/install wiring for userdb components (`systemd-userwork`, `systemd-userdbd`, `userdbctl`) and optional SSH config drop-in.
- Important symbols/configuration: `ENABLE_USERDB`, `ENABLE_SSH_USERDB_CONFIG`, `LINK_SSHD_USERDB_DROPIN`, `sshdconfdir`, `libexecdir`.
- Dependencies: Meson features (`install_symlink` for >=1.3.0 fallback path for older Meson), `jinja2_cmdline`, shell install script fallback.
- Integration role: Controls whether userdb runtime and SSH integration artifacts are produced and where they are installed.
- Risks: Install-dir logic differs for `/usr/*` vs non-`/usr`; symlink behavior depends on meson version and distro layout.
- Study notes: Validate distro packaging choices for `sshdconfdir` and whether symlink/drop-in duplication can occur.

## `sources/base-system/systemd/src/userdb/userdbctl.c`
- Purpose: CLI frontend for querying users/groups/memberships/services, printing SSH authorized keys, and loading user/group records from credentials into drop-in DB directories.
- Important symbols/configuration:
  - Output modes: `OUTPUT_CLASSIC`, `OUTPUT_TABLE`, `OUTPUT_FRIENDLY`, `OUTPUT_JSON`.
  - Filters: UID/GID range, UUID, disposition mask, fuzzy matching, service selection (`SYSTEMD_ONLY_USERDB`).
  - Verbs: `user`, `group`, `users-in-group`, `groups-of-user`, `services`, `ssh-authorized-keys`, `load-credentials`.
  - Credential import paths: `/etc/userdb` and `/run/userdb` via `userdb.*` / `userdb.transient.*` credentials.
- Dependencies: systemd userdb APIs (`userdb_*`, `groupdb_*`, `membershipdb_*`), JSON APIs, table/pager/logging helpers, filesystem ops, credential helpers, namespace UID/GID map parsing.
- Integration role:
  - Operator/admin tool for direct introspection.
  - SSH key data provider (called by sshd drop-in).
  - Provisioning path from service credentials to static userdb drop-ins and membership records.
- Risks:
  - Privileged record handling complexity (`*-privileged` files and mode 0600).
  - Credential import can create users/groups/home dirs; mismatch/existence checks are strict but operationally sensitive.
  - `--chain` executes external absolute command after key output; path normalization checks reduce risk but still expands execution surface.
  - Large code surface with many error branches; behavior depends on backend availability (NSS/drop-in/varlink).
- Study notes:
  - Review `load_credential_one()` for idempotency and atomicity guarantees.
  - Trace `arg_userdb_flags` interactions (`--with-varlink`, `--with-nss`, multiplexer toggles).
  - Verify UID/GID boundary rendering logic in user namespace contexts.

## `sources/base-system/systemd/src/userdb/userdbd-manager.c`
- Purpose: Supervisor for `systemd-userdbd` worker processes, socket setup, and elastic worker scaling with rate limiting.
- Important symbols/configuration:
  - Worker bounds: `USERDB_WORKERS_MIN`/`MAX` (from header).
  - Rate limit: 2s interval, burst 2500; deferred restart timer when exceeded.
  - Socket: `/run/systemd/userdb/io.systemd.Multiplexer` plus symlink aliases `...NameServiceSwitch` and `...DropIn`.
  - Listen timeout: `LISTEN_TIMEOUT_USEC` (25s) via `SO_RCVTIMEO`.
- Dependencies: `sd-event`, `sd-daemon` fd passing, pidref/fork helpers, unix socket helpers, set/ratelimit utilities.
- Integration role: Core daemon control plane; ensures at least fixed worker pool and scales up on `SIGUSR2` hints from busy workers.
- Risks:
  - High max workers (4096) can amplify resource pressure if upstream load is abusive.
  - Rate-limit branch exits daemon if worker count drops to zero while restart requests keep happening.
  - Socket alias correctness is critical for client service routing semantics.
- Study notes:
  - Examine `start_workers()` semantics for explicit vs implicit growth.
  - Confirm child env setup (`LISTEN_PID`, `LISTEN_FDS`, `USERDB_FIXED_WORKER`) matches worker expectations.

## `sources/base-system/systemd/src/userdb/userdbd-manager.h`
- Purpose: Manager struct and lifecycle API for userdbd supervisor.
- Important symbols/configuration: `USERDB_WORKERS_MIN 3`, `USERDB_WORKERS_MAX 4096`; worker sets split into fixed and dynamic pools; embedded `RateLimit`.
- Dependencies: `shared-forward.h`, `ratelimit.h`, `sd_event`, `Set`.
- Integration role: Public internal contract between `userdbd.c` and manager implementation.
- Risks: Header comment typo (`USERD_WORKERS_MIN`) is cosmetic but can confuse readers.
- Study notes: Constants here are operational policy knobs; cross-check with service limits/cgroup defaults in packaging.

## `sources/base-system/systemd/src/userdb/userdbd.c`
- Purpose: Main entrypoint for daemon process that initializes manager and runs event loop.
- Important symbols/configuration:
  - Hard-sets `SYSTEMD_BYPASS_USERDB` to avoid lookup recursion through its own exposed services.
  - Strict no-argument behavior (`argc != 1` errors out).
- Dependencies: `userdbd-manager`, `sd-event`, daemon notify helpers (`notify_start` ready/stopping messages).
- Integration role: Thin bootstrap layer around manager startup and long-running loop.
- Risks: Environment variable policy is central to loop-avoidance; regressions here could cause recursive resolution paths.
- Study notes: Track where `SYSTEMD_BYPASS_USERDB` is consumed in lookup stack to understand recursion prevention end-to-end.

## `sources/base-system/systemd/src/userdb/userwork.c`
- Purpose: Worker process serving Varlink `io.systemd.UserDatabase` methods over accepted unix socket connections.
- Important symbols/configuration:
  - Lifecycle caps: `ITERATIONS_MAX`, `RUNTIME_MAX_USEC`, idle cutoffs (`CONNECTION_IDLE_USEC`, `LISTEN_IDLE_USEC`).
  - Methods: `GetUserRecord`, `GetGroupRecord`, `GetMemberships`.
  - Service filter mapping: `io.systemd.NameServiceSwitch`, `io.systemd.DropIn`, `io.systemd.Multiplexer` -> `UserDBFlags`.
  - Trust model: peer UID controls privileged field stripping in returned records.
- Dependencies: `sd-varlink`, systemd JSON dispatch, user/group/membership db iterators, parent pidfd signaling, listen fd passing from manager.
- Integration role:
  - Data plane executor for actual queries.
  - Signals parent (`SIGUSR2`) when queue pressure indicates more workers may be needed.
  - Prevents NSS recursion with `userdb_block_nss_systemd(true)`.
- Risks:
  - Conflicting-record detection and sentinel mapping must stay protocol-consistent for clients.
  - Security-sensitive filtering of privileged fields depends on accurate peer UID acquisition.
  - Worker churn policy trades memory cleanup vs request latency under sustained load.
- Study notes:
  - Verify `build_user_json()` vs `build_group_json()` trust differences (user owner access vs root-only group privileged access).
  - Check error translation paths (`NoRecordFound`, `ServiceNotAvailable`, `NonMatchingRecordFound`) for client compatibility.

