# Research: sources/desktop/mutter/src/tests/kvm/install-udev-rules.sh

Source group: `group-011674-5b4553d4f417`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/mutter/src/tests/kvm/README.md`
- **Purpose:** High-level map of the KVM test harness files under `src/tests/kvm`.
- **Important symbols/config:** Names the core scripts and their responsibilities (`build-linux.sh`, `virtme-run.sh`, `run-kvm-test.sh`, `meson.build`, `kernel-version.txt`).
- **Dependencies:** Implies reliance on QEMU/virtme, Meson, and mocked DBus/system services.
- **Integration role:** Serves as onboarding/index documentation for the KVM-based privileged test path.
- **Risks:** README can drift from actual scripts if behavior changes.
- **Study notes:** Use this as navigation only; real behavior is defined in shell scripts + Meson logic.

## `sources/desktop/mutter/src/tests/kvm/build-linux.sh`
- **Purpose:** Build a Linux kernel image for VM test execution, from a specified repo/tag.
- **Important symbols/config:**
  - `get-subarch()` maps host `uname -m` to kernel arch subdir names.
  - Inputs: `REPO`, `BRANCH_OR_TAG` (read from file path arg), `IMAGE`, extra config args.
  - Applies an inline `git am` patch for C23 header compatibility.
  - Kernel config flow: `make defconfig`, `make kvm_guest.config`, then `vng --kconfig --config .config ...`.
  - Build uses `KCFLAGS="-Wno-error"` and outputs `arch/$SUBARCH/boot/bzImage`.
- **Dependencies:** `git`, `make`, kernel build toolchain, `vng`, working network access to kernel repo.
- **Integration role:** Produces `bzImage` consumed by Meson KVM tests; tied to `kernel-version.txt` invalidation.
- **Risks:**
  - Embedded patch may fail once upstream diverges.
  - Hardcoded `-j8` may under/over-utilize builders.
  - Assumes `bzImage` path shape; arch differences may break.
  - Leaves `linux/` checkout in place (cleanup commented out), which can carry state across runs.
- **Study notes:** Verify how often patch is needed; consider migrating to fixed commit or patch file managed in-tree.

## `sources/desktop/mutter/src/tests/kvm/install-udev-rules.sh`
- **Purpose:** Inject temporary udev rule for test input devices.
- **Important symbols/config:** Writes `/run/udev/rules.d/mutter-kvm-tests.rules` with `ID_SEAT="meta-test-seat0"` for `ATTRS{name}=="Test *"` input devices, then reloads udev rules.
- **Dependencies:** Writable `/run`, `udevadm`.
- **Integration role:** Prepares device seat tagging expected by KVM tests.
- **Risks:** Global rule reload and broad match (`KERNELS=="*input*"`) can affect concurrent tests/services in shared environments.
- **Study notes:** Ephemeral location (`/run`) is good for test isolation; check teardown/overlap handling in parallel jobs.

## `sources/desktop/mutter/src/tests/kvm/kernel-version.txt`
- **Purpose:** Single source for kernel ref used by build logic.
- **Important symbols/config:** Contains `drm-next-2024-05-25`.
- **Dependencies:** Must correspond to reachable ref in `https://gitlab.freedesktop.org/drm/kernel.git`.
- **Integration role:** Meson uses this file as target input so ref changes trigger kernel rebuild.
- **Risks:** Stale tag may disappear/age; behavior and compatibility can drift over time.
- **Study notes:** Pinning to commit SHA would improve reproducibility versus moving branch-like tags.

## `sources/desktop/mutter/src/tests/kvm/meson.build`
- **Purpose:** Wire kernel image provisioning and KVM test execution into Meson tests.
- **Important symbols/config:**
  - `kvm_kernel_image` option: must be absolute and existing if provided.
  - Else defines `custom_target('linux-kernel', ...)` calling `build-linux.sh` with VKMS and `UINPUT` config items.
  - Iterates `privileged_tests`, builds `vm_env`, runs `virtme-run.sh`.
  - Uses `meta_dbus_runner`, optional `catch` wrapper, `is_parallel: false`, `timeout: 60`.
- **Dependencies:** Meson FS API, `build-linux.sh`, `virtme-run.sh`, external `privileged_tests` structure, `meta_dbus_runner`.
- **Integration role:** Central orchestration point connecting test metadata to VM runtime.
- **Risks:**
  - `timeout: 60` may be tight for kernel boot + test startup.
  - Serial execution (`is_parallel: false`) reduces throughput.
  - Relies on external structures/options; failures may be opaque without good Meson logs.
- **Study notes:** Inspect where `privileged_tests` and `catch` are defined to understand full test matrix/wrapping behavior.

## `sources/desktop/mutter/src/tests/kvm/run-kvm-test.sh`
- **Purpose:** Set deterministic runtime env inside VM, install rules, execute test wrapper, persist exit code.
- **Important symbols/config:**
  - Exports test env vars (`XDG_RUNTIME_DIR`, `GSETTINGS_SCHEMA_DIR`, allocator/debug toggles, AT bridge disable).
  - Runs `glib-compile-schemas` and `install-udev-rules.sh`.
  - Executes `"$WRAPPER" $WRAPPER_ARGS "${@:4}"` and writes status to `TEST_RESULT`.
- **Dependencies:** `glib-compile-schemas`, wrapper executable, writable runtime dir.
- **Integration role:** Inner VM launcher used by `virtme-run.sh`; translates test process status to file-based result channel.
- **Risks:**
  - `WRAPPER_ARGS` is a single shell-expanded word sequence (word-splitting/injection sensitivity).
  - No cleanup of generated runtime dir here (cleanup responsibility is outside).
- **Study notes:** Confirm expected quoting contract for wrapper args from Meson caller.

## `sources/desktop/mutter/src/tests/kvm/virtme-run.sh`
- **Purpose:** Host-side VM harness: create in-VM script, run kernel under `vng`, collect file-based test status.
- **Important symbols/config:**
  - Args: kernel image, wrapper + args, build dir, VM env, then test command.
  - Creates `TEST_RESULT_FILE` and executable `SCRIPT_FILE`.
  - Passes selected host env into VM (`HOME`, `LD_LIBRARY_PATH`, debug vars + `VM_ENV`).
  - Handles stdin edge case (FIFO when fd0 is `0:0`), optional `MUTTER_TEST_ROOT` rwdir, fixed QEMU opts (`-cpu host,pdcm=off`), 1GiB RAM, 2 CPUs.
- **Dependencies:** `vng`/virtme stack, `stat`, `mktemp`, shell utilities, writable build dir.
- **Integration role:** Bridge between Meson test runner and in-VM execution path; returns actual test status from guest.
- **Risks:**
  - `set -e` can abort before `VM_RESULT` handling if `vng` exits non-zero.
  - `[ ! -v "$XDG_RUNTIME_DIR" ]` checks value as variable name, likely not intended for unset detection.
  - Inline env export in generated script may mis-handle values containing shell-sensitive chars/spaces.
  - Leaves potential artifact cleanup dependent on trap path correctness.
- **Study notes:** Priority audit points are `set -e` failure-path behavior and `-v` usage; both can skew diagnostics/isolation.

