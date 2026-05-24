# Research: sources/virtualization-containers/libvirt/ci/cirrus/freebsd-15.vars

Source group: `group-029530-53eb3ec91862`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/ci/cirrus/build.yml`

**Purpose**
Defines the Cirrus CI build task flow (install, clone, build/test) using placeholder tokens (`@...@`) that are substituted per target platform/image.

**Important symbols/configuration**
- VM selector keys: `@CIRRUS_VM_INSTANCE_TYPE@`, `@CIRRUS_VM_IMAGE_SELECTOR@`, `@CIRRUS_VM_IMAGE_NAME@`.
- CI env passthrough: `CI_REPOSITORY_URL`, `CI_COMMIT_REF_NAME`, `CI_MERGE_REQUEST_REF_PATH`, `CI_COMMIT_SHA`.
- Tool/path injection: `PATH`, `PKG_CONFIG_PATH`, `PYTHON`, `MAKE`.
- Test verbosity: `VIR_TEST_VERBOSE=1`, `VIR_TEST_DEBUG=1`.
- `install_script`: update/upgrade/install via templated package manager commands; optional pip install with `--break-system-packages`.
- `clone_script`: shallow clone + fetch MR/branch ref + hard reset to exact commit SHA.
- `build_script`: Meson setup (special-case Darwin with `--optimization 0`), `meson dist`, compile, then tests excluding `syntax-check`; on failure prints macOS crash reports.

**Dependencies**
- Git, Meson, compiler toolchain, Python/pip, package manager commands injected by vars/manifests.
- Depends on platform-specific variable files for concrete binaries and package names.

**Integration role**
Central executable CI template consumed after variable substitution from generated `.vars` files and manifest tooling (`lcitool` flow implied by other files).

**Risks**
- `git reset --hard` is destructive inside workspace (fine for CI, risky if reused elsewhere).
- `--break-system-packages` can mask packaging conflicts.
- Darwin-only `--optimization 0` may hide optimization-related regressions.
- Test command excludes `syntax-check`, so style/static gates may be handled elsewhere or skipped.

**Study notes**
- Trace where `@...@` substitutions happen (likely lcitool/manifest pipeline).
- Confirm whether syntax-check suite runs in a separate job.
- Validate crash-log path handling on non-macOS agents (currently in failure fallback command).

---

### `sources/virtualization-containers/libvirt/ci/cirrus/freebsd-14.vars`

**Purpose**
Auto-generated FreeBSD 14 variable set supplying concrete tool paths, package manager, and dependency package list for the generic Cirrus template.

**Important symbols/configuration**
- Build tools pinned to `/usr/local/bin`: `ccache`, `gmake`, `ninja`, `python3`, `pip`.
- Package manager: `PACKAGING_COMMAND='pkg'`.
- `PKGS` includes core build/test deps: Meson/Ninja, GLib, libxml2/libxslt, libssh/libssh2, gnutls, qemu, Python lint/test tools (`py311-*`), etc.
- `PYPI_PKGS=''` (no extra pip-layer Python deps).

**Dependencies**
- FreeBSD ports/pkg ecosystem, Python 3.11 package naming (`py311-*`), qemu and virtualization-adjacent libs.

**Integration role**
Feeds `build.yml` placeholders for FreeBSD 14 jobs; keeps platform-specific package resolution out of shared CI logic.

**Risks**
- Auto-generated file: manual edits will be overwritten.
- Tight coupling to package names (`py311-*`) can break with repo/package transitions.
- Missing pip extras means all needed Python tooling must remain in `pkg` set.

**Study notes**
- Compare with manifest source (`ci/manifest.yml`) when package drift occurs.
- Verify whether `python3` default aligns with `py311-*` package ABI expectations.

---

### `sources/virtualization-containers/libvirt/ci/cirrus/freebsd-15.vars`

**Purpose**
Auto-generated FreeBSD 15 variable set; currently mirrors FreeBSD 14 tool/package selections.

**Important symbols/configuration**
- Same tool paths and manager strategy as FreeBSD 14 (`pkg`, `/usr/local/bin/*`).
- Same `PKGS` list and empty `PYPI_PKGS`.

**Dependencies**
- Same dependency surface as FreeBSD 14; relies on FreeBSD 15 repos exposing identical names/versions compatible with this list.

**Integration role**
Provides version-specific target variables so CI can matrix across FreeBSD releases without duplicating build logic.

**Risks**
- Identical package list across OS major versions may conceal subtle ABI/toolchain differences until runtime.
- Generated artifact risk same as above (source-of-truth is manifest tooling).

**Study notes**
- Watch for future divergence between FreeBSD 14/15 in package naming or Python default tracks.
- Useful diff target when investigating release-specific CI failures.

---

### `sources/virtualization-containers/libvirt/ci/cirrus/macos-14.vars`

**Purpose**
Auto-generated macOS 14 variable set for Cirrus builds, using Homebrew-based toolchain paths and package set.

**Important symbols/configuration**
- Homebrew prefix tools: `/opt/homebrew/bin/*` (`ccache`, `gmake`, `ninja`, `python3`, `pip3`).
- Package manager: `PACKAGING_COMMAND='brew'`.
- `PKGS` uses brew formula names (e.g., `gnu-sed`, `pkg-config`, `python-setuptools`, `qemu`).
- `PYPI_PKGS='pytest'` adds pip-installed pytest on top of brew packages.

**Dependencies**
- Homebrew availability and formula consistency on macOS 14 ARM-style prefix.
- Mixed dependency sources: brew + pip.

**Integration role**
Supplies macOS-specific command/package substitutions for the shared `build.yml`, including Python test dependency split (brew + pip).

**Risks**
- Mixed package provenance (brew + pip) can cause interpreter/site-packages mismatches.
- Homebrew formula changes/renames can break install step quickly.
- `pytest` from pip while other Python tools from brew may introduce version skew.

**Study notes**
- Check whether `pytest` could be moved to brew for consistency, or document why pip is required.
- Confirm Cirrus macOS image architecture matches `/opt/homebrew` assumption.

