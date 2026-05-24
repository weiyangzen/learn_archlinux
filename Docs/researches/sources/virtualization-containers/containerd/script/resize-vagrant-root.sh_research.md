# Research: sources/virtualization-containers/containerd/script/resize-vagrant-root.sh

Source group: `group-028625-b28a1e98dd56`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/script/critest.sh`

- **Purpose:** Spins up an isolated `containerd` instance and runs CRI conformance-style tests via `critest`, writing reports/logs to a caller-provided directory.
- **Key symbols/config:**
  - `report_dir=$1` output target.
  - `BDIR=$(mktemp -d -p $PWD)` temp root for `containerd` socket/state/root/config.
  - `traverse_path()` sets `go+rx` / `go+x` on path ancestors so `runc` can traverse rootfs paths during userns flows.
  - Generated `config.toml` sets `version = 2`, runtime `runtime_type = "${TEST_RUNTIME}"`, and overlayfs `slow_chown = true`.
  - `CGROUP_DRIVER=systemd` appends `SystemdCgroup = true` and adds a Ginkgo skip for OOMKilled testcase.
  - Optional test filters: `SKIP_TEST`, `FOCUS_TEST`, `EXTRA_CRITEST_OPTIONS`.
- **Dependencies:** `bash`, `sudo`, `mktemp`, `pkill`, `crictl`, `critest`, `/usr/local/bin/containerd`, working CNI config path (`/etc/cni/net.d`), and env vars such as `TEST_RUNTIME`.
- **Integration role:** CI/test harness for validating CRI behavior under specific runtime and cgroup-driver combinations without touching global containerd config.
- **Risks/fragility:**
  - Uses `pkill containerd` in cleanup, which can kill unrelated host/containerd processes.
  - Broadens directory execute/read permissions on ancestors; necessary for traversal but security-sensitive.
  - `set -u` plus direct `$CGROUP_DRIVER` references can fail if unset.
  - `mkdir -p $report_dir` is unquoted (path with spaces can break).
  - Readiness loop retries 10s then proceeds; failure is deferred to `critest`.
- **Study notes:** Examine CI job/env that sets `TEST_RUNTIME`/`CGROUP_DRIVER`, and confirm whether `pkill` scope is acceptable in shared runners.

---

### `sources/virtualization-containers/containerd/script/go-test-fuzz.sh`

- **Purpose:** Smoke-runs all Go fuzz targets for short duration (`30s`) to ensure fuzz tests are runnable (not to discover deep bugs).
- **Key symbols/config:**
  - `fuzztime=30s`.
  - `pkgs` from `git grep 'func Fuzz.*testing\.F' ...` (excluding `vendor`) to discover fuzz functions.
  - Per-discovered target: extract `pkg_path` and `fuzz_name`, then run `go test -fuzz=$fuzz_name ./$pkg_path -fuzztime=$fuzztime`.
- **Dependencies:** `git`, `grep`, `sort`, `uniq`, `go` with fuzzing support, Bash.
- **Integration role:** CI guardrail to catch broken fuzz harnesses, compile/link issues, or immediate crashes in fuzz entrypoints.
- **Risks/fragility:**
  - Discovery is regex-based text parsing; unusual formatting could be missed.
  - `go test -fuzz` invocation may still run other tests depending on Go defaults, potentially adding noise/flakiness/time.
  - No parallelization; large repos may run slowly.
- **Study notes:** If runtime grows, consider constraining non-fuzz tests explicitly and/or caching discovered targets.

---

### `sources/virtualization-containers/containerd/script/resize-vagrant-root.sh`

- **Purpose:** Expands root partition/filesystem in Vagrant/VM environments to use full disk capacity.
- **Key symbols/config:**
  - Installs `cloud-utils-growpart` via `dnf` if `growpart` missing.
  - Parses root device from `df -T /`.
  - Runs `growpart /dev/$dev $part`; treats `NOCHANGE` as non-fatal.
  - Filesystem grow paths:
    - `btrfs`: `btrfs filesystem resize max /`
    - `xfs`: `xfs_growfs -d /`
- **Dependencies:** `growpart`, `dnf` (Rocky path), `df`, `awk`, `grep`, plus filesystem-specific tools (`btrfs`, `xfs_growfs`).
- **Integration role:** Provisioning helper to prevent disk-space failures during CI/dev VM runs.
- **Risks/fragility:**
  - Device regex only matches simple `/dev/<letters><single-digit>`; likely fails for NVMe/MMC and multi-digit partitions.
  - Explicitly unsupported `/dev/mapper/*` (TODO branch).
  - Only handles `btrfs` and `xfs`; `ext4`/others fail.
  - Requires root privileges and package repo/network access when auto-installing.
- **Study notes:** Regex/device handling is the biggest portability limit; likely candidate for hardening if used beyond a narrow VM image set.

---

### `sources/virtualization-containers/containerd/script/verify-go-modules.sh`

- **Purpose:** Verifies `require`/`replace` directive consistency between root `go.mod` and a secondary module’s `go.mod`.
- **Key symbols/config:**
  - Argument: directory containing second `go.mod`.
  - Uses `go mod edit -json | jq` to load maps:
    - `map_requires_1`, `map_replaces_1` (root)
    - `map_requires_2`, `map_replaces_2` (secondary)
  - `ERRORS` counter accumulates mismatches.
  - Special-case skip for keys starting `github.com/containerd/containerd` in replace checks.
- **Dependencies:** Bash 4+ (associative arrays), `go`, `jq`.
- **Integration role:** CI consistency check for multi-module dependency alignment, especially replace directives.
- **Risks/fragility:**
  - Require comparison only checks overlapping keys; missing requires in either file are not fully enforced.
  - String-splitting via `IFS='#'` with formatted `" # "` introduces whitespace sensitivity.
  - Assumes parsed JSON sections exist; unusual module states could behave unexpectedly.
- **Study notes:** Good for drift detection in replaces; if stricter parity is needed, add explicit missing-key checks for `require` in both directions.

