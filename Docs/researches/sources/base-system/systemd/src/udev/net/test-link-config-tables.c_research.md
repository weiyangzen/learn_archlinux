# Research: sources/base-system/systemd/src/udev/net/test-link-config-tables.c

Source group: `group-008877-a9f0f7446a6d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/src/udev/net/fuzz-link-parser.c`

- **Purpose**: LibFuzzer entrypoint that stress-tests `.link` file parsing (`link_load_one`) with arbitrary byte input written to a temp file.
- **Important symbols/config**:
  - `LLVMFuzzerTestOneInput()`: main fuzz harness.
  - Size gate `outside_size_range(size, 0, 65536)`.
  - `_cleanup_` patterns for `LinkConfigContext`, temp filename unlinking, and `FILE*`.
- **Dependencies**:
  - Internal fuzz infra: `fuzz.h`, `fuzz_setup_logging()`.
  - Parser stack via `link-config.h` (`link_config_ctx_new`, `link_load_one`).
  - Temp file helpers: `fmkostemp_safe`, `unlink_tempfilep`.
- **Integration role**: Exercises parser robustness in CI/fuzzing pipelines; catches crashes/leaks in config parsing and validation paths.
- **Risks**:
  - Uses `/tmp`; behavior depends on filesystem semantics/permissions.
  - Only tests single-file load path, not full directory enumeration/udev application flow.
- **Study notes**:
  - Pair with `fuzz-link-parser.options` and parser table in `link-config-gperf.gperf` to understand input surface.
  - Good anchor for tracing parse-time memory ownership and error handling.

---

## `sources/base-system/systemd/src/udev/net/fuzz-link-parser.options`

- **Purpose**: LibFuzzer runtime options for this target.
- **Important symbols/config**:
  - `max_len = 65536` matches harness size guard.
- **Dependencies**: Consumed by fuzzing infrastructure (not by production runtime).
- **Integration role**: Keeps fuzz input bounded to realistic parser stress size; aligned with harness early return.
- **Risks**:
  - If parser paths with larger blobs matter, this cap may under-explore them.
- **Study notes**:
  - Confirms intended corpus/input scale and should remain synchronized with `outside_size_range()`.

---

## `sources/base-system/systemd/src/udev/net/link-config-gperf.gperf`

- **Purpose**: Declarative key-to-parser dispatch table for `.link` config sections/keys, compiled by `gperf` into fast lookup code.
- **Important symbols/config**:
  - Sections: `[Match]`, `[Link]`, `[SR-IOV]`, `[EnergyEfficientEthernet]`.
  - Entries map `Section.Key -> parser function + ltype + offsetof(LinkConfig, field)`.
  - Includes parsers for matching, renaming, MAC policy, ethtool knobs, RPS/IRQ affinity, SR-IOV, EEE.
- **Dependencies**:
  - `conf-parser` framework (`ConfigPerfItem` dispatch contract).
  - `link-config.h` struct layout (heavy `offsetof` coupling).
  - Various parser helpers (`net-condition`, `ethtool-util`, `netif-sriov`, etc.).
- **Integration role**: Core schema for accepted `.link` directives; drives `config_parse_many_full(..., link_config_gperf_lookup, ...)`.
- **Risks**:
  - Struct layout drift can break `offsetof` targets silently if not validated.
  - Deprecated/compat handlers (e.g., `config_parse_warn_compat`) can obscure behavior changes.
- **Study notes**:
  - Treat as authoritative grammar of `.link` files.
  - When adding a key, update both table and corresponding `LinkConfig` field/parser behavior.

---

## `sources/base-system/systemd/src/udev/net/link-config.c`

- **Purpose**: Full lifecycle for `.link` configs: load/parse/match and apply network interface settings (ethtool, rtnetlink, SR-IOV, naming, IRQ/RPS, udev properties).
- **Important symbols/config**:
  - Context/config lifecycle: `link_config_ctx_new/free`, `link_load_one`, `link_config_load`, `link_config_should_reload`.
  - Device binding: `link_new`, `link_get_config`, `link_apply_config`.
  - Application stages:
    - `link_apply_ethtool_settings`
    - `link_apply_rtnl_settings`
    - `link_generate_new_name` / `link_generate_alternative_names`
    - `link_apply_sr_iov_config`
    - `link_apply_rps_cpu_mask`
    - `link_apply_irq_affinity` (`single`/`spread`)
    - `link_apply_udev_properties`
  - Parser callbacks for custom keys: udev property parsing, alias validation, queue lengths, WoL password, RPS mask, IRQ NUMA/policy.
  - IRQ spread algorithm: topology discovery + die/L3 grouping + equidistant permutation + round-robin assignment.
- **Dependencies**:
  - systemd internals: `sd-device`, `sd-netlink`, udev event/property APIs, config parser framework.
  - Kernel/sysfs/proc interfaces: `/sys/devices/system/cpu`, `device/msi_irqs`, `/proc/irq/*/smp_affinity`.
  - ethtool/rtnl helper layers.
- **Integration role**:
  - This is the operational engine behind predictable link naming and runtime link tuning from `.link` files.
  - Bridges static config to per-udev-event device mutation.
- **Risks**:
  - High privilege/system coupling: writes to sysfs/proc; failures are mostly logged-and-continue, potentially masking misconfiguration.
  - Topology/NUMA assumptions may vary across hardware; fallback paths may reduce intended affinity quality.
  - Multiple policy interactions (`NamePolicy`, `MACAddressPolicy`, `IRQAffinity` + NUMA intersection) are complex and order-sensitive.
  - Security-sensitive WoL password paths involve file/credential resolution and in-memory secret handling.
- **Study notes**:
  - Read in order: load/match path first (`link_load_one` -> `link_get_config`), then apply pipeline in `link_apply_config`.
  - For behavior debugging, focus on event mode guards (`EVENT_UDEV_WORKER`) and verbose `log_link_*` branches.
  - IRQ affinity spread logic is self-contained and worth isolated reasoning/testing.

---

## `sources/base-system/systemd/src/udev/net/link-config.h`

- **Purpose**: Public/internal interface and data model for link config handling.
- **Important symbols/config**:
  - Core structs: `LinkConfigContext`, `LinkConfig`, `Link`.
  - Enums: `MACAddressPolicy`, `IRQAffinityPolicy`.
  - Special constants: `IRQ_AFFINITY_NUMA_UNSET`, `IRQ_AFFINITY_NUMA_LOCAL`.
  - Function contracts for context lifecycle, loading, matching, applying, and parser hooks.
  - Declares gperf lookup API `link_config_gperf_lookup`.
- **Dependencies**:
  - Pulls shared utility types: `CPUSet`, ethtool structs, `NetMatch`, `Condition`, list/hashmap-related abstractions.
- **Integration role**:
  - Contract between parser table, implementation (`link-config.c`), tests, and other udev/network components.
- **Risks**:
  - Tight coupling between struct fields and gperf `offsetof` table; incompatible changes can break parsing semantics.
- **Study notes**:
  - Use this header as the schema map when reading `link-config-gperf.gperf` and apply paths in `link-config.c`.

---

## `sources/base-system/systemd/src/udev/net/test-link-config-tables.c`

- **Purpose**: Table-driven unit test for enum string conversion tables used by link config parsing/logging.
- **Important symbols/config**:
  - `test_table(MACAddressPolicy, mac_address_policy, MAC_ADDRESS_POLICY)`.
  - `test_table(IRQAffinityPolicy, irq_affinity_policy, IRQ_AFFINITY_POLICY)`.
- **Dependencies**:
  - `link-config.h` declarations.
  - test harness utilities: `test-tables.h`, `tests.h`.
- **Integration role**:
  - Guards correctness/completeness of string lookup tables/macros backing parse/format behavior.
- **Risks**:
  - Narrow scope: does not validate parser dispatch table or runtime application logic.
- **Study notes**:
  - Useful sanity check when adding/changing enum members; must be kept aligned with `_table` definitions in `link-config.c`.

