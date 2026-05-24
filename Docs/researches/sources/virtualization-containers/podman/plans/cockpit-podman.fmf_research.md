# Research: sources/virtualization-containers/podman/plans/cockpit-podman.fmf

Source group: `group-034790-5e77fa5d5606`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/plans/cockpit-podman.fmf`

**Purpose**
- Defines reverse-dependency test plans for `cockpit-podman` against Podman, mainly for Packit-triggered compatibility validation.

**Important symbols / configuration**
- `enabled: false` by default; `adjust+` enables only when `revdeps == yes`.
- `discover.url`: `https://github.com/cockpit-project/cockpit-podman`, `ref: main`.
- `prepare` step for Packit runs `contrib/packit-tmt/update-deps.sh` (`order: 20`).
- Environment relaxations:
  - `TEST_AUDIT_NO_SELINUX: 1`
  - `TEST_ALLOW_JOURNAL_MESSAGES: ".*"`
- Three subplans select test sets:
  - `/podman-system` → `/test/browser/system`
  - `/podman-user` → `/test/browser/user`
  - `/podman-misc` → `/test/browser/other`

**Dependencies**
- `tmt`/`fmf` execution model.
- External upstream test tree (`cockpit-podman` repo).
- Local helper script `update-deps.sh`.

**Integration role**
- Acts as reverse-dep gate so Podman changes are checked against cockpit browser/system test suites.
- Comments indicate maintainers are expected to be notified on failures (Packit workflow coupling).

**Risks**
- Plan-structure duplication is explicitly required (tmt limitation), increasing drift risk with upstream cockpit plan changes.
- Broad journal allowlist (`.*`) can hide meaningful noisy regressions.
- SELinux audit bypass may reduce security-signal coverage.

**Study notes**
- Track whether tmt issue/limitation is resolved to remove duplicated structure.
- Verify sync cadence with cockpit test path/layout updates on `main`.

---

## FILE: `sources/virtualization-containers/podman/plans/system.fmf`

**Purpose**
- Main Podman system-level test plan set, split by local/remote and root/rootless execution modes.

**Important symbols / configuration**
- `discover: how: fmf`; `execute: how: tmt`.
- `prepare` sequence:
  - `modprobe null_blk nr_devices=1` (order 5).
  - EPEL enablement on `centos-stream`/`rhel` (order 10).
  - Packit dependency update script (order 20).
- `adjust+` disables this plan for `revdeps == yes`.
- `provision: artemis` with high resource floor (>=16 GB RAM, >=4 cores, >=8 threads, >=512 GB disk).
- `finish` archives audit log and full boot journal into `$TMT_PLAN_DATA/logs/`.
- Subplans by tags:
  - `/local-root`, `/local-rootless`, `/remote-root`, `/remote-rootless`.

**Dependencies**
- Kernel module support (`null_blk`), `dnf` + EPEL availability on EL-family distros.
- Artemis provisioning backend.
- Tagged test metadata in discovered fmf tests.

**Integration role**
- Central matrix entrypoint for Podman CI/system validation across privilege and locality axes.
- Produces post-test forensic artifacts to aid failure triage.

**Risks**
- Heavy hardware requirements can reduce scheduling throughput/capacity.
- `modprobe`/kernel capability assumptions may fail in constrained runners.
- EPEL bootstrap from network URL adds external availability and reproducibility risk.
- Full journal capture may produce large artifacts.

**Study notes**
- Confirm whether all test tags remain consistently applied; missing tags silently reduce coverage.
- Consider log size controls/rotation if artifact quotas are tight.

---

## FILE: `sources/virtualization-containers/podman/plans/tmt.fmf`

**Purpose**
- Reverse-dependency test plan for upstream `tmt` project tests tagged for Podman.

**Important symbols / configuration**
- `enabled: false` by default; enabled only when `revdeps == yes`.
- `discover.url`: `https://github.com/teemtee/tmt`, `filter: "tag:podman"`.
- `discover.adjust-tests` includes `check: avc`.
- Packit-only `prepare` step runs dependency update script (`order: 20`).
- `execute: how: tmt`.

**Dependencies**
- External `tmt` repository layout and tag taxonomy.
- `tmt` tooling plus local `update-deps.sh`.

**Integration role**
- Compatibility signal ensuring Podman changes do not break tmt’s Podman-related tests.

**Risks**
- Coverage tightly coupled to upstream tagging quality (`tag:podman`).
- Default-disabled behavior means accidental non-revdeps runs will skip this suite.
- Upstream repo or branch changes can alter test scope unexpectedly.

**Study notes**
- Validate what `check: avc` enforces in this context and whether it affects pass/fail strictness.
- Periodically inspect upstream tag hygiene for completeness.

---

## FILE: `sources/virtualization-containers/podman/plans/toolbox.fmf`

**Purpose**
- Downstream-only plan to run Fedora toolbox test suite against Podman environment.

**Important symbols / configuration**
- `enabled: false` baseline.
- `adjust+` enables only when `initiator != packit and distro == fedora`.
- Artemis provisioning with high resource floor (same 16 GB/4 cores/8 threads/512 GB profile).
- `prepare` installs `toolbox-tests`.
- `discover.url`: Fedora dist-git toolbox repo, `ref: rawhide`.
- `execute: how: tmt`.

**Dependencies**
- Fedora distro context and package availability for `toolbox-tests`.
- Fedora dist-git (`src.fedoraproject.org`) test metadata on `rawhide`.
- Artemis infrastructure.

**Integration role**
- Extends Podman validation into toolbox ecosystem but intentionally excludes Packit path.

**Risks**
- `rawhide` reference is moving target; can introduce frequent instability/noise.
- Downstream-only gating leaves potential gap in Packit-driven compatibility checks.
- Large hardware requirements may constrain run frequency.

**Study notes**
- If stability is needed, evaluate pinning to a commit/branch snapshot instead of moving rawhide.
- Confirm rationale for excluding Packit aligns with current CI ownership boundaries.

