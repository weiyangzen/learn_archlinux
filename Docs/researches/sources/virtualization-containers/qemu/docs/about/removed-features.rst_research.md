# Research: sources/virtualization-containers/qemu/docs/about/removed-features.rst

Source group: `group-036163-df0aaafc7345`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/docs/about/build-platforms.rst`

- **Purpose**: Defines QEMU’s supported **host build/runtime platforms** and minimum dependency policy baseline used for CI/testing and merge confidence.
- **Important symbols/configuration**:
  - Host architecture support matrix (Arm/PPC/RISC-V/s390x/SPARC/x86) and accelerator coverage (`kvm`, `tcg`, `hvf`, `whpx`, `xen`, etc.).
  - Unsupported-host fallback: `--enable-tcg-interpreter` (TCI) for system emu only, with major performance caveat.
  - Version policy windows for Linux/macOS/*BSD major/minor support.
  - Toolchain minimums called out explicitly: Python >= 3.9, Rust 1.83.0, `bindgen` 0.60.x.
  - Packaging/workaround knobs: `--python`, manual `rustc`/`rustdoc` path on Ubuntu, `cargo install --locked bindgen-cli`, crate wrap script `scripts/get-wraps-from-cargo-registry.py`.
- **Dependencies**:
  - Distro/package ecosystems (CentOS/Debian/Fedora/openSUSE/RHEL/SLES/Ubuntu LTS), Homebrew/MacPorts, pkgsrc/ports.
  - Python modules (sometimes via `pip`) and Rust crates/tooling.
  - Windows build path via MinGW/MSYS2 + symlink privilege requirements.
- **Integration role**: Acts as policy anchor for `configure` behavior, CI matrix design, dependency version bumps, and distro maintainer expectations.
- **Risks**:
  - Assuming distro backports are supported when upstream version gates say otherwise.
  - TCI misused as production path.
  - Windows symlink permissions causing opaque build failures.
  - Rust/Python version drift on LTS distros.
- **Study notes**:
  - Read this together with setup-build-env docs.
  - Treat stated minimums as upstream contract; distro-specific patches are best-effort unless auto-detectable.

## `sources/virtualization-containers/qemu/docs/about/deprecated.rst`

- **Purpose**: Active deprecation ledger: what still works now, emits warnings, and is expected to be removed soon.
- **Important symbols/configuration**:
  - Global rule: deprecated in release N, usually removable after N+1.
  - Special policy for **versioned machine types**: auto-deprecate at 3 years, remove at 6 years (18 releases total lifecycle).
  - Extensive command/API renames and replacements across:
    - CLI options
    - QMP commands/fields
    - HMP commands
    - CPU/machine/property names
    - backend/device options
- **Dependencies**:
  - Management layers using QMP/HMP, orchestration scripts, migration tooling, CI command templates.
  - Machine/CPU naming in automation and compatibility baselines.
- **Integration role**: Primary migration planning input before upgrading QEMU versions; maps old interfaces to preferred successors.
- **Risks**:
  - Silent behavior changes (e.g., ignored options) masking breakage.
  - Error-type differences in QMP replacements (`DeviceNotActive` vs `GenericError`) impacting client logic.
  - Security-sensitive deprecations (`iscsi,password=`, DH params file handling) left unresolved.
- **Study notes**:
  - Maintain a “deprecated usage scanner” in infra configs.
  - Prioritize replacing anything marked since older releases first; those are closest to removal.

## `sources/virtualization-containers/qemu/docs/about/emulation.rst`

- **Purpose**: Overview of TCG-based emulation capabilities, supported guest architectures/modes, semihosting, and plugin instrumentation ecosystem.
- **Important symbols/configuration**:
  - Architecture matrix: system/user-mode support by ISA.
  - Semihosting model, redirection via gdbstub/chardev, and strong host-security warning.
  - Plugin enablement and usage:
    - `-plugin ...` CLI
    - `QEMU_PLUGIN` env var (linux-user)
    - Debug output via `-d plugin`
  - Large catalog of built-in/contrib plugins (`bb`, `insn`, `mem`, `syscall`, `hotblocks`, `hotpages`, `howvec`, `execlog`, `cache`, `uftrace`, etc.) with per-plugin arguments.
- **Dependencies**:
  - TCG backend.
  - Optional Capstone for disassembly-rich tracing (`execlog`).
  - External analysis tools (SimPoint, uftrace, perfetto), and in some workflows container/tooling stacks.
- **Integration role**:
  - Bridges end-user emulation and developer observability/profiling.
  - Critical for performance analysis, correctness debugging, trace-based research, and deterministic experiments.
- **Risks**:
  - Semihosting can bypass isolation and block indefinitely; only trusted code should use it.
  - High tracing overhead (notably uftrace, execlog) can distort timing/behavior.
  - Plugin output volume and instrumentation scope can become operationally expensive.
- **Study notes**:
  - Start with lightweight plugins (`bb`, `insn`) before full traces.
  - For reproducibility-heavy debugging, pair with record/replay and controlled filters.

## `sources/virtualization-containers/qemu/docs/about/index.rst`

- **Purpose**: Top-level “About QEMU” entry page; frames QEMU operation modes and links to core policy/reference docs.
- **Important symbols/configuration**:
  - Distinguishes `System Emulation` vs `User Mode Emulation`.
  - Mentions accelerator-assisted virtualization path (KVM/Xen/Hypervisor.Framework) vs pure emulation.
  - `toctree` wires subpages: `build-platforms`, `emulation`, `deprecated`, `removed-features`, `license`.
- **Dependencies**:
  - Sphinx cross-references and toctree structure.
- **Integration role**: Navigation hub and conceptual orientation point for the whole `docs/about` section.
- **Risks**:
  - If toctree drifts from real policy docs, readers miss critical compatibility/deprecation info.
- **Study notes**:
  - Use as reading order anchor; follow linked pages in listed sequence for onboarding.

## `sources/virtualization-containers/qemu/docs/about/license.rst`

- **Purpose**: Minimal licensing/trademark statement for QEMU.
- **Important symbols/configuration**:
  - Trademark attribution (Fabrice Bellard).
  - Main project license: GPL v2.
  - Points to repository `LICENSE` file for component-specific licenses.
- **Dependencies**:
  - External GPL text URL and upstream `LICENSE` artifact.
- **Integration role**: Legal entry point; informs redistribution/compliance workflows.
- **Risks**:
  - Assuming uniform licensing without checking per-component exceptions in `LICENSE`.
- **Study notes**:
  - For packaging/compliance audits, treat this page as summary only; authoritative details are in top-level `LICENSE`.

## `sources/virtualization-containers/qemu/docs/about/removed-features.rst`

- **Purpose**: Historical record of features/options already removed after deprecation; upgrade breakage reference.
- **Important symbols/configuration**:
  - Organized by domain (CLI, QMP, HMP, host/guest architectures, machines, devices, tools, block backends, etc.).
  - Provides old->new migration mappings and “removed with no replacement” markers.
  - Includes concrete version stamps (`removed in X.Y`) for timeline tracking.
- **Dependencies**:
  - Upgrade tooling, command templates, orchestration frameworks, and distro packaging scripts that may still use legacy syntax.
  - Related docs referenced for replacement workflows (e.g., live block ops).
- **Integration role**:
  - Post-upgrade incident triage source.
  - Backward-compatibility planning artifact for fleet migrations.
- **Risks**:
  - Legacy automation can fail hard when removed flags/commands are still present.
  - Security-related removals (plaintext secrets, obsolete crypto/network paths) indicate prior unsafe defaults.
  - Architecture/machine removals can invalidate old test images and CI jobs.
- **Study notes**:
  - Build a compatibility checklist keyed by QEMU target version.
  - Diff your production command lines/QMP usage against this file before major upgrades.

