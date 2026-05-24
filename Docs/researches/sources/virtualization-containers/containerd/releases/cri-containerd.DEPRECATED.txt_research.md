# Research: sources/virtualization-containers/containerd/releases/cri-containerd.DEPRECATED.txt

Source group: `group-028624-cdb4f9a189a3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/containerd/releases/README.md`
- **Purpose:** Canonical release runbook for containerd maintainers (prepare notes, tag, publish, branch/labels/milestones, downstream updates).
- **Important symbols/config:** CI gates (`containerd-build-1.x`, GitHub Actions `ci.yml`), release template files under `releases/`, `version/version.go`, `RELEASES.md`, `.mailmap`, signed tag format `vx.y.z[-rc.n]`, `release-tool` invocation.
- **Dependencies:** `release-tool`, GitHub Actions release pipeline, Testgrid, containerd.io `config.toml`, Kubernetes test-infra.
- **Integration role:** Connects source repo release mechanics with website, ecosystem CI, and comms channels.
- **Risks:** Bad/partial tag push triggers broken release artifacts; stale `.mailmap` duplicates contributors; forgetting api replace cleanup or release branch/labels causes process drift.
- **Study notes:** Treat as operational contract; map each step to automation opportunities/checklists.

## `sources/virtualization-containers/containerd/releases/cri-containerd.DEPRECATED.txt`
- **Purpose:** Deprecation notice for `cri-containerd-(cni-)` bundled tarballs.
- **Important symbols/config:** Explicitly states deprecated since 1.6, removed in 2.0; points to separate install sources (`containerd`, `runc`, `CNI plugins`).
- **Dependencies:** External projects/releases (`opencontainers/runc`, `containernetworking/plugins`).
- **Integration role:** User-facing migration guidance away from legacy bundled packaging.
- **Risks:** Users relying on old bundles may break on 2.0 transition.
- **Study notes:** Aligns with v1.6/v1.7 release notes and 2.x postface packaging guidance.

## `sources/virtualization-containers/containerd/releases/v1.0.0.toml`
- **Purpose:** Release-tool template for 1.0.0 final release.
- **Important symbols/config:** `commit="HEAD"`, `previous="v1.0.0-rc.0"`, `pre_release=false`, long `preface`, empty `[notes]` and `[breaking]`.
- **Dependencies:** `release-tool` TOML schema; links to API docs/getting-started/README.
- **Integration role:** Seeds generated GitHub tag/release notes.
- **Risks:** Historical references (Docker/K8s/cri-containerd) can age; typo/duplication exists in prose (“designed for use designed for use”).
- **Study notes:** Baseline format for early release templates; compare with later addition of dependency controls.

## `sources/virtualization-containers/containerd/releases/v1.1.0.toml`
- **Purpose:** 1.1 release notes template emphasizing CRI integration.
- **Important symbols/config:** `previous="v1.0.0"`, `pre_release=true` (notable for a `v1.1.0` file), extensive CRI/Kubernetes compatibility and migration notes.
- **Dependencies:** Heavy cross-links to `containerd/cri` docs, Kubernetes docs, benchmarks/prow.
- **Integration role:** Documents shift from external `cri-containerd` daemon to built-in CRI plugin.
- **Risks:** `pre_release=true` may be intentional historical state or config oddity; compatibility statements are version-bound.
- **Study notes:** Key milestone for CRI becoming first-class in containerd narrative.

## `sources/virtualization-containers/containerd/releases/v1.2.0.toml`
- **Purpose:** 1.2 release template covering runtime v2, CRI updates, proxy plugins.
- **Important symbols/config:** `match_deps` regex introduced; `rename_deps.ttrpc` mapping old/new module path; CRI config keys (`stream_server_address`, runtime options).
- **Dependencies:** containerd/cri docs, Kubernetes runtime class docs, plugin docs.
- **Integration role:** Expands release-tool dependency-changelog behavior and migration hints.
- **Risks:** Deprecated/untrusted runtime path and transitional CRI knobs can confuse operators.
- **Study notes:** First file here showing explicit dependency rename handling for release diffs.

## `sources/virtualization-containers/containerd/releases/v1.3.0.toml`
- **Purpose:** 1.3 template summarizing runtime/snapshot/plugin/client/API/CRI changes.
- **Important symbols/config:** `match_deps`, CRI configuration transitions (`default_runtime` deprecation, registry config evolution), many feature/deprecation bullets.
- **Dependencies:** containerd and containerd/cri PR/issue references.
- **Integration role:** Release communication bridge across core + CRI ecosystem evolution.
- **Risks:** Dense deprecation list increases upgrade misconfiguration risk.
- **Study notes:** Good source for tracing config key migrations that continue into 1.4/1.5.

## `sources/virtualization-containers/containerd/releases/v1.4.0.toml`
- **Purpose:** 1.4 template highlighting cgroups v2, SELinux, lazy-pull snapshotters, Windows CRI progress.
- **Important symbols/config:** Runtime deprecation of `io.containerd.runtime.v1.*` and `io.containerd.runc.v1`; CRI defaults moving to `io.containerd.runc.v2`.
- **Dependencies:** Core + CRI PR references; stargz snapshotter ecosystem.
- **Integration role:** Consolidates major platform/support expansion while keeping API additions minimal.
- **Risks:** Runtime deprecations + default changes can affect production nodes if configs are pinned.
- **Study notes:** Important transition point before CRI codebase merge in 1.5.

## `sources/virtualization-containers/containerd/releases/v1.5.0.toml`
- **Purpose:** 1.5 template focused on project restructuring and module/runtime maturity.
- **Important symbols/config:** CRI merged into main repo, Go modules switch, new `registry.config_path`, deprecation of `registry.mirrors/configs`, config `version=2` recommendation.
- **Dependencies:** Internal import path migration (`github.com/containerd/cri` -> `github.com/containerd/containerd/pkg/cri`), registry host dir layout.
- **Integration role:** Key internal architecture milestone affecting contributors/integrators.
- **Risks:** Breaking downstream imports/build pipelines; overlapping old/new registry configs are mutually constrained.
- **Study notes:** Critical file for anyone maintaining containerd client libraries or CRI-adjacent tooling.

## `sources/virtualization-containers/containerd/releases/v1.6.0.toml`
- **Purpose:** 1.6 template with runtime/CRI/Windows/other enhancements and bundle deprecation warning.
- **Important symbols/config:** CRI v1 + v1alpha parallel support, cgroups v2 unified resources, swap config, tar bundle deprecation block.
- **Dependencies:** runc 1.1.0, devmapper/xfs, TLS auth for gRPC.
- **Integration role:** Stabilization release plus explicit packaging transition messaging.
- **Risks:** Users on distro-incompatible dynamic runc from old bundles; mixed CRI API version usage.
- **Study notes:** Direct precursor to `cri-containerd` bundle removal in 2.0.

## `sources/virtualization-containers/containerd/releases/v1.7.0.toml`
- **Purpose:** 1.7 template (last 1.x major) preparing path to 2.0.
- **Important symbols/config:** Experimental Sandbox API, Transfer Service, gRPC shim support, NRI updates, CRI v1alpha2 deprecation, `postface` download guidance including deprecated bundles.
- **Dependencies:** containerd/ttrpc streaming, NRI project, Kubernetes CRI version expectations.
- **Integration role:** Bridges stable 1.x guarantees with forthcoming 2.0 removals/refactors.
- **Risks:** Experimental features may be adopted prematurely; deprecation deadlines require upgrade planning.
- **Study notes:** High-value roadmap artifact for understanding 2.0 design intent.

## `sources/virtualization-containers/containerd/releases/v2.0.0.toml`
- **Purpose:** 2.0 major release template focused on stable upgrade from 1.x and deprecated feature removal.
- **Important symbols/config:** `ignore_deps=["github.com/containerd/containerd"]`, `override_deps.*.previous` pins, `postface` removes deprecated CRI bundle options.
- **Dependencies:** Split containerd subprojects (`log`, `plugin`, `platforms`, `errdefs`) with explicit previous commit overrides.
- **Integration role:** Defines dependency diff boundaries in first 2.x release.
- **Risks:** Incorrect override pins can skew generated dependency changelog accuracy.
- **Study notes:** First template with explicit per-module previous commit overrides; useful for monorepo split tracking.

## `sources/virtualization-containers/containerd/releases/v2.1.0.toml`
- **Purpose:** 2.1 minor release template introducing time-based release messaging.
- **Important symbols/config:** `previous="v2.0.0"`, glibc baseline in postface updated to 2.35 (Ubuntu 22.04).
- **Dependencies:** Same external install guidance (`runc`, `CNI plugins`).
- **Integration role:** Establishes 2.x cadence and packaging/runtime baseline communication.
- **Risks:** Preface has typo (“released”/“harderened”), indicating minimal editorial polish checks.
- **Study notes:** Watch for ABI/runtime baseline changes communicated only in postface.

## `sources/virtualization-containers/containerd/releases/v2.2.0.toml`
- **Purpose:** 2.2 minor release template continuing time-based release framing.
- **Important symbols/config:** `previous="v2.1.0"`, unchanged postface download/install guidance.
- **Dependencies:** Same release-tool metadata pattern as 2.1.
- **Integration role:** Lightweight incremental template with stable messaging structure.
- **Risks:** Sparse preface may under-communicate impactful changes unless changelog generation is strong.
- **Study notes:** Suggests increasing reliance on autogenerated changelog vs handcrafted narrative.

## `sources/virtualization-containers/containerd/releases/v2.3.0.toml`
- **Purpose:** 2.3 template defining cadence alignment with Kubernetes and first annual LTS model.
- **Important symbols/config:** `previous="v2.2.0"`, explicit cadence (`~4 months`), LTS support horizon (`at least two years`), sequential LTS upgrade promise example (`1.7 -> 2.3`).
- **Dependencies:** Process-level dependency on Kubernetes release schedule.
- **Integration role:** Strategic policy document embedded in release notes template.
- **Risks:** Support/upgrade guarantees become operational commitments; requires validation coverage to match claims.
- **Study notes:** Key governance/release-engineering shift; useful anchor for support matrix docs and CI planning.

