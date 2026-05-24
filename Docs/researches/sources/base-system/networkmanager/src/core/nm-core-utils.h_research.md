# Research: sources/base-system/networkmanager/src/core/nm-core-utils.h

Source group: `group-003938-988562c4b6e2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: [sources/base-system/networkmanager/src/core/nm-core-utils.c](/home/sansha/Github/learn_archlinux/sources/base-system/networkmanager/src/core/nm-core-utils.c)

**Purpose**
- Central utility implementation for NetworkManager core daemon: process lifecycle control, identity generation (machine/boot/host IDs), matching/filtering specs, stable address generation (MAC/IPv6/DUID/IAID), plugin/path/file helpers, Wi-Fi IE parsing, async helper execution, and misc operational helpers.

**Important symbols / configuration**
- Test mode: `_nm_utils_testing`, `nm_utils_get_testing()`, `_nm_utils_set_testing()`.
- Singleton teardown tracking: `_singletons`, `_nm_singleton_instance_register_destruction()`.
- Process kill APIs: `nm_utils_kill_child_async/sync()`, `nm_utils_kill_process_sync()`.
- Match engines: `nm_match_spec_device()`, `nm_match_spec_config()`, `nm_match_spec_split/join()`, wildcard/kernel-cmdline match.
- Host identity pipeline: `_machine_id_get()`, `_host_id_read()`, `_host_id_hash_v2()`, `SECRET_KEY_FILE`, `SECRET_KEY_V2_PREFIX`.
- Stable identity/addressing: `nm_utils_stable_id_parse()`, `nm_utils_ipv6_addr_set_stable_privacy*()`, `nm_utils_hw_addr_gen_*()`.
- DHCP identity: `nm_utils_create_dhcp_iaid()`, `nm_utils_dhcp_client_id_*()`, `nm_utils_generate_duid_*()`.
- Async core tasks: `nm_utils_ping_host()`, `nm_utils_spawn_helper()`, `nm_utils_read_private_files()`.
- Build-feature gates used by `nm_utils_connection_supported()`: `WITH_TEAMDCTL`, `WITH_OPENVSWITCH`, `WITH_WIFI`, `WITH_WWAN`.

**Dependencies**
- Heavy GLib/GObject/GIO main-loop usage (`GTask`, sources, child watch, cancellables, atomics, `GChecksum`).
- Linux/POSIX networking/process APIs (`kill`, `waitpid`, raw/packet sockets, ICMPv6, ARP types, `/proc`).
- Internal NM utilities and settings APIs (`nm_utils_*`, `nm_connection_*`, logging, hash/checksum helpers).

**Integration role**
- Acts as shared low-level utility layer consumed across core daemon modules and connection/device handling.
- Bridges policy/config abstractions (match specs, stable IDs, connection support) with OS primitives (processes, files, sockets, kernel cmdline).

**Risks / sharp edges**
- Concurrency relies on atomic-once patterns and non-barrier reads; correctness depends on strict one-way initialization assumptions.
- Child process handling notes an existing GLib race around child reaping/watchers; code includes explicit warning.
- Identity fallback paths (fake machine-id/host timestamp) preserve operability but can reduce persistence guarantees.
- Parsing/matching behavior is strict and nuanced (`except:` semantics, fuzzy matches, version format strictness); easy to misconfigure.
- Security-sensitive file/plugin paths rely on ownership/permission checks; policy is minimal but critical.

**Study notes**
- Trace callers of kill/helper APIs to confirm main-context assumptions and cancellation behavior.
- Review how `nm_utils_stable_id_parse()` outputs feed IPv6/MAC generation for collision/privacy expectations.
- Map unit/integration tests for host-id push/pop and fake-ID fallback paths.
- Cross-check Wi-Fi IE parsing assumptions (element lengths, vendor IE checks) against current 802.11 handling elsewhere in NM.

---

### FILE: [sources/base-system/networkmanager/src/core/nm-core-utils.h](/home/sansha/Github/learn_archlinux/sources/base-system/networkmanager/src/core/nm-core-utils.h)

**Purpose**
- Public/internal header defining the core utility surface used by the daemon: lifecycle helpers, match/spec APIs, identity/address generation, DHCP/DUID utilities, async helper/ping APIs, and compatibility checks.

**Important symbols / configuration**
- Singleton macros: `NM_DEFINE_SINGLETON_GETTER`, `NM_DEFINE_SINGLETON_ALLOW_MULTIPLE`, `NM_UTILS_KEEP_ALIVE`.
- Match-spec contracts: `NMMatchSpecMatchType`, `NMMatchSpecDeviceData`, tag macros (`mac:`, `interface-name:`, etc.).
- Stable-ID model: `NMUtilsStableType` enum with explicit numeric stability requirements.
- DHCP/DUID and privacy constants: `NM_STABLE_PRIVACY_RFC7217_IDGEN_RETRIES`, `NM_UTILS_EPOCH_DATETIME_200001010000`.
- Test flags ABI: `NMUtilsTestFlags` with `_INITIALIZED/_GENERAL` internals and external flags.
- Rate limiting state struct: `NMRateLimit`.

**Dependencies**
- Exposes APIs depending on NM core types (`NMConnection`, `NMSetting`, `NMIPAddrTyped`, `NMUuid`) and GLib async/error/container types.
- Inline helpers rely on NM networking utilities (`nm_ip6_addr_clear_host_address`, family checks, hash APIs).

**Integration role**
- Contract boundary for `nm-core-utils.c`; many daemon subsystems consume this header for shared behavior and consistent policy semantics.

**Risks / sharp edges**
- Macro-heavy singleton pattern can hide lifecycle/test reset pitfalls if object refs are leaked.
- Some APIs encode behavioral compatibility constraints (stable-type numeric values, legacy IAID byte order), making refactors sensitive.
- Header exposes both production and test-only hooks (`nmtst_utils_host_id_push/pop`), requiring disciplined use.

**Study notes**
- Treat this header as a “utility ABI” inside NM core: check all enum/macro invariants before changing.
- For future research, build a caller map by API family (process, identity, DHCP, matching) to understand impact radius of changes.

