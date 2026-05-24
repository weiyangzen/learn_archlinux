# Research: sources/virtualization-containers/libvirt/examples/c/domain/dommigrate.c

Source group: `group-029559-78ff81d71411`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/examples/c/domain/dommigrate.c`
- **Purpose:** Minimal peer-to-peer live migration example: connect to source hypervisor, look up a domain by name, migrate it to a destination URI.
- **Important symbols/config:**
  - `virConnectOpenAuth(src_uri, virConnectAuthPtrDefault, 0)`
  - `virDomainLookupByName(conn, domname)`
  - `virDomainMigrateToURI(..., VIR_MIGRATE_PEER2PEER, NULL, 0)`
- **Dependencies:** `libvirt/libvirt.h`, `libvirt/virterror.h`, libc stdio/stdlib.
- **Integration role:** Standalone teaching utility showing the shortest p2p migration flow and cleanup pattern (`virDomainFree`, `virConnectClose`).
- **Risks/limitations:** Hardcoded migration mode/flags; no bandwidth, downtime, TLS, or compatibility checks; weak diagnostics (generic failure text).
- **Study notes:** Good reference for API call order; extend by adding migration flags/options and richer error reporting.

### `sources/virtualization-containers/libvirt/examples/c/domain/domtop.c`
- **Purpose:** Demo “top”-like CPU usage monitor for a domain, or list active domains if no name is given.
- **Important symbols/config:**
  - CLI parser supports `--connect`, `--delay`, `--debug`.
  - Domain listing via `virConnectListAllDomains(..., VIR_CONNECT_LIST_DOMAINS_ACTIVE)`.
  - CPU stats via `virDomainGetCPUStats` and typed params (`VIR_DOMAIN_CPU_STATS_CPUTIME`/`VCPUTIME`).
  - Loop control via `run_top` and signal handlers (`SIGINT`, `SIGTERM`).
- **Dependencies:** libvirt APIs, typed parameter utilities (`virTypedParamsClear`, `virTypedParamsFree`), POSIX time/signal/sleep.
- **Integration role:** More advanced sample for periodic stats collection, parsing typed metrics, and interactive stop behavior.
- **Risks/limitations:**
  - `virDomainPtr dom;` is uninitialized; cleanup checks `if (dom)` can read garbage if lookup fails.
  - `--delay=0` can make `now == then` and cause divide-by-zero in usage calculation.
  - Uses `signal()` (portable, but less robust than `sigaction`).
- **Study notes:** Useful template for two-sample delta metrics and typed-param scanning; initialize `dom = NULL` and guard zero interval.

### `sources/virtualization-containers/libvirt/examples/c/domain/info1.c`
- **Purpose:** Basic read-only connection example to fetch and print domain vCPU count.
- **Important symbols/config:**
  - `virConnectOpenReadOnly(uri)`
  - `virDomainLookupByName(conn, name)`
  - `virDomainGetInfo(dom, &info)` and `info.nrVirtCpu`
- **Dependencies:** libvirt core API + stdio.
- **Integration role:** Introductory example for connect/lookup/query/cleanup lifecycle.
- **Risks/limitations:** Uses legacy `virDomainGetInfo` (coarse info only); no detailed libvirt error message output.
- **Study notes:** Good first-file for newcomers; pair with newer stats APIs for richer telemetry.

### `sources/virtualization-containers/libvirt/examples/c/domain/meson.build`
- **Purpose:** Build/install wiring for domain C examples.
- **Important symbols/config:**
  - `example_domain_files = ['dommigrate','domtop','info1','rename','suspend']`
  - Per-file `executable(...)` linked against `libvirt_lib` with `libvirt_inc`.
  - `install_data(source_file, install_dir: example_dir / 'c' / 'domain')`.
- **Dependencies:** Meson variables from higher-level build (`libvirt_inc`, `libvirt_lib`, `example_dir`).
- **Integration role:** Registers these demos as build targets and installs source `.c` files as examples.
- **Risks/limitations:** Assumes upstream Meson context defines required variables; no conditional feature gating here.
- **Study notes:** Straightforward pattern for scaling example lists with a single loop.

### `sources/virtualization-containers/libvirt/examples/c/domain/rename.c`
- **Purpose:** Demonstrates renaming a domain and renaming it back.
- **Important symbols/config:**
  - `virConnectOpen(NULL)` (default hypervisor URI)
  - `virDomainLookupByName(conn, argv[1])`
  - `virDomainRename(dom, newname, 0)` called twice.
- **Dependencies:** libvirt core API + stdio/stdlib.
- **Integration role:** Focused sample of mutating domain metadata and observing name changes.
- **Risks/limitations:** If second rename fails, domain remains at temporary name; no rollback strategy beyond second call.
- **Study notes:** Illustrates mutable-domain operations; production code should add conflict checks and safer rollback handling.

### `sources/virtualization-containers/libvirt/examples/c/domain/suspend.c`
- **Purpose:** Suspend a running domain for N seconds, then resume; or list active domains.
- **Important symbols/config:**
  - CLI options: `--connect`, `--seconds`, `--debug`.
  - State check via `virDomainGetInfo` and switch on `dom_info.state`.
  - Suspend/resume path: `virDomainSuspend` → `sleep(seconds)` → `virDomainResume`.
- **Dependencies:** libvirt API, getopt, POSIX `sleep`, libvirt error header.
- **Integration role:** Operational control example with basic state gating before performing lifecycle actions.
- **Risks/limitations:**
  - `virDomainPtr dom;` is uninitialized before lookup; cleanup `if (dom)` is unsafe on early failure.
  - Uses older `virDomainGetInfo` state model; no handling for async state transitions during sleep window.
- **Study notes:** Good control-flow sample for guarded lifecycle operations; initialize locals and consider stronger state/event handling for real tools.

