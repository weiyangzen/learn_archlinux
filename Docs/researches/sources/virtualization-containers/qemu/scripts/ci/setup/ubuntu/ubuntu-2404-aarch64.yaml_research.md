# Research: sources/virtualization-containers/qemu/scripts/ci/setup/ubuntu/ubuntu-2404-aarch64.yaml

Source group: `group-036623-31c1daed102b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/scripts/ci/setup/ubuntu/ubuntu-2404-aarch64.yaml`

- **Purpose**
  - Auto-generated CI dependency manifest for building/testing QEMU on **Ubuntu 24.04** with host arch **aarch64**.
  - Header shows generator command: `lcitool variables --host-arch aarch64 ubuntu-2404 qemu` (from libvirt-ci tooling), so this is derived config, not hand-maintained.

- **Important symbols/configuration**
  - Single top-level key: `packages` (APT package list).
  - Encodes toolchain + runtime feature surface: `gcc/clang/llvm`, `ninja-build`, `pkgconf`, Python docs/test stack, Rust (`rustc-1.83`, `bindgen`, `libstd-rust-dev`), sanitizers (`libasan8`, `libubsan1`), tracing (`systemtap-sdt-dev`, `liblttng-ust-dev`).
  - aarch64-specific manifest includes `libspice-server-dev` and `libxen-dev` (not mirrored in the s390x file here).

- **Dependencies**
  - Broad QEMU optional subsystem deps: storage/network/virt (`libiscsi-dev`, `librbd-dev`, `libnfs-dev`, `libslirp-dev`, `libseccomp-dev`, `libcapstone-dev`, `libfdt-dev`, `libvirglrenderer-dev`, `libxdp-dev`, `swtpm`).
  - UI/graphics/audio deps: GTK, SDL2, virgl, pipewire/pulse/alsa, spice, vte, vulkan tools.
  - Test/docs/tooling deps: `gcovr`, `sparse`, `python3-sphinx*`, `tesseract-ocr*`, `python3-opencv`, `python3-pillow`.

- **Integration role**
  - Serves as CI environment contract for package installation before QEMU configure/build/test jobs on Ubuntu 24.04 ARM64 workers.

- **Risks**
  - Regeneration drift: manual edits can be lost because file is auto-generated.
  - Distro/package churn can break CI (`rustc-1.83` naming/version availability is a common fragility point).
  - Very broad dependency set increases CI bootstrap time and failure surface.

- **Study notes**
  - Treat `lcitool` inputs as the real source of truth.
  - Compare with other arch manifests to infer feature gating by architecture/package availability.

---

### `sources/virtualization-containers/qemu/scripts/ci/setup/ubuntu/ubuntu-2404-s390x.yaml`

- **Purpose**
  - Auto-generated CI dependency manifest for QEMU on **Ubuntu 24.04** with host arch **s390x**.
  - Generated via `lcitool variables --host-arch s390x ubuntu-2404 qemu`.

- **Important symbols/configuration**
  - Same schema: top-level `packages` list.
  - Largely mirrors aarch64 toolchain/test stack and subsystem deps.
  - Notable deltas vs aarch64 manifest in this work item: `libspice-server-dev` and `libxen-dev` are absent, indicating arch-specific dependency shaping.

- **Dependencies**
  - Same major groups: compilers/build (`gcc/clang/llvm/ninja`), Rust/bindgen, Python docs/test tooling, virtualization/network/storage/audio/UI libraries, sanitizers and tracing libs.
  - Includes `libspice-protocol-dev` without `libspice-server-dev`, suggesting protocol headers are needed but server-side build path may be excluded on s390x CI.

- **Integration role**
  - Defines s390x CI host provisioning inputs so jobs run with predictable package baseline on Ubuntu 24.04.

- **Risks**
  - Cross-arch parity assumptions can be wrong; features available in aarch64 CI may not build/test on s390x.
  - Auto-generated file risk remains: edits should happen upstream in generator metadata, not directly here.
  - Large dependency surface can mask whether a failure is package availability vs QEMU source regression.

- **Study notes**
  - For architecture-specific behavior, diff these manifests first before digging into build-system conditionals.
  - Keep an eye on packages present in one arch only; they often map to disabled/unsupported accelerators or device backends.

