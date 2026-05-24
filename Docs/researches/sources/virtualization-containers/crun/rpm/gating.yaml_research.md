# Research: sources/virtualization-containers/crun/rpm/gating.yaml

Source group: `group-029458-ac0f3697bcfb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/crun/rpm/Makefile`

- **Purpose**
  - Helper Makefile for RPM/SRPM preparation, especially Copr `make_srpm` workflows.
  - Automates minimal dependency install, tarball creation with submodules, autotools setup, and SRPM target chaining.

- **Important symbols/config**
  - `CWD := ...` resolves Makefile directory for reliable relative `cd`.
  - `SUDO_CMD` is conditionally `sudo` when not running as root.
  - Targets:
    - `srpm-dep`: installs a reduced dependency set via `dnf`.
    - `tarball-prep`: marks multiple git paths as `safe.directory` and runs `git-archive-all --force-submodules`.
    - `setup`: runs `./autogen.sh` and `./configure --disable-silent-rules`.
    - `srpm`: builds `libocispec` then `make srpm`.
  - `.ONESHELL` used so each recipe executes in one shell context.

- **Dependencies**
  - Tooling: `autoconf`, `automake`, `git`, `git-archive-all`, `libtool`, `m4`, `rpm-build`.
  - Build libs: `libcap-devel`, `libseccomp-devel`, `systemd-devel`, `json-c-devel`.

- **Integration role**
  - Bridges upstream git workspace/submodules into an SRPM-friendly tarball/build bootstrap.
  - Intentionally uses fewer configure options than spec path, to keep Copr SRPM path lightweight.

- **Risks**
  - Modifies **global** git config (`--global --add safe.directory`), which persists outside build and may accumulate entries.
  - Dependency list is explicitly incomplete for full RPM build; suitable for SRPM prep only.
  - Assumes repo/submodule layout and specific paths (`/crun`, `/crun/libocispec`, etc.).

- **Study notes**
  - Compare this SRPM-only bootstrap path against `crun.spec` full BuildRequires for mismatch-driven failures.
  - Validate whether global git config writes can be scoped or cleaned in CI contexts.

---

### `sources/virtualization-containers/crun/rpm/crun.spec`

- **Purpose**
  - RPM spec for building and packaging `crun` plus optional flavor subpackages (`krun`, `wasm`).

- **Important symbols/config**
  - Feature option globals:
    - `krun_opts`, `wasmedge_opts`, `blake3_opts` (`--enable-embedded-blake3` by default).
  - Conditional toggles:
    - `copr_build` when `copr_username` defined (also sets `Epoch: 102`).
    - `krun_support` and `wasm_support` only on `aarch64/x86_64`; further Fedora gating enables `libkrun` and `wasmedge`.
  - Version handling:
    - `Version: 0` intentionally; comments state Packit updates in build pipelines.
  - Build flow:
    - `%prep` via `%autosetup -Sgit`.
    - `%build` runs `autogen.sh`, `configure` with dynamic opts, `%make_build`.
    - `%install` removes installed libs under `%{_prefix}/lib*`.
  - Subpackages:
    - `krun` provides symlinked runtime variant with libkrun dependency.
    - `wasm` provides `%{name}-wasm` variant; Fedora gets stronger wasm dependency behavior.

- **Dependencies**
  - Core build deps include autotools, compiler, `gperf`, `libcap`, `systemd`, `json-c`, `libseccomp`, `protobuf-c`, `criu-devel`, `glibc-static`, Python tooling.
  - Optional deps: `libkrun-devel`, `wasmedge-devel`.
  - Runtime recommends `criu`, `criu-libs`; provides `oci-runtime`.

- **Integration role**
  - Central packaging contract for Fedora/RHEL/Copr/Packit pipelines.
  - Encodes distro/arch feature policy and subpackage exposure.

- **Risks**
  - `Version: 0` is pipeline-dependent; local/manual builds can break without Packit substitution.
  - Epoch usage only in Copr path may complicate NEVR comparisons across repos.
  - Feature matrix complexity (arch + distro conditionals) can create divergent behavior and test gaps.
  - `rm -rf %{buildroot}%{_prefix}/lib*` is broad; relies on install layout assumptions.

- **Study notes**
  - Track which CI lanes validate each conditional feature combination (`krun`, `wasm`, Fedora vs RHEL).
  - Verify subpackage file ownership/symlink generation originates from upstream build system as assumed.

---

### `sources/virtualization-containers/crun/rpm/gating.yaml`

- **Purpose**
  - Defines release-gating policies and required CI test cases for Fedora and RHEL flows.

- **Important symbols/config**
  - Two policy docs:
    - Fedora policy:
      - `product_versions: fedora-*`
      - `decision_contexts`: `bodhi_update_push_stable`, `bodhi_update_push_testing`
      - Required test: `fedora-ci.koji-build.tier0.functional`
    - RHEL policy:
      - `product_versions: rhel-*`
      - `decision_context: osci_compose_gate`
      - Required test: `osci.brew-build.tier0.functional`

- **Dependencies**
  - Depends on external CI systems producing named test results in Bodhi/OSCI contexts.

- **Integration role**
  - Acts as policy gate between build/update workflow and promotion decisions.
  - Couples package lifecycle to minimum tier0 functional coverage per distro family.

- **Risks**
  - Narrow single-test gating per policy may miss regressions outside tier0 scope.
  - Fedora uses plural `decision_contexts`; RHEL uses singular `decision_context` (intentional schema variance, but easy to mis-edit).
  - Test case name drift in CI would block promotion.

- **Study notes**
  - Confirm policy schema compatibility with current gating engine for both context key forms.
  - Map these gates to feature-conditional builds to ensure optional paths are still exercised.

