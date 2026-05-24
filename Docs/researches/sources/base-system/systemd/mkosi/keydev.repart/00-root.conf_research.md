# Research: sources/base-system/systemd/mkosi/keydev.repart/00-root.conf

Source group: `group-008465-da5fec0acd5d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/mkosi/keydev.repart/00-root.conf`

**Purpose**
- Defines a `systemd-repart` partition entry used in mkosi image builds for a small ext4 partition labeled `varcrypt_keydev`.
- Appears intended to carry a copied key material file (`/keyfile`) into a dedicated block device/partition.

**Important Symbols / Configuration**
- `[Partition]`: `systemd-repart` partition definition section.
- `Type=linux-generic`: Uses the generic Linux data partition type.
- `UUID=0fc63daf-8483-4772-8e79-3d69d8477de4`: Fixed type/partition GUID value in config (not a random per-build UUID field here).
- `Label=varcrypt_keydev`: Human-readable label likely referenced later by mount/lookup logic.
- `SizeMinBytes=16M`: Minimum partition size; small footprint suitable for key storage.
- `Format=ext4`: Filesystem created on this partition.
- `CopyFiles=/keyfile:/keyfile`: Injects `/keyfile` from build context into filesystem root as `/keyfile`.

**Dependencies**
- Build pipeline dependency on `systemd-repart` semantics and mkosi integration.
- Requires source-side `/keyfile` to exist at image build time; otherwise copy step may fail.
- Depends on ext4 tooling support in build/runtime environments.

**Integration Role**
- Likely part of a multi-partition encryption/key provisioning flow (name suggests key device for `/var` crypto handling).
- Provides a deterministic labeled partition that other boot-time units/scripts can discover and consume for key retrieval.

**Risks / Caveats**
- Embedding a raw keyfile in an image partition can be a security risk if image artifacts are broadly accessible.
- Static label/UUID conventions can cause operational confusion if multiple similar devices coexist and discovery logic is weak.
- `SizeMinBytes=16M` is probably sufficient now but leaves little headroom for future metadata/policy additions.
- No explicit hardening flags here (permissions/ownership handling for `/keyfile` depends on defaults and downstream handling).

**Study Notes**
- Cross-check corresponding `.repart` entries and boot units for how `varcrypt_keydev` is discovered/mounted.
- Verify mkosi source path semantics for `CopyFiles` in this repo (host path vs staging path expectations).
- Review threat model: whether key-at-rest inside image is acceptable or should move to TPM/PKCS#11/network unlock flow.

