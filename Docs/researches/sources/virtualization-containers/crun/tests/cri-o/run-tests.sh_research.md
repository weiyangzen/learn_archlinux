# Research: sources/virtualization-containers/crun/tests/cri-o/run-tests.sh

Source group: `group-029475-4572980d114b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/crun/tests/cri-o/Dockerfile`

**Purpose**
- Builds a Fedora-based CI/test image that compiles CRI-O plus supporting test tooling, then runs a custom entrypoint for CRI-O integration tests against `crun`.

**Important symbols/configuration**
- `ENV GOPATH=/root/go`
- `ENV PATH=/usr/bin:/usr/sbin:/root/go/bin:/usr/local/bin::/usr/local/sbin` (note the double `::`)
- Installs a large native/runtime toolchain via `dnf` (compiler stack, container/network tools, bats, CRIU libs, etc.).
- Replaces distro Go by removing `golang` and manually installing `go1.19.4` from Google tarball.
- Clones/builds:
  - `cri-o` (`make all test-binaries`)
  - CNI plugins (`./build_linux.sh`, copied to `/opt/cni/bin`)
  - `cri-tools` (`crictl` copied to `/usr/local/bin`)
- `COPY run-tests.sh /usr/local/bin`
- `WORKDIR /root/go/src/github.com/cri-o/cri-o`
- `ENTRYPOINT /usr/local/bin/run-tests.sh`

**Dependencies**
- External package repos (`dnf`, `builddep`) and GitHub network access.
- Go toolchain tarball URL availability.
- Upstream build scripts for CRI-O/CNI/cri-tools remaining compatible with pinned Go version and Fedora latest.

**Integration role**
- Serves as the reproducible test environment for `tests/cri-o/run-tests.sh`.
- Prepares CRI-O source tree and binaries so runtime substitution (`crun` as `runc`) and BATS tests can execute in-container.

**Risks**
- `fedora:latest` is non-deterministic; package updates can break builds over time.
- Unpinned git clones can introduce sudden regressions.
- Manual Go pin (`1.19.4`) may drift from upstream minimum requirements.
- Use of `sudo` inside container build is unusual and may fail if image changes sudo behavior.
- PATH contains `::`, potentially introducing empty path element behavior differences.

**Study notes**
- If reproducing failures, first record exact image digest and upstream commit SHAs at build time.
- Consider pinning Fedora tag, repository commits, and checksumming Go tarball for stronger reproducibility.

---

## `sources/virtualization-containers/crun/tests/cri-o/run-tests.sh`

**Purpose**
- Root-only orchestration script that builds/installs local `crun`, forces CRI-O tests to use it as `runc`, rewrites/skips incompatible tests, then executes CRI-O’s BATS runner.

**Important symbols/configuration**
- Root guard: exits unless `id -u == 0`.
- `set -e` for fail-fast execution.
- In `/crun`:
  - marks git safe directory
  - cleans tree (`git clean -fdx`)
  - builds with `./configure --enable-embedded-blake3 CFLAGS='-Wall -Wextra -Werror' --prefix=/usr`
  - `make && make install`
- Runtime override:
  - removes existing `runc` binaries
  - symlinks `/usr/bin/crun -> /usr/bin/runc`
- Deletes `/usr/bin/journalctl` (test-environment behavior forcing).
- Exports:
  - `CONTAINER_CGROUP_MANAGER=cgroupfs`
  - `RUNTIME_BINARY_PATH=/usr/bin/crun`
  - `CONTAINER_CONMON_CGROUP=pod`
  - `JOBS=2`
- Mass `sed` edits:
  - strip `.slice` from JSON test data
  - inject `skip` into many named BATS tests
  - skip all `irqbalance` tests
- Removes selected test files before run.
- Executes `test/test_runner.sh`.

**Dependencies**
- Assumes `/crun` source is mounted/populated.
- Requires autotools toolchain and CRI-O test assets already present (from Dockerfile build).
- Depends on GNU utilities (`sed`, `rm`, `ln`, `git`, `make`) and BATS-based CRI-O test harness.

**Integration role**
- Adapts upstream CRI-O tests to this environment (`cgroupfs`, no systemd/journalctl assumptions, runtime aliasing) so `crun` can be validated using CRI-O’s suite.

**Risks**
- `git clean -fdx` is destructive in `/crun`; unsafe for uncommitted work.
- Mutates upstream tests in place, so failures may be masked by broad skips.
- Name-based `sed` patching is fragile if upstream test titles change.
- Removing `journalctl` and test files changes coverage semantics significantly.
- Forcing `crun` as `runc` can hide runtime-selection bugs specific to native config paths.

**Study notes**
- Treat this as an environment-specific compatibility harness, not a pure upstream conformance run.
- Track skipped/removed tests explicitly over time to prevent silent coverage erosion.
- Prefer declarative skip lists/config where possible to reduce brittle text rewriting.

