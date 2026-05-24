# Research: sources/base-system/systemd/src/report/report-cgroup-server.c

Source group: `group-008787-ccc1154ce732`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/src/report/meson.build`
- **Purpose:** Declares report-related binaries for systemd’s build graph.
- **Important symbols/config:** Adds three `libexec_template` executables: `systemd-report`, `systemd-report-basic`, `systemd-report-cgroup`; only first two are marked `'public': true`.
- **Dependencies:** `report.c` + `report-upload.c`, `report-basic-server.c` + `report-basic.c`, `report-cgroup.c` + `report-cgroup-server.c`.
- **Integration role:** Splits the feature into one client/aggregator binary and two varlink metric-provider services.
- **Risks:** Public/non-public visibility asymmetry may affect packaging/install expectations.
- **Study notes:** Track where `libexec_template` sets install path/socket activation conventions.

## `sources/base-system/systemd/src/report/report-basic-server.c`
- **Purpose:** Varlink server entrypoint for “basic” host metrics.
- **Important symbols/config:** `vl_server()`, `parse_argv()`, `run()`, binds `io.systemd.Metrics.List`/`Describe` to `vl_method_*`.
- **Dependencies:** `sd-varlink`, generated `varlink-io.systemd.Metrics.h`, option/help/log helpers, `report-basic.h`.
- **Integration role:** Activated as a service endpoint; only runs when `sd_varlink_invocation(SD_VARLINK_ALLOW_ACCEPT)` confirms varlink mode.
- **Risks:** Hard-fails when not varlink-invoked; intended for service use, not direct CLI use.
- **Study notes:** Compare with cgroup server for common server bootstrap pattern.

## `sources/base-system/systemd/src/report/report-basic.c`
- **Purpose:** Implements host-level metric generation for the basic provider.
- **Important symbols/config:** `metric_family_table[]` under prefix `io.systemd.Basic.`; generators for architecture, IDs, hostname, kernel, CPUs, memory, virtualization, and `OSRelease.*`.
- **Dependencies:** `metrics.h` (`metrics_method_list/describe`, `metric_build_send_*`), `sd-id128`, `sd-json`, `parse_os_release`, `virt`, CPU/memory helpers.
- **Integration role:** Exposes varlink methods `vl_method_list_metrics`/`vl_method_describe_metrics` consumed by `systemd-report`.
- **Risks:** Includes sensitive identifiers (`MachineID`, `BootID`); `os_release_generate()` and table ordering are tightly coupled (“keep in sync” comment); `uname()` is asserted (abort on unexpected failure).
- **Study notes:** `OSRelease.NAME` intentionally prefers `PRETTY_NAME` over `NAME`; missing os-release is non-fatal and silently omits those metrics.

## `sources/base-system/systemd/src/report/report-basic.h`
- **Purpose:** Shared interface for basic metrics provider.
- **Important symbols/config:** `METRIC_IO_SYSTEMD_BASIC_PREFIX`, `vl_method_list_metrics()`, `vl_method_describe_metrics()`.
- **Dependencies:** `shared-forward.h` for forward declarations.
- **Integration role:** Connects server wrapper and metric implementation translation unit.
- **Risks:** Prefix changes must stay synchronized with metric names and consumer-side service matching.
- **Study notes:** Minimal header; all behavior lives in `.c`.

## `sources/base-system/systemd/src/report/report-cgroup-server.c`
- **Purpose:** Varlink server entrypoint for cgroup/unit metrics.
- **Important symbols/config:** Same bind pattern as basic server; uses `SD_VARLINK_SERVER_INHERIT_USERDATA`.
- **Dependencies:** varlink stack, help/option/log helpers, `report-cgroup.h`.
- **Integration role:** Service-side dispatcher for cgroup metric listing/description.
- **Risks:** Same “service-only” execution restriction via varlink invocation check.
- **Study notes:** Help text/manpage target differs (`systemd-report-cgroup(8)`).

## `sources/base-system/systemd/src/report/report-cgroup.c`
- **Purpose:** Collects per-unit cgroup metrics by traversing cgroup hierarchy and reading controller files.
- **Important symbols/config:**  
  - `cpu_stat_parse()` -> `CpuUsage` (total/user/system, converted usec→nsec).  
  - `io_stat_parse()` -> `IOReadBytes` + `IOReadOperations` (sums `rbytes=`/`rios=`).  
  - `memory_usage_send()` -> `MemoryUsage` with field type `current|available|peak`.  
  - `tasks_current_send()` -> `TasksCurrent`.  
  - `walk_cgroups()` recursion with delegation boundary stop.
- **Dependencies:** `cgroup-util`, parsing/file helpers, `metrics.h`, `sd-json`.
- **Integration role:** One generator (`cgroup_stats_send` on first family) emits all 5 metric families; varlink methods expose them.
- **Risks:** Deep recursion cost on large trees; “unit cgroups are leaf nodes” assumption can skip deeper data by design; silent omission on `ENOENT` may hide partial controller availability.
- **Study notes:** Available memory is computed from tightest ancestor `memory.max`/`memory.high`; delegated subtrees are intentionally skipped.

## `sources/base-system/systemd/src/report/report-cgroup.h`
- **Purpose:** Shared interface for cgroup metrics provider.
- **Important symbols/config:** `METRIC_IO_SYSTEMD_CGROUP_PREFIX`, varlink method prototypes.
- **Dependencies:** `shared-forward.h`.
- **Integration role:** Header contract between server wrapper and cgroup metric implementation.
- **Risks:** Prefix/name drift would break reporter-side prefix validation/filtering.
- **Study notes:** Mirrors structure of `report-basic.h`.

## `sources/base-system/systemd/src/report/report-upload.c`
- **Purpose:** Builds final report JSON and either uploads (HTTP/libcurl) or dispatches to local upload handlers via varlink directory.
- **Important symbols/config:**  
  - `build_json_report()` emits `{mediaType,timestamp,metrics}`.  
  - `http_upload_collected()` sets headers, TLS material, timeout, and handles response.  
  - `REPORT_UPLOAD_DIR` path execution via `varlink_execute_directory()`.
- **Dependencies:** `sd-json`, `varlink-util`, global args from `report.h`; optional `curl-util` guarded by `HAVE_LIBCURL`.
- **Integration role:** Post-processing stage called by `report_collected()` after metrics aggregation in `report.c`.
- **Risks:** `--trust=all` disables TLS verification; HTTPS path may require client cert/key defaults and fail if absent; server reply capped at 1 MiB and must be valid UTF-8.
- **Study notes:** If no `--url`, upload is plugin-like fan-out to local handlers (`io.systemd.Report.Upload`) under `/run/systemd/metrics-upload`.

## `sources/base-system/systemd/src/report/report.c`
- **Purpose:** Main CLI orchestrator for listing/describing/generating/uploading metrics from local varlink sources.
- **Important symbols/config:**  
  - Limits: `METRICS_MAX=4096`, `METRICS_LINKS_MAX=128`, varlink timeout `TIMEOUT_USEC=30s`.  
  - Verbs: `metrics`, `describe`, `generate`, `upload`, `list-sources`.  
  - Matching/validation: `metrics_name_valid()`, `metric_startswith_prefix()`, `parse_metrics_matches()`, `test_service_matches()`.
- **Dependencies:** `sd-event`, `sd-varlink`, JSON/table/verb frameworks, runtime path lookup, directory recursion, upload/report helpers.
- **Integration role:** Discovers sources in runtime `systemd/report` dir, opens varlink connections, streams replies, filters/sorts metrics, prints or hands off to upload path.
- **Risks:** Source loop ignores `call_collect()` return (best-effort behavior may hide per-source failures); warning text for skipped sources uses `set_size(context.link_infos)` after loop lifecycle, which may underreport contacted count; strict metric-name validation can drop malformed producer output.
- **Study notes:** For `metrics`/`describe`, JSON-SEQ is enabled; `list-sources` resolves sockets via `chase(..., CHASE_MUST_BE_SOCKET)` and prints `unix:` addresses.

## `sources/base-system/systemd/src/report/report.h`
- **Purpose:** Shared types/constants/globals for report command and upload path.
- **Important symbols/config:** default cert paths (`REPORT_PRIV_KEY_FILE`, `REPORT_CERT_FILE`, `REPORT_TRUST_FILE`), global CLI/upload args, `Action` enum, `Context` accumulator state.
- **Dependencies:** forward decls plus `iovec-wrapper.h`.
- **Integration role:** Contract between collector core (`report.c`) and upload/report assembly (`report-upload.c`).
- **Risks:** Global mutable args are process-wide; misuse across future threads would need care.
- **Study notes:** `Context` includes metric counters and buffered upload response, making it the central per-invocation state container.

