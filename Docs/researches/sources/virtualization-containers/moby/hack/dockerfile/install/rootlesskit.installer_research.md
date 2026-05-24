# Research: sources/virtualization-containers/moby/hack/dockerfile/install/rootlesskit.installer

Source group: `group-032685-e4a2b432914e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/hack/dockerfile/install/install.sh`

**Purpose**
- Generic installer entrypoint for Moby’s `hack/dockerfile/install` tooling.
- Sets up build environment, dispatches to a per-binary `*.installer` script, and runs `install_<bin>`.

**Important symbols / configuration**
- `TMP_GOPATH`: optional externally provided GOPATH; if unset, script creates a temp GOPATH via `mktemp -d`.
- `RM_GOPATH`: flag set when temp GOPATH is created (not consumed in this file; likely intended for cleanup logic elsewhere or legacy).
- `PREFIX` (default `/usr/local/bin`): install destination consumed by installer scripts.
- `GO_BUILDMODE`: set to `-buildmode=pie` on most arches; cleared on `mips*`/`ppc64` due to unsupported PIE.
- `bin=$1`: installer target name; script sources `${dir}/${bin}.installer` and calls `install_${bin}`.

**Dependencies**
- Tooling: `bash`, `go` (`go env GOARCH`, `go install` in child scripts), `mktemp`.
- Filesystem dependency: matching installer file in same directory (`${bin}.installer`).

**Integration role**
- Central dispatcher used by Dockerfile/build pipeline scripts to install specific helper binaries in a consistent way.
- Exports shared env (`GOPATH`, `PREFIX`, `GO_BUILDMODE`) so child installers can be thin wrappers.

**Risks / edge cases**
- Uses `set -e -x`: fails fast but logs all commands/expanded args (can expose env-sensitive values if present).
- `dirname $0` is unquoted; unusual paths with spaces could break path resolution.
- No cleanup of temp GOPATH in this file despite `RM_GOPATH` tracking.
- Dynamic function call `install_${bin}` assumes trusted `bin` input and compatible function definition.

**Study notes**
- Check callers for GOPATH cleanup behavior and trusted `bin` values.
- Verify architecture list for PIE exceptions is still current with supported Go toolchains.

---

## `sources/virtualization-containers/moby/hack/dockerfile/install/rootlesskit.installer`

**Purpose**
- Installs `rootlesskit` binary from source using `go install`, with optional dynamic-linking mode.

**Important symbols / configuration**
- `ROOTLESSKIT_VERSION` default: `v3.0.0` (comment says updates should stay aligned with `go.mod` and Dockerfile).
- `install_rootlesskit` modes:
  - default (`""`): sets `CGO_ENABLED=0` and installs.
  - `"dynamic"`: routes through `install_rootlesskit_dynamic`.
- `install_rootlesskit_dynamic`:
  - sets `ROOTLESSKIT_LDFLAGS="-linkmode=external"`,
  - sets `BUILD_MODE=${GO_BUILDMODE}` (from parent script),
  - invokes shared installer.
- `_install_rootlesskit` executes:
  - `GOBIN="${PREFIX}" go install ${BUILD_MODE} -ldflags="$ROOTLESSKIT_LDFLAGS" github.com/rootless-containers/rootlesskit/v3/cmd/rootlesskit@${ROOTLESSKIT_VERSION}`

**Dependencies**
- Go toolchain with module-aware `go install pkg@version`.
- Parent environment from `install.sh`: `PREFIX`, `GO_BUILDMODE`.
- Network/module fetch for `github.com/rootless-containers/rootlesskit/v3`.

**Integration role**
- Provides install target for rootless container support tooling in Moby build images.
- Encodes static/default vs dynamic build behavior for compatibility needs.

**Risks / edge cases**
- Dynamic mode depends on external linker availability/toolchain correctness.
- Relies on externally set `GO_BUILDMODE`; behavior differs by architecture from dispatcher.
- Version pin drift risk despite comment (needs synchronized updates across multiple files).

**Study notes**
- Confirm whether produced binary is expected to be fully static in default mode (`CGO_ENABLED=0`) for target runtime.
- Validate that dynamic mode is actually used in current Dockerfile paths and why.

---

## `sources/virtualization-containers/moby/hack/dockerfile/install/tini.installer`

**Purpose**
- Builds and installs `tini` as `docker-init`, used for Docker `--init` container startup behavior.

**Important symbols / configuration**
- `TINI_VERSION` default: `v0.19.0`.
- Build flow:
  1. `git clone https://github.com/krallin/tini.git "$GOPATH/tini"`
  2. `git checkout -q "$TINI_VERSION"`
  3. `cmake -DCMAKE_POLICY_VERSION_MINIMUM=3.5 .`
  4. `make tini-static`
  5. install as `${PREFIX}/docker-init`
- Explicit CMake compatibility workaround for CMake 4.x policy handling; marked removable after upstream PR release.

**Dependencies**
- `git`, `cmake`, `make`, C toolchain.
- Network access to GitHub repository.
- Writable `GOPATH` and `PREFIX`.

**Integration role**
- Supplies Docker’s init binary (`docker-init`) in build/install images.
- Handles source build rather than prebuilt artifact, preserving controlled version pinning.

**Risks / edge cases**
- Build depends on upstream repository layout/targets (`tini-static`) remaining stable.
- CMake policy workaround is temporary; may fail if upstream or toolchain changes further.
- Clone into fixed path `$GOPATH/tini` can conflict if directory already exists from prior runs.

**Study notes**
- Track upstream tini release containing the referenced PR to remove workaround safely.
- Confirm expected binary properties of `tini-static` on all target architectures/toolchains.

