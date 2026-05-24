# Research: sources/virtualization-containers/containerd/contrib/Dockerfile.test

Source group: `group-028348-418f5b677909`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/containerd/contrib/Dockerfile.test`

**Purpose**
Builds multi-stage test images to run containerd test suites inside containers (integration, CRI integration, critest, and rootless UserNS variants), including optional custom `runc` versioning.

**Important symbols / configuration**
- Build args: `GOLANG_VERSION`, `GOLANG_IMAGE`, `RUNC_VERSION`, `GOPROXY`, `DESTDIR`.
- Public test targets: `integration`, `cri-integration`, `critest`, `cri-in-userns`, `cri-in-userns-systemd`.
- Runtime env toggles:
  - `CONTAINERD_RUNTIME="io.containerd.runc.v2"`
  - `TEST_RUNTIME="io.containerd.runc.v2"`
  - `IS_SYSTEMD_CGROUP=true|false`
  - `GITHUB_WORKSPACE=""` (explicit for scripts)
- Entrypoints:
  - `docker-entrypoint.sh` for cgroup v2 nesting/rootless prep.
  - `critest.sh` in systemd userns stage.
- Volumes:
  - `/tmp`, `/var/lib`, and in `critest` `/go/src/github.com/containerd/containerd` to satisfy test mount/delete behavior.
- Build tags for binaries: `no_btrfs no_devmapper`.

**Dependencies**
- Apt packages: `libseccomp-dev`, `btrfs-progs`, `xfsprogs`, `lsof`, `sudo`, `iptables`, `systemd`, `sysvinit-core`.
- Repo scripts: `install-runc`, `install-cni`, `install-critools`, `install-failpoint-binaries`, version files under `script/setup/`.
- Test configs/scripts under `contrib/Dockerfile.test.d/*`.

**Integration role**
Acts as the reproducible containerized test harness for containerd CI/dev workflows, especially for privileged runtime and CRI behavior under standard and rootless/userns conditions.

**Risks**
- Requires `--privileged` and specific host capabilities (cgroup v2 delegation for rootless modes), so failures can be environment-driven.
- Intentional test skips in UserNS modes may hide regressions in sysctl/apparmor/privilege-escalation behavior.
- `install-failpoint-binaries` note indicates stage-coupling/DESTDIR limitations.
- Systemd-in-container behavior is brittle across runtimes.

**Study notes**
- Read this as a matrix: base toolchain stages (`runc`, `cni`, `critools`) feed test stages.
- Rootless paths are explicitly treated as separate compliance envelopes, not parity with privileged baseline.
- Comments document expected host/runtime flags; they are operational requirements, not optional hints.

---

## `sources/virtualization-containers/containerd/contrib/README.md`

**Purpose**
Defines `contrib` scope: non-core but useful containerd-adjacent packages/tools, often platform-dependent.

**Important symbols / configuration**
- Conceptual boundaries only; no executable config.
- Examples called out: AppArmor, SELinux, packaging/build tooling.

**Dependencies**
- Organizational dependency on core containerd: `contrib` complements core, but is not guaranteed part of core test guarantees.

**Integration role**
Serves as policy/documentation guardrail for what belongs in `contrib`, signaling reduced stability/testing assumptions versus core paths.

**Risks**
- Explicitly warns code here may not be covered by normal core test pipeline; downstream packagers/users may over-assume quality parity.

**Study notes**
- Treat `contrib` artifacts as “best-effort ecosystem support” unless specific CI coverage is verified elsewhere.
- Useful when triaging bugs: location under `contrib` implies looser compatibility/testing contract.

---

## `sources/virtualization-containers/containerd/contrib/v2-migrate.sh`

**Purpose**
Bulk migration script for Go imports during containerd v2 module transition, including package relocations and repository split-outs.

**Important symbols / configuration**
- Iterates all `*.go` excluding `./vendor/`.
- Core migration flow per file:
  1. Rewrite `github.com/containerd/containerd...` to `/v2` (excluding existing `/v2` and `/api` cases via regex negative lookahead).
  2. Apply large ordered set of Perl substitution rules mapping old paths to new `core/`, `plugins/`, `pkg/`, `internal/`, `cmd/`, and `api` locations.
  3. Rewrite split repos (`containerd/platforms`, `containerd/errdefs`, `containerd/plugin`, `moby/sys/user/userns`).
  4. Run `gofmt -s -w`.
- Special alias injection:
  - Bare import of `/v2` becomes `containerd "…/v2/client"`.

**Dependencies**
- Shell tooling: `find`, `grep`, `perl`, `gofmt`.
- Assumes Go toolchain present and consistent formatting expectations.

**Integration role**
One-shot/refactor utility for maintainers to mechanically update large codebases to new import topology before compile/test cleanup.

**Risks**
- Regex-based rewriting can mis-handle edge cases (string literals/comments/import formatting variants).
- Order-sensitive substitutions: earlier broad matches can affect later specific rules.
- In-place edits are destructive if run on uncommitted code without backup/branching.
- Performance/noise on very large trees; every Go file gets rewritten/formatted.

**Study notes**
- This is migration automation, not runtime logic; correctness must be validated by `go test`/build after execution.
- Rule list doubles as an import-mapping reference for manual fixes when automatic rewrite misses cases.
- The explicit `vendor` exclusion avoids third-party corruption, which is a key safety boundary.

