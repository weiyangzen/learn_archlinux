# Research: sources/virtualization-containers/libvirt/tests/capabilityschemadata/caps-qemu-kvm.xml

Source group: `group-029687-beaf7bd2bcc1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `caps-qemu-kvm.xml`
**Purpose**  
Comprehensive libvirt capabilities fixture modeling a KVM/QEMU host with rich CPU, NUMA, cache, security, migration, and many guest-arch definitions. Likely used to validate schema parsing and backward compatibility against a large real-world-style capability set.

**Important symbols/configuration**  
- Host CPU: `x86_64`, model `Haswell-noTSX`, `microcode version='45'`, many `<feature name='...'>` flags, `maxphysaddr mode='emulate' bits='39'`.  
- Topology: 2 NUMA cells, per-cell memory/page counts, explicit CPU placement (`id`, `socket_id`, `core_id`, etc.), NUMA distance matrix.  
- Hugepage declarations at host and cell scopes (`4 KiB`, `2 MiB`, `1 GiB`).  
- Cache banks: two L3 banks mapped to disjoint CPU sets.  
- Security models: `selinux` and `dac` with `baselabel` for `kvm`/`qemu`.  
- Migration: `<live/>`, URI transports `tcp` + `rdma`.  
- Guests: broad architecture matrix (`i686`, `x86_64`, `armv6l`, `armv7l`, `aarch64`, `mips*`, `sparc`, `ppc`, `riscv*`, etc.), machine lists, mixed domain types (`qemu`, `kvm`), and some guest features (`acpi/apic`, `cpuselection`, `disksnapshot`, `pae/nonpae`).

**Dependencies**  
- Depends on libvirt capabilities XML schema expectations used by tests in `tests/capabilityschemadata`.  
- Encodes assumptions about QEMU binary paths and machine naming conventions.

**Integration role**  
- Acts as a high-coverage golden input for parser/validator tests across host+guest capability dimensions.

**Risks**  
- Highly version-sensitive machine names/features can become stale as QEMU/libvirt evolve.  
- Mixed legacy/new fields (e.g., detailed CPU topology attrs) can hide schema drift if tests only check parse success.

**Study notes**  
- Good reference for full capability surface area, especially NUMA + secmodel + multi-arch guest modeling in one file.

---

### `caps-test.xml`
**Purpose**  
Minimal synthetic capabilities fixture for the `test` hypervisor path, focusing on core schema elements with low complexity.

**Important symbols/configuration**  
- Host CPU: `i686`, vendor `Intel`, `maxphysaddr bits='46'`, CPU features expressed via nested `<features><pae/><nonpae/></features>`.  
- Host topology: 2 cells with CPU ID interleaving across cells.  
- Guests: two simple entries (`os_type hvm` and `os_type xen`), both `arch i686`, `emulator /usr/bin/test-hv`, `domain type='test'`, plus `pae/nonpae`.

**Dependencies**  
- Tied to libvirt schema support for legacy `<features>` container style in host CPU and minimal guest blocks.  
- Uses synthetic test emulator/domain names, not production QEMU/KVM.

**Integration role**  
- Fast sanity fixture for basic capability parsing and guest/domain discrimination (`hvm` vs `xen`) without extra noise.

**Risks**  
- Sparse coverage; won’t catch regressions in advanced fields (secmodel, migration transports, machine aliases, cache, hugepages).  
- Could mask incompatibilities if test logic implicitly assumes richer host metadata.

**Study notes**  
- Useful baseline when debugging parser failures: start here before moving to larger fixtures.

---

### `caps-test2.xml`
**Purpose**  
Medium-complexity x86 capabilities fixture showing richer host metadata plus dual guest arches (`i686` and `x86_64`) with explicit machine history.

**Important symbols/configuration**  
- Host CPU: `x86_64`, model `SandyBridge`, `microcode version='36'`, topology `sockets='1' cores='2' threads='2'`, feature list, hugepage sizes.  
- Power/migration: only `<suspend_mem/>`; migration live over `tcp` only.  
- Guests: both arches use `/usr/bin/qemu-system-x86_64`; machine list from `pc-1.2` down to `pc-0.10` + `isapc`; canonical alias `pc -> pc-1.2`; both `qemu` and `kvm` domain sections.  
- Guest features include `cpuselection`, `deviceboot`, and ACPI/APIC toggles; `i686` additionally has `pae/nonpae`.

**Dependencies**  
- Depends on schema handling of canonical machine aliases and duplicated machine sets under nested `<domain type='kvm'>`.

**Integration role**  
- Exercises common x86 guest capability logic and feature-toggle parsing in a realistic but bounded fixture.

**Risks**  
- Historical machine versions may age out in newer QEMU environments, making fixture semantics less representative.  
- Repetition between top-level arch machine list and kvm-domain list can diverge if edited inconsistently.

**Study notes**  
- Good comparative file against `caps-test.xml` (minimal) and `caps-qemu-kvm.xml` (maximal) for incremental parser behavior checks.

---

### `caps-test3.xml`
**Purpose**  
Host-only capabilities fixture emphasizing NUMA memory layout and security model variations, without guest capability blocks.

**Important symbols/configuration**  
- Host identity: explicit `<uuid>`.  
- CPU: `x86_64` Westmere, `microcode version='36'`, topology `1 socket / 6 cores / 2 threads`, feature list, hugepage sizes.  
- Power/migration: only `<suspend_disk/>`; live migration via `tcp`.  
- NUMA: 2 cells with per-cell memory; cell 0 includes page accounting, cell 1 omits pages; each cell has 12 CPUs (IDs split even/odd).  
- Security models: `none` and `dac` (`baselabel` values `107:107` for kvm/qemu).

**Dependencies**  
- Relies on schema behavior for optionality/asymmetry (e.g., page info present in one cell but not the other).  
- Tests secmodel parsing for multiple entries including model `none`.

**Integration role**  
- Targeted fixture for host capability parsing paths, especially NUMA and security handling independent of guest parsing.

**Risks**  
- No `<guest>` sections, so tests using this alone can miss guest-domain regression paths.  
- Asymmetric cell detail may be misinterpreted by consumers that assume uniform cell subelements.

**Study notes**  
- Useful for isolating host-topology/security parsing issues from guest capability complexity.

