# Research: sources/base-system/systemd/src/storage/io.systemd.storage.policy

Source group: `group-008835-642f00ff2843`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/systemd/src/storage/io.systemd.storage.policy`

- **Purpose:** Polkit policy for storage provider `Acquire` operations (block and filesystem volumes).
- **Important symbols/config:**
  - Actions: `io.systemd.storage.block.acquire`, `io.systemd.storage.fs.acquire`.
  - Default auth: `allow_any=auth_admin`, `allow_inactive=auth_admin`, `allow_active=auth_admin_keep`.
  - User-facing auth message includes `$(name)` volume interpolation.
- **Dependencies:** Polkit policy schema (`policyconfig.dtd`), consumed by code paths calling `varlink_verify_polkit_async(...)`.
- **Integration role:** Defines authorization gate used by provider daemons before returning file descriptors.
- **Risks:** Active sessions get cached admin auth (`auth_admin_keep`), which is convenient but broad if session security is weak.
- **Study notes:** Map these action IDs directly to calls in `storage-block.c` / `storage-fs.c` to verify least-privilege behavior.

## FILE: `sources/base-system/systemd/src/storage/meson.build`

- **Purpose:** Build/install wiring for storage components.
- **Important symbols/config:**
  - Builds libexec providers: `systemd-storage-block`, `systemd-storage-fs`.
  - Builds public CLI: `storagectl`.
  - Installs symlink `mount.storage -> .../storagectl`.
  - Installs polkit policy file to `polkitpolicydir`.
- **Dependencies:** Meson templates (`libexec_template`, `executable_template`), runtime `mount(8)` helper convention.
- **Integration role:** Connects provider daemons + CLI + mount helper + policy installation into one feature set.
- **Risks:** Helper behavior depends on symlink invocation name (`mount.storage`); packaging/path mistakes would break mount integration.
- **Study notes:** Confirm install paths and service activation/socket placement in surrounding systemd build units.

## FILE: `sources/base-system/systemd/src/storage/storage-block.c`

- **Purpose:** Varlink storage provider for existing block devices (`/dev/...`), supporting list + acquire.
- **Important symbols/config:**
  - `block_device_pick_name()` prefers stable symlink namespaces (`/dev/mapper`, `/dev/disk/by-id`, etc.) and keeps aliases.
  - `vl_method_list_volumes()` enumerates via `blockdev_list(...)`, returns `type="blk"`, readonly/size metadata.
  - `vl_method_acquire()` validates params, enforces `name` under normalized `/dev`, rejects creation/templates/non-blk requests, polkit-checks `io.systemd.storage.block.acquire`, opens FD with RW→RO fallback.
  - `device_open_disk_auto_rw()` handles write-refused fallback logic.
- **Dependencies:** `sd-varlink`, `sd-json`, `sd-device`, block listing helpers, polkit helper, generated Varlink interface header.
- **Integration role:** One backend under `io.systemd.StorageProvider`; `storagectl` discovers and calls it alongside other providers.
- **Risks:**
  - Broad access surface to block nodes if polkit rules are loosened.
  - Pattern matching (`fnmatch`) can unintentionally match multiple devices.
  - No template/create support by design; callers must handle `CreateNotSupported`.
- **Study notes:** Cross-check error IDs with client-side mapping in `storagectl.c`; review `storage_volume_name_is_valid()` rules for edge-case path safety.

## FILE: `sources/base-system/systemd/src/storage/storage-fs.c`

- **Purpose:** Varlink storage provider backed by managed filesystem objects in state directory (`.../storage/*.volume`), with create/open support.
- **Important symbols/config:**
  - Runtime scope switchable (`--system`/`--user`), default system.
  - Built-in templates: `sparse-file`, `allocated-file`, `directory`, `subvolume`.
  - `open_storage_dir()` creates/opens storage dir with race-aware logic.
  - `create_volume_reg()` supports sparse or preallocated files (+ optional `FS_NOCOW_FL`).
  - `create_volume_dir()` creates directory/subvolume with inner `root` owned by foreign UID/GID range.
  - `vl_method_acquire()` handles create modes, template/type checks, readonly semantics, returns FD + metadata (`baseUID/baseGID` for dirs).
- **Dependencies:** Varlink/JSON, file/mount/open_tree helpers, uid classification, subvolume/xopen helpers, polkit (system scope only).
- **Integration role:** Main “managed volume” backend used by `storagectl` and `mount.storage`; supports both discovery and provisioning.
- **Risks:**
  - Kernel/filesystem feature dependence (subvolume flags, mount attribute APIs, idmapped flows).
  - Ownership invariants for directory volumes are strict; mismatches fail with EPERM-style paths.
  - Concurrency races around create are handled once; repeated pathological races may still surface as errors.
- **Study notes:** Follow `FOREIGN_UID_*` and `USERNS_RANGE_SIZE` definitions to understand directory volume ownership model end-to-end.

## FILE: `sources/base-system/systemd/src/storage/storagectl.c`

- **Purpose:** User-facing CLI and `mount.storage` helper for listing providers/volumes/templates and mounting acquired volumes.
- **Important symbols/config:**
  - Global flags: JSON output, pager, legend, ask-password, runtime scope.
  - Verbs: `volumes`, `templates`, `providers` (directory-wide Varlink calls).
  - Reply handlers parse provider responses into tables (`on_list_reply`, `on_list_templates_reply`).
  - `run_as_mount_helper()` implements util-linux external-helper contract:
    - Parses `provider:volume` and `storage.*` options (`create`, `create-size`, `template`, `ro/rw`).
    - Calls `storage_acquire_volume(...)`.
    - Retries REG→BLK when fs-type mount requested and provider reports type mismatch.
    - For directory volumes, sets up idmapped mount using user namespace mapping and bind-mount flow.
    - Chain-execs `/bin/mount` with prepared `-o` options and `/proc/self/fd/N`.
- **Dependencies:** Varlink client utilities, polkit agent, mount/userns helpers, table/verb framework, storage utility API.
- **Integration role:** Operational entrypoint tying together providers, auth prompting, and actual mount execution.
- **Risks:**
  - Strong dependency on modern mount APIs and namespace support.
  - Option parsing intentionally rejects unknown `storage.*` keys (strict but less forgiving).
  - Correctness depends on provider metadata (`type`, `baseUID/GID`, readonly) being trustworthy.
- **Study notes:** Inspect `storage_acquire_volume()` implementation for transport details/timeouts and provider selection behavior.

