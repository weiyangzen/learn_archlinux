# Research: sources/virtualization-containers/buildah/plans/main.fmf

Source group: `group-027307-30bc12ef6c69`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/buildah/plans/main.fmf`

### Purpose
Defines the `tmt`/`fmf` test plan for Buildah virtualization/container test runs: how tests are discovered/executed, conditional environment prep, required provisioning shape, and post-run log collection.

### Important symbols and configuration
- `discover.how: fmf`: test metadata/discovery comes from FMF structure.
- `execute.how: tmt`: execution delegated to `tmt`.
- `prepare` steps:
  - `when: distro == centos-stream or distro == rhel`:
    - Installs and enables EPEL via `dnf` and dynamic RHEL version lookup (`rpm --eval '%{?rhel}'`).
    - `order: 10`.
  - `when: initiator == packit`:
    - Targets `*podman-next*.repo`, enforces/normalizes `priority=1` using `sed`.
    - Runs `dnf -y upgrade --allowerasing`.
    - `order: 20`.
- `provision.how: artemis` with high resource floor:
  - Memory `>= 16 GB`, CPU cores `>= 4`, threads `>= 8`, disk `>= 512 GB`.
- `finish` script:
  - Uses `$TMT_PLAN_DATA/logs` as archive destination.
  - Copies `/var/log/audit/audit.log` if present.
  - Captures full current-boot journal with `journalctl -b ...` to `journal.log`.

### Dependencies
- Tooling/runtime: `tmt`, `fmf`, Artemis provisioning backend.
- OS/package tools: `dnf`, `rpm`, `config-manager` plugin, EPEL repo availability.
- Shell utilities: `compgen`, `sed`, `cp`, `mkdir`, `journalctl`.
- Optional data source: `auditd` log file path (`/var/log/audit/audit.log`).

### Integration role
Acts as CI/test-orchestration glue for Buildah’s heavy virtualization/container scenarios:
- Normalizes repo/setup differences across RHEL-family distros and Packit-triggered runs.
- Enforces large-machine provisioning likely needed for integration/system-level workloads.
- Ensures diagnosability by exporting audit/journal evidence for post-failure analysis.

### Risks / caveats
- `dnf upgrade --allowerasing` may introduce environment drift or remove packages unexpectedly.
- Repo rewrite via `sed -i -n ...` is aggressive; malformed matching could damage repo files.
- Hard resource requirements may reduce test scheduling availability/capacity.
- Journal/audit log archiving can create large artifacts.
- Assumes `$TMT_PLAN_DATA` exists and is writable.

### Study notes
- Verify `when` context variables (`distro`, `initiator`) in the surrounding `tmt` environment.
- Confirm whether `dnf config-manager` is always present (often from `dnf-plugins-core`).
- Check if log retention limits/compression are needed for long-running jobs.
- Review whether `priority=1` policy for Podman-next COPR is still desired across all Packit runs.

