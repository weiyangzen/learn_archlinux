# Research: sources/virtualization-containers/libvirt/src/openvz/openvz_driver.h

Source group: `group-029624-86c7affa0ab8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/libvirt/src/openvz/meson.build`
- **Purpose:** Build wiring for the OpenVZ driver objects and symbol export handling.
- **Important symbols/config:**
  - `openvz_sources`: `openvz_conf.c`, `openvz_driver.c`, `openvz_util.c`.
  - `WITH_OPENVZ` feature gate controls whether `virt_openvz` static library is built.
  - `libvirt_openvz.syms` goes to `used_sym_files` when enabled, otherwise to `sym_files`.
- **Dependencies:** `src_dep`, `conf_inc_dir`, Meson feature map `conf`.
- **Integration role:** Conditionally contributes OpenVZ backend into `libvirt_libs` and symbol processing pipeline.
- **Risks:** Feature-flag/symbol-list mismatch could cause unresolved/unused symbol export expectations during different build profiles.
- **Study notes:** This file is the compile-time boundary; runtime behavior is entirely in the C sources.

## `sources/virtualization-containers/libvirt/src/openvz/openvz_conf.c`
- **Purpose:** OpenVZ configuration/domain-definition plumbing: capability setup, config read/write, UUID handling, and conversion of OpenVZ config to `virDomainDef`.
- **Important symbols/config:**
  - `openvzLocateConfFile` function pointer (test hook) defaults to `openvzLocateConfFileDefault`.
  - Config keys parsed: `IP_ADDRESS`, `NETIF`, `OSTEMPLATE`, `VE_PRIVATE`, `DISKSPACE`, `VMGUARPAGES`, `PRIVVMPAGES`, `CPUS`, `ONBOOT`.
  - `openvzDomainDefParserConfig` callbacks enforce OpenVZ-specific post-parse behavior.
  - UUID convention stored as comment line `#UUID: ...` in `.conf` files.
- **Dependencies:** libvirt internals (`virDomainDef*`, `virCapabilities*`, `virCommand`, parsing helpers), glib string/memory helpers, OpenVZ CLI constants from header (`VZLIST`, `VZCTL`).
- **Integration role:** Supplies most of the data-model and config I/O primitives used by `openvz_driver.c` when loading, defining, and mutating containers.
- **Risks:**
  - Many parsers rely on strict CLI/file text formats (`vzlist --help`, `NETIF` syntax, `#UUID:` token layout).
  - `strtoI()` returns `0` on parse failure, conflating invalid parse with valid `0`.
  - Memory conversion paths multiply by page-size/1024; overflow checks exist in some paths but not all.
  - `openvzAssignUUIDs()` does not propagate per-file UUID assignment failures.
- **Study notes:** This is the best file to understand OpenVZ-to-libvirt schema mapping, especially FS/network/memory semantics and how persistent metadata is embedded in native OpenVZ config.

## `sources/virtualization-containers/libvirt/src/openvz/openvz_conf.h`
- **Purpose:** Public OpenVZ config-layer declarations and driver struct definition.
- **Important symbols/config:**
  - Command constants: `VZLIST`, `VZCTL`, `VZMIGRATE`, `VZ_CONF_FILE`.
  - Version gate: `VZCTL_BRIDGE_MIN_VERSION`.
  - `struct openvz_driver` core state: `lock`, `caps`, `xmlopt`, `domains`, `version`.
  - Exposed APIs for config access, domain loading, XML options, VE lookup, UUID handling.
- **Dependencies:** `internal.h`, domain object list/types, thread primitives.
- **Integration role:** Interface contract between config/util layers and core driver layer.
- **Risks:** Hard-coded command names/paths assume environment consistency.
- **Study notes:** Use this as the symbol index before reading implementation files.

## `sources/virtualization-containers/libvirt/src/openvz/openvz_driver.c`
- **Purpose:** Main libvirt hypervisor driver implementation for OpenVZ lifecycle, resources, networking, migration, and registration.
- **Important symbols/config:**
  - Driver callbacks registered in `openvzHypervisorDriver` and `openvzConnectDriver`.
  - URI probe/open expects `openvz:///system` and writable `/proc/vz`.
  - Migration feature contract from `OPENVZ_MIGRATION_FLAGS` / `OPENVZ_MIGRATION_PARAMETERS`.
  - Resource setters/getters use OpenVZ CLI (`vzctl`, `vzlist`, `vzmigrate`) and map into libvirt domain state.
- **Dependencies:** Heavy libvirt core APIs (domain object lifecycle, typed params, capabilities, host stats, URI parsing, command execution), OpenVZ config/util helpers.
- **Integration role:** The runtime control plane bridging libvirt API calls to OpenVZ command-line operations and in-memory `virDomainObj` state.
- **Risks:**
  - Command-construction correctness is critical; example to verify: `openvzDomainUndefineFlags()` builds `vzctl --quiet start destroy ...` (looks suspicious).
  - `openvzDomainGetMemoryParameters()` loops `for (i = 0; i <= *nparams; i++)`, which appears off-by-one for caller-provided array length.
  - State coherence depends on parsing external command output and manual state updates; drift is possible if commands partially fail.
  - Concurrency correctness depends on lock discipline; confirm mutex initialization path across the wider codebase.
- **Study notes:** Read in layers: connection open/load, domain lifecycle, resource management, migration, then callback table wiring.

## `sources/virtualization-containers/libvirt/src/openvz/openvz_driver.h`
- **Purpose:** Minimal public header for OpenVZ driver registration and migration parameter macros.
- **Important symbols/config:**
  - `OPENVZ_MIGRATION_FLAGS` currently allows only `VIR_MIGRATE_LIVE`.
  - `OPENVZ_MIGRATION_PARAMETERS` whitelist includes URI, destination name, destination XML.
  - `openvzRegister()` entry point.
- **Dependencies:** `internal.h` and libvirt migration typed parameter names/types.
- **Integration role:** Shared contract between migration callback implementation and compile-time interface.
- **Risks:** Narrow migration flag support may reject callers expecting broader libvirt migration modes.
- **Study notes:** Good quick reference for what migration surface area this backend intentionally supports.

## `sources/virtualization-containers/libvirt/src/openvz/openvz_util.c`
- **Purpose:** Small utility helpers for page-size conversion and fetching single string parameters from `vzlist`.
- **Important symbols/config:**
  - `openvzKBPerPages()` caches host page size in KB.
  - `openvzVEGetStringParam()` executes `vzlist -o <param> <name> -H` and trims trailing newline.
- **Dependencies:** libvirt command runner/error handling, OpenVZ command constants, system page size helper.
- **Integration role:** Shared low-level utilities used by config and driver resource/state operations.
- **Risks:** Static cache in `openvzKBPerPages()` is process-global and assumes page size immutability (normally safe on Linux).
- **Study notes:** Tiny but central to unit conversion correctness in memory/quota paths.

## `sources/virtualization-containers/libvirt/src/openvz/openvz_util.h`
- **Purpose:** Declarations for utility helpers used across OpenVZ source files.
- **Important symbols/config:** `openvzKBPerPages()`, `openvzVEGetStringParam(...)`.
- **Dependencies:** Implicitly depends on `virDomainPtr` type availability from included libvirt headers in consumers.
- **Integration role:** Keeps util API surface narrow and reusable.
- **Risks:** Header itself is low-risk; correctness issues come from callers’ assumptions about units and returned CLI strings.
- **Study notes:** Pair this with call sites in `openvz_conf.c` and `openvz_driver.c` to trace data-flow and unit handling.

