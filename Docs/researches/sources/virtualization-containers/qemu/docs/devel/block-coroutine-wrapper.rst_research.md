# Research: sources/virtualization-containers/qemu/docs/devel/block-coroutine-wrapper.rst

Source group: `group-036165-22413543f3b7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/docs/devel/atomics.rst`
- **Purpose:** Defines QEMU’s concurrency model around C11 atomics, barriers, and acquire/release pairing rules for low-level lock-free paths.
- **Important symbols/config:** `qemu/atomic.h`; `qatomic_*`; `smp_rmb/wmb/mb`; `smp_mb__before_rmw`/`after_rmw`; `qatomic_set_mb`; `barrier()`.
- **Dependencies:** C11 memory model semantics, architecture memory-order guarantees, and higher-level sync primitives (mutexes, condvars, RCU, `QemuEvent`, `QemuLockCnt`).
- **Integration role:** Reference doc for writing/reading hot-path synchronization across subsystems and guest/host interaction points.
- **Risks:** Mispaired acquire/release, assuming Linux-kernel atomic semantics map 1:1 to QEMU, and RMW ordering misunderstandings causing subtle races.
- **Study notes:** Treat this as normative for memory-order reasoning; cross-read with `rcu`/`lockcnt` docs and inspect real call-sites of `smp_mb__after_rmw()`.

## `sources/virtualization-containers/qemu/docs/devel/bitops.rst`
- **Purpose:** Entry point for QEMU bit-operations API.
- **Important symbols/config:** `qemu/bitops.h` (kernel-doc generated).
- **Dependencies:** Underlying header docs for exact function contracts.
- **Integration role:** API index node for reusable bit manipulation utilities.
- **Risks:** This page is minimal; developers may miss semantics if they don’t read header docs.
- **Study notes:** Go directly to `include/qemu/bitops.h` for behavior and atomicity expectations.

## `sources/virtualization-containers/qemu/docs/devel/block-coroutine-wrapper.rst`
- **Purpose:** Explains auto-generation of sync wrappers for `coroutine_fn` block-layer APIs.
- **Important symbols/config:** `co_wrapper` marker, `scripts/block-coroutine-wrapper.py`, Meson `block_gen_c`, generated `block/block-gen.c`, core API in `block/block-gen.h`.
- **Dependencies:** Block coroutine context rules, `BDRV_POLL_WHILE()`, Meson input file lists.
- **Integration role:** Standardizes coroutine/non-coroutine bridging in block subsystem.
- **Risks:** Missing `co_wrapper` annotation or Meson input registration silently omits wrapper; hand-written wrappers can diverge.
- **Study notes:** Validate declaration placement (`block/coroutines.h` / `include/block/block.h`) and generated output during build.

## `sources/virtualization-containers/qemu/docs/devel/build-environment.rst`
- **Purpose:** Describes host dependency setup across Linux/macOS/Windows, with `libvirt-ci`/`lcitool` as canonical source.
- **Important symbols/config:** `qemu-minimal.yml` vs `qemu.yml`; package-manager commands; MSYS2 env choices (`MINGW64`, `CLANGARM64`); Windows aarch64 cross flags.
- **Dependencies:** System package managers, Python, Meson/Ninja toolchain, distro packaging metadata.
- **Integration role:** Operational guide to get reproducible build prerequisites.
- **Risks:** Distro `build-dep` may lag new deps; MSYS2 environment mismatch causes missing packages; Windows-aarch64 CPU detection pitfalls.
- **Study notes:** Prefer generated `lcitool` recipes for CI parity; treat package-manager quick commands as best-effort baseline.

## `sources/virtualization-containers/qemu/docs/devel/build-system.rst`
- **Purpose:** Architecture-level explanation of QEMU’s 3-stage build (`configure` → Meson → Make wrapper).
- **Important symbols/config:** `config-host.mak`, `config-meson.cross`, `pyvenv`, sourcesets (`common_ss`, `system_ss`, `specific_ss`, modules), `scripts/meson-buildoptions.sh`.
- **Dependencies:** POSIX shell in `configure`, Meson/Ninja, Python venv and `pythondeps.toml`, GNU Make orchestration.
- **Integration role:** Core mental model for adding features, checks, targets, scripts, and dependency probes safely.
- **Risks:** Bash-isms in `configure`, Python interpreter mismatch, stale buildoptions script, wrong sourceset/module placement.
- **Study notes:** For most changes, edit Meson first; only touch `configure` for host/tool detection or Python-env bootstrapping concerns.

## `sources/virtualization-containers/qemu/docs/devel/clocks.rst`
- **Purpose:** Defines QOM clock-tree modeling API for device input/output clocks and propagation semantics.
- **Important symbols/config:** `TYPE_CLOCK`; `qdev_init_clock_in/out`, `qdev_init_clocks`, `clock_set_source`, `clock_set_mul_div`, `clock_update_*`, `VMSTATE_CLOCK`.
- **Dependencies:** QOM/QDev lifecycle, reset/migration phases, iothread lock discipline for side-effectful updates.
- **Integration role:** Canonical contract for board/device timing wiring, callback behavior, and migration-safe clock state handling.
- **Risks:** Updating clocks during forbidden phases (migration/reset enter), forgetting `clock_propagate()` after mul/div changes, migration compatibility regressions.
- **Study notes:** Distinguish `clock_set_*` (state only) vs `clock_update_*` (state + propagate); enforce wiring via `clock_has_source()` in `realize`.

## `sources/virtualization-containers/qemu/docs/devel/code-of-conduct.rst`
- **Purpose:** Behavioral baseline for respectful and harassment-free collaboration.
- **Important symbols/config:** Links to `conflict-resolution` escalation path.
- **Dependencies:** Community communication channels (mailing list, IRC, events, issue tracker).
- **Integration role:** Governance policy used in contributor interactions and moderation decisions.
- **Risks:** Ignoring boundaries around harassment/privacy; unresolved interpersonal conflict harms project throughput.
- **Study notes:** Pair with conflict-resolution doc for reporting and enforcement process.

## `sources/virtualization-containers/qemu/docs/devel/code-provenance.rst`
- **Purpose:** Legal/process rules for contribution provenance via mandatory DCO sign-offs.
- **Important symbols/config:** `Signed-off-by`, DCO clauses, tag taxonomy (`Reviewed-by`, `Acked-by`, `Tested-by`, etc.), AI-content policy.
- **Dependencies:** Git commit workflow, maintainer review/queueing process, mailing-list submission norms.
- **Integration role:** Compliance gate for accepting patches and tracing authorship responsibility.
- **Risks:** Missing/incorrect sign-offs, misordered multi-author tags, uncertain copyright/licensing from generated content.
- **Study notes:** Strongly note current policy: contributions believed to include LLM-generated content are declined.

## `sources/virtualization-containers/qemu/docs/devel/codebase.rst`
- **Purpose:** High-level map of QEMU repo subsystems and directory responsibilities.
- **Important symbols/config:** `MAINTAINERS` as canonical subsystem index; links to subsystem docs and source tree.
- **Dependencies:** External GitLab and docs anchors for navigation.
- **Integration role:** Onboarding/reference index for locating code ownership and architecture areas.
- **Risks:** Directory overview can lag ongoing refactors; incomplete subsystem docs mean source is authoritative.
- **Study notes:** Use this as navigation, then pivot quickly to subsystem-specific docs + current source.

## `sources/virtualization-containers/qemu/docs/devel/conflict-resolution.rst`
- **Purpose:** Defines conflict handling escalation path and possible remedies.
- **Important symbols/config:** Contact `qemu@sfconservancy.org`; leadership committee role and confidentiality.
- **Dependencies:** Code-of-conduct enforcement framework.
- **Integration role:** Procedural counterpart to behavioral policy.
- **Risks:** Delayed escalation in severe cases; ambiguity about scope/purview if reports lack references.
- **Study notes:** Practical sequence is direct resolution/mediation first, then committee escalation when needed.

## `sources/virtualization-containers/qemu/docs/devel/control-flow-integrity.rst`
- **Purpose:** Documents QEMU’s Clang-based forward-edge CFI hardening.
- **Important symbols/config:** `--enable-cfi`, `--enable-debug-cfi`, `QEMU_DISABLE_CFI`, implicit LTO, LLVM toolchain (`llvm-ar`, optionally `lld`).
- **Dependencies:** Clang (and for fuzzing combo, newer Clang/lld), compile-time visibility of call targets.
- **Integration role:** Security hardening guidance for production builds and CFI-incompatible code paths.
- **Risks:** False positives in JIT/dlopen/plugin/module/signal-handler patterns; disabling CFI too broadly weakens protection.
- **Study notes:** Disable CFI at **caller** sites only where justified and documented.

## `sources/virtualization-containers/qemu/docs/devel/crypto.rst`
- **Purpose:** Crypto section index.
- **Important symbols/config:** Toctree currently points to `luks-detached-header`.
- **Dependencies:** Sphinx toctree wiring.
- **Integration role:** Documentation hub entry for cryptography topics.
- **Risks:** Minimal content may hide other crypto-relevant internals if not cross-linked elsewhere.
- **Study notes:** Follow through to LUKS-specific doc; inspect `crypto/` source for broader implementation detail.

## `sources/virtualization-containers/qemu/docs/devel/decodetree.rst`
- **Purpose:** Formal DSL spec for instruction decode generation (fields, formats, args, patterns, groups).
- **Important symbols/config:** `%field`, `&args`, `@format`, pattern/group syntax `{}` / `[]`, translator call conventions (`trans_*`).
- **Dependencies:** TCG translator architecture and generated decoder pipeline.
- **Integration role:** Core tool for target instruction decoder definition and maintenance.
- **Risks:** Field dependency loops, overlap errors, confusing control vs no-overlap grouping semantics.
- **Study notes:** Keep a worked example handy; verify emitted matching/ordering behavior when specializing instructions.

## `sources/virtualization-containers/qemu/docs/devel/docs.rst`
- **Purpose:** Explains QEMU docs pipeline (`.rst`, Sphinx, `.hx` processing).
- **Important symbols/config:** `scripts/hxtool`, `docs/sphinx/hxtool.py`, directives `HXCOMM`, `SRST`, `ERST`, `DEFHEADING`, `ARCHHEADING`.
- **Dependencies:** Sphinx extensions and dual-use `.hx` sources (C + docs).
- **Integration role:** Critical for command-line/HMP help text and manual consistency.
- **Risks:** Bad `.hx` structure breaks either C header generation or docs; duplicate labels in `qemu-options.hx`.
- **Study notes:** Prefer `SRST()` generated labels over manual rST labels in dual-included files.

## `sources/virtualization-containers/qemu/docs/devel/ebpf_rss.rst`
- **Purpose:** Describes eBPF-based RSS path for virtio-net/TAP, including vhost=on cases.
- **Important symbols/config:** `--enable-bpf`; `CONFIG_EBPF`; `EBPFRSSContext`; `EBPFRSSConfig`; maps for config/key/indirection; `set_steering_ebpf`.
- **Dependencies:** Linux TAP support, libbpf/bpftool toolchain for skeleton regeneration, kernel features (bounded loops; ~5.8+).
- **Integration role:** Network datapath scaling and queue steering strategy alongside in-QEMU RSS fallback.
- **Risks:** eBPF load/set failures silently fall back; hash reporting limitations; config mismatch across tap/vhost/virtio options.
- **Study notes:** Validate runtime mode matrix (`rss`/`hash`/`vhost`) and whether guest-visible features match actual behavior.

## `sources/virtualization-containers/qemu/docs/devel/index-api.rst`
- **Purpose:** Toctree index for internal API reference docs.
- **Important symbols/config:** Entries like `bitops`, `memory`, `qom-api`, `qdev-api`, etc.
- **Dependencies:** Sphinx-generated kernel-doc and sibling rst files.
- **Integration role:** Navigation layer for API-focused developer reading.
- **Risks:** Missing/broken refs reduce discoverability.
- **Study notes:** Good starting point when tracing API contracts before source deep dive.

## `sources/virtualization-containers/qemu/docs/devel/index-build.rst`
- **Purpose:** Build-system documentation index.
- **Important symbols/config:** Includes `build-system`, `build-environment`, `kconfig`, `docs`, `qapi-*`, `control-flow-integrity`.
- **Dependencies:** Sphinx toctree consistency.
- **Integration role:** Curates build-related docs into one path.
- **Risks:** Stale ordering can hide important prerequisites for new contributors.
- **Study notes:** Use as reading order for build modifications: architecture → environment → Kconfig/options.

## `sources/virtualization-containers/qemu/docs/devel/index-internals.rst`
- **Purpose:** Toctree index for internal subsystem docs.
- **Important symbols/config:** References `atomics`, `rcu`, `clocks`, `migration/index`, `virtio-backends`, etc.
- **Dependencies:** Internal subsystem documents.
- **Integration role:** Primary navigation hub for non-API subsystem behavior.
- **Risks:** Partial coverage; some subsystems still source-first.
- **Study notes:** Pair this index with `codebase.rst` for breadth-first exploration.

## `sources/virtualization-containers/qemu/docs/devel/index-process.rst`
- **Purpose:** Toctree index for community/development process docs.
- **Important symbols/config:** Includes conduct, maintainers, submitting patches/PRs, provenance, stable process, rust process notes.
- **Dependencies:** Governance/process rst pages.
- **Integration role:** Procedural onboarding and contribution workflow.
- **Risks:** Contributors skipping this often fail submission norms.
- **Study notes:** Read before sending patches to avoid avoidable review friction.

## `sources/virtualization-containers/qemu/docs/devel/index-tcg.rst`
- **Purpose:** Toctree index for TCG emulation internals.
- **Important symbols/config:** `tcg`, `tcg-ops`, `decodetree`, MTTCG, plugins, replay.
- **Dependencies:** TCG documentation set.
- **Integration role:** Entry point for CPU emulation work.
- **Risks:** New contributors can underestimate required background depth.
- **Study notes:** Start with `tcg` overview, then `decodetree` and ops details.

## `sources/virtualization-containers/qemu/docs/devel/index.rst`
- **Purpose:** Top-level developer-information landing page.
- **Important symbols/config:** Toctree links to process/build/testing/api/internals/tcg/codebase.
- **Dependencies:** All major developer-doc sections.
- **Integration role:** Canonical documentation root for source contributors.
- **Risks:** If section links break, discoverability across docs collapses quickly.
- **Study notes:** Follow its recommended path: process first, then subsystem-specific tracks.

## `sources/virtualization-containers/qemu/docs/devel/kconfig.rst`
- **Purpose:** Defines QEMU’s simplified Kconfig model for board/device/subsystem composition.
- **Important symbols/config:** `depends on`, `select`, `imply`, `default`; groups (`PCI_DEVICES`, `I2C_DEVICES`, `TEST_DEVICES`); `Kconfig.host`; `configs/*.mak`.
- **Dependencies:** `hw/*/Kconfig`, target config makefiles, Meson host feature export to Kconfig symbols.
- **Integration role:** Governs what code is linked per target and how optional features are enabled.
- **Risks:** Dependency contradictions, misuse of `select` vs `imply`, hiding test failures with config hacks.
- **Study notes:** Use category guidelines (subsystem/device/board/internal) to choose correct directive semantics.

## `sources/virtualization-containers/qemu/docs/devel/loads-stores.rst`
- **Purpose:** Taxonomy of QEMU load/store APIs by address type, context, exception behavior, and abstraction level.
- **Important symbols/config:** `ld/st*_p`, `cpu_ld/st*_mmu`, `*_data_ra`, `translator_ld*`, `address_space_*`, `dma_memory_*`, `pci_dma_*`, plus regexes.
- **Dependencies:** CPU emulation exception unwind (`GETPC`, `retaddr`), `AddressSpace`, `MemOp`, MMU/index semantics.
- **Integration role:** Decision guide to pick correct memory access API in CPU helpers, devices, DMA, debug paths.
- **Risks:** Wrong API choice causes bad fault handling, incorrect endianness/alignment, ignored transaction failures.
- **Study notes:** Prefer `address_space_*`/DMA APIs in device code; use `*_data_ra` helpers carefully with proper return-address semantics.

## `sources/virtualization-containers/qemu/docs/devel/lockcnt.rst`
- **Purpose:** Explains `QemuLockCnt` for thread-safe + reentrant traversal/lifetime protection patterns.
- **Important symbols/config:** `qemu_lockcnt_inc/dec`, `dec_and_lock`, `dec_if_lock`, `inc_and_unlock`, `qemu_lockcnt_count`, lock+counter invariants.
- **Dependencies:** RCU-style access macros (`qatomic_rcu_*`, `QLIST_FOREACH_RCU`) for lockless reads with concurrent writers.
- **Integration role:** Middle ground between pure refcounting and RCU deferred reclamation in event-loop/list-walk code.
- **Risks:** Forgetting lockcnt protocol at mutating sites, or omitting RCU-safe reads when traversing unlocked structures.
- **Study notes:** Internalize two core rules: no frees unless count==0 with lock held; no new visit when count==0 and lock held.

## `sources/virtualization-containers/qemu/docs/devel/luks-detached-header.rst`
- **Purpose:** Design and usage of LUKS payload/header split across separate block nodes/volumes.
- **Important symbols/config:** LUKS `detached-header=true`, `header` child node, `key-secret`, blockdev graph examples, QMP hotplug sequence.
- **Dependencies:** QEMU block graph composition (`file/raw/qcow2/luks` layering), secrets object management.
- **Integration role:** Security/flexibility feature for encrypted storage deployment and operational recovery patterns.
- **Risks:** Miswired node names/secrets break unlock; two-volume lifecycle complexity; TODO notes shared-header gaps.
- **Study notes:** Treat command examples as graph templates; verify secret IDs and node linkage carefully.

## `sources/virtualization-containers/qemu/docs/devel/maintainers.rst`
- **Purpose:** Defines maintainer/reviewer roles, expectations, and onboarding mechanics.
- **Important symbols/config:** `MAINTAINERS` file semantics, support-status meanings, GPG key/signing requirements.
- **Dependencies:** Mailing-list review process and pull-request trust model.
- **Integration role:** Social-technical ownership map for patch routing and subsystem stewardship.
- **Risks:** Misreading “supported/maintained” as SLA; weak maintainer succession planning.
- **Study notes:** For contribution strategy, identify designated reviewers first, then maintainers.

## `sources/virtualization-containers/qemu/docs/devel/memory.rst`
- **Purpose:** Comprehensive model of `MemoryRegion`/`AddressSpace` graph semantics, lifecycle, and visibility.
- **Important symbols/config:** Region kinds (RAM/MMIO/ROM/alias/container/IOMMU), overlap priorities, migration-related init APIs, MMIO ops constraints.
- **Dependencies:** Device/board modeling, migration subsystem, KVM features (dirty tracking, ioeventfd/coalescing).
- **Integration role:** Foundational contract for guest physical map construction and device memory behavior.
- **Risks:** Dynamic region destruction misuse, wrong owner lifecycle, incorrect overlap priority assumptions, migration ABI break via RAM naming.
- **Study notes:** Master visibility algorithm and overlap-hole behavior; many subtle bugs originate there.

## `sources/virtualization-containers/qemu/docs/devel/modules.rst`
- **Purpose:** API entry point for QEMU module infrastructure.
- **Important symbols/config:** `include/qemu/module.h` kernel-doc.
- **Dependencies:** Header-level implementation docs.
- **Integration role:** Minimal docs index for loadable/modular component interfaces.
- **Risks:** Page itself is sparse; behavior must be read from header and call-sites.
- **Study notes:** Inspect module init/registration macros in header for real usage pattern.

## `sources/virtualization-containers/qemu/docs/devel/multi-process.rst`
- **Purpose:** Design document for process disaggregation of QEMU services, especially remote device emulation via proxies.
- **Important symbols/config:** Proxy device model (`pci-proxy-dev`), per-device/primary channels, remote QMP, DMA/IOMMU forwarding, migration relay, proposed KVM user-device acceleration ideas.
- **Dependencies:** QOM/device model, memory API, KVM/ioeventfd/irqfd, vhost-user concepts, host MAC policy (SELinux/AppArmor-like controls).
- **Integration role:** Strategic architecture direction for attack-surface reduction and privilege separation.
- **Risks:** Explicitly aspirational and may diverge from implementation; complexity in sync MMIO, interrupt routing, migration state handoff.
- **Study notes:** Treat as goals/architecture rationale, then validate against current wiki/implementation before coding decisions.

