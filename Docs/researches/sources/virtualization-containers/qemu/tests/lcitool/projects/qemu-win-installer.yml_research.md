# Research: sources/virtualization-containers/qemu/tests/lcitool/projects/qemu-win-installer.yml

Source group: `group-036862-a74b46c72bce`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/tests/lcitool/projects/qemu-minimal.yml`
- **Purpose:** Defines a very small dependency profile for QEMU minimal cross-compile sanity checks (explicitly stated in file comment).
- **Important symbols/configuration:** Single top-level `packages:` key; focused on core build stack (`gcc`, `make`, `meson`, `ninja`, `pkg-config`), parser/toolchain bits (`bison`, `flex`), and essential runtime/libs (`glib2`, `pixman`, `libfdt`, `libffi`), including static/native variants (`glib2-static`, `libc-static`, `gcc-native`, `glib2-native`).
- **Dependencies profile:** Intentionally excludes most optional/device/UI/network features; includes only what is needed to compile a reduced target matrix.
- **Integration role:** Likely used by CI/lcitool to provision a fast, low-surface environment for early “does it build at all” validation.
- **Risks:** Minimal set can miss regressions tied to optional backends/features; static/native package naming may be distro-sensitive in automation.
- **Study notes:** Good baseline to understand QEMU’s hard minimum build requirements and to compare against full manifest growth over time.

### `sources/virtualization-containers/qemu/tests/lcitool/projects/qemu-win-installer.yml`
- **Purpose:** Adds packages required for building code under `qga/vss-win32/` (from file comment), i.e., Windows guest-agent installer/VSS-related build path.
- **Important symbols/configuration:** `packages:` contains only `g++` and `mingw-w64-tools`.
- **Dependencies profile:** This is an additive/specialized overlay rather than a full environment definition.
- **Integration role:** Enables Windows-specific build steps in CI/provisioning without polluting base Linux-oriented dependency sets.
- **Risks:** Very narrow list assumes base manifests already provide complementary toolchain/runtime pieces; cross-compilation failures may appear if base image/toolchain versions drift.
- **Study notes:** Treat as feature-scope extension; track alongside whichever primary manifest invokes it in job definitions.

### `sources/virtualization-containers/qemu/tests/lcitool/projects/qemu.yml`
- **Purpose:** Main comprehensive dependency manifest for building/testing QEMU across broad feature coverage.
- **Important symbols/configuration:** Single `packages:` list spanning toolchains (`gcc`, `clang`, `llvm`, `rust`), build/test tools (`meson`, `ninja`, `cmocka`, `gcovr`, `sparse`), docs/python stack (`sphinx`, `PyYAML`, `tomli`, `venv`, `wheel`), graphics/UI (`gtk3`, `sdl2`, `virglrenderer`, `vulkan-tools`), storage/network/virt/security libs (`libiscsi`, `librbd`, `libseccomp`, `gnutls`, `libssh`, `xen`, `swtpm`), and static/native variants.
- **Dependencies profile:** High-completeness “kitchen sink” profile to exercise many optional QEMU subsystems and packaging/doc/test workflows.
- **Integration role:** Primary lcitool project definition for full CI provisioning, broader than minimal sanity-check profiles.
- **Risks:** Large package surface increases maintenance burden, distro portability issues, and CI variability; optional-feature dependency churn can break jobs unexpectedly.
- **Study notes:** Use this file as the canonical map of enabled/expected QEMU capabilities in CI; compare diffs against `qemu-minimal.yml` to identify mandatory vs optional build paths.

