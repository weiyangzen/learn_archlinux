# Research: sources/virtualization-containers/moby/project/BRANCHES-AND-TAGS.md

Source group: `group-032806-c68950618b3a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/project/BRANCHES-AND-TAGS.md`
- **Purpose:** Defines branch strategy and tag naming across repo components (Moby core, Docker Engine, API module, Client module).
- **Important symbols/config:** `master` as primary dev branch; release branches like `docker-29.x`; contribution statuses (`Maintained`, `Maintained (security)`, `Unmaintained`); tag formats `vX.Y.Z[-suffixN]`, `docker-vX.Y.Z`, `api/vX.Y.Z`, `client/vX.Y.Z`; cherry-pick linkage to patch workflow via `PATCH-RELEASES.md`.
- **Dependencies:** References `MAINTAINERS`, `PACKAGERS.md`, `PATCH-RELEASES.md`, external distributor lifecycle pages, and GitHub Releases.
- **Integration role:** Operational source for deciding target branch, backport expectations, and release tag conventions used by maintainers and release tooling.
- **Risks:** Branch maintenance table can age quickly; contributors may mis-target branches if they rely on stale status rows; mixed historical branch naming (`26.1`, `26.0` vs `docker-*.x`) can cause confusion.
- **Study notes:** Cross-read with `PATCH-RELEASES.md` and `REVIEWING.md` process labels to understand how branch policy maps to PR labeling/backports.

## `sources/virtualization-containers/moby/project/GOVERNANCE.md`
- **Purpose:** Establishes governance model, maintainer roles, voting thresholds, inactivity policy, and conflict resolution.
- **Important symbols/config:** Role tiers (`reviewer`, `committer`); maintainer promotion thresholds (reviewer needs 1/3 committers, committer needs 2/3); inactivity removal vote at 66%; conflict-resolution vote at 2/3 committers; “Everything is a pull request.”
- **Dependencies:** Relies on `MAINTAINERS` file as role source of truth and references Docker Code of Conduct/enforcement contact.
- **Integration role:** Defines who can approve/merge and how project-level decisions are formalized in repo artifacts.
- **Risks:** Human-process dependency (forum discussion, mailing-list votes) can bottleneck decisions; ambiguous boundaries between informal discussion and formal voting may lead to procedural drift.
- **Study notes:** Pair with `REVIEWING.md` to connect governance authority (who decides) with workflow mechanics (how PRs move).

## `sources/virtualization-containers/moby/project/ISSUE-TRIAGE.md`
- **Purpose:** Provides issue triage workflow for information gathering, labeling taxonomy, and priority signaling.
- **Important symbols/config:** Required reporter data (`docker version`, `docker info`, `uname -a`, repro case); label sets `kind/*`, `area/*`, `platform/*`, `exp/*`, `status/*`, `priority/P0..P3`; one-week follow-up/closure guidance for missing info.
- **Dependencies:** Depends on consistent GitHub label vocabulary and milestone usage for priority labels.
- **Integration role:** Front-door intake process that normalizes issues before engineering/review work begins.
- **Risks:** Label sprawl and inconsistent triager interpretation can reduce signal quality; closure-after-week policy may drop valid but slow-to-respond reports.
- **Study notes:** Compare status labels here with `REVIEWING.md` status labels to avoid mixing issue and PR lifecycle states.

## `sources/virtualization-containers/moby/project/PACKAGERS.md`
- **Purpose:** Guidance for downstream distributors packaging Docker/Moby components.
- **Important symbols/config:** Package naming preference (`docker`, `docker-engine`, `docker.io`); build entrypoint `./hack/make.sh`; `DOCKER_BUILDTAGS` options (`exclude_graphdriver_btrfs`, `exclude_graphdriver_zfs`); explicit “do not strip binaries” rule; runtime dependency minimums (containerd, iptables, e2fsprogs, xfsprogs, xz, etc.).
- **Dependencies:** Tied to `Dockerfile`, vendored `./vendor`, `go.mod`, kernel config checker `contrib/check-config.sh`, init scripts in `contrib/init`.
- **Integration role:** Bridges upstream source/release artifacts to distro-specific build systems and runtime packaging decisions.
- **Risks:** Version constraints and incompatibility notes can become stale; typo (“non-exhuastive”) suggests doc age/maintenance debt; distro policy conflicts with anti-stripping guidance can cause broken binaries if ignored.
- **Study notes:** Validate dependency versions against current release branches/tags in `BRANCHES-AND-TAGS.md` when doing packaging research.

## `sources/virtualization-containers/moby/project/PATCH-RELEASES.md`
- **Purpose:** Minimal policy for when patch releases come from `master` vs release branch, plus backport criteria.
- **Important symbols/config:** Backport gate: bugfix/small improvement only, no major features, no breakage; PR label pattern `process/cherry-pick/<BRANCH_NAME>`.
- **Dependencies:** Explicitly depends on branch model in `BRANCHES-AND-TAGS.md` and label mechanics described in review workflows.
- **Integration role:** Core release-manager checklist for assembling patch candidates and selecting backports.
- **Risks:** Concise rules leave room for subjective interpretation (“small improvement”); enforcement depends on consistent label usage.
- **Study notes:** Read together with `REVIEWING.md` process labels and milestone section for full operational flow.

## `sources/virtualization-containers/moby/project/PRINCIPLES.md`
- **Purpose:** High-level engineering philosophy for design/review decisions.
- **Important symbols/config:** Non-formal heuristics (reversibility, simplicity, portability, documentation+testing requirements, avoid deferred refactors).
- **Dependencies:** No hard technical dependency; acts as normative guidance.
- **Integration role:** Cultural guardrails that influence PR acceptance criteria and architectural direction.
- **Risks:** Marked “Work in progress,” so authority/scope may be interpreted inconsistently; principles can conflict without explicit prioritization.
- **Study notes:** Use as a lens while reading `REVIEWING.md` comments or contentious design discussions.

## `sources/virtualization-containers/moby/project/README.md`
- **Purpose:** Entry index for project process docs and core build tool.
- **Important symbols/config:** Pointers to `CONTRIBUTING.md`, `MAINTAINERS`, `PACKAGERS.md`, `RELEASE-PROCESS.md`, `ROADMAP.md`, and `hack/make.sh`.
- **Dependencies:** Purely navigational; depends on linked docs being current.
- **Integration role:** Onboarding router for contributors, maintainers, packagers, and release owners.
- **Risks:** If linked documents diverge or become outdated, this hub can direct users to inconsistent process definitions.
- **Study notes:** Start here for role-based reading order before deep-diving into workflow docs.

## `sources/virtualization-containers/moby/project/RELEASE-PROCESS.md`
- **Purpose:** Describes time-based release cadence and freeze/RC handling.
- **Important symbols/config:** 9-week cycle (6 weeks development + 3 weeks freeze); RC created at freeze start; critical fixes cherry-picked during freeze.
- **Dependencies:** References `PATCH-RELEASES.md`, `ROADMAP.md`, and `CONTRIBUTING.md`; assumes active maintainer communication channels.
- **Integration role:** Sets planning calendar for feature landing, stabilization, and coordinated release timing.
- **Risks:** Mentions multiple Docker subprojects (Compose, Kitematic, Machine, Swarm, etc.) which may not match current repo scope; wording about freeze timing (“6 weeks” vs diagram “7th week”) can be misread.
- **Study notes:** Reconcile with `BRANCHES-AND-TAGS.md` current branch policy before using this as authoritative release timing guidance.

## `sources/virtualization-containers/moby/project/REVIEWING.md`
- **Purpose:** Defines PR labeling system, state-machine workflow, escalation, and milestone practices.
- **Important symbols/config:** Status labels (`status/0-triage` through merge-ready), DCO gate (`dco/no`), process labels (`process/cherry-pick`, `process/merge-to-master`, etc.), impact labels (`impact/api`, `impact/changelog`, etc.), approval expectations (generally two maintainers).
- **Dependencies:** Depends on governance role definitions (`GOVERNANCE.md`), patch/backport process (`PATCH-RELEASES.md`), and docs split with external `docker/docs` repo.
- **Integration role:** Primary operational playbook for moving PRs from intake to merge and release bookkeeping.
- **Risks:** Label naming inconsistency appears in document (`status/4-merge` vs `status/4-ready-to-merge`); partial mismatch with issue labels and with other docs may cause workflow drift.
- **Study notes:** Build a quick label crosswalk (Issue vs PR vs Release labels) when auditing process compliance or automating triage/review tooling.

