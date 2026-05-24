# Research: sources/base-system/systemd/src/shared/bus-log-control-api.h

Source group: `group-008804-fd266b7504c9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/systemd/src/shared/bootspec.c`
- **Purpose:** Core parser/loader for Boot Loader Specification entries (Type #1 `.conf`, Type #2 UKI `.efi`), plus extras/add-ons, sorting, default/selected resolution, and text/JSON rendering.
- **Important symbols/configuration:** `BootEntry` lifecycle (`boot_entry_free`), filename tries parsing (`boot_filename_extract_tries`), Type1 parser (`boot_entry_load_type1`), UKI section parser (`pe_find_uki_sections`), load pipeline (`boot_config_load[_auto]`), entry ordering (`boot_entry_compare`), de-dup title pass (`boot_entries_uniquify`), loader EFIVAR pointers (`boot_load_efi_entry_pointers`), output (`show_boot_entries`, `boot_entry_to_json`).
- **Dependencies:** heavy use of `chase.*` path hardening, EFI vars (`efivars.h`), PE/UKI helpers (`pe-binary.h`, `uki.h`), env parser (`env-file.h`), directory traversal, JSON (`sd-json`), sorting/string/path utilities.
- **Integration role:** Shared backend used by boot-related userland tools to discover entries on ESP/XBOOTLDR, merge loader-reported entries, and present deterministic default/selected boot choices.
- **Risks:** subtle ordering semantics must match `sd-boot`; path normalization/anti-symlink checks are security-sensitive; duplicate inode suppression can hide legitimate duplicates if assumptions change; partial parse failures are often ignored by design (robustness over strictness), so broken entries may silently degrade.
- **Study notes:** track two data planes: on-disk entries vs EFIVAR “pointers”; understand profile handling (`@profile`) for UKIs; note command line composition includes global+local extras and add-on `.cmdline` sections.

### FILE: `sources/base-system/systemd/src/shared/bootspec.h`
- **Purpose:** Public shared types/APIs for boot entry/config handling.
- **Important symbols/configuration:** enums `BootEntryType`, `BootEntrySource`, `BootEntryExtraType`; structs `BootEntry`, `BootConfig`, `BootEntryExtras`; initializers `BOOT_ENTRY_INIT`, `BOOT_CONFIG_NULL`; convenience accessors for default/selected entries.
- **Dependencies:** `shared-forward.h`, fundamental bootspec definitions.
- **Integration role:** Contract header consumed by callers needing load/select/show/JSON conversion of boot entries.
- **Risks:** callers must respect ownership rules (`global_extras` is backpointer, not owned); many fields optional and sentinel-driven (`UINT_MAX`, `-1`), easy to misuse.
- **Study notes:** `boot_entry_title()` fallback chain is `show_title ?: title ?: id`, important when diagnosing display collisions.

### FILE: `sources/base-system/systemd/src/shared/bpf-link.c`
- **Purpose:** Small helpers around libbpf link/ring-buffer objects and capability probing.
- **Important symbols/configuration:** `bpf_can_link_program()`, `bpf_can_link_lsm_program()`, `bpf_serialize_link()`, `bpf_link_free()`, `bpf_ring_buffer_free()`.
- **Dependencies:** dynamic libbpf wrapper (`dlopen_bpf`, `sym_*`), fd serialization.
- **Integration role:** Used by higher-level BPF components to check attach capabilities and safely serialize link FDs.
- **Risks:** capability probes depend on specific errno expectations (`-EBADF`, translated errors); behavior may vary with libbpf/kernel changes.
- **Study notes:** free helpers intentionally tolerate unresolved symbols when libbpf not loaded.

### FILE: `sources/base-system/systemd/src/shared/bpf-link.h`
- **Purpose:** `HAVE_LIBBPF`-gated declarations for link helpers.
- **Important symbols/configuration:** exported predicates, serializer, cleanup funcs (`DEFINE_TRIVIAL_CLEANUP_FUNC`).
- **Dependencies:** libbpf headers and shared forward declarations.
- **Integration role:** compile-time boundary so non-libbpf builds exclude link APIs cleanly.
- **Risks:** callers must guard usage similarly; symbols absent when `HAVE_LIBBPF` is off.
- **Study notes:** this file is intentionally minimal; logic lives in `.c`.

### FILE: `sources/base-system/systemd/src/shared/bpf-program.c`
- **Purpose:** Manages raw BPF program objects, kernel load/attach/detach lifecycle, map helpers, and attachment serialization.
- **Important symbols/configuration:** support probe (`bpf_program_supported` with `BPF_PROG_DETACH` errno heuristic), constructors/loaders (`bpf_program_new*`, `bpf_program_load_kernel`), cgroup attach/detach state tracking, map syscalls, serialization/deserialization of attachments, hash ops.
- **Dependencies:** Linux `bpf()` syscall ABI (`linux/bpf.h`, `sys/bpf.h`), systemd fd/set/serialize utilities.
- **Integration role:** foundational low-level BPF abstraction used by sandboxing/firewalling features in systemd components.
- **Risks:** kernel ABI quirks (padding/zero-init of `union bpf_attr`), manual lifecycle management to avoid leaked attachments, single-attachment state model may constrain multi-attach use cases, error handling sensitive to kernel/libc/compiler behavior.
- **Study notes:** key design choice is explicit detach in destructor to avoid kernel retaining attached programs after process death.

### FILE: `sources/base-system/systemd/src/shared/bpf-program.h`
- **Purpose:** Public API/struct for BPF program wrapper.
- **Important symbols/configuration:** `BPFProgram` fields (kernel fd, instructions, attachment metadata), program/map APIs, serialization APIs, hash ops export.
- **Dependencies:** shared forward declarations for `FDSet`, `Set`, etc.
- **Integration role:** Stable interface for modules that need to create/load/attach/persist BPF programs.
- **Risks:** struct carries mutable state across phases; invalid phase transitions (e.g., modify after load) return runtime errors.
- **Study notes:** comment explicitly defines three concepts bundled together: code, loaded object, attachment.

### FILE: `sources/base-system/systemd/src/shared/bpf-util.c`
- **Purpose:** Runtime `dlopen`/`dlsym` bridge for libbpf across multiple libbpf versions.
- **Important symbols/configuration:** `dlopen_bpf()`, global `sym_*` function pointers, optional symbol loading for version-specific APIs, `bpf_get_error_translated()` workaround for kernel internal errno 524.
- **Dependencies:** `sd-dlopen`, `dlfcn-util`, initrd/log helpers.
- **Integration role:** Decouples systemd from hard link-time dependency on specific libbpf SONAME and symbol set.
- **Risks:** symbol matrix complexity across libbpf versions; silent feature degradation when optional symbols missing; logging level differs in initrd vs normal boot.
- **Study notes:** `bpf_token_create` has fallback stub returning `-ENOSYS`, useful marker for feature gating.

### FILE: `sources/base-system/systemd/src/shared/bpf-util.h`
- **Purpose:** Declarations for dynamic libbpf symbols and compatibility helpers.
- **Important symbols/configuration:** redeclarations to stabilize `typeof()` in `DLSYM_PROTOTYPE`, exported `sym_*` pointers, `compat_bpf_map_create()`, translated error helper declaration.
- **Dependencies:** libbpf headers when enabled; `dlfcn-util`.
- **Integration role:** shared shim layer used by all BPF-related modules.
- **Risks:** compile-time vs runtime API mismatch is possible if header/library drift; compat path assumes `opts == NULL` for old API.
- **Study notes:** comments document version cut lines (0.7, 1.0, 1.5).

### FILE: `sources/base-system/systemd/src/shared/bridge-util.c`
- **Purpose:** String table mapping for bridge STP/forwarding states.
- **Important symbols/configuration:** `bridge_state_table`, `DEFINE_STRING_TABLE_LOOKUP(bridge_state, BridgeState)`.
- **Dependencies:** `string-table.h`.
- **Integration role:** human-readable conversion used by network tooling/logging.
- **Risks:** enum/table coverage mismatch if kernel states evolve.
- **Study notes:** `BLOCKING` exists in enum but not explicitly mapped here, so lookup behavior for it should be verified.

### FILE: `sources/base-system/systemd/src/shared/bridge-util.h`
- **Purpose:** Bridge state enum aligned to kernel `if_bridge.h`.
- **Important symbols/configuration:** `BridgeState` values map directly to `BR_STATE_*`, invalid sentinel.
- **Dependencies:** Linux bridge header, shared forward.
- **Integration role:** type-safe bridge state usage across shared/network code.
- **Risks:** ABI dependence on kernel constants.
- **Study notes:** include both mapped and potentially unmapped states in tests.

### FILE: `sources/base-system/systemd/src/shared/btrfs-util.c`
- **Purpose:** Comprehensive Btrfs helper layer: subvolume ops, snapshot/remove recursion, qgroup/quota management, device/chunk introspection, and misc ioctls.
- **Important symbols/configuration:** subvolume detection/RO toggles, snapshot engine (`btrfs_subvol_snapshot_at_full`, `subvol_snapshot_children`), recursive removal (`subvol_remove_children`), qgroup functions (`*_assign`, `*_find_parents`, `*_auto_qgroup_fd`), quota read/set/copy, physical extent mapping (`btrfs_get_file_physical_offset_fd`), replace/resize helpers.
- **Dependencies:** Linux Btrfs ioctls/structures, path/fd/chase/copy/rm helpers, endian/stat/time utilities.
- **Integration role:** shared backend for higher-level system management features that manipulate Btrfs snapshots and quotas safely.
- **Risks:** ioctl-heavy code is privilege/kernel-version sensitive; recursive snapshot/remove logic is complex and error-prone; race windows around read-only toggles and subtree traversal; warns explicitly about issuing ioctls on wrong fd types.
- **Study notes:** important kernel-compat strategy: newer `ROOTREF + INO_LOOKUP_USER` used to avoid `CAP_SYS_ADMIN` requirements from older tree search flows.

### FILE: `sources/base-system/systemd/src/shared/btrfs-util.h`
- **Purpose:** Public API/types for Btrfs operations.
- **Important symbols/configuration:** `BtrfsSubvolInfo`, `BtrfsQuotaInfo`, snapshot/remove flag enums, broad function surface for subvol/qgroup/quota/device/replace/resize operations.
- **Dependencies:** `sd-id128`, basic btrfs shared header, shared forward.
- **Integration role:** contract for callers across systemd components needing Btrfs primitives.
- **Risks:** many APIs return nuanced statuses (`0/1`, errno-style negatives); caller must interpret flags and return semantics correctly.
- **Study notes:** fallback snapshot flags (`FALLBACK_COPY`, `FALLBACK_DIRECTORY`, `FALLBACK_IMMUTABLE`) are central for cross-filesystem behavior.

### FILE: `sources/base-system/systemd/src/shared/bus-get-properties.c`
- **Purpose:** Generic sd-bus property getter/setter helpers for common scalar/systemd-specific types.
- **Important symbols/configuration:** bool/tristate/id128 helpers, architecture-conditional size/long serializers, `bus_property_get_rlimit()`, `bus_property_get_string_set()`, `bus_property_get_pidfdid()`, predefined global constants via `BUS_DEFINE_PROPERTY_GET_GLOBAL`.
- **Dependencies:** `sd-bus`, message helpers, pidref/rlimit/string utilities.
- **Integration role:** reused by many D-Bus interfaces to avoid repetitive property glue code.
- **Risks:** `userdata` type expectations are strict; wrong offsets/types in vtables can cause memory corruption-like behavior; tristate interpretation (`>0` true) may surprise callers.
- **Study notes:** rlimit helper can read live kernel rlimits when explicit struct pointer is absent, based on property name suffix/prefix parsing.

### FILE: `sources/base-system/systemd/src/shared/bus-get-properties.h`
- **Purpose:** Declarations/macros for bus property accessor helpers and codegen macros for getter wrappers.
- **Important symbols/configuration:** conditional macro aliases to `NULL` serializer on native-width architectures, `BUS_DEFINE_PROPERTY_GET*` macro family, `BUS_PROPERTY_DUAL_TIMESTAMP`.
- **Dependencies:** sd-bus types, shared forward.
- **Integration role:** declarative support for sd-bus vtable property definitions across project.
- **Risks:** macro-heavy API can hide type mismatches; architecture-conditionals must stay consistent with actual ABI sizes.
- **Study notes:** many “getters” are intentionally `NULL` to rely on sd-bus default marshaling when type widths already match.

### FILE: `sources/base-system/systemd/src/shared/bus-locator.c`
- **Purpose:** Centralizes common D-Bus destination/path/interface triplets and wraps sd-bus convenience calls around a `BusLocator`.
- **Important symbols/configuration:** constants like `bus_systemd_mgr`, `bus_login_mgr`, etc.; wrappers `bus_call_method*`, `bus_get_property*`, `bus_match_signal*`, `bus_message_new_method_call`.
- **Dependencies:** `sd-bus`, `bus-locator.h`.
- **Integration role:** reduces string duplication and call-site errors in clients talking to standard systemd-related services.
- **Risks:** stale constants if service names/interfaces change; wrappers are thin so error semantics are unchanged and must be handled by caller.
- **Study notes:** this is API ergonomics, not policy logic.

### FILE: `sources/base-system/systemd/src/shared/bus-locator.h`
- **Purpose:** `BusLocator` type and wrapper declarations plus externs for common service locators.
- **Important symbols/configuration:** struct fields `destination/path/interface`; function prototypes for wrapped sd-bus operations.
- **Dependencies:** shared forward declarations.
- **Integration role:** shared header for client components performing D-Bus RPC/property/signal operations.
- **Risks:** incorrect locator usage still possible if wrong constant chosen.
- **Study notes:** use locators for compile-time consistency rather than passing raw strings everywhere.

### FILE: `sources/base-system/systemd/src/shared/bus-log-control-api.c`
- **Purpose:** Implements `org.freedesktop.LogControl1` object exposing runtime log-level/target control.
- **Important symbols/configuration:** registration (`bus_log_control_api_register`), writable properties `LogLevel`/`LogTarget`, read-only `SyslogIdentifier`, `log_control_vtable`, `log_control_object`.
- **Dependencies:** sd-bus object framework, log/syslog utilities, property helper macros.
- **Integration role:** gives remote management interfaces a standard way to adjust daemon logging behavior.
- **Risks:** runtime log target switching can affect observability; input validation depends on string parsers.
- **Study notes:** property setters log their own changes (`log_info`), useful for audit trails.

### FILE: `sources/base-system/systemd/src/shared/bus-log-control-api.h`
- **Purpose:** Public declarations for LogControl object and property handlers.
- **Important symbols/configuration:** extern `log_control_object`, register API, getter/setter prototypes.
- **Dependencies:** shared forward.
- **Integration role:** lets services expose consistent log-control D-Bus endpoint with minimal boilerplate.
- **Risks:** none beyond implementation semantics in `.c`.
- **Study notes:** mostly interface surface; behavior defined in vtable implementation.

### FILE: `sources/base-system/systemd/src/shared/bus-map-properties.c`
- **Purpose:** Maps D-Bus `GetAll` property dictionaries into C structs via map descriptors and optional custom setters.
- **Important symbols/configuration:** custom mappers (`bus_map_id128`, `bus_map_strv_sort`, `bus_map_job_id`), generic `map_basic()`, main walkers `bus_message_map_all_properties()` and `bus_map_all_properties()`.
- **Dependencies:** sd-bus APIs, message/bus/string/strv utils.
- **Integration role:** generic decoding utility reused by many clients to avoid repetitive per-property parser code.
- **Risks:** offset-based writes require correct `struct bus_properties_map` definitions; signature mismatches can silently skip or parse incorrectly.
- **Study notes:** unknown properties are skipped by design, improving forward compatibility.

### FILE: `sources/base-system/systemd/src/shared/bus-map-properties.h`
- **Purpose:** Defines property map descriptor and mapping flags/APIs.
- **Important symbols/configuration:** `struct bus_properties_map { member, signature, set, offset }`, flags `BUS_MAP_STRDUP`, `BUS_MAP_BOOLEAN_AS_BOOL`.
- **Dependencies:** shared forward.
- **Integration role:** schema for table-driven D-Bus property decoding.
- **Risks:** `offset` misuse is the main hazard.
- **Study notes:** `signature` exists in map entries but current parser mostly trusts message content plus setter/basic path.

### FILE: `sources/base-system/systemd/src/shared/bus-message-util.c`
- **Purpose:** Reusable helpers for common sd-bus message parsing/serialization/dumping tasks.
- **Important symbols/configuration:** `bus_message_read_id128`, typed readers (`ifindex`, `family`, `in_addr`), DNS array decoding (`bus_message_read_dns_servers`), `bus_message_append_string_set`, stream dump helpers, `bus_message_hash_ops`.
- **Dependencies:** sd-bus, network/address helpers, set/copy utilities.
- **Integration role:** shared parsing primitives used across multiple bus-facing modules for consistent validation.
- **Risks:** strict shape assumptions for DNS tuples and byte-array lengths; dump helpers can copy arbitrary FD data to stdout (intended but sensitive).
- **Study notes:** `bus_message_read_id128` treats empty array as null-id and checks all-zero payloads without requiring aligned input.

### FILE: `sources/base-system/systemd/src/shared/bus-message-util.h`
- **Purpose:** Header for bus message utility helpers and hash-ops export.
- **Important symbols/configuration:** declarations for ID128/address/DNS readers, string-set append, dump helpers, `bus_message_hash_ops`.
- **Dependencies:** shared forward declarations for sd-bus and networking structs.
- **Integration role:** common include for modules needing robust message decode helpers.
- **Risks:** caller must pass correct expected message cursor/signatures before invoking each helper.
- **Study notes:** pair with `.c` for validation behavior details (especially DNS parsing rules).

