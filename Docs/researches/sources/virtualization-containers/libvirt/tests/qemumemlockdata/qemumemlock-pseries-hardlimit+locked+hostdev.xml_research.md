# Research: sources/virtualization-containers/libvirt/tests/qemumemlockdata/qemumemlock-pseries-hardlimit+locked+hostdev.xml

Source group: `group-029786-c52b8be11bb6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `qemumemlock-pc-hardlimit+hostdev.xml`
- **Purpose:** PC/KVM fixture combining explicit memlock ceiling (`memtune/hard_limit`) with PCI passthrough host device.
- **Important symbols/configuration:** `domain type='kvm'`, `arch='x86_64' machine='pc'`, `memory=1048576 KiB`, `hard_limit=2097152 KiB`, one `hostdev` PCI address.
- **Dependencies:** libvirt domain XML parser, QEMU x86_64 binary path, hostdev/VFIO handling in test logic.
- **Integration role:** Exercises memlock calculation path where both hard limit and passthrough pressure are present.
- **Risks:** Hard-limit semantics can differ from auto memlock expectations; fake PCI BDF must remain treated as test data only.
- **Study notes:** Compare against `+locked+hostdev` and `hardlimit`-only fixtures to isolate additive effects.

### `qemumemlock-pc-hardlimit+locked+hostdev.xml`
- **Purpose:** PC/KVM fixture with all three knobs: `hard_limit`, `memoryBacking/locked`, and PCI hostdev.
- **Important symbols/configuration:** Adds `<memoryBacking><locked/></memoryBacking>` to hardlimit+hostdev baseline.
- **Dependencies:** Same as above plus locked-memory handling in qemu driver logic.
- **Integration role:** Maximal PC-side memlock stress case for precedence/combination rules.
- **Risks:** Potential double-accounting of lock-related memory if test expectations are brittle.
- **Study notes:** Key case for ordering rules: explicit hard limit vs implicit lock/hostdev requirements.

### `qemumemlock-pc-hardlimit+locked.xml`
- **Purpose:** PC/KVM fixture combining explicit hard limit with locked guest memory, no passthrough device.
- **Important symbols/configuration:** `hard_limit=2097152 KiB`, `<locked/>`, no `hostdev`.
- **Dependencies:** libvirt memtune + memoryBacking parsing.
- **Integration role:** Separates locked-memory behavior from hostdev side effects.
- **Risks:** Confusion between “hard cap” and “required lock amount” in assertions.
- **Study notes:** Useful midpoint between plain `hardlimit` and triple-combo fixture.

### `qemumemlock-pc-hardlimit.xml`
- **Purpose:** Minimal PC/KVM hard-limit-only fixture.
- **Important symbols/configuration:** `memtune/hard_limit` present; no `<locked/>`, no passthrough.
- **Dependencies:** memtune parser and qemu memlock selection path.
- **Integration role:** Baseline for explicit hard_limit precedence.
- **Risks:** If defaults change, expected memlock fallback can shift.
- **Study notes:** Treat as control for all PC hardlimit combinations.

### `qemumemlock-pc-hostdev-nvme.xml`
- **Purpose:** PC/KVM fixture with both PCI hostdev and NVMe disk sourced from PCI.
- **Important symbols/configuration:** `<disk type='nvme'>` with `source type='pci' managed='yes' namespace='1'` plus separate `hostdev`.
- **Dependencies:** NVMe-disk XML support, PCI address parsing, hostdev handling.
- **Integration role:** Validates memlock logic when multiple passthrough-like PCI consumers coexist.
- **Risks:** Two independent PCI resources increase accounting ambiguity in tests.
- **Study notes:** Distinct from simple hostdev case; check whether NVMe path contributes similarly to memlock sizing.

### `qemumemlock-pc-hostdev.xml`
- **Purpose:** PC/KVM hostdev-only passthrough fixture.
- **Important symbols/configuration:** One PCI `hostdev`, no hard limit, no locked backing.
- **Dependencies:** VFIO/hostdev-related XML and memlock heuristics.
- **Integration role:** Baseline for implicit memlock boost due to passthrough.
- **Risks:** Behavior can vary across architectures or driver capability flags.
- **Study notes:** Compare with `pc-kvm.xml` to quantify hostdev-only delta.

### `qemumemlock-pc-kvm.xml`
- **Purpose:** Plain PC/KVM baseline with no memlock modifiers.
- **Important symbols/configuration:** `domain type='kvm'`, x86_64 pc machine, standard emulator only.
- **Dependencies:** Core domain parsing only.
- **Integration role:** Reference baseline for PC/KVM default memlock behavior.
- **Risks:** Minimal; mainly vulnerable to global default policy changes.
- **Study notes:** Primary control case for PC matrix.

### `qemumemlock-pc-locked+hostdev.xml`
- **Purpose:** PC/KVM fixture with locked memory plus PCI hostdev, without explicit hard limit.
- **Important symbols/configuration:** `<memoryBacking><locked/></memoryBacking>` and one `hostdev`.
- **Dependencies:** Locked-memory logic + hostdev memlock path.
- **Integration role:** Tests implicit/auto memlock when two demand drivers combine.
- **Risks:** May expose precedence bugs between lock requirement and passthrough overhead.
- **Study notes:** Bridge case between `pc-locked.xml` and triple-combo fixture.

### `qemumemlock-pc-locked.xml`
- **Purpose:** PC/KVM locked-memory-only fixture.
- **Important symbols/configuration:** `<memoryBacking><locked/></memoryBacking>` only.
- **Dependencies:** memoryBacking parsing and lock-related limit computation.
- **Integration role:** Isolates effect of locked memory on memlock policy.
- **Risks:** Host kernel/user limits could affect real-world behavior differently than fixture assumptions.
- **Study notes:** Compare against `pc-kvm.xml` for pure locked-memory impact.

### `qemumemlock-pc-tcg.xml`
- **Purpose:** PC/QEMU-TCG baseline (non-KVM acceleration path).
- **Important symbols/configuration:** `domain type='qemu'` instead of `kvm`; otherwise minimal.
- **Dependencies:** Domain type branching in memlock logic.
- **Integration role:** Ensures memlock behavior differences between TCG and KVM are covered.
- **Risks:** Test expectations may drift if accelerator-specific rules evolve.
- **Study notes:** Pair with `pc-kvm.xml` for accelerator-type comparison.

### `qemumemlock-pseries-hardlimit+hostdev.xml`
- **Purpose:** pSeries/KVM counterpart of PC hardlimit+hostdev case.
- **Important symbols/configuration:** `arch='ppc64' machine='pseries'`, ppc64 emulator, hard_limit + hostdev.
- **Dependencies:** pseries machine handling and ppc64 qemu path.
- **Integration role:** Cross-architecture parity check for combined explicit limit + passthrough.
- **Risks:** Architecture-specific defaults can alter memlock expectations.
- **Study notes:** Use to verify behavior symmetry vs x86 fixture.

### `qemumemlock-pseries-hardlimit+locked+hostdev.xml`
- **Purpose:** Full pSeries/KVM triple-combination fixture.
- **Important symbols/configuration:** hard_limit + locked backing + hostdev on ppc64/pseries.
- **Dependencies:** Same as pseries set plus lock handling.
- **Integration role:** Highest-complexity pSeries memlock scenario.
- **Risks:** Increased chance of architecture-conditioned edge behavior.
- **Study notes:** Compare directly with PC triple case for portability of rules.

### `qemumemlock-pseries-hardlimit+locked.xml`
- **Purpose:** pSeries/KVM hard-limit plus locked-memory, no hostdev.
- **Important symbols/configuration:** `hard_limit=2097152 KiB`, `<locked/>`, ppc64/pseries.
- **Dependencies:** pseries + memtune + memoryBacking parsing.
- **Integration role:** Isolates lock+limit interaction on non-x86 platform.
- **Risks:** Potential mismatch with x86 assumptions baked into tests.
- **Study notes:** Midpoint in pSeries matrix, mirroring PC variant.

### `qemumemlock-pseries-hardlimit.xml`
- **Purpose:** pSeries/KVM hard-limit-only baseline.
- **Important symbols/configuration:** explicit `memtune/hard_limit`; no lock, no hostdev.
- **Dependencies:** memtune parsing on ppc64 domain definition.
- **Integration role:** Control case for explicit-limit behavior on pSeries.
- **Risks:** Changes in default pSeries memory accounting can affect expected output.
- **Study notes:** Foundation for all pSeries hardlimit comparisons.

### `qemumemlock-pseries-hostdev.xml`
- **Purpose:** pSeries/KVM hostdev-only passthrough fixture.
- **Important symbols/configuration:** single PCI `hostdev`, no hardlimit/locked.
- **Dependencies:** Hostdev parsing in pSeries context.
- **Integration role:** Measures implicit memlock impact of passthrough on pSeries.
- **Risks:** Hostdev behavior may not be fully architecture-neutral.
- **Study notes:** Compare with `pseries-kvm.xml` and PC hostdev analog.

### `qemumemlock-pseries-kvm.xml`
- **Purpose:** Plain pSeries/KVM baseline.
- **Important symbols/configuration:** minimal ppc64/pseries KVM domain, no memlock modifiers.
- **Dependencies:** Core domain parsing and accelerator selection.
- **Integration role:** Base reference for pSeries memlock default behavior.
- **Risks:** Mostly baseline drift if global defaults change.
- **Study notes:** Control for all pSeries delta cases.

### `qemumemlock-pseries-locked+hostdev.xml`
- **Purpose:** pSeries/KVM locked memory plus hostdev fixture.
- **Important symbols/configuration:** `<locked/>` and one PCI `hostdev`; no explicit hard limit.
- **Dependencies:** lock + hostdev logic in ppc64 path.
- **Integration role:** Covers implicit combined-demand path on pSeries.
- **Risks:** Interaction bugs between lock policy and passthrough reserve logic.
- **Study notes:** Direct counterpart to `pc-locked+hostdev.xml`.

### `qemumemlock-pseries-locked.xml`
- **Purpose:** pSeries/KVM locked-only fixture.
- **Important symbols/configuration:** `<memoryBacking><locked/></memoryBacking>` on ppc64/pseries.
- **Dependencies:** locked-memory parser and memlock calculator.
- **Integration role:** Isolates lock effect on pSeries baseline.
- **Risks:** Architecture-specific lock overhead assumptions may differ.
- **Study notes:** Compare with `pseries-kvm.xml` and PC locked analog.

### `qemumemlock-pseries-tcg.xml`
- **Purpose:** pSeries/QEMU-TCG baseline (non-KVM) fixture.
- **Important symbols/configuration:** `domain type='qemu'`, ppc64/pseries, no extra memlock knobs.
- **Dependencies:** domain-type conditional logic in test target.
- **Integration role:** Ensures TCG path is covered for pSeries as well.
- **Risks:** Divergence between KVM and TCG policies can invalidate cross-path assumptions.
- **Study notes:** Pair with `pseries-kvm.xml` for accelerator-type delta on ppc64.

