# Research: sources/virtualization-containers/containerd/docs/cri/registry.md

Source group: `group-028433-d96865fec1b8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/containerd/docs/cri/registry.md`

- **Purpose:** Explains how to configure container image registry behavior for containerd’s CRI plugin, with version-specific paths for containerd 1.x vs 2.x, plus auth setup and a GCR service-account example.
- **Important symbols/configuration:**
  - `config_path` under:
    - containerd 2.x: `[plugins."io.containerd.cri.v1.images".registry]`
    - containerd 1.x: `[plugins."io.containerd.grpc.v1.cri".registry]`
  - Default cert search path fallback: `/etc/containerd/certs.d:/etc/docker/certs.d`.
  - Deprecated-but-documented keys: `registry.mirrors`, `registry.configs`, and especially `registry.configs.*.auth` (still supported in 1.x/LTS, but marked deprecated).
  - Config version markers: `version = 3` (2.x examples), `version = 2` (1.x examples).
  - Precedence rule: CRI-passed auth from Kubernetes overrides host config auth.
- **Dependencies/external systems:**
  - containerd service and CRI plugin.
  - Kubernetes CRI callers (for runtime-provided auth).
  - Docker-compatible cert layout.
  - GCR/GCP flow in example (`docker login/push`, service account JSON key, `jq`, `crictl`).
- **Integration role:** This is an operator-facing bridge between containerd runtime config, registry trust/auth material, and Kubernetes image-pull behavior.
- **Risks/caveats:**
  - Doc mixes “deprecated” notice with mirror/config examples later, which can confuse migration decisions.
  - Storing plaintext-ish auth in `config.toml` is explicitly a temporary compromise; secret-management plugin is not yet described here.
  - Wrong plugin path (1.x vs 2.x) or wrong config version can silently break pulls.
  - Requires containerd restart after edits; missed restart leads to stale behavior.
- **Study notes:**
  - Focus on migration path: old inline registry settings -> `config_path`-based host configs.
  - Track exact precedence chain for troubleshooting auth failures (Kubernetes CRI auth first, local fallback second).
  - Keep version mapping handy when reading other CRI docs, since plugin namespaces changed between major versions.

## `sources/virtualization-containers/containerd/docs/cri/testing.md`

- **Purpose:** Minimal contributor test checklist for CRI plugin changes before PR submission.
- **Important symbols/configuration:**
  - Build prerequisite pointer: `../../BUILDING.md`.
  - CRI integration test entrypoint: `make cri-integration`.
  - Scoped test execution: `FOCUS=<TEST_NAME> make cri-integration` (example `TestContainerListStats`).
  - CRI validation workflow requires running local containerd with debug logging: `containerd -l debug`.
  - Node e2e trigger via PR comments: `/test all`, `/test pull-containerd-node-e2e`.
- **Dependencies/external systems:**
  - Local dev toolchain (Go, git, repo checkout).
  - `kubernetes-sigs/cri-tools` validation framework and its install steps.
  - Kubernetes/prow CI infrastructure for node e2e on PRs.
- **Integration role:** Serves as process glue between local runtime testing (unit/integration/validation) and upstream Kubernetes CI conformance checks.
- **Risks/caveats:**
  - No explicit pass/fail criteria or required subsets; relies on contributor judgment.
  - Heavy dependence on external docs/infra links; link drift can degrade usability.
  - Node e2e appears PR-comment-driven rather than locally reproducible from this doc, which may slow debugging.
- **Study notes:**
  - Treat this as a routing doc, not a full test spec.
  - Pair it with referenced CRI-tools validation docs for exact env and command details.
  - For research continuity, map which regressions are usually caught by `cri-integration` vs CRI validation vs node e2e.

