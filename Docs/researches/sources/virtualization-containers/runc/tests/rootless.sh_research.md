# Research: sources/virtualization-containers/runc/tests/rootless.sh

Source group: `group-037053-c7a8f67ce676`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/runc/tests/rootless.sh`

**Purpose**
- Test runner for `runc` rootless integration tests across multiple optional feature combinations.
- Executes the same test suite under every subset of enabled features (`idmap`, `cgroup`) to validate baseline behavior plus opportunistic capabilities.

**Important symbols and configuration**
- `ALL_FEATURES`: feature toggles under test; reduced to `("idmap")` when `RUNC_USE_SYSTEMD` is set.
- `ENV_LIST`: explicit env vars propagated into rootless test execution (especially needed for SSH path).
- `enable_idmap` / `disable_idmap`: manages `/etc/subuid`, `/etc/subgid`, `{newuidmap,newgidmap}` helper availability, and aux directory ownership setup.
- `enable_cgroup` / `disable_cgroup`: configures delegated writable cgroup paths for rootless user on both cgroup v2 and v1-style layouts.
- `ALL_CGROUPS`, `CGROUP_MOUNT`, `CGROUP_PATH`, `CGROUP_PIN_PID`: cgroup discovery and lifecycle state.
- `powerset()`: generates all feature combinations; test loop iterates each combo.
- `ROOTLESS_TESTPATH`: optional test path narrowing.
- `RUNC_USE_SYSTEMD`: switches execution path to `ssh rootless@localhost` (systemd user session) instead of `sudo -u rootless`.

**Dependencies**
- Host tools: `bash`, `grep`, `cut`, `sed`, `mv`, `mkdir`, `chown`, `chmod`, `rmdir`, `ssh`, `sudo`, `bats`, `readlink`, `mktemp`.
- Files/system state: `/etc/subuid`, `/etc/subgid`, `/usr/bin/newuidmap`, `/usr/bin/newgidmap`, `/proc/self/cgroup`, `/sys/fs/cgroup`.
- External scripts: `tests/integration/get-images.sh`.
- User/setup assumptions: `rootless` user and group, SSH key at `$HOME/.ssh/rootless.key`, localhost SSH reachable when systemd mode is used.

**Integration role**
- Sits as a high-level orchestration layer for rootless integration tests, preparing host state before each run and restoring/tearing down after.
- Bridges test harness and host privilege boundaries so rootless behaviors can be validated with realistic UID/GID mapping and cgroup delegation.

**Risks and fragility**
- Mutates host-global security/accounting files (`/etc/subuid`, `/etc/subgid`) and system binaries by rename; interruption can leave inconsistent state.
- Uses `set -e` plus direct filesystem/process operations; partial cleanup is possible if killed unexpectedly.
- Hardcoded assumptions (`rootless` account/group, mapping sizes, UID math around `1000` container ID).
- Uses `kill -9` for cgroup pin process; abrupt termination is intentional but forceful.
- Powerset scaling is exponential (`O(2^n)`), so adding features can quickly increase runtime.
- Some cgroup operations tolerate failure (`|| true`), which can mask environment-specific setup issues.

**Study notes**
- This script is a good reference for practical rootless test-environment bootstrapping (UID/GID maps + cgroup delegation).
- The systemd-vs-sudo split demonstrates why SSH env forwarding is manually reconstructed.
- cgroup v2 delegation comments align with kernel delegation rules and known systemd cleanup behavior (pinned process workaround).

