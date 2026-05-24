# Research: sources/multimedia/sof/zephyr/test/userspace/test_intel_ssp_dai.c

Source group: `group-026240-e630e93db118`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/sof/zephyr/test/userspace/README.md`
- Purpose: documents the user-space test suite for Intel ADSP in Zephyr/SOF, including DMA, DAI, LL scheduler, and mailbox coverage.
- Important symbols/configuration: build flags `CONFIG_SOF_BOOT_TEST_STANDALONE`, `CONFIG_SOF_USERSPACE_INTERFACE_DMA`, `CONFIG_SOF_USERSPACE_LL`; target overlays for Panther Lake; QEMU target `qemu_xtensa_mmu`.
- Dependencies: `xtensa-build-zephyr.py`, `cavstool.py`, Zephyr Intel ADSP platform support, host-side HDA test flow.
- Integration role: entry point for running these tests on real hardware and simulator; maps this suite to related Zephyr kernel-space HDA tests.
- Risks: host-runner coupling (`cavstool.py`) can hide whether failures are firmware-side or host-orchestration-side; README notes these tests are subset validation, not full driver qualification.
- Study notes: compare with `zephyr/tests/boards/intel_adsp/hda/` for deeper DMA coverage and to distinguish syscall-layer validation from raw driver behavior.

### `sources/multimedia/sof/zephyr/test/userspace/ksem.c`
- Purpose: validates Zephyr user-thread behavior with kernel semaphores (`k_sem`) and syscall semaphores (`sys_sem`) under memory-domain constraints.
- Important symbols/configuration: `USER_STACKSIZE=2048`; `K_SEM_DEFINE(user_sem, 0, 1)`; tests `user_space` and `test_sys_sem`; page-aligned `simple_sem` buffer (4096 bytes) with `K_MEM_PARTITION_P_RW_U_RW`.
- Dependencies: Zephyr threading, `k_thread_access_grant`, `k_mem_domain_*`, `sys_sem_*`, ztest assertions, SOF boot test log module.
- Integration role: exercises core userspace permission model needed by SOF components that synchronize user and privileged contexts.
- Risks: inline comments indicate a known instability/crash path around `sys_sem_take(&simple_sem.sem1, K_MSEC(20))`; memory-domain/partition ordering is delicate and likely architecture-sensitive.
- Study notes: this file is partly a repro harness for userspace semaphore/mem-domain issues; useful for debugging DSP crashes tied to syscall object placement and access grants.

### `sources/multimedia/sof/zephyr/test/userspace/test_intel_hda_dma.c`
- Purpose: tests SOF DMA syscall-layer usage from user mode for host HDA DMA (DSP-to-host transfer), coordinated with host-side validation.
- Important symbols/configuration: `TEST_BUF_SIZE=256`, `TEST_CHANNEL=0`, `HD_DMA_BUF_ALIGN=128`; semaphores `ipc_sem_wake_user/kernel`; alignment from `DMA_BUF_ADDR_ALIGNMENT(DT_NODELABEL(hda_host_in))`; IPC timeout `1500 ms`.
- Dependencies: SOF DMA API (`sof_dma_*`), Zephyr device tree/device model, Intel ADSP IPC/HDA helpers (`hda_ipc_msg`, `intel_adsp_ipc_set_message_handler`), ztest.
- Integration role: bridges user-thread DMA setup with kernel-side host-link orchestration (`IPCCMD_HDA_RESET/CONFIG/START/VALIDATE`), validating data path and userspace-access plumbing.
- Risks: busy-wait loop with microsecond sleeps and hard iteration bound (`i < 100`) is timing-sensitive; relies on external host behavior and IPC synchronization; `sof_dma_get` returns kernel-memory-backed object pointers by design, so access assumptions must hold.
- Study notes: strongest end-to-end test in this set because it verifies payload correctness (`msg_validate_res == 1`) rather than only API success.

### `sources/multimedia/sof/zephyr/test/userspace/test_intel_ssp_dai.c`
- Purpose: validates userspace access to SOF DAI + DMA interfaces for SSP flows, focusing on programming/configuration paths rather than real host-synchronized transfer correctness.
- Important symbols/configuration: `USER_STACKSIZE=8192`; `TEST_CHANNEL_OUT=3`, `TEST_CHANNEL_IN=4`; `SSP_DEVICE=ssp00`; handcrafted SSP v3 NHLT-like blob in `call_dai_set_ssp_v3_config_48k_2ch_32bit`.
- Dependencies: SOF DAI/DMA APIs, copier/SSP internal headers, Zephyr DT devices (`hda_link_out`, `hda_link_in`, SSP node), DAI trigger/state transitions.
- Integration role: mimics production control-plane flows (probe, config, pre-start/start, status, stop/remove) from a user thread, including DMA and DAI coordination.
- Risks: blob fields are hardcoded to one topology/rate/format assumption; host environment requirement (`HDAMLI2S` offload) can make failures environment-dependent; assertions check status movement but not actual audio payload integrity.
- Study notes: useful as syscall and sequence regression coverage; less useful for functional audio-data validation without an external synchronized loopback harness.

### `sources/multimedia/sof/zephyr/test/userspace/test_ll_task.c`
- Purpose: tests low-latency scheduler/task usage and pipeline allocation behavior in userspace context.
- Important symbols/configuration: UUID `test_task_uuid`; app mem partition `userspace_ll_part`; shared counter `test_runs`; LL scheduling with `schedule_task(..., 0, 1000)` (1 ms period).
- Dependencies: SOF scheduler/LL domain APIs, pipeline APIs, userspace heap/mem-domain helpers (`zephyr_ll_task_alloc`, `zephyr_ll_mem_domain`, `zephyr_ll_user_heap`), Zephyr ztest.
- Integration role: validates that userspace can allocate LL tasks, schedule/cancel/free them, and create pipelines on the intended user heap.
- Risks: timing-based execution check (`k_sleep(10 ms)`) can be flaky under load; comment indicates work-in-progress parity with pipeline scheduling internals; no deep validation of callback jitter/deadline behavior.
- Study notes: good smoke test for userspace LL control-plane correctness and heap routing, not a performance/real-time qualification test.

### `sources/multimedia/sof/zephyr/test/userspace/test_mailbox.c`
- Purpose: verifies `sof/lib/mailbox.h` write path from both kernel and user contexts.
- Important symbols/configuration: writes `ipc4_pipeline_registers` into mailbox SW regs at `offsetof(struct ipc4_fw_registers, pipeline_regs)`; uses `user_access_to_mailbox()` to grant user-thread access.
- Dependencies: SOF mailbox API, userspace helper API, Zephyr mem domains and threads, IPC4 register definitions (with note that test still applies to IPC3 targets).
- Integration role: confirms mailbox register write API can be safely exposed to userspace with explicit domain/thread access setup.
- Risks: test is write-only and does not read back/verify register contents; scope is narrow (single mailbox region/structure); correctness depends on platform mailbox mapping via helper.
- Study notes: a targeted permission-and-path smoke test; pair with mailbox read/host-observable checks if stronger validation is needed.

