# Research: sources/base-system/systemd/src/sysupdate/org.freedesktop.sysupdate1.service

Source group: `group-008846-5b3d1ee12473`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/src/sysupdate/meson.build`
- Purpose: Build wiring for sysupdate binaries and service artifacts.
- Important symbols/configuration:
  - `systemd_sysupdate_sources`, `systemd_sysupdate_extract_sources`, `systemd_updatectl_sources`.
  - Executables: `systemd-sysupdate`, `systemd-sysupdated` (libexec + dbus), `updatectl`.
  - Feature gates: `ENABLE_SYSUPDATE`, `ENABLE_SYSUPDATED`.
  - Installs D-Bus policy/service + polkit policy when sysupdated enabled.
  - Compatibility symlink: `libexec/systemd-sysupdate -> bin/systemd-sysupdate`.
- Dependencies: `libfdisk_cflags`, `libopenssl_cflags` for `systemd-sysupdate`.
- Integration role: Defines what gets compiled/installed, and runtime activation metadata.
- Risks: Mis-set feature flags can produce mismatched CLI/daemon availability; compatibility symlink can mask path migration issues.
- Study notes: Track `objects: ['systemd-sysupdate']` for `updatectl` reuse/link behavior.

## `sources/base-system/systemd/src/sysupdate/org.freedesktop.sysupdate1.conf`
- Purpose: D-Bus bus policy for `org.freedesktop.sysupdate1`.
- Important symbols/configuration:
  - `root` can own/send/receive full service traffic.
  - Default context denies destination by default, then allows selected interfaces/methods.
  - Allowed methods include read/introspection plus manager/target/job operations (`List*`, `CheckNew`, `Acquire`, `Install`, `Vacuum`, feature APIs, `Cancel`).
- Dependencies: D-Bus daemon policy engine.
- Integration role: First-line IPC authorization before polkit action checks.
- Risks: Broad method allowlist means security relies heavily on daemon-side polkit and internal checks.
- Study notes: Compare allowed D-Bus methods against `org.freedesktop.sysupdate1.policy` action coverage.

## `sources/base-system/systemd/src/sysupdate/org.freedesktop.sysupdate1.policy`
- Purpose: Polkit action definitions and defaults for sysupdate operations.
- Important symbols/configuration:
  - Actions: `check`, `update`, `update-to-version`, `vacuum`, `manage-features`.
  - Defaults: active local sessions allowed for `check`/`update`; stronger `auth_admin_keep` for version pinning/vacuum/feature management.
- Dependencies: polkit.
- Integration role: Authorization layer for privileged operations exposed via D-Bus.
- Risks: Explicitly permissive default (`allow_active=yes`) for update/check may be too open in some environments.
- Study notes: Security comment documents rationale and expected distro overrides.

## `sources/base-system/systemd/src/sysupdate/org.freedesktop.sysupdate1.service`
- Purpose: D-Bus service activation descriptor.
- Important symbols/configuration:
  - `Name=org.freedesktop.sysupdate1`
  - `Exec=/bin/false` + `SystemdService=dbus-org.freedesktop.sysupdate1.service`
  - `User=root`
- Dependencies: D-Bus system bus + systemd service activation bridge.
- Integration role: Redirects bus activation to systemd-managed unit instead of direct executable.
- Risks: If mapped unit missing/broken, D-Bus activation fails silently from caller perspective.
- Study notes: `/bin/false` is intentional; systemd unit is the real entrypoint.

## `sources/base-system/systemd/src/sysupdate/sysupdate-cache.c`
- Purpose: In-memory manifest cache keyed by URL + verify mode.
- Important symbols/configuration:
  - Limits: `WEB_CACHE_ENTRIES_MAX=64`, `WEB_CACHE_ITEM_SIZE_MAX=64MiB`.
  - `web_cache_add_item()`, `web_cache_get_item()`.
  - Value destructor hash ops with `WebCacheItem`.
- Dependencies: systemd hashmap utilities, memory helpers.
- Integration role: Avoids re-downloading identical manifests during one sysupdate run.
- Risks: Fixed-size cache can evict/deny in large multi-target sessions; equality check includes byte content only, keyed URL replacement behavior may hide stale/changed remote data within one run.
- Study notes: `verified` flag is part of lookup semantics, preventing verify/no-verify cross-contamination.

## `sources/base-system/systemd/src/sysupdate/sysupdate-cache.h`
- Purpose: Cache data model + API declarations.
- Important symbols/configuration:
  - `WebCacheItem { url, verified, size, data[] }`.
  - API: `web_cache_add_item`, `web_cache_get_item`.
- Dependencies: forward types from `sysupdate-forward.h`.
- Integration role: Shared cache contract for resource loading from web.
- Risks: Flexible array payload requires careful allocation discipline (implemented in `.c`).
- Study notes: Comment clarifies cache is per-invocation, not persistent.

## `sources/base-system/systemd/src/sysupdate/sysupdate-feature.c`
- Purpose: Feature definition object lifecycle + parsing from `.feature` files.
- Important symbols/configuration:
  - `Feature` refcounted (`feature_new`, `feature_unref`).
  - Hash ops for feature map keyed by feature id.
  - `config_parse_url_specifiers()` validates/expands URLs.
  - `feature_read_definition()` parses `[Feature]` fields (`Description`, `Documentation`, `AppStream`, `Enabled`) and sets id from filename.
- Dependencies: config parser, URL validation, specifier expansion, path utilities.
- Integration role: Feature flags gate transfer enablement decisions.
- Risks: Invalid URLs/specifiers are downgraded to warnings (feature metadata may degrade silently).
- Study notes: ID is filename stem ending `.feature`; drop-ins supported via `filename.d`.

## `sources/base-system/systemd/src/sysupdate/sysupdate-feature.h`
- Purpose: `Feature` struct/API declarations.
- Important symbols/configuration:
  - Fields: `id`, `description`, `documentation`, `appstream`, `enabled`, `n_ref`.
  - Ref/unref macros and `feature_hash_ops` extern.
- Dependencies: forward declarations.
- Integration role: Shared feature object across config loading and transfer evaluation.
- Risks: String ownership must remain with refcounted object lifecycle.
- Study notes: `feature_read_definition()` takes config dir set for overlay/drop-in semantics.

## `sources/base-system/systemd/src/sysupdate/sysupdate-forward.h`
- Purpose: Central forward declarations to reduce include coupling.
- Important symbols/configuration: typedefs for `Context`, `PartitionInfo`, `Resource`, `Instance`, `InstanceMetadata`.
- Dependencies: `shared-forward.h`.
- Integration role: Breaks header dependency cycles across sysupdate modules.
- Risks: Must stay synced with actual struct definitions.
- Study notes: Marked with IWYU pragmas for include hygiene.

## `sources/base-system/systemd/src/sysupdate/sysupdate-instance.c`
- Purpose: Instance/metadata allocation and cleanup.
- Important symbols/configuration:
  - `instance_metadata_destroy()` currently frees `version`.
  - `instance_new()` deep-copies path + version, initializes partition info null.
  - `instance_free()` frees metadata/path/partition info.
- Dependencies: partition info destroy, alloc/log utilities.
- Integration role: Canonical object representing one source/target update instance.
- Risks: Metadata has mixed value/reference fields; future additions must update destroy/copy logic.
- Study notes: `metadata=*f` then version pointer replaced by owned duplicate.

## `sources/base-system/systemd/src/sysupdate/sysupdate-instance.h`
- Purpose: Defines instance metadata schema and runtime state.
- Important symbols/configuration:
  - `InstanceMetadata` includes version, GPT attrs, file attrs, boot tries, hash.
  - `INSTANCE_METADATA_NULL` sentinel defaults (`USEC_INFINITY`, `MODE_INVALID`, etc.).
  - `Instance` includes `resource*`, metadata, `path`, `PartitionInfo`, flags `is_partial/is_pending`.
- Dependencies: `sd-id128`, partition header.
- Integration role: Common metadata contract for pattern parsing/formatting and transfer operations.
- Risks: Sentinel-based optional fields require strict checks before use.
- Study notes: Path may include temporary prefixes (`.sysupdate.partial.`).

## `sources/base-system/systemd/src/sysupdate/sysupdate-partition.c`
- Purpose: GPT partition discovery, state derivation, and mutation helpers.
- Important symbols/configuration:
  - App-specific IDs derive partial/pending partition type UUIDs.
  - `read_partition_info()`, `find_suitable_partition()`, `patch_partition()`.
  - `_empty` label convention denotes free slot.
  - Flags handling honors GPT type capabilities (`no_auto/read_only/growfs`).
- Dependencies: libfdisk wrappers (`sym_fdisk_*`), GPT helpers, block device locking (`flock`).
- Integration role: Enables partition targets to represent lifecycle state via type UUID transitions.
- Risks:
  - Writes partition table live; failures can leave inconsistent state.
  - Assumes GPT label; non-GPT hard-fails.
  - Slot selection strategy is “smallest fitting `_empty`”.
- Study notes: Uses lock on device fd to reduce races with udev while patching.

## `sources/base-system/systemd/src/sysupdate/sysupdate-partition.h`
- Purpose: Partition data structures/flags/API declarations.
- Important symbols/configuration:
  - `PartitionChange` bitmask (label, type, uuid, flags, per-flag tweaks).
  - `PartitionInfo` structure + `PARTITION_INFO_NULL`.
  - APIs for read/find/patch and derived UUID helpers.
- Dependencies: `sd-id128`, forward types.
- Integration role: Shared contract between resource scanning and transfer execution.
- Risks: Callers must combine `PARTITION_FLAGS` vs fine-grained bits correctly.
- Study notes: `device` may reference non-existing path for loopback contexts.

## `sources/base-system/systemd/src/sysupdate/sysupdate-pattern.c`
- Purpose: Parse/match/format versioned naming patterns for instances.
- Important symbols/configuration:
  - Field markers: `@v @u @f @t @m @s @d @l @a @r @g @h`.
  - Return states: YES/NO/RETRY; `RETRY` used for slash-aware recursive directory matching.
  - `pattern_split()`, `pattern_match()`, `pattern_match_many()`, `pattern_valid()`, `pattern_format()`.
  - Enforces one `@v`, forbids duplicate markers, restricts unsafe chars.
- Dependencies: parsing utilities, id128 parsing, mode/time parsing, hex encode/decode.
- Integration role: Core normalization bridge between filenames/labels and `InstanceMetadata`.
- Risks:
  - Strict grammar may reject legacy names.
  - Security checks intentionally reject dangerous mode/values.
- Study notes: Supports escaping literal `@` as `@@`; metadata fields use sentinel defaults for “unset”.

## `sources/base-system/systemd/src/sysupdate/sysupdate-pattern.h`
- Purpose: Pattern API and match-result constants.
- Important symbols/configuration: `PATTERN_MATCH_NO/YES/RETRY` and function declarations.
- Dependencies: forward types.
- Integration role: Used by resource discovery and transfer naming.
- Risks: `RETRY` semantics must be handled by callers (directory recursion logic).
- Study notes: Formatting path depends on complete required metadata fields.

## `sources/base-system/systemd/src/sysupdate/sysupdate-resource.c`
- Purpose: Discover/load source/target instances from filesystem, GPT partitions, or web manifests; resolve resource paths.
- Important symbols/configuration:
  - Loaders: `resource_load_from_directory*`, `resource_load_from_blockdev`, `resource_load_from_web`.
  - Manifest acquisition via `systemd-pull raw --direct` and SHA256SUMS parsing.
  - Magic marker support: `BEST-BEFORE-*` freshness enforcement (`SYSTEMD_SYSUPDATE_VERIFY_FRESHNESS` override).
  - Sorting/search: newest-first version sort + binary search by version.
  - Path resolution supports `Path=auto`, root/image modes, ESP/XBOOTLDR/BOOT resolution.
- Dependencies: many core systemd libs (fdisk, import, fs/block utils, utf8, find-esp/xbootldr, cache, pattern engine).
- Integration role: Builds canonical `Resource.instances` lists consumed by transfer planning/install/vacuum.
- Risks:
  - Complex source-dependent behavior; subtle mismatches in pattern/path conventions can hide instances.
  - Web manifest parser intentionally strict; malformed data hard-fails.
  - Auto path resolution in volatile/overlay setups is nuanced and environment-sensitive.
- Study notes: Partial/pending state now represented both by filename prefixes (fs targets) and derived GPT types (partition targets).

## `sources/base-system/systemd/src/sysupdate/sysupdate-resource.h`
- Purpose: Resource model + type/path enums and helper predicates.
- Important symbols/configuration:
  - `ResourceType`, `PathRelativeTo`.
  - Predicates: `RESOURCE_IS_SOURCE/TARGET/FILESYSTEM/TAR/URL`.
  - `Resource` fields: path, auto/relative mode, patterns, partition type, instances, `n_empty`.
  - APIs: destroy/load/find/resolve + enum string lookups.
- Dependencies: GPT + forward types.
- Integration role: Shared schema for transfer config and runtime discovery.
- Risks: Type compatibility correctness depends on callers (validated in transfer parser).
- Study notes: `n_empty` only meaningful for partition resources.

## `sources/base-system/systemd/src/sysupdate/sysupdate-transfer.c`
- Purpose: Parse transfer definitions and execute update lifecycle (vacuum, acquire, pending/partial handling, install).
- Important symbols/configuration:
  - Parsing helpers for transfer/source/target fields, URL/path/pattern validation.
  - Feature gating via `Features`/`RequisiteFeatures`.
  - `transfer_read_definition()` performs extensive semantic validation and defaulting.
  - `transfer_vacuum()` enforces retention/protection constraints and partition slot safety.
  - Acquisition uses external helpers (`systemd-import`, `systemd-import-fs`, `systemd-pull`) with event-driven progress via notify socket.
  - State transitions:
    - FS targets: `.sysupdate.partial.*` -> `.sysupdate.pending.*` -> final rename.
    - Partition targets: base type -> derived partial type -> derived pending type -> base type.
  - Optional `CurrentSymlink` update to latest installed artifact/device.
- Dependencies: large set of systemd subsystems (config parsing, process/event, fs ops, GPT/partition helpers, resource/pattern/feature modules).
- Integration role: Orchestrator of end-to-end update transaction logic.
- Risks:
  - High complexity and many branches by source/target type.
  - External helper failures and partial state cleanup require careful recovery.
  - Security hinges on strict validation plus trusted helpers.
- Study notes: Good focal points are `transfer_read_definition`, `transfer_acquire_instance`, `transfer_install_instance`, and notify progress plumbing.

## `sources/base-system/systemd/src/sysupdate/sysupdate-transfer.h`
- Purpose: Transfer object layout and public transfer APIs.
- Important symbols/configuration:
  - `Transfer` aggregates policy/config/state for one transfer pipeline.
  - Includes override attrs, temporary/final paths, partition-state UUIDs, source/target resources.
  - APIs: create/free/read config/resolve/vacuum/acquire/process pending/install.
- Dependencies: resource + partition + id128 + forward types.
- Integration role: Interface consumed by higher-level sysupdate control flow.
- Risks: Stateful struct reused across phases; stale fields can cause logic coupling bugs if not reset carefully.
- Study notes: Distinguish configured flags (`read_only/no_auto/growfs`) from derived runtime fields (`install_read_only`, partition change bits).

## `sources/base-system/systemd/src/sysupdate/sysupdate-update-set-flags.c`
- Purpose: Map `UpdateSetFlags` combinations to UI color/glyph/status strings.
- Important symbols/configuration:
  - `update_set_flags_to_color`, `update_set_flags_to_glyph`, `update_set_flags_to_string`.
  - Explicit switch over many valid bit combinations; uses `assert_not_reached` for invalid states.
- Dependencies: ansi/glyph utility helpers.
- Integration role: Presentation layer for CLI/status output semantics.
- Risks: Adding new flags or combinations requires exhaustive mapping updates to avoid assertion paths.
- Study notes: Encodes invariants (e.g., “available+incomplete” should never be offered).

## `sources/base-system/systemd/src/sysupdate/sysupdate-update-set-flags.h`
- Purpose: Defines update-state bitmask vocabulary.
- Important symbols/configuration:
  - Flags: `NEWEST`, `AVAILABLE`, `INSTALLED`, `OBSOLETE`, `PROTECTED`, `INCOMPLETE`, `PARTIAL`, `PENDING`.
  - Declares mapping helpers.
- Dependencies: `shared-forward.h`.
- Integration role: Shared status model across set construction and UI output.
- Risks: Bitmask combinations can explode; invariant enforcement is mostly in consumers.
- Study notes: `PARTIAL/PENDING` reflect transfer intermediate states surfaced to UX.

## `sources/base-system/systemd/src/sysupdate/sysupdate-update-set.c`
- Purpose: Minimal `UpdateSet` lifecycle and ordering.
- Important symbols/configuration:
  - `update_set_free()` frees version + pointer array (not pointed instances).
  - `update_set_cmp()` orders by version descending.
- Dependencies: version compare helper.
- Integration role: Supports grouping per-version instances and sorted reporting/planning.
- Risks: Ownership split for `instances` pointers can be misused by callers.
- Study notes: Explicit comment clarifies that instance objects are freed elsewhere.

## `sources/base-system/systemd/src/sysupdate/sysupdate-update-set.h`
- Purpose: `UpdateSet` struct and API declarations.
- Important symbols/configuration:
  - Fields: `flags`, `version`, `Instance**`, `n_instances`.
  - APIs: free and comparator.
- Dependencies: forward types + flags header.
- Integration role: Per-version aggregation container.
- Risks: Requires consistent flag derivation logic outside this module.
- Study notes: Keep in sync with flag presentation module expectations.

## `sources/base-system/systemd/src/sysupdate/sysupdate-util.c`
- Purpose: Utility to request immediate reboot through logind D-Bus.
- Important symbols/configuration:
  - `reboot_now()` calls `RebootWithFlags` with `SD_LOGIND_ROOT_CHECK_INHIBITORS`.
- Dependencies: sd-bus, login manager bus locator/error helpers.
- Integration role: Post-update reboot trigger for workflows needing immediate activation.
- Risks: Depends on system bus/logind availability and policy; failure path logs detailed bus errors.
- Study notes: Uses system bus (not direct reboot syscall), so inhibitor semantics are respected.

## `sources/base-system/systemd/src/sysupdate/sysupdate-util.h`
- Purpose: Utility API + public sysupdate flag constants.
- Important symbols/configuration:
  - `reboot_now()` declaration.
  - `SD_SYSUPDATE_OFFLINE`, `SD_SYSUPDATE_FLAGS_ALL`.
- Dependencies: none beyond standard integer macros.
- Integration role: Shared constants/interface for consumers invoking sysupdate actions.
- Risks: Flag surface currently tiny; future expansion must preserve compatibility.
- Study notes: `OFFLINE` flag likely controls deferred/offline behavior in higher layers (not shown here).

