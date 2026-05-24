# Research: sources/multimedia/gstreamer/tests/virtme/run-virt-test.sh

Source group: `group-025338-67dcc203779a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/multimedia/gstreamer/tests/virtme/README.md](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/tests/virtme/README.md)
- **Purpose:** Directory-level map for the virtme-based test harness.
- **Important symbols/configuration:** Documents `virtme-run.sh`, `run-virt-test.sh`, and `meson.build` responsibilities.
- **Dependencies:** Assumes `virtme`/QEMU flow and Meson test integration exist.
- **Integration role:** Serves as the entry doc connecting Meson test declarations to VM execution scripts.
- **Risks:** High-level only; does not capture failure-mode nuances (for example, shell `set -e` interactions).
- **Study notes:** Read this first to understand control flow, then inspect scripts in the order listed.

### [sources/multimedia/gstreamer/tests/virtme/meson.build](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/tests/virtme/meson.build)
- **Purpose:** Declares virtme-backed Meson tests for V4L2 stateless decoder validation.
- **Important symbols/configuration:** `virtme_kernel_image` option gate; absolute-path and existence checks; `supported_decoders` map with per-decoder skip vectors; test suite name `v4l2-stateless-decoders`; `timeout: 180`; `is_parallel: true`.
- **Dependencies:** Meson (`get_option`, `find_program`, `test`), filesystem helpers (`fs.is_absolute`, `fs.is_file`), local `virtme-run.sh`.
- **Integration role:** Build-time orchestrator that fans out one VM test per codec and passes kernel/build/source context into runtime script.
- **Risks:** Decoder coverage is explicitly curated and may drift from runtime script claims (runtime comment includes `av1`, map does not); parallel VM tests can increase host resource pressure.
- **Study notes:** The skip lists encode known problematic vectors and are a key maintenance surface for CI stability.

### [sources/multimedia/gstreamer/tests/virtme/run-virt-test.sh](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/tests/virtme/run-virt-test.sh)
- **Purpose:** Runs a command inside Meson devenv and writes its exit code to a status file for out-of-band result capture.
- **Important symbols/configuration:** Inputs `$1` command, `$2` status file; uses `MESON_BUILD_DIR`; executes `meson devenv -C ${MESON_BUILD_DIR} ${COMMAND}`.
- **Dependencies:** POSIX shell, Meson CLI, valid `MESON_BUILD_DIR`.
- **Integration role:** Bridge between in-VM command execution and host-visible test status consumed by `virtme-run.sh`.
- **Risks:** `set -e` can prevent status-file write on command failure, undermining the stated purpose of capturing non-zero exit codes.
- **Study notes:** Quoting/word-splitting behavior (`${COMMAND}` unquoted at exec site) is important if command strings contain complex shell syntax.

### [sources/multimedia/gstreamer/tests/virtme/virtme-run.sh](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/tests/virtme/virtme-run.sh)
- **Purpose:** Launches a VM with `virtme-run`, runs Fluster decoder tests inside it, and returns test exit status via temp file.
- **Important symbols/configuration:** Args `IMAGE`, `MESON_BUILD_DIR`, `MESON_SOURCE_DIR`, `DECODER`, optional skipped vectors; `TEST_SUITES_DIR=${MESON_SOURCE_DIR}/ci/fluster/visl_references`; `FLUSTER_PATH=/opt/fluster`; junit output `fluster-results-${DECODER}.xml`; kernel args `visl.stable_output=true` and `visl.codec_variability=true`; QEMU opts `-cpu host,pdcm=off -smp 8`; memory set to half host RAM via `/proc/meminfo` + `bc`.
- **Dependencies:** `sudo virtme-run` (virtme-ng + QEMU), shell tools (`grep`, `awk`, `xargs`, `bc`, `mktemp`), Fluster install at `/opt/fluster`, Meson build dir shared into VM.
- **Integration role:** Core runtime executor called by Meson tests; converts VM-contained test execution into host test artifacts and final exit code.
- **Risks:** `set -e` may abort before post-run handling if `virtme-run` returns non-zero; requires passwordless/available `sudo`; hardcoded `/opt/fluster` path; skip-vector handling via string concat can be brittle; resource assumptions (`-smp 8`, half RAM) may not fit constrained CI hosts.
- **Study notes:** The temp status-file pattern is central because VM tool exit behavior is unreliable; verify both VM-level exit and inner command status propagation when debugging flakes.

