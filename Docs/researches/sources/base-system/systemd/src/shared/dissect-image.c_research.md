# Research: sources/base-system/systemd/src/shared/dissect-image.c

Source group: `group-008810-11ffddf0f87d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/src/shared/dissect-image.c`

**Purpose**
- Core implementation for image dissection in systemd: detect partition/filesystem layout, enforce image policy, set up dm-crypt/dm-verity, mount partitions, and extract image metadata.
- Supports multiple execution paths: local blkid/cryptsetup flow, loop-device flow, and mountfsd/varlink-assisted flow.

**Important symbols and configuration**
- Filesystem allowlist: `allowed_fstypes()`, `dissect_fstype_ok()`, env override `SYSTEMD_DISSECT_FILE_SYSTEMS`.
- Sector probing: `probe_sector_size()`, `probe_sector_size_prefer_ioctl()`.
- Main probe pipeline: `dissect_image()` plus `dissected_image_probe_filesystems()`.
- Policy gates: `image_policy_may_use()`, `image_policy_check_protection()`, `image_policy_check_partition_flags()`.
- Verity/LUKS handling: `dissected_image_decrypt()`, `decrypt_partition()`, `verity_partition()`, `do_crypt_activate_verity()`, `validate_signature_userspace()`.
- Mount orchestration: `dissected_image_mount()`, `mount_partition()`, `partition_pick_mount_options()`, `mount_root_tmpfs()`.
- Metadata extraction: `dissected_image_acquire_metadata()` (fork + private mount namespace + pipes).
- Compile/runtime switches: `HAVE_BLKID`, `HAVE_LIBCRYPTSETUP`, `HAVE_OPENSSL`, and many env knobs (`SYSTEMD_DISSECT_VERITY_*`, `SYSTEMD_ALLOW_USERSPACE_VERITY`, `SYSTEMD_VERITY_SHARING`).

**Dependencies**
- Heavy internal coupling to shared helpers: GPT parsing, blkid wrappers, loop utilities, mount helpers, policy parsing, fsck/resize, namespace helpers, varlink/json, cryptsetup wrappers.
- External kernel/userspace interfaces: blkid, dm-crypt, dm-verity, udev device properties, BLKPG/ioctl, mount API, proc cmdline, xattrs.

**Integration role**
- Central “engine” behind image mount/dissect operations used by higher-level systemd tools (portable/sysext/confext/mountfsd workflows).
- Defines the handoff between discovery (`DissectedImage`) and execution (decrypt/mount/relinquish).
- Also bridges local direct operations and privileged mountfsd RPC (`mountfsd_mount_image_fd()`, `mountfsd_mount_directory_fd()`).

**Risks and edge cases**
- Very high complexity and many state transitions (`found`, `ignored`, `rw`, `growfs`, verity readiness), increasing regression risk.
- Races around device node availability and shared verity activation are explicitly handled but still delicate.
- Security posture depends on correct policy/fstype/env combination; permissive env settings can widen trust boundaries.
- Multiple fallback paths (kernel signature validation, userspace signature validation, unsigned verity if policy permits) require careful audit for policy bypass.
- Error-space is broad and semantic (`-ERFKILL`, `-EDESTADDRREQ`, `-ENOPKG`, etc.); callers must preserve distinctions.

**Study notes**
- Read in this order: `dissect_image()` → `dissected_image_probe_filesystems()` → `dissected_image_decrypt()` → `dissected_image_mount()`.
- Track `DissectImageFlags` usage end-to-end; many behaviors are flag-gated and non-obvious.
- Pay attention to “single filesystem image” vs GPT/MBR partitioned flow; both are first-class paths.
- The varlink/mountfsd path mirrors local behavior but changes privilege and FD ownership assumptions.

---

### `sources/base-system/systemd/src/shared/dissect-image.h`

**Purpose**
- Public/shared interface for image dissection, decryption, mount, metadata, and mountfsd RPC helpers.
- Defines core data models and behavioral flags consumed by callers and implemented in `dissect-image.c`.

**Important symbols and configuration**
- Core structs: `DissectedPartition`, `DissectedImage`, `VeritySettings`, `MountOptions`, `ImageFilter`, `ExtensionReleaseData`.
- Behavior flags enum: `DissectImageFlags` (read-only modes, GPT-only, generic root fallback, fsck/growfs, verity sharing, idmapped mounts, mountfsd auth modes, etc.).
- Key APIs: `dissect_image_file()`, `dissect_loop_device()`, `dissected_image_decrypt()`, `dissected_image_mount()`, `verity_dissect_and_mount()`, mountfsd wrappers.
- Inline helpers: `dissected_partition_fstype()`, `verity_settings_data_covers()`, bootability predicates.

**Dependencies**
- Tied to systemd shared types: `Architecture`, `PartitionDesignator`/GPT, `iovec`, `LoopDevice`, `ImagePolicy`, varlink types.
- Consumers must respect ownership/lifetime patterns (`*_free`, `*_unref`, cleanup macros).

**Integration role**
- Contract boundary for all code that needs to inspect/mount images without re-implementing probing/decryption logic.
- Encodes policy and mount behavior via flags and per-partition options in a stable API surface.

**Risks and edge cases**
- Large flag surface means invalid combinations are possible; some are guarded by asserts/runtime checks only.
- `DissectedPartition` contains both raw and decrypted fields; consumers must consistently use `dissected_partition_fstype()` to avoid stale-type mistakes.
- Lifetime complexity: partitions, loop devices, decrypted-image state, and fsmount FDs can be independently present.

**Study notes**
- Treat this header as the canonical map before reading implementation.
- Build a quick matrix of `DissectImageFlags` interactions; many bugs come from misunderstood flag combinations.
- Verify caller assumptions around mutable fields (`rw`, `growfs`, `verity_ready`) after probing/decrypt phases.

---

### `sources/base-system/systemd/src/shared/dm-util.c`

**Purpose**
- Minimal device-mapper utility for cancelling deferred remove on an existing DM device.

**Important symbols and configuration**
- `dm_deferred_remove_cancel(const char *name)`.
- Builds packed `dm_ioctl` + `dm_target_msg` payload and sends `DM_TARGET_MSG` with `"@cancel_deferred_remove"` to `/dev/mapper/control`.
- Uses kernel DM version macros (`DM_VERSION_*`) and checks DM name length against ioctl struct capacity.

**Dependencies**
- Linux DM ioctl ABI (`<linux/dm-ioctl.h>`), raw `ioctl`, and systemd helpers (`fd-util.h`, `string-util.h`).

**Integration role**
- Called by verity setup flow to temporarily disable deferred removal while validating/reusing shared DM verity devices, reducing races with auto-removal.

**Risks and edge cases**
- ABI-sensitive packed layout; kernel/userspace mismatch would fail at runtime.
- Returns low-level errno from open/ioctl; callers must interpret retryable states correctly.
- Name-length guard prevents impossible lookups but may surprise callers with long generated names.

**Study notes**
- Understand alongside `verity_partition()` logic in `dissect-image.c`, where deferred-remove toggling is part of race handling.
- Useful to trace with DM state transitions (`EEXIST`, `EBUSY`, `ENXIO`, `ENOENT`) during concurrent activations.

---

### `sources/base-system/systemd/src/shared/dm-util.h`

**Purpose**
- Header declaration for DM deferred-remove cancellation helper.

**Important symbols and configuration**
- Declares: `int dm_deferred_remove_cancel(const char *name);`

**Dependencies**
- No direct dependencies beyond inclusion in DM/verity orchestration call sites.

**Integration role**
- Lightweight API surface consumed by shared image dissection code to control DM lifecycle behavior.

**Risks and study notes**
- Small surface but operationally important: correctness depends on caller sequencing and retry logic in higher-level code, not this header itself.

