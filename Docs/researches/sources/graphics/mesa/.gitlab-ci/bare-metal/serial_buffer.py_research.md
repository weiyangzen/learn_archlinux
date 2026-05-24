# Research: sources/graphics/mesa/.gitlab-ci/bare-metal/serial_buffer.py

Source group: `group-020553-993e3d8d76bc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/.gitlab-ci/bare-metal/.editorconfig`
- **Purpose:** Enforces shell script formatting in this directory scope.
- **Important symbols/config:** `[*.sh]` with `indent_size = 2`.
- **Dependencies:** Consumed by editors/IDE plugins that support EditorConfig.
- **Integration role:** Keeps CI helper scripts stylistically consistent, reducing churn in reviews.
- **Risks:** Very narrow rule set; tabs, line endings, and charset are not constrained here.
- **Study notes:** Minimal policy file; likely relies on repo-global `.editorconfig` for broader defaults.

## `sources/graphics/mesa/.gitlab-ci/bare-metal/bm-init.sh`
- **Purpose:** Rootfs init entrypoint for bare-metal DUTs; runs staged init then idles.
- **Important symbols/config:** `/init-stage1.sh`, `/init-stage2.sh`, `CURRENT_SECTION=dut_boot`, `sleep 6000`.
- **Dependencies:** Expects stage scripts to exist in rootfs and be executable.
- **Integration role:** Invoked as `/init` on DUT; gates stage2 execution on stage1 success.
- **Risks:** Fixed long sleep can hide failure modes and tie up devices; no explicit logging beyond stage scripts.
- **Study notes:** Exit behavior is intentionally suppressed to avoid kernel panic noise from PID 1 exit.

## `sources/graphics/mesa/.gitlab-ci/bare-metal/gitlab-ci.yml`
- **Purpose:** Defines reusable GitLab CI templates for bare-metal ARM GL/VK test jobs.
- **Important symbols/config:** `.baremetal-test`, arch-specific variants, sanitizer variants (`DEQP_FORCE_ASAN`), `BM_ROOTFS`, `S3_ARTIFACT_NAME`, `HWCI_TEST_SCRIPT`, `needs`, junit artifact report.
- **Dependencies:** External templates/anchors (`.test`, `.download_s3`, `.use-debian/*`), upstream build jobs (`debian-*`), and artifact naming conventions.
- **Integration role:** Connects build artifacts to hardware test runners and standardizes artifact/report collection.
- **Risks:** `needs.optional: true` can mask missing producer jobs; mis-set `DEBIAN_ARCH`/artifact names can silently break runtime prep.
- **Study notes:** This file is mostly composition glue; execution semantics are distributed across referenced templates/scripts.

## `sources/graphics/mesa/.gitlab-ci/bare-metal/poe-off`
- **Purpose:** Powers off DUT PoE port via SNMP.
- **Important symbols/config:** `BM_POE_INTERFACE`, `BM_POE_ADDRESS`, optional `BM_POE_BASE`, OID `mib-2.105.1.1.1.3.1.<port>`, SNMP value `i 2`.
- **Dependencies:** `snmpset`, `flock`, reachable PoE switch, community string `mesaci`.
- **Integration role:** Used as power-control primitive by higher-level orchestration (`BM_POWERDOWN`).
- **Risks:** Hardcoded community string and direct OID math; failures only surfaced via command exit.
- **Study notes:** Locking on `/var/run/poe.lock` serializes concurrent PoE operations on shared runners.

## `sources/graphics/mesa/.gitlab-ci/bare-metal/poe-on`
- **Purpose:** Power-cycles DUT PoE port (off then on) to force clean boot.
- **Important symbols/config:** Same env vars/OID logic as `poe-off`; `SNMP_OFF="i 2"` then `SNMP_ON="i 1"` with `sleep 3s`.
- **Dependencies:** Same as `poe-off`.
- **Integration role:** Typical `BM_POWERUP` action passed into boot orchestration.
- **Risks:** Fixed 3s delay may be insufficient/excessive across switches; repeated toggles can stress hardware.
- **Study notes:** Uses lock for both transitions, but as separate calls with a sleep gap.

## `sources/graphics/mesa/.gitlab-ci/bare-metal/poe-powered.sh`
- **Purpose:** End-to-end CI driver for PoE-managed bare-metal testing with NFS/TFTP boot setup and retry logic.
- **Important symbols/config:** Mandatory runner vars (`BM_SERIAL`, `BM_POE_*`, `BM_POWERUP`, `BM_POWERDOWN`), job vars (`BM_ROOTFS`, `BM_BOOTFS|BM_KERNEL+BM_DTB`, `BM_CMDLINE`), retries (`ATTEMPTS=3`), timeouts (`BOOT_PHASE_TIMEOUT_SECONDS`, `TEST_PHASE_TIMEOUT_MINUTES`), structured logging (`custom_logger.py`), execution (`poe_run.py`).
- **Dependencies:** Mounted `/nfs` and `/tftp`, `rsync`, `curl`, `tar`, Python scripts, `setup-test-env.sh`, `rootfs-setup.sh`.
- **Integration role:** Main orchestration layer bridging GitLab job context, filesystem/image prep, hardware boot/test cycle, and artifact return (`results/`).
- **Risks:** Heavy reliance on environment correctness; unquoted expansions and broad `set +e` section can make failure attribution harder.
- **Study notes:** Distinguishes boot failures (`ret == 2`) from test failures for retry policy; always closes DUT job metadata.

## `sources/graphics/mesa/.gitlab-ci/bare-metal/poe_run.py`
- **Purpose:** Monitors serial output during power-on test run, detects boot/test outcomes, and returns CI exit code.
- **Important symbols/config:** `PoERun` class, `SerialBuffer`, regex triggers (`Booting Linux`, kernel panic marker, GPU/network known-failure signatures, `hwci: mesa: exit_code: N`), return code `2` for boot-detection failure.
- **Dependencies:** `custom_logger.CustomLogger`, `serial_buffer.SerialBuffer`, shell power commands.
- **Integration role:** Core runtime state machine used by `poe-powered.sh`; its exit codes drive retry and job status.
- **Risks:** Regex-based heuristics can miss changed log strings; always calls powerdown but ignores its return code for final status.
- **Study notes:** Separates boot and test phases in structured logs, improving fleet-level triage.

## `sources/graphics/mesa/.gitlab-ci/bare-metal/rootfs-setup.sh`
- **Purpose:** Prepares NFS rootfs content for DUT boot and test execution.
- **Important symbols/config:** Copies init scripts (`bm-init.sh`, `init*.sh`), propagates JWT (`S3_JWT_FILE`), writes `set-job-env-vars.sh` via `filter_env_vars`, syncs Mesa install tree into `$CI_PROJECT_DIR/install/` inside rootfs.
- **Dependencies:** Env vars (`BM`, `CI_COMMON`, `CI_PROJECT_DIR`, `SCRIPTS_DIR`), `rsync`, helper function `filter_env_vars` from sourced env script.
- **Integration role:** Called by `poe-powered.sh` after rootfs sync, before power-up.
- **Risks:** Sensitive env propagation must be filtered correctly; incorrect paths break DUT-side init/test.
- **Study notes:** Creates `results/` in rootfs so DUT-side scripts can deposit artifacts predictably.

## `sources/graphics/mesa/.gitlab-ci/bare-metal/serial_buffer.py`
- **Purpose:** Serial I/O utility that captures serial bytes, persists logs, emits decoded lines, and supports timeout-driven consumers.
- **Important symbols/config:** `SerialBuffer` class, dual read modes (`dev` vs `file`), `byte_queue`/`line_queue`, sentinel-based shutdown, `lines(timeout, phase)` generator, fixed serial settings (`115200`).
- **Dependencies:** `pyserial` (`serial.Serial`), `threading`, `queue`, file I/O.
- **Integration role:** Underpins `poe_run.py` log monitoring and can also replay/merge streams in other tooling.
- **Risks:** Threaded lifecycle is subtle; partial line handling and decode replacement may hide byte-level issues; serial timeout behavior depends on driver/read semantics.
- **Study notes:** Designed to prevent device buffer overflow by continuously draining serial in a dedicated thread.

