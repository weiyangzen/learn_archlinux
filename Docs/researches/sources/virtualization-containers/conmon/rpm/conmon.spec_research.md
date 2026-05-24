# Research: sources/virtualization-containers/conmon/rpm/conmon.spec

Source group: `group-028273-48917d3439af`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/conmon/rpm/conmon.spec`

- **Purpose**: RPM spec for building and packaging `conmon` (OCI container runtime monitor) from upstream GitHub tarballs (`v%{version}.tar.gz`), with optional manpage docs and distro-conditional behavior.
- **Important symbols/configuration**:
- `%global with_debug 1`: enables debug handling branch.
- Debug branch sets `%_find_debuginfo_dwz_opts %{nil}` and `%_dwz_low_mem_die_limit 0`; else disables debug package (`%global debug_package %{nil}`).
- `%bcond_with docs` on RHEL and `%bcond_without docs` elsewhere: docs are default-off on RHEL, default-on otherwise.
- `Epoch` differs by distro (`3` on RHEL, `2` otherwise), which affects RPM upgrade ordering.
- `Version: 2.2.1`, `Release: %autorelease`, `%autochangelog` indicate automated release/changelog flow.
- `%prep` patches Makefile via `sed` to adjust `install.bin` target behavior.
- **Dependencies (build-time)**:
- Core toolchain: `gcc`, `make`, `git-core`.
- Libraries via pkg-config: `libsystemd`, `glib-2.0`, `libseccomp`.
- Optional docs: `go-md2man` when docs are enabled.
- **Integration role**:
- Produces the packaged `conmon` binary at `%{_bindir}/conmon`.
- Hooks into RPM macros (`%make_build`, `%autosetup`, `%autorelease`) for standardized distro build pipelines.
- Optional docs path installs `%{_mandir}/man8/conmon.8.gz`.
- **Risks / maintenance concerns**:
- `sed` patch against `Makefile` is brittle if upstream target names/layout change.
- Split `Epoch` values across distros can complicate cross-distro version reasoning.
- Docs behavior differs by distro, so artifact parity may vary.
- Debug/DWZ tuning may interact with distro debuginfo policies.
- **Study notes**:
- Verify why `install.bin` target is rewritten and whether upstream has a stable fix.
- Check downstream policy rationale for `Epoch` divergence.
- Confirm whether docs should be consistently enabled/disabled across target distros.
- Validate that BuildRequires match current upstream `conmon` build expectations for `2.2.1`.

