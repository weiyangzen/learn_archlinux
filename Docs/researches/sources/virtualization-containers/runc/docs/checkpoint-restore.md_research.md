# Research: sources/virtualization-containers/runc/docs/checkpoint-restore.md

Source group: `group-037024-204150d086fa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/runc/docs/Security-Audit.pdf`

**Purpose**
- Third-party 2019 security review report for `runc` by Cure53, covering both project security posture and a focused manual code-audit phase.
- Acts as historical assurance evidence and process guidance, not runtime behavior docs.

**Important symbols/configuration**
- Scope pinned to `runc v1.0.0-rc9`, commit `46def4cc4cb7bae86d8c80cedd43e96708218f0a`.
- Two-phase methodology:
  - `Phase 1`: posture/process checks.
  - `Phase 2`: manual auditing/pentest focus.
- Reported vulnerability identifier:
  - `RUN-01-001 Race-condition bypassing masked paths (High)`.
- Security contact/process references (security mailboxes, issue trackers, disclosure links) are embedded as links/annotations in the PDF.

**Dependencies**
- Organizational dependencies: CNCF sponsorship and maintainer response workflows.
- Technical references: GitHub repo, OCI context, external disclosure/reporting channels.
- Historical dependency: findings reflect 2019 code/process state.

**Integration role**
- Complements current docs by supplying threat-model context and known historical failure modes (especially path/mount race surfaces).
- Useful for security onboarding, audit trails, and regression test design for mount/bind/symlink handling.

**Risks**
- Temporal risk: recommendations and severity reflect 2019 state; controls may have changed.
- Misuse risk: treating this as current spec can cause stale assumptions.
- Practical security risk highlighted by report: race conditions around masked/bound paths can lead to boundary bypass if not continuously regression-tested.

**Study notes**
- Use this as “why” context for stricter path-resolution and mount-hardening logic in code/docs.
- Cross-map reported issue class to current tests and changelog; verify regression coverage exists for TOCTOU-style path attacks.
- Keep as archival reference, but prioritize current docs/manpages for operational behavior.

---

## FILE: `sources/virtualization-containers/runc/docs/cgroup-v2.md`

**Purpose**
- Operational guidance for running `runc` on cgroup v2 hosts (host requirements, rootless delegation, and systemd interaction).

**Important symbols/configuration**
- Version statement: full cgroup v2 support since `v1.0.0-rc93`.
- Detection marker: `/sys/fs/cgroup/cgroup.controllers`.
- Kernel guidance:
  - Recommended `>=5.2`.
  - Minimum `>=4.15`.
  - Older kernels explicitly warned (freezer and device permission controls).
- systemd guidance:
  - Prefer `--systemd-cgroup`.
  - Recommended systemd `>=244` for `cpuset` delegation.
- Boot config hint: `systemd.unified_cgroup_hierarchy=1` on non-default distros.
- Rootless/systemd cgroup path pattern:
  - `user.slice:runc:foo`.
- Delegation override:
  - `/etc/systemd/system/user@.service.d/delegate.conf`
  - `Delegate=cpu cpuset io memory pids`.

**Dependencies**
- Kernel cgroup v2 support.
- systemd + dbus runtime (`dbus-user-session` / `dbus-daemon`).
- Rootless flows depend on user service/slice topology.

**Integration role**
- Baseline prerequisite doc for resource isolation behavior and rootless operability.
- Feeds directly into `systemd.md` semantics and OCI `linux.cgroupsPath` usage.

**Risks**
- Running on too-old kernel/systemd can silently degrade controller behavior.
- Missing dbus/systemd delegation causes rootless failures or partial limits.
- Misconfigured delegation can broaden user control over host resources.

**Study notes**
- Validate host with `cgroup.controllers` and systemd version before debugging container limits.
- Treat rootless delegation as explicit infra policy, not a default guarantee.

---

## FILE: `sources/virtualization-containers/runc/docs/checkpoint-restore.md`

**Purpose**
- Documents how OCI annotations influence CRIU config selection during checkpoint/restore.

**Important symbols/configuration**
- Annotation key: `org.criu.config`.
- Default additional config path passed by `runc`: `/etc/criu/runc.conf`.
- Behavior:
  - `""` (empty string): disable extra CRIU config file.
  - non-empty path: pass that file to CRIU as extra config.
  - if CRIU cannot open extra file: CRIU ignores and continues.

**Dependencies**
- CRIU installed and used by `runc` checkpoint/restore commands.
- OCI runtime spec annotations in `config.json`.

**Integration role**
- Connects `runc` CLI/manpage behavior with CRIU’s config-file layer for policy/control.
- Enables per-container override or hard-disable of host-level CRIU defaults.

**Risks**
- Hidden host config (`/etc/criu/runc.conf`) can create non-reproducible behavior.
- Ignored missing file can mask operator misconfiguration.
- Annotation-controlled paths can become policy bypass if not governed.

**Study notes**
- Use empty annotation for hermetic behavior in controlled environments.
- Add validation in higher-level tooling to fail fast on missing intended CRIU config.

---

## FILE: `sources/virtualization-containers/runc/docs/deprecated.md`

**Purpose**
- Tracks deprecation/removal timeline for features.

**Important symbols/configuration**
- `cgroup v1`:
  - Deprecation release: `v1.4.0`.
  - Removal release target: `(May 2029)`.
- Explicit caveat: support may continue in at least one maintained branch even if latest drops it.

**Dependencies**
- Release/branch maintenance policy and downstream distro/runtime requirements.

**Integration role**
- Planning signal for operators and integrators to migrate from cgroup v1 to v2.
- Input for long-term compatibility matrix and branch selection strategy.

**Risks**
- Teams staying on v1 risk late migration and branch lock-in.
- Ambiguity (“may not necessarily support”) requires active release tracking.

**Study notes**
- Treat as migration deadline guidance, not hard API contract for every branch.
- Pair with `cgroup-v2.md` readiness checks.

---

## FILE: `sources/virtualization-containers/runc/docs/experimental.md`

**Purpose**
- Historical ledger of features that were once experimental and later graduated or dropped.

**Important symbols/configuration**
- `cgroup v2`: `v1.0.0-rc91` → `v1.0.0-rc93`.
- `runc features` command: `v1.1.0` → `v1.2.0`.
- `runc-dmz`: `v1.2.0-rc1` → dropped in `v1.2.1`.

**Dependencies**
- Release lifecycle and stability policy.

**Integration role**
- Helps interpret old docs/scripts and understand feature maturity transitions.

**Risks**
- Assuming “experimental forever” or “available forever” is incorrect (`runc-dmz` shows removal risk).

**Study notes**
- Use this file to date behavior changes in debugging/version triage.

---

## FILE: `sources/virtualization-containers/runc/docs/spec-conformance.md`

**Purpose**
- Declares OCI Runtime Spec conformance target for this branch and supported architecture/seccomp mapping.

**Important symbols/configuration**
- Conformance claim: OCI Runtime Spec `v1.3.0` for Linux.
- Architecture/seccomp matrix includes:
  - `amd64`, `arm64`, `armel`, `armhf`, `ppc64le`, `riscv64`, `s390x`, `loong64`.
- Notes non-official support for other potentially compilable targets (i386, big-endian ppc64, some mips variants).

**Dependencies**
- OCI runtime-spec version.
- libseccomp arch constants and kernel support per architecture.

**Integration role**
- Canonical compatibility statement for packaging, CI target selection, and platform support policy.

**Risks**
- Confusing “compilable” with “supported” can create unsupported production deployments.
- Spec version pin can drift from user assumptions if they follow newer spec docs.

**Study notes**
- Treat this as authoritative for branch-specific platform guarantees.
- Align CI/test matrices with “officially supported,” not merely buildable architectures.

---

## FILE: `sources/virtualization-containers/runc/docs/systemd.md`

**Purpose**
- Defines semantics of `--systemd-cgroup` driver: unit naming/placement, resource translation, and annotations for extra unit properties.

**Important symbols/configuration**
- `Linux.CgroupsPath` grammar: `[slice]:[prefix]:[name]`.
- Defaults:
  - slice defaults to `system.slice`, except rootless+cgroupv2 defaults to `user.slice`.
  - empty cgroupsPath equivalent to `:runc:<container-id>`.
- Unit naming:
  - usually `<prefix>-<name>.scope`.
  - if `name` ends with `.slice`, prefix ignored and slice unit used directly.
- Scope units: `Slice=` + `Delegate=true`.
- Slice units: weak dependency via `Wants=`.
- Always-on accounting properties (`CPUAccounting`, `IOAccounting`/`BlockIOAccounting`, `MemoryAccounting`, `TasksAccounting`).
- Translation tables split by cgroup v1/v2 and minimum systemd versions (notably v242/v244/v252 gates).
- Annotation prefix for raw systemd properties:
  - `org.systemd.property.<PropertyName>` with gvariant-formatted value.

**Dependencies**
- systemd over dbus; version-specific property availability.
- Kernel cgroup version and controller support.
- OCI `linux.resources` and optional `unified.*` fields.

**Integration role**
- Core bridge between OCI resource model and systemd unit model.
- Works with fs fallback when systemd cannot express certain limits.

**Risks**
- Invalid slice format (slashes instead of dash hierarchy) breaks placement.
- Systemd version mismatch leads to partial translation and silent expectation gaps.
- Annotation misuse can override critical lifecycle/resource behavior.
- Dual-path (systemd + fs fallback) complexity can complicate debugging.

**Study notes**
- For deterministic ops, pin/verify systemd version against needed properties.
- Audit `org.systemd.property.*` annotations in generated configs for policy safety.

---

## FILE: `sources/virtualization-containers/runc/docs/terminals.md`

**Purpose**
- Deep behavior guide for `stdio` handling in `runc`: terminal modes and runtime modes, with security caveats.

**Important symbols/configuration**
- `stdio`: fd `0/1/2`; ancillary fd passing via `--preserve-fds`.
- Automatic pass-through of `LISTEN_FDS`/`LISTEN_PID` (systemd socket activation semantics).
- Two terminal modes:
  - `terminal: true` (new PTY).
  - `terminal: false` (pass-through).
- Two runtime modes:
  - foreground (default, long-running `runc` mediates IO).
  - detached (`run -d` or `create`/`start`), no long-lived `runc`.
- Detached+new-terminal requires `--console-socket` and SCM_RIGHTS fd handoff.
- Security reference: CVE-2016-9962 (fd escape class).
- Known issue reference: detached pass-through + pipes hang (`issue-1721`).

**Dependencies**
- Linux TTY/PTMX semantics and ioctls.
- Unix domain sockets + SCM_RIGHTS for PTY master transfer.
- Parent monitor/subreaper behavior (`prctl(PR_SET_CHILD_SUBREAPER, 1, ...)`) in detached setups.
- systemd env (`LISTEN_FDS`) interactions.

**Integration role**
- Operational contract for higher-level runtimes/shims integrating with `runc`.
- Explains why container managers often use detached mode with dedicated monitor processes.

**Risks**
- High-risk fd leakage (`--preserve-fds`, especially sensitive descriptors).
- Detached pass-through in shell can enable host TTY abuse/races (including `TIOCSTI`-style input injection risks).
- Missing subreaper handling causes zombie accumulation.
- Confusion between modes leads to nondeterministic IO behavior and brittle automation.

**Study notes**
- Default recommendation (foreground + new terminal) is safest for interactive use.
- Detached mode should be used with explicit monitor/subreaper design and strict fd hygiene.
- In non-tty environments, set `terminal: false` unless a PTY is deliberately provisioned.

