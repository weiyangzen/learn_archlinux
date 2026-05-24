# Research: sources/base-system/networkmanager/src/nm-cloud-setup/nm-cloud-setup.service.in

Source group: `group-004087-3681e330e157`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/networkmanager/src/nm-cloud-setup/90-nm-cloud-setup.sh`
- **Purpose:** NetworkManager dispatcher hook that restarts `nm-cloud-setup.service` on relevant link events.
- **Important symbols/config:** reacts only to `$2` actions `pre-up` (blocking) and `dhcp4-change` (`--no-block`); exits for all others.
- **Dependencies:** `systemctl`, dispatcher execution context.
- **Integration role:** bridges NM runtime events to systemd oneshot refresh of cloud-derived network config.
- **Risks:** frequent `dhcp4-change` can trigger restart storms (mitigated partly by systemd unit StartLimit tuning); script does nothing if service disabled.

## `sources/base-system/networkmanager/src/nm-cloud-setup/README.md`
- **Purpose:** Minimal component description and pointer to manual page.
- **Important symbols/config:** references `man 8 nm-cloud-setup`.
- **Dependencies:** external docs site/manual.
- **Integration role:** entry point for operator/developer orientation.
- **Risks:** very sparse; behavior/config details live in code/man page.

## `sources/base-system/networkmanager/src/nm-cloud-setup/main.c`
- **Purpose:** Main orchestration binary: detect cloud provider, fetch metadata-derived config, map to NM devices/connections, reapply or create connections.
- **Important symbols/config:**  
  - `SigTermData`, `ProviderDetectData` for cancellation and lifecycle control.  
  - Provider list (`EC2`, `GCP`, `Azure`, `Aliyun`, `OCI`) in `_provider_detect()`.  
  - Test/debug env mapping: `NM_CLOUD_SETUP_MAP_INTERFACES`.  
  - New-connection gate: `NM_CLOUD_SETUP_ALLOW_NEW_CONN` (default enabled for OCI only).  
  - Per-connection skip tag: `org.freedesktop.nm-cloud-setup.skip`.
- **Dependencies:** libnm client/device APIs, GLib main loop/async, Linux rtnetlink constants, provider subsystem, utility helpers.
- **Integration role:** central coordinator between metadata providers and NetworkManager applied connection state.
- **Risks:**  
  - Complex async + retry flow (`version_id` races) can mask intermittent failures.  
  - Policy routing table IDs are derived from `iface_idx` and capped (`<100`).  
  - SIGTERM is intentionally ignored once reconfiguration starts to avoid partial updates.  
  - Behavior differs by device type (Ethernet/MACVLAN/VLAN), especially OCI VLAN chain creation.
- **Study notes:** trace `_provider_detect()` → `_get_config()` → `_config_all()` → `_config_one()` for end-to-end behavior.

## `sources/base-system/networkmanager/src/nm-cloud-setup/meson.build`
- **Purpose:** Build/install rules for `nm-cloud-setup`, its static core lib, service/timer, and dispatcher hook.
- **Important symbols/config:** conditional `if install_systemdunitdir`; installs script into `dispatcher.d/pre-up.d`; links executable against `libnm_cloud_setup_core` and several internal NM libs.
- **Dependencies:** Meson, systemd unit paths, libcurl/jansson/glib/libnm deps.
- **Integration role:** packaging boundary where runtime pieces (binary + unit + timer + dispatcher) are assembled.
- **Risks:** missing `install_systemdunitdir` means no unit/timer/script install; tight coupling to internal NM libraries can complicate downstream builds.

## `sources/base-system/networkmanager/src/nm-cloud-setup/nm-cloud-setup-utils.c`
- **Purpose:** Shared runtime helpers: shutdown object tracking, addr normalization/parsing, URI helpers, IP setting replacement, and async wrappers for libnm calls.
- **Important symbols/config:**  
  - `nmcs_wait_for_objects_register()` / `nmcs_wait_for_objects_iterate_until_done()` for graceful async teardown.  
  - `nmcs_utils_hwaddr_normalize()` accepts delimiter-less MACs (Azure case).  
  - `nmcs_setting_ip_replace_ipv4_{addresses,routes,rules}()` perform diff-like replace with change detection.  
  - Wrappers: `nmcs_device_get_applied_connection()`, `nmcs_device_reapply()`, `nmcs_add_and_activate()`.
- **Dependencies:** GLib threading/mainloop, libnm IP/connection APIs, misc NM utility libs.
- **Integration role:** foundational reliability layer used by main + providers + HTTP client.
- **Risks:** global wait-object lists are lock-protected but process-global; misuse can deadlock/shutdown-timeout; reapply fallback logic depends on daemon-version behavior.

## `sources/base-system/networkmanager/src/nm-cloud-setup/nm-cloud-setup-utils.h`
- **Purpose:** Public utility interface and shared constants/macros.
- **Important symbols/config:** provider enable env vars (`NM_CLOUD_SETUP_{EC2,GCP,AZURE,ALIYUN,OCI}`), debug/test env vars (`*_HOST`, `MAP_INTERFACES`, `ALLOW_NEW_CONN`), logging macro `_NMLOG`, `NMCS_DEFINE_HOST_BASE`.
- **Dependencies:** NM logging/utility headers and GLib types.
- **Integration role:** config contract between providers/main and environment; exposes utility APIs.
- **Risks:** many env vars are intentionally undocumented/internal; accidental use in production can alter behavior silently.

## `sources/base-system/networkmanager/src/nm-cloud-setup/nm-cloud-setup.service.in`
- **Purpose:** systemd oneshot unit definition for `nm-cloud-setup`.
- **Important symbols/config:** `Before=network-online.target`, `After=NetworkManager.service`; aggressive `StartLimitBurst=100`; provider env vars are opt-in and commented.
- **Dependencies:** systemd, installed `@libexecdir@/nm-cloud-setup`.
- **Integration role:** secure execution wrapper and lifecycle policy for the binary.
- **Risks:** providers disabled by default unless admin opts in; hardening options may require upkeep if binary capabilities change.

## `sources/base-system/networkmanager/src/nm-cloud-setup/nm-cloud-setup.timer`
- **Purpose:** periodic trigger for service rerun.
- **Important symbols/config:** `OnBootSec=5min`, `OnUnitActiveSec=5min`.
- **Dependencies:** systemd timer infra.
- **Integration role:** complements dispatcher-triggered runs with periodic reconciliation.
- **Risks:** 5-minute cadence may be too frequent or too slow depending on environment churn.

## `sources/base-system/networkmanager/src/nm-cloud-setup/nm-http-client.c`
- **Purpose:** async HTTP/polling client over libcurl multi integrated into GLib main loop.
- **Important symbols/config:**  
  - `nm_http_client_poll_req()` with poll timeout + ratelimit + optional response check callback.  
  - Curl multi socket/timer callbacks map to GLib `GSource`.  
  - Per-request timeout and cancellation handling via `GCancellable`.  
  - Guarantees response `GBytes` has trailing NUL byte.
- **Dependencies:** libcurl, GLib object/task/mainloop, NM utility polling helpers.
- **Integration role:** transport backbone for all provider metadata queries.
- **Risks:** lifecycle complexity (curl global init/cleanup + object finalization); if polling checks are wrong, callers may spin until timeout; partial header append failure only logs.

## `sources/base-system/networkmanager/src/nm-cloud-setup/nm-http-client.h`
- **Purpose:** public API for NM HTTP client and polling interface.
- **Important symbols/config:** `NMHttpClientPollReqCheckFcn`, `nm_http_client_poll_req()`, `nm_http_client_poll_req_finish()`.
- **Dependencies:** GLib async types, `GBytes`.
- **Integration role:** abstraction boundary used by provider implementations.
- **Risks:** header guard name `__NM_HTTP_CLIENT_C__` is unusual (looks like C-file marker), though functional.

## `sources/base-system/networkmanager/src/nm-cloud-setup/nmcs-provider-aliyun.c`
- **Purpose:** Aliyun provider detect/get-config implementation via metadata API.
- **Important symbols/config:**  
  - Base host override via `NM_CLOUD_SETUP_ALIYUN_HOST`.  
  - Fetches `macs/` then per-interface fields (`vpc-cidr-block`, `private-ipv4s`, `primary-ip-address`, `netmask`, `gateway`).  
  - Reorders IP list to put primary IP first.
- **Dependencies:** provider base, HTTP client polling, IP parsing helpers.
- **Integration role:** produces `NMCSProviderGetConfigIfaceData` entries keyed by normalized MAC.
- **Risks:** partial metadata tolerated; malformed fields may reduce validity and skip config; parser strips `[]\"` chars heuristically for IP list.

## `sources/base-system/networkmanager/src/nm-cloud-setup/nmcs-provider-aliyun.h`
- **Purpose:** GObject type declaration for Aliyun provider subclass.
- **Important symbols/config:** `NMCS_TYPE_PROVIDER_ALIYUN` and cast/check macros.
- **Dependencies:** `nmcs-provider.h`.
- **Integration role:** enables provider instantiation by type in `main.c`.
- **Risks:** none beyond standard macro/type maintenance.

## `sources/base-system/networkmanager/src/nm-cloud-setup/nmcs-provider-azure.c`
- **Purpose:** Azure provider detect/get-config via Azure metadata endpoints.
- **Important symbols/config:**  
  - Required header `Metadata:true`.  
  - Host override `NM_CLOUD_SETUP_AZURE_HOST`.  
  - Enumerates interface indices, resolves MAC, gathers per-IP `privateIpAddress`, subnet address/prefix.
- **Dependencies:** HTTP polling, provider task model, NM parse helpers.
- **Integration role:** fills per-interface IPv4 list + CIDR used later for routing policy generation.
- **Risks:** duplicate MAC detection causes error path; many nested async steps with shared counters (`n_pending`, `n_iface_data_pending`) are sensitive to callback accounting correctness.

## `sources/base-system/networkmanager/src/nm-cloud-setup/nmcs-provider-azure.h`
- **Purpose:** GObject type declaration for Azure provider subclass.
- **Important symbols/config:** `NMCS_TYPE_PROVIDER_AZURE` macros.
- **Dependencies:** `nmcs-provider.h`.
- **Integration role:** compile-time/runtime type registration for provider selection.
- **Risks:** low.

## `sources/base-system/networkmanager/src/nm-cloud-setup/nmcs-provider-ec2.c`
- **Purpose:** EC2 provider detect/get-config with IMDSv2 token flow.
- **Important symbols/config:**  
  - Token acquisition via `PUT latest/api/token` and TTL header.  
  - Uses token in subsequent metadata headers.  
  - Per-MAC fetches `subnet-ipv4-cidr-block` + `local-ipv4s`.  
  - Host override `NM_CLOUD_SETUP_EC2_HOST`.
- **Dependencies:** HTTP polling, provider framework, addr parsing.
- **Integration role:** secure AWS metadata traversal and network config extraction.
- **Risks:** token kept in memory string; if token request fails provider is undetected; metadata readiness check polls until requested MACs appear or timeout.

## `sources/base-system/networkmanager/src/nm-cloud-setup/nmcs-provider-ec2.h`
- **Purpose:** GObject type declaration for EC2 provider subclass.
- **Important symbols/config:** `NMCS_TYPE_PROVIDER_EC2` macros.
- **Dependencies:** `nmcs-provider.h`.
- **Integration role:** constructor/type identity for provider list.
- **Risks:** low.

## `sources/base-system/networkmanager/src/nm-cloud-setup/nmcs-provider-gcp.c`
- **Purpose:** GCP provider detect/get-config from Compute Metadata service.
- **Important symbols/config:**  
  - Required header `Metadata-Flavor: Google`.  
  - Host override `NM_CLOUD_SETUP_GCP_HOST`.  
  - Resolves interfaces by index/MAC and reads `forwarded-ips`; translates each into local /32 route with type `local`.
- **Dependencies:** HTTP polling, provider task infra, NM route APIs.
- **Integration role:** unlike others, primarily contributes extra routes (`iproutes`) rather than multi-IP/CIDR policy only.
- **Risks:** treats “no forwarded ip” as error; may fail in setups where forwarded IPs are legitimately absent.

## `sources/base-system/networkmanager/src/nm-cloud-setup/nmcs-provider-gcp.h`
- **Purpose:** GObject type declaration for GCP provider subclass.
- **Important symbols/config:** `NMCS_TYPE_PROVIDER_GCP` macros.
- **Dependencies:** `nmcs-provider.h`.
- **Integration role:** provider registration target for detection loop.
- **Risks:** low.

## `sources/base-system/networkmanager/src/nm-cloud-setup/nmcs-provider-oci.c`
- **Purpose:** OCI provider detect/get-config using JSON VNIC metadata.
- **Important symbols/config:**  
  - Auth header `Authorization:Bearer Oracle`.  
  - Endpoint `opc/v2/vnics`.  
  - Baremetal detection via presence of `nicIndex`; VLAN modeling via `vlanTag` and parent NIC mapping.
- **Dependencies:** HTTP polling, jansson JSON parser, provider framework, addr normalization.
- **Integration role:** feeds both standard interface config and OCI-specific parent/VLAN metadata consumed by main’s MACVLAN/VLAN creation logic.
- **Risks:** malformed/partial JSON fields produce per-VNIC skips; parent NIC resolution failures remove VNIC entries; higher complexity on baremetal path.

## `sources/base-system/networkmanager/src/nm-cloud-setup/nmcs-provider-oci.h`
- **Purpose:** GObject type declaration for OCI provider subclass.
- **Important symbols/config:** `NMCS_TYPE_PROVIDER_OCI` macros.
- **Dependencies:** `nmcs-provider.h`.
- **Integration role:** type used in provider detection and OCI-specific union handling.
- **Risks:** low.

## `sources/base-system/networkmanager/src/nm-cloud-setup/nmcs-provider.c`
- **Purpose:** Base provider framework: enable/disable gating, async detect/get-config lifecycle, result aggregation/sorting, task cancellation/finalization.
- **Important symbols/config:**  
  - `NMCSProviderGetConfigTaskData` with `n_pending`, `intern_cancellable`, `extra_data`.  
  - `nmcs_provider_get_config_iface_data_create()` initializes provider-specific union members.  
  - `_get_config_task_maybe_return()` central completion path with cancellation fan-out.  
  - Env-driven enable check in `nmcs_provider_detect()`.
- **Dependencies:** GObject, GTask, HTTP client property wiring, provider subclass hooks.
- **Integration role:** common contract that keeps provider implementations uniform and composable in `main.c`.
- **Risks:** pending-counter correctness is critical; premature completion/cancellation would truncate metadata collection.

## `sources/base-system/networkmanager/src/nm-cloud-setup/nmcs-provider.h`
- **Purpose:** Core data model and interface for provider subsystem.
- **Important symbols/config:**  
  - `NMCSProviderGetConfigIfaceData` schema (MAC key, IPv4/CIDR/gateway, `iproutes`, provider-private union for Aliyun/OCI).  
  - Validity rule: iface index set and either `(IPv4 + CIDR)` or non-empty routes.  
  - `NMCSProviderClass` virtual methods `detect` and `get_config`.
- **Dependencies:** HTTP client header, GLib/libnm types.
- **Integration role:** canonical contract consumed by provider implementations and by `main.c` config applier.
- **Risks:** base type knows provider-specific union internals (intentional layering violation); adding new providers requires careful union/init/free extension.

