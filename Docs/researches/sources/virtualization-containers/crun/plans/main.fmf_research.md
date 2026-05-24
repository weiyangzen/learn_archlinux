# Research: sources/virtualization-containers/crun/plans/main.fmf

Source group: `group-029456-230eeb5c8afb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/crun/plans/main.fmf`

### Purpose
Primary `tmt` plan definition for `crun` testing: how tests are discovered/executed, plus distro/initiator-specific environment prep.

### Important Symbols / Configuration
- `discover.how: fmf`: test metadata discovery via FMF.
- `execute.how: tmt`: execution delegated to `tmt`.
- `prepare` steps (ordered):
  - `order: 10` for `centos-stream`/`rhel`: installs and enables EPEL.
  - `order: 20` for `initiator == packit`: modifies `*podman-next*.repo` priority and runs `dnf upgrade --allowerasing`.
  - `order: 30` for `centos-stream-9`: installs `iptables-legacy` (temporary workaround, linked TODO).
  - final generic install: `bats`, `crun`, `podman-tests`.
- `/shellcheck` plan node:
  - `discover+ filter: tag:shellcheck`
  - explicitly `enabled: false` on `centos-stream-10`/`rhel-10`.
  - `prepare+` installs `ShellCheck`.
- `/tests` plan node:
  - `discover+ filter: 'tag:podman | tag:sanity'`.

### Dependencies
- Runtime/tooling: `tmt`, FMF-compatible metadata, `dnf`, RPM macros.
- Package sources: Fedora EPEL URL, distro repos, possible Packit/COPR repo files.
- Test packages: `bats`, `crun`, `podman-tests`, optionally `ShellCheck`, `iptables-legacy`.

### Integration Role
Acts as the repository’s test orchestration layer for `crun` in RPM-based CI contexts, branching behavior by distro and CI initiator (`packit`) and defining specialized subplans (`/shellcheck`, `/tests`) through tag filters.

### Risks
- External repo/network dependency (EPEL URL/repo availability).
- `sed` mutation of repo files may be brittle if repo file format/path changes.
- `dnf upgrade --allowerasing` can introduce non-deterministic dependency resolution.
- Temporary `iptables-legacy` workaround may become stale if not removed after upstream fix.
- Explicit disabling of shellcheck on RHEL/CentOS 10 can mask lint regressions there.

### Study Notes
- Verify how `/shellcheck` and `/tests` are invoked in CI (default vs explicit plan selection).
- Track TODO issue (`RHEL-153064`) for cleanup timing.
- Confirm whether Packit always provides `*podman-next*.repo` and expected `priority` semantics.

---

## `sources/virtualization-containers/crun/plans/tmt.fmf`

### Purpose
Defines a plan that imports and runs upstream `tmt` integration tests (friends `/podman` plan).

### Important Symbols / Configuration
- `/: inherit: false`: isolates this plan from inherited defaults.
- `summary`: documents intent (“Run tmt's integration tests”).
- `plan.import`:
  - `url: https://github.com/teemtee/tmt`
  - `path: /plans/friends`
  - `name: /podman`

### Dependencies
- External GitHub repository (`teemtee/tmt`) and its plan layout stability.
- `tmt` support for remote plan import.

### Integration Role
Bridges this repo’s testing workflow to upstream `tmt` podman-related integration coverage, enabling reuse of canonical external plans instead of duplicating them locally.

### Risks
- Upstream plan renames/restructures can break import.
- External pinning is not shown; test behavior may drift as upstream changes.
- Network/access constraints in CI can block plan retrieval.

### Study Notes
- Check whether CI pins a commit/revision elsewhere to stabilize imported plan behavior.
- Validate compatibility between local environment preparation and assumptions in upstream `/podman` plan.

