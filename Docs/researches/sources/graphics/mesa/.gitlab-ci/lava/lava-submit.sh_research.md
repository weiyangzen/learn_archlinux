# Research: sources/graphics/mesa/.gitlab-ci/lava/lava-submit.sh

Source group: `group-020564-d2d20a094c22`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/.gitlab-ci/lava/gitlab-ci.yml`

**Purpose**
- Defines reusable GitLab CI templates for Mesa hardware CI jobs submitted to LAVA across `x86_64`, `arm32`, and `arm64`, including GL/VK/video/Android/ASAN/piglit-traces variants.

**Important symbols / configuration**
- `LAVA_SSH_CLIENT_IMAGE`: pinned SSH client container tag for SSH-output jobs.
- `.lava-test`: core template with LAVA trigger image, `timeout: 1h`, `GIT_STRATEGY: none`, test script defaults, artifact/result paths, and post-job results extraction from `${JOB_RESULTS_PATH}`.
- Rootfs/artifact addressing:
  - `LAVA_ROOTFS_PATH="${MESA_IMAGE_PATH}:${FDO_DISTRIBUTION_TAG}/lava-rootfs.tar.zst"`
  - `S3_ARTIFACT_NAME` defaults to `mesa-${ARCH}-default-debugoptimized`
  - `S3_RESULTS_UPLOAD`/`JOB_RESULTS_PATH` drive result upload/download.
- Script flow:
  - `before_script` fetches `lava-submit.sh` from the current commit SHA.
  - `script` sources that submit script.
- Arch templates set boot/kernel metadata:
  - `KERNEL_IMAGE_NAME`, `KERNEL_IMAGE_TYPE`, `BOOT_METHOD`, `DEBIAN_ARCH`.
- Variant toggles:
  - ASAN jobs set `DEQP_FORCE_ASAN=1` and use ASAN artifact names.
  - Android jobs switch to `install/cuttlefish-runner.sh`, set Android artifact names, and add relevant `needs`.
  - Piglit traces increase `DEVICE_HANGING_TIMEOUT_SEC`.

**Dependencies**
- External container images from `registry.freedesktop.org/gfx-ci/lava-job-submitter/...`.
- Upstream templates/anchors referenced via `extends` (for example `.use-debian/...`, `.android-variables`, `.piglit-traces-test`) defined elsewhere.
- Build jobs referenced in `needs` (for example `debian-arm64`, `debian-android`).

**Integration role**
- Bridges build-stage artifacts and LAVA execution by wiring job inheritance, artifact dependencies (`needs`), and standardized result collection/JUnit reporting.

**Risks**
- Heavy reliance on pinned image tags and external artifact endpoints; stale/missing artifacts can fail tests before execution.
- `needs` with `optional: true` can mask missing preparatory jobs until runtime.
- Shared defaults (for example `FDO_CI_CONCURRENT: 6`) may mismatch device-specific capacity.

**Study notes**
- Read this file as a template matrix: start at `.lava-test`, then arch base templates, then workload-specific overlays.
- `after_script` result untar is critical for always-on artifact recovery even on failures.

---

## FILE: `sources/graphics/mesa/.gitlab-ci/lava/lava-submit.sh`

**Purpose**
- Runtime submission wrapper that resolves rootfs/artifact sources, prepares DUT environment, composes optional overlays, and invokes `lava-job-submitter` with full job metadata.

**Important symbols / configuration**
- `source "${FDO_CI_BASH_HELPERS}"`: imports helper functions (`fdo_find_s3_path`, logging, env filtering).
- Rootfs resolution:
  - `ROOTFS_URL="$(fdo_find_s3_path "$LAVA_ROOTFS_PATH")"` with explicit failure messaging and hard exit.
- DUT env prep:
  - `fdo_filter_env_vars > dut-env-vars.sh`
  - forces `SCRIPTS_DIR='$CI_PROJECT_DIR/install'` for device-side script lookup.
- Timeout logic:
  - For `marge-bot`, sets `CI_JOB_TIMEOUT=1500`.
  - LAVA timeout is `CI_JOB_TIMEOUT/60 - 5` minutes.
- Optional overlay assembly in `LAVA_EXTRA_OVERLAYS` based on env flags:
  - Firmware (`LAVA_FIRMWARE`)
  - Kernel modules (`HWCI_KERNEL_MODULES`)
  - Android CTS (`ANDROID_CTS_TAG`)
  - Fluster vectors (`FLUSTER_TAG`)
  - VKD3D-Proton (`VKD3D_PROTON_TAG`)
  - Wine (`WINE_TAG`)
  - Cuttlefish images/packages (`S3_ANDROID_ARTIFACT_NAME`)
- Core `lava-job-submitter` call includes rootfs/kernel URLs, JWT auth, structured logging (`results/lava_job_detail.json`), SSH client image, mesa overlay tar, and final `submit`.

**Dependencies**
- Requires `lava-job-submitter` binary in container image.
- Depends on CI-provided env vars for paths, credentials, farm/device routing, and artifact naming.
- Consumes artifacts from S3-like endpoints via HTTPS.

**Integration role**
- Operational centerpiece of LAVA CI execution: converts CI metadata + artifacts into an executable LAVA job specification and submission.

**Risks**
- Many required env vars are implicit; unset/malformed values can produce invalid URLs or submission failures.
- Overlay URL construction is string-heavy; tag/path drift can break only specific feature jobs.
- `set -x` may increase exposure of command context (though JWT is passed by file path, not inline token).
- Timeout subtraction assumes `CI_JOB_TIMEOUT` is valid and sufficiently large.

**Study notes**
- To debug failures, inspect `results/lava.log` and `results/lava_job_detail.json` first.
- Overlay behavior is purely env-driven; reproducing a job requires capturing the exact CI env set.

