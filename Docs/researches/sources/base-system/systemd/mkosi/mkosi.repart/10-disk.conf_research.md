# Research: sources/base-system/systemd/mkosi/mkosi.repart/10-disk.conf

Source group: `group-008540-2dfeb4ed5646`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/systemd/mkosi/mkosi.repart/00-esp.conf`

**Purpose**
- Defines an EFI System Partition (ESP) for image assembly via `systemd-repart` (used by `mkosi`).

**Important symbols / configuration**
- `[Partition]`
- `Type=esp`: GPT ESP type alias.
- `Format=vfat`: required/common filesystem for UEFI boot.
- `CopyFiles=/boot:/` and `CopyFiles=/efi:/`: stage boot artifacts into ESP root.
- `SizeMinBytes=1G`, `SizeMaxBytes=1G`: fixed 1 GiB partition.

**Dependencies**
- UEFI boot flow expecting a VFAT ESP.
- Source paths `/boot` and `/efi` must exist/populate in the build root.
- `mkosi.repart` pipeline invoking `systemd-repart`.

**Integration role**
- Boot partition in the final disk image; carries EFI/boot files separate from Linux/root partitions.

**Risks**
- Fixed 1 GiB may be too small if kernel/initrd/EFI payload grows.
- Missing or mis-populated `/boot` or `/efi` leads to non-bootable images.
- VFAT constraints (permissions/features) can affect copied content expectations.

**Study notes**
- Confirm exact `CopyFiles` semantics in this build context (merge behavior, overwrite precedence).
- Verify resulting ESP tree (`/EFI/...`, bootloader binaries) in produced images.

---

## FILE: `sources/base-system/systemd/mkosi/mkosi.repart/10-disk.conf`

**Purpose**
- Defines an additional generic Linux ext4 partition labeled by type alias `linux-generic`.

**Important symbols / configuration**
- `Type=linux-generic`
- `Format=ext4`
- `SizeMinBytes=498M`, `SizeMaxBytes=498M`: fixed 498 MiB partition.

**Dependencies**
- `systemd-repart` type alias handling for `linux-generic`.
- Consumers (if any) must know this partition’s intended mount/use; no `CopyFiles` specified.

**Integration role**
- Likely a non-root data/system partition reserved in the image layout; currently provisioned as empty ext4.

**Risks**
- No content/mount metadata here, so role can be ambiguous and easy to misconfigure downstream.
- Fixed small size may be insufficient if later repurposed.
- If unused, it adds image size and partition-table complexity without clear benefit.

**Study notes**
- Track where this partition is mounted/consumed (fstab/generator/unit files).
- Validate whether `linux-generic` is required by a specific workflow or legacy layout.

---

## FILE: `sources/base-system/systemd/mkosi/mkosi.repart/20-root.conf`

**Purpose**
- Defines the root filesystem partition for the built image.

**Important symbols / configuration**
- `Type=root`: root GPT type alias.
- `Format=ext4`
- `CopyFiles=/`: copies full prepared filesystem tree into this partition.
- `SizeMinBytes=8G`, `SizeMaxBytes=8G`: fixed 8 GiB root partition.

**Dependencies**
- Build root content must be fully prepared before repart stage.
- Boot chain and init logic must reference this root partition type/layout.
- ext4 tooling and `systemd-repart` support in build environment.

**Integration role**
- Main OS payload partition; central runtime filesystem in final artifact.

**Risks**
- Fixed 8 GiB can fail builds if payload exceeds space, or waste space if much smaller.
- Full-root copy may include unintended files if staging is not tightly controlled.
- Root type alias expectations must match bootloader/kernel root discovery logic.

**Study notes**
- Check image size headroom trends over time (package growth).
- Audit staging filters/exclusions to avoid leaking transient build artifacts into `/`.

