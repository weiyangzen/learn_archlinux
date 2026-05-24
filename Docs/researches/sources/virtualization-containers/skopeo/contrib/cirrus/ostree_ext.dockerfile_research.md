# Research: sources/virtualization-containers/skopeo/contrib/cirrus/ostree_ext.dockerfile

Source group: `group-037207-d07f0fd4677f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [mac_cleanup.sh](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/skopeo/contrib/cirrus/mac_cleanup.sh)
- **Purpose:** Best-effort cleanup for Cirrus CI Mac M1 persistent workers, safe to run both pre-task and post-task without failing the job.
- **Important symbols/config:** `set +e -x` (ignore failures, print commands), `TMPDIR`, `CIRRUS_TASK_ID`, `HOME/ci` layout assumptions.
- **Key behavior:** Kills likely leaked test processes (`podman`, `vfkit`, `gvproxy`, `make`, `go`, `ginkgo`), force-enables write bits, removes temp and prior task directories, preserves current task directory by name pattern.
- **Dependencies:** `bash`, `killall`, `chmod`, `rm`, `find`; Cirrus-provided env vars and task directory naming convention.
- **Integration role:** Worker hygiene guardrail for CI stability on persistent macOS hosts where state leakage between runs is likely.
- **Risks:** Broad recursive `chmod`/`rm -rf` can be dangerous if `TMPDIR`/`HOME` assumptions are wrong; process-name-based `killall` may terminate unrelated processes on shared workers.
- **Study notes:** Cleanup is intentionally non-fatal; correctness relies more on directory scoping and env setup than command success.

### [ostree_ext.dockerfile](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/skopeo/contrib/cirrus/ostree_ext.dockerfile)
- **Purpose:** CI image extension that replaces distro Rust with rustup-managed stable toolchain.
- **Important symbols/config:** `ARG BASE_FQIN`, `ARG/ENV CIRRUS_IMAGE_VERSION` (cache invalidation trigger), `ADD https://sh.rustup.rs`, explicit `PATH` preferring cargo binaries.
- **Key behavior:** Removes `rust` via `dnf`, installs rustup minimal stable non-interactively, exposes Cargo-installed tools in runtime path.
- **Dependencies:** Base image from `quay.io/coreos-assembler/fcos-buildroot`, network access during build, `dnf`, external rustup installer script.
- **Integration role:** Normalizes Rust toolchain in Cirrus build environments, likely for OSTree-related or Rust-dependent validation/build steps.
- **Risks:** Remote `ADD` of installer script is a supply-chain and reproducibility risk; build depends on upstream URL availability and script behavior drift.
- **Study notes:** `CIRRUS_IMAGE_VERSION` is a CI-controlled knob to force rebuild when Docker cache would otherwise mask environment changes.

### [runner.sh](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/skopeo/contrib/cirrus/runner.sh)
- **Purpose:** Central CI/dev task dispatcher for Skopeo under `hack/get_ci_vm.sh` automation context.
- **Important symbols/config:** Global `set -a` export block, `SKOPEO_CONTAINER_TESTS=1`, `SKOPEO_PATH`, `SKOPEO_CIDEV_CONTAINER_FQIN`, `BUILDTAGS`, `OS_RELEASE_ID/VER`, `AUTOMATION_LIB_PATH`.
- **Key behavior:** Loads automation env/lib, validates command by `_run_<arg>` function existence, prints run banner, `cd` to source path, executes target handler (`setup`, `vendor`, `build`, `cross`, `doccheck`, `unit`, `integration`, `system`).
- **Dependencies:** `common_lib.sh` helpers (`req_env_vars`, `die`, `msg`, `warn`, `showrun`), `dnf`, `sed`, `podman`, `make`, Fedora VM assumptions.
- **Integration role:** Bridges CI orchestration to concrete build/test flows; `setup` hydrates VM with binaries/config extracted from a matched container image.
- **Risks:** Strong environment coupling (Fedora-only, automation install expected); host-mutating operations (`/usr/local/bin` copy, `/registry` creation, system test host modifications, `podman system reset --force`).
- **Study notes:** `/.ci_setup_complete` prevents repeated one-time mutation; setup includes OS-release compatibility check between VM and pulled container to avoid binary mismatch.

