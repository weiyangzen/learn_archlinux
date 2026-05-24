# Research: sources/virtualization-containers/crun/CODE-OF-CONDUCT.md

Source group: `group-029438-71a9658eddec`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## Research Notes: group-029438-71a9658eddec

### FILE: `sources/virtualization-containers/crun/.clang-format`
- **Purpose:** Repository-wide C/C++ formatting policy for `clang-format`.
- **Important config:** GNU-based style, `IndentWidth: 2`, `UseTab: Never`, `ColumnLimit: 0` (no hard wrap), custom brace wrapping, `SortIncludes: false`.
- **Dependencies/integration:** Used by `make clang-format` target in `Makefile.am`; applies mainly to `contrib`, `src`, `tests` C/H files (with exclusions).
- **Risks:** `ColumnLimit: 0` allows very long lines; broad “allow short function/lambda on single line” can reduce readability consistency.
- **Study notes:** This file is authoritative for formatter output; change it only with team-wide style agreement.

### FILE: `sources/virtualization-containers/crun/.codespellrc`
- **Purpose:** Config for `codespell` typo checks.
- **Important config:** Large skip list for generated/vendor/build artifacts; ignored words: `ser,passt`.
- **Dependencies/integration:** Used in lint workflows (not explicitly wired in shown make targets).
- **Risks:** Ignored terms can hide real misspellings if overused.
- **Study notes:** Skip list indicates intentionally excluded directories (`libocispec`, `build-aux`, etc.).

### FILE: `sources/virtualization-containers/crun/.editorconfig`
- **Purpose:** Baseline editor behavior for whitespace/indentation.
- **Important config:** `*.c` uses 2 spaces; `*.py` uses 4 spaces; final newline and trailing-whitespace trimming enabled.
- **Dependencies/integration:** Developer tooling/editor support; complements `.clang-format` for C and style for Python tests/scripts.
- **Risks:** Applies only to listed globs (`*.c`, `*.py`), not headers/shell/make files.
- **Study notes:** Indentation policy matches build docs and formatting targets.

### FILE: `sources/virtualization-containers/crun/.git`
- **Purpose:** Marks this directory as a Git submodule checkout/worktree pointer.
- **Important config:** `gitdir: ../../../.git/modules/sources/virtualization-containers/crun`.
- **Dependencies/integration:** Relies on parent repository’s `.git/modules/...` structure.
- **Risks:** Moving/copying directory without parent repo metadata breaks Git operations.
- **Study notes:** Confirms crun is vendored as a submodule-like component in a larger mono-repo.

### FILE: `sources/virtualization-containers/crun/.gitignore`
- **Purpose:** Ignore build outputs, generated autotools files, test artifacts, local tooling files.
- **Important config:** Extensive patterns for autotools, RPM outputs, LuaRocks artifacts, coverage/temp files.
- **Dependencies/integration:** Supports Autotools, RPM, Lua packaging, and test workflows.
- **Risks:** Duplicate entries and broad ignores can mask accidental untracked important files.
- **Study notes:** Ignore list reflects multi-mode build ecosystem (C, RPM, Lua, coverage, local IDE).

### FILE: `sources/virtualization-containers/crun/.gitmodules`
- **Purpose:** Declares submodule dependency.
- **Important config:** `libocispec` path and upstream URL `https://github.com/containers/libocispec.git`.
- **Dependencies/integration:** `autogen.sh` and build steps rely on submodule checkout.
- **Risks:** Submodule drift or missing init causes build/configure failures.
- **Study notes:** `libocispec` is a core parsing dependency integrated as source.

### FILE: `sources/virtualization-containers/crun/.lgtm.yml`
- **Purpose:** LGTM/CodeQL extraction bootstrap config.
- **Important config:** C++ extraction runs `./autogen.sh` then `./configure`.
- **Dependencies/integration:** Mirrors standard project bootstrap flow.
- **Risks:** If bootstrap steps change, static analysis extraction can silently degrade.
- **Study notes:** Confirms autotools configure is expected before analysis.

### FILE: `sources/virtualization-containers/crun/.packit.yaml`
- **Purpose:** Packit CI/CD configuration for Fedora/CentOS/COPR/Koji/Bodhi integration.
- **Important config:** `files_to_sync`, package profiles (`fedpkg`, `centpkg`), build deps, archive action, multiple `copr_build` and `tests` jobs, downstream proposal/build/update jobs.
- **Dependencies/integration:** Depends on RPM spec (`rpm/crun.spec`), COPR repos, TMT test artifacts, release/commit/PR triggers.
- **Risks:** Complex matrix can fail from target drift, external infra URL changes, or inconsistent package definitions.
- **Study notes:** This is release automation critical path for distro consumers.

### FILE: `sources/virtualization-containers/crun/AGENTS.md`
- **Purpose:** Repository-specific rules for automated/assisted contributors.
- **Important config:** Enforces `make clang-format`, commit splitting/fixups, author retention, file registration in `Makefile.am`, and test conventions.
- **Dependencies/integration:** Ties process requirements to autotools build/test structure.
- **Risks:** Conflicts with generic agent behavior if not followed (especially commit policy).
- **Study notes:** Important governance doc for machine-generated changes.

### FILE: `sources/virtualization-containers/crun/CODE-OF-CONDUCT.md`
- **Purpose:** Community behavior policy pointer.
- **Important config:** Delegates to Containers Community Code of Conduct.
- **Dependencies/integration:** External link dependency to `containers/common`.
- **Risks:** Link rot; otherwise low technical risk.
- **Study notes:** Minimal local text; policy ownership is upstream community-wide.

### FILE: `sources/virtualization-containers/crun/CONTRIBUTING.md`
- **Purpose:** Contributor onboarding for build, test, lint, and commit expectations.
- **Important config:** Autotools build commands, `make check`, `make clang-format`, DCO sign-off, commit subject/body style guidance.
- **Dependencies/integration:** Aligns with project tooling and Podman contribution norms.
- **Risks:** Some guidance can drift from actual CI requirements if not kept updated.
- **Study notes:** Canonical process doc for human contributors; complements `AGENTS.md`.

### FILE: `sources/virtualization-containers/crun/COPYING`
- **Purpose:** Full GNU GPL v2 license text.
- **Important config:** Governs project licensing terms for GPL-covered components.
- **Dependencies/integration:** Referenced by distribution and compliance workflows.
- **Risks:** Any mismatch between declared license in source/spec/docs and this file can create compliance ambiguity.
- **Study notes:** Legal artifact; not runtime logic, but release-critical.

### FILE: `sources/virtualization-containers/crun/COPYING.libcrun`
- **Purpose:** Full GNU LGPL v2.1 license text for library components.
- **Important config:** Defines redistribution/linking terms for libcrun usage.
- **Dependencies/integration:** Relevant to shared library consumers and packaging.
- **Risks:** Incorrect component-level licensing boundaries can affect downstream compliance.
- **Study notes:** Dual-license structure (GPL runtime + LGPL library) is explicit across repo docs.

### FILE: `sources/virtualization-containers/crun/GNUmakefile`
- **Purpose:** Maintainer-oriented GNU Make entrypoint layering generated `Makefile`, `cfg.mk`, and `maint.mk`.
- **Important config/symbols:** `_version` autoreconf refresh path, Git-version synchronization for dist/install targets, fallback abort target when `Makefile` missing, `.NOTPARALLEL` logic for recursive targets.
- **Dependencies/integration:** Depends on autotools-generated files and `build-aux/git-version-gen`.
- **Risks:** Version refresh heuristics are subtle; incorrect assumptions can cause stale version strings or unexpected autoreconf runs.
- **Study notes:** Mostly maintainer/release ergonomics, not end-user build path.

### FILE: `sources/virtualization-containers/crun/Makefile.am`
- **Purpose:** Core Automake build definition for binaries, libraries, tests, docs, packaging helpers, and coverage.
- **Important symbols/config:** `libcrun_SOURCES`, `crun_SOURCES`, many `AM_CONDITIONAL` branches (`ENABLE_*`, `BUILD_TESTS`, bindings), `EXTRA_DIST`, manpage generation, RPM targets, coverage targets, formatter/shellcheck targets, generated sources (`git-version.h`, `.version`).
- **Dependencies/integration:** Links with `libocispec`, `json-c`, optional `libseccomp`, `systemd`, `CRIU`, Lua/Python, gperf, coverage tools.
- **Risks:** High complexity and conditional branching increase regression risk across feature combinations and platforms.
- **Study notes:** Primary integration map of project architecture and build feature matrix.

### FILE: `sources/virtualization-containers/crun/NEWS`
- **Purpose:** Detailed changelog across releases.
- **Important content:** Security fixes (multiple CVEs), cgroup/systemd evolution, mount API transitions, krun/wasm feature growth, CRIU enhancements, many bugfix regressions and compatibility updates.
- **Dependencies/integration:** Serves release communication and behavior history for packagers/users.
- **Risks:** Long history can include duplicate/overlapping entries and typo noise; not machine-verifiable.
- **Study notes:** Useful for tracing feature introduction points and regression windows.

### FILE: `sources/virtualization-containers/crun/README.md`
- **Purpose:** Project overview, rationale, dependencies, build/install instructions, and high-level features.
- **Important config:** Distro-specific dependency lists, autotools build commands, note on `--enable-shared`, static builds via Nix, Lua binding pointer.
- **Dependencies/integration:** External ecosystems: OCI spec, Podman workflows, Nix, Ansible role.
- **Risks:** Package lists can age quickly; benchmark claims are contextual and may become stale.
- **Study notes:** Best first-entry doc for developers/operators.

### FILE: `sources/virtualization-containers/crun/SECURITY.md`
- **Purpose:** Vulnerability reporting policy.
- **Important config:** Private disclosure email `security@oci.run`; explicitly avoid public issues.
- **Dependencies/integration:** Security triage process for maintainers.
- **Risks:** Single contact channel can become stale/unmonitored.
- **Study notes:** Minimal but operationally important for responsible disclosure.

### FILE: `sources/virtualization-containers/crun/autogen.sh`
- **Purpose:** Bootstrap script for autotools setup.
- **Important symbols/config:** Checks `pkg-config`, creates `m4`, initializes submodules recursively, execs `autoreconf -fi`.
- **Dependencies/integration:** Hard dependency on Git submodule availability and autotools toolchain.
- **Risks:** Network/submodule failures block fresh checkouts.
- **Study notes:** Standard entrypoint before `./configure`.

### FILE: `sources/virtualization-containers/crun/cfg.mk`
- **Purpose:** Maintainer check configuration (gnulib/maint.mk style).
- **Important config:** `VC_LIST_EXCEPT_DEFAULT`, skipped maintainer checks, custom `sc_prohibit_sprintf`, VC exclude regexes.
- **Dependencies/integration:** Loaded by `GNUmakefile`/`maint.mk` for source hygiene checks.
- **Risks:** Skipping many checks may hide quality issues; custom rules must track codebase changes.
- **Study notes:** Encodes project-specific policy exceptions to generic GNU maintainer checks.

### FILE: `sources/virtualization-containers/crun/configure.ac`
- **Purpose:** Autoconf feature detection and build-option matrix definition.
- **Important symbols/config:** `AC_INIT` version from `git-version-gen`, optional features (`caps`, `seccomp`, `systemd`, `bpf`, CRIU, wasm backends, krun, bindings, coverage), `AM_CONDITIONAL`s, generated outputs (`Makefile`, subdir `libocispec`), `FOUND_LIBS` handling.
- **Dependencies/integration:** Central handshake between platform capabilities and `Makefile.am` conditionals.
- **Risks:** Large conditional logic is fragile; minor typos/macro changes can break specific platforms/features.
- **Study notes:** This file is the authoritative capability contract for downstream builds.

### FILE: `sources/virtualization-containers/crun/crun.1`
- **Purpose:** Generated roff man page for `crun` CLI.
- **Important content:** Commands/options, state paths, OCI extension annotations, cgroup v1/v2 behavior and conversion tables.
- **Dependencies/integration:** Installed as `man1` target; generated from markdown when `go-md2man` is available.
- **Risks:** Can drift from actual runtime behavior if source docs/code not synchronized.
- **Study notes:** Includes many experimental annotations; valuable for operator-facing semantics.

### FILE: `sources/virtualization-containers/crun/crun.1.md`
- **Purpose:** Source markdown for `crun` man page.
- **Important content:** Mirrors `crun.1` feature/option/annotation documentation in editable form.
- **Dependencies/integration:** `Makefile.am` rule converts this to `crun.1` via `md2man`.
- **Risks:** Formatting glitches in markdown can propagate to installed man page; docs drift from code is possible.
- **Study notes:** Prefer editing this file, not generated `crun.1`.

### FILE: `sources/virtualization-containers/crun/flake.lock`
- **Purpose:** Pins Nix dependencies for reproducible builds.
- **Important config:** Locks `nixpkgs` revision/hash and metadata.
- **Dependencies/integration:** Consumed by `flake.nix` for deterministic package resolution.
- **Risks:** Stale pin can miss security/compat fixes; updating can break reproducibility if not coordinated.
- **Study notes:** Critical for hermetic static build workflows.

### FILE: `sources/virtualization-containers/crun/flake.nix`
- **Purpose:** Nix flake defining static build packages across architectures.
- **Important symbols/config:** `archConfigs`, `mkCrunPackage`, conditional zlib overlay for s390x cross builds, static overrides for libcap/libseccomp/systemd/criu, outputs for per-arch variants with/without systemd.
- **Dependencies/integration:** Builds from local `nix/derivation.nix` + `nix/static.nix`; uses pinned `nixpkgs`.
- **Risks:** Cross-toolchain and overlay complexity can break specific arches; custom patches may require frequent maintenance.
- **Study notes:** Encodes reproducible multi-arch release strategy outside autotools.

### FILE: `sources/virtualization-containers/crun/krun.1`
- **Purpose:** Generated man page for `krun` mode (libkrun-backed execution).
- **Important content:** Describes `krun` as symlink mode of `crun` using KVM-isolated environments.
- **Dependencies/integration:** Installed conditionally when krun support is enabled.
- **Risks:** Short doc; less detailed than markdown source, potential for missing newer options.
- **Study notes:** Acts as pointer to `crun.1` for command set.

### FILE: `sources/virtualization-containers/crun/krun.1.md`
- **Purpose:** Source markdown for krun manual, including configuration details.
- **Important content:** OCI annotations (`krun.cpus`, `krun.ram_mib`, `krun.use_passt`, `krun.nested_virt`, `krun.variant`) and `.krun_vm.json` schema.
- **Dependencies/integration:** Converted to `krun.1`; ties runtime behavior to OCI annotations.
- **Risks:** Annotation docs can lag implementation; nested virtualization requirements are host-dependent.
- **Study notes:** Best doc for microVM tuning and krun-specific behavior.

### FILE: `sources/virtualization-containers/crun/libcrun.lds`
- **Purpose:** Linker version script controlling exported symbols from `libcrun`.
- **Important symbols/config:** Exports `libcrun_*`, selected `runtime_spec_*`/`free_runtime_spec_*`/`make_runtime_spec_*`; marks all others local.
- **Dependencies/integration:** Applied through `-Wl,--version-script=...` in `Makefile.am` for symbol visibility ABI shaping.
- **Risks:** Export set changes are ABI-sensitive; accidental symbol removal/addition can break consumers.
- **Study notes:** Core ABI boundary file for library consumers and packaging stability.

