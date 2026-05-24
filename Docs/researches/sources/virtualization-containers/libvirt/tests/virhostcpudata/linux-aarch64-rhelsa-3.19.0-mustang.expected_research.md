# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-aarch64-rhelsa-3.19.0-mustang.expected

Source group: `group-030978-e306b299424b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-aarch64-f21-mustang.cpuinfo`
- **Purpose:** AArch64 `/proc/cpuinfo` fixture for host CPU topology parsing.
- **Important symbols/config:** 8 `processor` entries, minimal `Features` (`fp asimd evtstrm`), implementer `0x50`, board string `APM X-Gene Mustang`.
- **Dependencies/integration:** Consumed with matching `.expected` to validate parsed count/topology despite sparse metadata.
- **Risks/study notes:** Lacks per-core/socket IDs; parser must infer topology from limited ARM-era fields.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-aarch64-f21-mustang.expected`
- **Purpose:** Golden topology output for the Mustang fixture.
- **Important symbols/config:** `CPUs: 8/8`, `Sockets: 4`, `Cores: 2`, `Threads: 1`, `MHz: 0`.
- **Dependencies/integration:** Assertion target for parser result.
- **Risks/study notes:** Non-obvious inferred socket/core split from sparse source data.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-aarch64-high-ids.cpuinfo`
- **Purpose:** ARM64 fixture stressing topology inference with 16 CPUs.
- **Important symbols/config:** `processor: 0..15`, `cpuid` present in features, implementer `0x50`, arch `8`.
- **Dependencies/integration:** Paired with `.expected` validating node/socket/core/thread decomposition.
- **Risks/study notes:** Tests behavior where explicit package/core IDs are absent but topology is still expected.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-aarch64-high-ids.expected`
- **Purpose:** Expected parsed topology for high-ids ARM64 fixture.
- **Important symbols/config:** `16/16`, `Nodes: 2`, `Sockets: 2`, `Cores: 2`, `Threads: 2`.
- **Dependencies/integration:** Used as strict equality output.
- **Risks/study notes:** Encodes heuristic mapping that can break if parser rules change.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-aarch64-rhel74-moonshot.cpuinfo`
- **Purpose:** ARM64 Moonshot fixture with 8 CPUs.
- **Important symbols/config:** `processor: 0..7`, generic ARMv8 fields, no explicit topology IDs.
- **Dependencies/integration:** Validates default ARM topology behavior against `.expected`.
- **Risks/study notes:** Similar metadata profile to other ARM fixtures; useful to detect distro/kernel-specific parsing drift.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-aarch64-rhel74-moonshot.expected`
- **Purpose:** Golden output for Moonshot fixture.
- **Important symbols/config:** `8/8`, `Sockets: 1`, `Cores: 8`, `Threads: 1`, `MHz: 0`.
- **Dependencies/integration:** Parser assertion baseline.
- **Risks/study notes:** Contrasts with Mustang/high-ids expectations to ensure platform-dependent inference works.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-aarch64-rhelsa-3.19.0-mustang.cpuinfo`
- **Purpose:** Empty-input edge-case fixture.
- **Important symbols/config:** File is blank.
- **Dependencies/integration:** Tested with non-empty `.expected`.
- **Risks/study notes:** High-value negative/compatibility case; parser likely falls back to alternate data source or synthetic defaults.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-aarch64-rhelsa-3.19.0-mustang.expected`
- **Purpose:** Expected fallback topology for empty ARM64 fixture.
- **Important symbols/config:** `8/8`, `Sockets: 1`, `Cores: 8`, `Threads: 1`.
- **Dependencies/integration:** Verifies behavior when cpuinfo text is missing.
- **Risks/study notes:** If fallback logic changes, this test will fail even without parser bug in normal path.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-aarch64-with-clusters.cpuinfo`
- **Purpose:** ARM64 fixture with cluster-like topology implications.
- **Important symbols/config:** 8 CPUs, implementer `0x43`, richer features (`aes/pmull/sha*/crc32/atomics/asimdrdm`).
- **Dependencies/integration:** Paired with `.expected` showing 2 nodes and SMT (`Threads: 2`) despite ARM input format.
- **Risks/study notes:** Exercises cluster-to-core/thread mapping heuristics.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-aarch64-with-clusters.expected`
- **Purpose:** Expected output for cluster-aware ARM64 parsing.
- **Important symbols/config:** `8/8`, `Nodes: 2`, `Sockets: 1`, `Cores: 2`, `Threads: 2`.
- **Dependencies/integration:** Assertion for advanced ARM topology inference.
- **Risks/study notes:** Compact summary hides complex internal derivation.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-armv6l-raspberrypi.cpuinfo`
- **Purpose:** Legacy ARMv6 single-core fixture.
- **Important symbols/config:** One `Processor`, BCM2708 hardware, no per-CPU repeated blocks.
- **Dependencies/integration:** Used to validate old ARM format handling.
- **Risks/study notes:** Parser must support non-AArch64 field style and singleton CPU descriptions.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-armv6l-raspberrypi.expected`
- **Purpose:** Golden output for Raspberry Pi ARMv6 fixture.
- **Important symbols/config:** `1/1`, single socket/core/thread, `MHz: 0`.
- **Dependencies/integration:** Basic sanity assertion.
- **Risks/study notes:** Guards against regressions in legacy architecture support.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-cpustat-24cpu.out`
- **Purpose:** CPU statistics fixture in key/value per-CPU format.
- **Important symbols/config:** Aggregate `cpu:` plus `cpu0..cpu23:` with `kernel/user/idle/iowait/guest`.
- **Dependencies/integration:** Likely expected transformed output corresponding to raw `.stat`.
- **Risks/study notes:** Field mapping correctness (`kernel` vs split user/nice/system in `/proc/stat`) is parser-sensitive.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-cpustat-24cpu.stat`
- **Purpose:** Raw `/proc/stat`-style input for 24 CPUs.
- **Important symbols/config:** Standard Linux counters (`user nice system idle iowait irq softirq ... guest`), `cpu` + `cpu0..cpu23`.
- **Dependencies/integration:** Input counterpart to `linux-cpustat-24cpu.out`.
- **Risks/study notes:** Large CPU counts and counter ordering test parser robustness.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-ppc-test1.cpuinfo`
- **Purpose:** Minimal POWER7 fixture.
- **Important symbols/config:** 2 processors, `clock: 8.388608MHz`, revision/pvr included.
- **Dependencies/integration:** Paired with `.expected` to validate PPC parsing and MHz rounding.
- **Risks/study notes:** Very low clock value emphasizes parser numeric handling/rounding.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-ppc-test1.expected`
- **Purpose:** Expected PPC topology output.
- **Important symbols/config:** `2/2`, `MHz: 8`, `Cores: 2`, `Threads: 1`.
- **Dependencies/integration:** Parser assertion result.
- **Risks/study notes:** Validates MHz truncation/rounding behavior.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-ppc64-deconf-cpus.cpuinfo`
- **Purpose:** POWER8 fixture with deconfigured CPUs (sparse processor IDs).
- **Important symbols/config:** Listed IDs are sparse (e.g., 16,24,...,136), model `8247-22L`, OPAL firmware.
- **Dependencies/integration:** Paired with `.expected` showing much larger present/possible count (`80/80`) than listed lines imply directly.
- **Risks/study notes:** Critical for handling PowerNV numbering gaps and capacity interpretation.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-ppc64-deconf-cpus.expected`
- **Purpose:** Golden parsed topology for deconfigured POWER system.
- **Important symbols/config:** `CPUs: 80/80`, `Sockets: 1`, `Cores: 80`, `Threads: 1`.
- **Dependencies/integration:** Asserts deconfiguration-aware normalization.
- **Risks/study notes:** High mismatch potential if parser relies only on visible processor entries.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-ppc64-deconf-cpus.signature`
- **Purpose:** Expected CPU signature fingerprint.
- **Important symbols/config:** `POWER8E ... rev 2.1 (pvr 004b 0201)`.
- **Dependencies/integration:** Validates signature extraction path separate from topology.
- **Risks/study notes:** Signature stability matters for host-model comparisons.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-ppc64-subcores1.cpuinfo`
- **Purpose:** POWER8 subcore mode fixture (dense regular stride IDs).
- **Important symbols/config:** Processor IDs increment by 8 up to 152; same POWER8E revision.
- **Dependencies/integration:** `.expected` encodes large possible CPU count (`160`) with SMT8 semantics.
- **Risks/study notes:** Tests subcore math and mapping from sparse IDs to full capacity.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-ppc64-subcores1.expected`
- **Purpose:** Golden output for subcores1.
- **Important symbols/config:** `160/160`, `Nodes: 4`, `Cores: 5`, `Threads: 8`.
- **Dependencies/integration:** Asserts parser’s subcore/SMT interpretation.
- **Risks/study notes:** Non-intuitive core count (`5`) indicates architecture-specific derivation logic.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-ppc64-subcores1.signature`
- **Purpose:** Signature baseline for subcores1.
- **Important symbols/config:** POWER8E pvr string.
- **Dependencies/integration:** Shared CPU model fingerprint across subcores fixtures.
- **Risks/study notes:** Keeps topology and signature verification orthogonal.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-ppc64-subcores2.cpuinfo`
- **Purpose:** POWER8 subcore fixture with fewer online CPUs.
- **Important symbols/config:** Very sparse IDs (0,8,16,24,32,48,96,136).
- **Dependencies/integration:** Expected file keeps possible CPUs at 160 but present at 64.
- **Risks/study notes:** Distinguishes online count from machine capacity.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-ppc64-subcores2.expected`
- **Purpose:** Golden for partial-online subcore system.
- **Important symbols/config:** `64/160`, `Nodes: 4`, `Threads: 8`.
- **Dependencies/integration:** Verifies present-vs-possible accounting.
- **Risks/study notes:** Regression-prone area in hotplug/deconfigure logic.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-ppc64-subcores2.signature`
- **Purpose:** Signature fingerprint for subcores2.
- **Important symbols/config:** POWER8E revision string.
- **Dependencies/integration:** Signature extraction consistency check.
- **Risks/study notes:** Same signature across varying topology must still pass.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-ppc64-subcores3.cpuinfo`
- **Purpose:** Irregular POWER8 subcore fixture (mixed IDs, one odd clock).
- **Important symbols/config:** Nonuniform processor IDs; one CPU at `2061 MHz` among `3690 MHz`.
- **Dependencies/integration:** Expected retains `MHz: 3690`, implying dominant/selected-frequency rule.
- **Risks/study notes:** Good test for outlier handling in frequency and topology parsing.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-ppc64-subcores3.expected`
- **Purpose:** Golden output for irregular subcore topology.
- **Important symbols/config:** `21/160`, `Nodes: 4`, `Cores: 5`, `Threads: 8`, `MHz: 3690`.
- **Dependencies/integration:** Ensures parser tolerates sparse and noisy inputs.
- **Risks/study notes:** Frequency selection policy is implicit and can change unintentionally.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-ppc64-subcores3.signature`
- **Purpose:** Signature baseline for subcores3.
- **Important symbols/config:** POWER8E pvr string.
- **Dependencies/integration:** Separate validation of model fingerprint.
- **Risks/study notes:** Confirms signature unaffected by per-CPU irregularities.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-s390x-with-frequency.cpuinfo`
- **Purpose:** s390x fixture emphasizing explicit CPU MHz fields.
- **Important symbols/config:** `# processors: 8`, facilities list, per-CPU `cpu MHz dynamic/static: 5000`.
- **Dependencies/integration:** Paired with `.expected` and `.signature` for topology+MHz+fingerprint.
- **Risks/study notes:** s390x has unique format; parser must read non-x86/ARM style blocks.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-s390x-with-frequency.expected`
- **Purpose:** Expected parsed s390x topology and MHz.
- **Important symbols/config:** `8/8`, `MHz: 5000`, single node/socket, 8 cores.
- **Dependencies/integration:** Assertion for frequency extraction path.
- **Risks/study notes:** Ensures MHz comes from s390-specific fields, not generic `bogomips`.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-s390x-with-frequency.signature`
- **Purpose:** s390x signature expectation.
- **Important symbols/config:** Vendor/machine ID plus long `facilities` list.
- **Dependencies/integration:** Validates feature-fingerprint serialization.
- **Risks/study notes:** Facility ordering/content changes can cause brittle failures.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-x86_64-test1.cpuinfo`
- **Purpose:** x86 baseline plus parser-prefix collision test.
- **Important symbols/config:** 2 CPUs, Xeon 2.80GHz, includes fake field `cpu MHz rounded up to GHz`.
- **Dependencies/integration:** `.expected` checks parser uses exact `cpu MHz` key only.
- **Risks/study notes:** Prevents accidental prefix-matching bugs in key parsing.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-x86_64-test1.expected`
- **Purpose:** Expected output for test1.
- **Important symbols/config:** `2/2`, `MHz: 2800`, `Cores: 2`, `Threads: 1`.
- **Dependencies/integration:** Topology/frequency assertion.
- **Risks/study notes:** Confirms fake MHz-like key is ignored.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-x86_64-test1.signature`
- **Purpose:** Signature baseline for Xeon test1.
- **Important symbols/config:** Vendor/model/family/model/stepping tuple.
- **Dependencies/integration:** Signature parser validation.
- **Risks/study notes:** Must remain independent of topology fields.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-x86_64-test2.cpuinfo`
- **Purpose:** x86 mobile Core2 Duo fixture with low live frequency.
- **Important symbols/config:** `cpu MHz: 800.000` despite model name `@ 2.80GHz`, 2 cores.
- **Dependencies/integration:** Tests parser uses runtime MHz field, not model string.
- **Risks/study notes:** Guards against string-based frequency extraction.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-x86_64-test2.expected`
- **Purpose:** Golden output for test2.
- **Important symbols/config:** `MHz: 800`, `2/2`, single socket, 2 cores.
- **Dependencies/integration:** Assertion for dynamic frequency parsing.
- **Risks/study notes:** Expected low MHz is intentional.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-x86_64-test2.signature`
- **Purpose:** Signature for Core2 fixture.
- **Important symbols/config:** GenuineIntel + T9600 family/model/stepping.
- **Dependencies/integration:** CPU signature validation path.
- **Risks/study notes:** Distinct from frequency behavior under test.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-x86_64-test3.cpuinfo`
- **Purpose:** Large AMD Opteron fixture with complex ID mapping.
- **Important symbols/config:** 48 processors, varying `physical id` values, APIC patterns, family 16 model 9.
- **Dependencies/integration:** `.expected` encodes unusual `Nodes: 8`, `Sockets: 1`, `Cores: 6`.
- **Risks/study notes:** Stresses topology derivation from nontrivial `physical id/core id/apicid` relationships.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-x86_64-test3.expected`
- **Purpose:** Golden topology for complex AMD mapping.
- **Important symbols/config:** `48/48`, `MHz: 2100`, `Nodes: 8`, `Cores: 6`, `Threads: 1`.
- **Dependencies/integration:** Parser assertion for large nonuniform inputs.
- **Risks/study notes:** Highly heuristic result; sensitive to algorithm changes.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-x86_64-test3.signature`
- **Purpose:** Signature for AMD 6172 fixture.
- **Important symbols/config:** `AuthenticAMD ... family: 16, model: 9, stepping: 1`.
- **Dependencies/integration:** Signature extraction validation.
- **Risks/study notes:** Shared across multiple topology variants in suite.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-x86_64-test4.cpuinfo`
- **Purpose:** Intel Xeon fixture with sparse/nonlinear core IDs.
- **Important symbols/config:** 16 CPUs across `physical id 0/1`, `siblings: 8`, core IDs like 1,2,8,9,16...
- **Dependencies/integration:** Tests robust mapping with unusual core-id numbering.
- **Risks/study notes:** Ensures parser does not assume contiguous core IDs.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-x86_64-test4.expected`
- **Purpose:** Golden output for Xeon E7 test.
- **Important symbols/config:** `16/16`, `MHz: 1064`, `Nodes: 2`, `Sockets: 1`, `Cores: 8`.
- **Dependencies/integration:** Validates interpretation of node/socket boundaries.
- **Risks/study notes:** `Sockets: 1` despite two physical IDs indicates parser-specific abstraction.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-x86_64-test4.signature`
- **Purpose:** Signature baseline for E7-8837.
- **Important symbols/config:** GenuineIntel family 6 model 47 stepping 2.
- **Dependencies/integration:** Signature parsing check.
- **Risks/study notes:** Independent of odd core-id topology behavior.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-x86_64-test5.cpuinfo`
- **Purpose:** Small 4-core Xeon fixture.
- **Important symbols/config:** `siblings: 4`, `cpu cores: 4`, one physical package.
- **Dependencies/integration:** Baseline x86 topology parser sanity test.
- **Risks/study notes:** Useful control case against more complex x86 inputs.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-x86_64-test5.expected`
- **Purpose:** Golden for straightforward quad-core system.
- **Important symbols/config:** `4/4`, `MHz: 1861`, `Cores: 4`, `Threads: 1`.
- **Dependencies/integration:** Simple assertion target.
- **Risks/study notes:** Confirms basic rounding/truncation of MHz.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-x86_64-test5.signature`
- **Purpose:** Signature for Xeon E5320.
- **Important symbols/config:** Vendor/model/family/model/stepping string.
- **Dependencies/integration:** Signature extraction baseline.
- **Risks/study notes:** Low-risk reference fixture.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-x86_64-test6.cpuinfo`
- **Purpose:** Partial-online SMT fixture.
- **Important symbols/config:** Missing `processor: 5` and `7` entries; `siblings: 6`, `cpu cores: 4` implies SMT2-capable.
- **Dependencies/integration:** `.expected` checks present/possible split (`6/8`) and `Threads: 2`.
- **Risks/study notes:** Exercises hotplug/offline CPU handling on x86.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-x86_64-test6.expected`
- **Purpose:** Golden for partial-online Intel system.
- **Important symbols/config:** `CPUs: 6/8`, `MHz: 1596`, `Cores: 4`, `Threads: 2`.
- **Dependencies/integration:** Assertion for online vs potential count and SMT.
- **Risks/study notes:** Possible breakage if parser changes missing-index treatment.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-x86_64-test6.signature`
- **Purpose:** Signature for Xeon E5640 fixture.
- **Important symbols/config:** GenuineIntel family 6 model 44 stepping 2.
- **Dependencies/integration:** Signature validation separate from partial-online logic.
- **Risks/study notes:** Ensures model ID unaffected by missing processors.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-x86_64-test7.cpuinfo`
- **Purpose:** AMD Opteron fixture with 24 visible CPUs and repeated core-id cycles.
- **Important symbols/config:** Family 16 model 9, two `physical id` groups shown, `siblings: 12`.
- **Dependencies/integration:** `.expected` resolves as `24/24`, `Cores: 24`, `Threads: 1`.
- **Risks/study notes:** Tests parser handling where SMT is not inferred despite sibling metadata.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-x86_64-test7.expected`
- **Purpose:** Golden topology for test7.
- **Important symbols/config:** `24/24`, `MHz: 2200`, single node/socket, 24 cores.
- **Dependencies/integration:** Assertion baseline for this AMD mapping style.
- **Risks/study notes:** Highlights architecture-specific assumptions around `siblings`.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-x86_64-test7.signature`
- **Purpose:** Signature for Opteron 6174 fixture.
- **Important symbols/config:** AuthenticAMD family 16 model 9 stepping 1.
- **Dependencies/integration:** Signature parser check.
- **Risks/study notes:** Comparable to test3 but different model string.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-x86_64-test8.cpuinfo`
- **Purpose:** Very large AMD fixture (64 CPUs) with extensive APIC/physical-id patterns.
- **Important symbols/config:** Family 21 model 1, `siblings: 16`, `cpu cores: 8`, 4 physical IDs repeated.
- **Dependencies/integration:** `.expected` gives `64/64`, `Cores: 64`, `Threads: 1`.
- **Risks/study notes:** Stress test for scalability and for topology normalization on Bulldozer-era AMD layouts.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-x86_64-test8.expected`
- **Purpose:** Golden output for 64-CPU AMD fixture.
- **Important symbols/config:** `64/64`, `MHz: 2593`, single node/socket, 64 cores.
- **Dependencies/integration:** Large-scale assertion.
- **Risks/study notes:** Non-SMT interpretation despite `siblings/cpu cores` ratio is deliberate and parser-specific.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-x86_64-test8.signature`
- **Purpose:** Signature fingerprint for Opteron 6282 SE.
- **Important symbols/config:** AuthenticAMD family 21 model 1 stepping 2.
- **Dependencies/integration:** Signature extraction validation.
- **Risks/study notes:** Keeps high-volume topology fixture anchored to stable CPU identity.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-x86_64-with-die.cpuinfo`
- **Purpose:** QEMU x86 fixture including topology extensions (`xtopology`) and die-like grouping.
- **Important symbols/config:** 12 CPUs, `physical id` 0/1, repeating `core id` 0/1 with different APIC IDs, virtual model string.
- **Dependencies/integration:** `.expected` reports `Cores: 12`, `Threads: 1`; `.signature` checks virtual CPU identity.
- **Risks/study notes:** Virtualized topology fields can differ from bare metal; parser must avoid over-assuming SMT from `siblings`.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-x86_64-with-die.expected`
- **Purpose:** Golden output for QEMU die/topology fixture.
- **Important symbols/config:** `12/12`, `MHz: 1897`, `Nodes: 1`, `Sockets: 1`, `Cores: 12`, `Threads: 1`.
- **Dependencies/integration:** Assertion for virtual CPU topology interpretation.
- **Risks/study notes:** Ensures consistent behavior with hypervisor-exposed synthetic IDs.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-x86_64-with-die.signature`
- **Purpose:** Signature baseline for virtual CPU fixture.
- **Important symbols/config:** `GenuineIntel, QEMU Virtual CPU version 2.5+ ...`.
- **Dependencies/integration:** Signature extraction test in virtualized context.
- **Risks/study notes:** Useful to detect signature formatting regressions for guest-visible CPUs.

