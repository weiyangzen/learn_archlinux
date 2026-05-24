# Research: sources/virtualization-containers/qemu/docs/devel/submitting-a-pull-request.rst

Source group: `group-036167-dfcefafe000f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/docs/devel/submitting-a-patch.rst`
- **Purpose:** Canonical workflow for contributing QEMU patches via mailing list, from patch prep to review iterations.
- **Important symbols/config:** `Signed-off-by`, `Fixes:`, `Resolves:`, `Buglink:`, `Based-on: $MESSAGE_ID`, version tags (`[PATCH v2]`), tools `scripts/checkpatch.pl`, `scripts/get_maintainer.pl`, `git format-patch`, `git send-email`, `b4`, `git-publish`.
- **Dependencies:** `qemu-devel@nongnu.org`, MAINTAINERS metadata, patchew/lore tooling, CI behavior, git email toolchain.
- **Integration role:** Defines social/technical contract for all upstreaming; tightly coupled with maintainer review and stable backport process.
- **Risks:** Missing signoff/CC/threading/version history can stall or invalidate submissions; mixing semantic and mechanical changes harms reviewability and bisectability.
- **Study notes:** Treat this as process spec; especially important are series structuring, cover letter quality, and resend discipline.

## `sources/virtualization-containers/qemu/docs/devel/submitting-a-pull-request.rst`
- **Purpose:** Rules for QEMU pull requests, mainly for submaintainers.
- **Important symbols/config:** Subject prefix `PULL`, `"not for master"` convention, required signed tag (GPG), preserved `Reviewed-by`/`Acked-by`, resend patches threaded under PR.
- **Dependencies:** `git request-pull`, `git format-patch --cover-letter`, signed tags, prior mailing-list review state.
- **Integration role:** Bridge from reviewed patch series to maintainer ingestion path.
- **Risks:** PRs for unreviewed code or missing signoffs/tags undermine trust and may be rejected.
- **Study notes:** Core heuristic is “don’t send PR unless asked”.

## `sources/virtualization-containers/qemu/docs/devel/tcg-icount.rst`
- **Purpose:** Explains TCG instruction counting (`icount`) for virtual time alignment and determinism/record-replay.
- **Important symbols/config:** `TimersState`, `QEMU_CLOCK_VIRTUAL`, per-vCPU `icount_decr`, `CF_USE_ICOUNT`, `gen_io_start()`, TB regeneration to hit timer boundaries.
- **Dependencies:** TCG system emulation path, timer subsystem, translator cooperation for I/O instructions.
- **Integration role:** Couples translation budgeting with timer expiry and accurate I/O-visible instruction counts.
- **Risks:** Incompatible with MTTCG; missing `gen_io_start()` or wrong TB termination around I/O breaks correctness/determinism.
- **Study notes:** Key mental model is “budgeted TB execution with forced exits near timing-sensitive operations”.

## `sources/virtualization-containers/qemu/docs/devel/tcg-ops.rst`
- **Purpose:** Reference for TCG IR semantics, operand/type system, helper rules, backend constraints, and opcode catalog.
- **Important symbols/config:** temp classes (`TEMP_GLOBAL`, `TEMP_TB`, etc.), types (`TCG_TYPE_*`), helper flags (`TCG_CALL_NO_*`), barrier op `mb`, memory ops `qemu_ld/st_*`, rule “use `tcg_gen_*` not raw op emission”.
- **Dependencies:** Backend (`tcg-target.h`, `tcg-target.c.inc`), translator emitters, optimization/liveness passes, host register constraints.
- **Integration role:** Contract between guest translators and host codegen backends.
- **Risks:** UB/unspecified behavior ops (division/shift edge cases), invalid global memory assumptions with `ld/st`, constraint mistakes causing bad codegen.
- **Study notes:** Learn by mapping guest translator patterns to IR ops and helper annotations.

## `sources/virtualization-containers/qemu/docs/devel/tcg-plugins.rst`
- **Purpose:** Plugin API model for dynamic out-of-tree instrumentation of TCG execution.
- **Important symbols/config:** exported `qemu_plugin_version`, `qemu_plugin_install`, API min/current via `qemu_info_t`, scoreboard inline ops, idle/resume callbacks.
- **Dependencies:** `include/plugins/qemu-plugin.h` kernel-doc API, callback/RCU/locking internals, MTTCG-safe behavior.
- **Integration role:** Observability/analysis extension point without exposing full translator internals.
- **Risks:** Callback handle lifetime is ephemeral; uninstall is asynchronous; API may break across versions.
- **Study notes:** Persist queried metadata immediately in callbacks; prefer upstreaming plugins for API drift handling.

## `sources/virtualization-containers/qemu/docs/devel/tcg.rst`
- **Purpose:** High-level internals of QEMU dynamic translation (TBs, chaining, invalidation, MMU, exceptions, profiling).
- **Important symbols/config:** `tcg_gen_lookup_and_goto_ptr`, `tcg_gen_goto_tb`, `tcg_gen_exit_tb`, TB state keys via `cpu_get_tb_cpu_state()`, perf options `-perfmap`/`-jitdump`.
- **Dependencies:** exec loop, TB cache, MMU/TLB, signal handlers, host perf tooling.
- **Integration role:** Explains runtime control flow between translated code and main loop.
- **Risks:** Incorrect chaining conditions (state/page boundary) can misexecute; self-modifying code invalidation is critical for correctness.
- **Study notes:** Focus on direct block chaining lifecycle and when forced main-loop exits are mandatory.

## `sources/virtualization-containers/qemu/docs/devel/tracing.rst`
- **Purpose:** End-to-end tracing infrastructure: event declaration, generation, runtime control, and backend selection.
- **Important symbols/config:** `trace-events` files, `trace_events_subdirs`, generated `trace-<subdir>.*`, runtime `--trace`, monitor `trace-event`, backend selection `--enable-trace-backends=...`, event property `disable`.
- **Dependencies:** `tracetool`, build system, backend-specific stacks (simple/log/ftrace/syslog/ust/dtrace).
- **Integration role:** Unified observability layer across subsystems with compile-time and runtime controls.
- **Risks:** Type/format mismatch in event declarations, wrong `trace-events-all` during simpletrace analysis, noisy events with overhead if not guarded.
- **Study notes:** Use correlator fields and state transitions in event design; gate expensive trace arg computation via `trace_event_get_state_backends()`.

## `sources/virtualization-containers/qemu/docs/devel/trivial-patches.rst`
- **Purpose:** Process for routing small low-risk patches that otherwise get neglected.
- **Important symbols/config:** CC `qemu-trivial@nongnu.org`, scope constraints (few lines, short series), rotating trivial-patches tree.
- **Dependencies:** Mailing-list review flow and rotating team maintainership.
- **Integration role:** Backlog relief lane for lightly-owned code areas.
- **Risks:** Misclassifying non-trivial changes can bypass needed subsystem scrutiny.
- **Study notes:** Useful escalation path for tiny fixes outside active maintainer coverage.

## `sources/virtualization-containers/qemu/docs/devel/uefi-vars.rst`
- **Purpose:** Describes host-side UEFI variable service as alternative to guest SMM-based variable protection.
- **Important symbols/config:** devices `uefi-vars-x64` / `uefi-vars-sysbus`, `jsonfile=` config, reimplemented handlers (`EfiSmmVariableProtocol`, `VarCheckPolicyLibMmiHandler`) and consumed events.
- **Dependencies:** Firmware request serialization protocol, virtual device trap path, secure boot requirements.
- **Integration role:** Enables secure variable handling without guest SMM/EL3 emulation dependency.
- **Risks:** Increased host attack surface and code duplication versus edk2 logic.
- **Study notes:** Key tradeoff is simplification of guest privilege emulation vs host-side trust expansion.

## `sources/virtualization-containers/qemu/docs/devel/ui.rst`
- **Purpose:** Placeholder entry for UI subsystem docs, currently exposing clipboard API reference.
- **Important symbols/config:** kernel-doc include of `include/ui/clipboard.h`.
- **Dependencies:** Actual details live in header kernel-doc, not this rst body.
- **Integration role:** Index node pointing readers to API-level documentation.
- **Risks:** Minimal narrative context; discoverability depends on reading header docs directly.
- **Study notes:** Treat as stub; real study target is `clipboard.h`.

## `sources/virtualization-containers/qemu/docs/devel/vfio-iommufd.rst`
- **Purpose:** Explains VFIO dual backend model (legacy container vs iommufd) and operational usage.
- **Important symbols/config:** `-object iommufd,id=...[,fd=]`, `-device vfio-pci,...,iommufd=...`, secure context ops (`bind_iommufd`/`attach_ioas` vs `set_container`/`set_iommu`), `CONFIG_IOMMUFD`.
- **Dependencies:** Linux `/dev/iommu`, VFIO cdev `/dev/vfio/devices/vfioX`, QEMU VFIOAddressSpace/memory listener path.
- **Integration role:** Abstract container base allows generic VFIO code to target either DMA mapping backend.
- **Risks:** Known caveats include PCI P2P DMA mapping gaps, mdev FD-passing detection limits, strict requirements with `intel_iommu x-flts=on`.
- **Study notes:** Understand backend selection logic and command-line object wiring first.

## `sources/virtualization-containers/qemu/docs/devel/virtio-backends.rst`
- **Purpose:** Developer guidance for implementing VirtIO device backends and transport variants in QEMU.
- **Important symbols/config:** QOM hierarchy (`TYPE_VIRTIO_DEVICE`), PCI proxy pattern (`VirtIOPCIProxy` + embedded vdev), backend choices (in-QEMU, vhost, vhost-user), APIs `vhost_dev_init` vs `vhost_user_backend_dev_init`.
- **Dependencies:** QOM type system, VirtIO transport devices, chardev control channel for vhost-user.
- **Integration role:** Connects device model structure to backend execution model selection.
- **Risks:** Doc explicitly contains a speculative note around `VirtIOPCIProxy`; design details may require code confirmation.
- **Study notes:** Compare virtio-blk and virtio-gpu patterns to choose inheritance/composition strategy.

## `sources/virtualization-containers/qemu/docs/devel/writing-monitor-commands.rst`
- **Purpose:** Practical guide for adding QMP commands and optional HMP wrappers via QAPI.
- **Important symbols/config:** schema definitions (`command`, `struct`, `returns`, optional `*field`), generated `qmp_*` signatures, `Error **errp`, `error_setg/error_set`, HMP glue (`hmp_handle_error`), unstable human-text pattern with `HumanReadableText` and feature `unstable`.
- **Dependencies:** QAPI schema modules, generated C bindings, monitor command tables (`hmp-commands*.hx`).
- **Integration role:** Standard path to expose internal functionality through stable machine APIs and human operator commands.
- **Risks:** Returning unstructured text for machine-facing APIs harms stability; misuse of optional fields/ownership can leak or break ABI expectations.
- **Study notes:** Follow “QMP-first, HMP-on-top” and model data explicitly unless command is intentionally unstable debug aid.

## `sources/virtualization-containers/qemu/docs/devel/zoned-storage.rst`
- **Purpose:** Overview of zoned block device models in QEMU block layer and emulation/pass-through usage.
- **Important symbols/config:** zoned modes `BLK_Z_HM`, `BLK_Z_HA`, `BLK_Z_NONE`; propagation via `BlockDriverState::bl` (`BlockLimits`); zoned APIs (report zones, zone ops, zone append); sample `qemu-io`/`virtio-blk` invocation.
- **Dependencies:** block graph (leaf to backend propagation), device users like `virtio-blk`, host zoned devices (`/dev/nullb0` example).
- **Integration role:** Enables guest-visible zoned semantics through block layer capability propagation and controller emulation.
- **Risks:** Model mismatch (host-aware vs host-managed) can cause incorrect write behavior assumptions; pass-through capabilities depend on stack (e.g., NVMe ZNS via VFIO full adapter).
- **Study notes:** Start with mode semantics and how they propagate to frontend emulations before testing zone commands.

