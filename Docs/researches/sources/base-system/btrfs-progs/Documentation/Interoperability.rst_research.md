# Research: sources/base-system/btrfs-progs/Documentation/Interoperability.rst

## Purpose
Maps Btrfs interactions with major Linux subsystems and services.

## Important Symbols and Config
- Covers cgroups, fsverity, idmapped mounts, DM/MD, overlayfs, SELinux, io_uring, NFS, Samba
- Lists fsverity ioctls and NFS fsid example

## Dependencies
- Depends on external subsystems and their versions/configurations.

## Integration Role
Integration planning reference for stacked deployments.

## Risks
- Interoperability quality is version-sensitive
- Layering DM/MD with Btrfs redundancy can waste resources

## Study Notes
- Strongly useful for system architecture decisions.

## Metadata
- Path: sources/base-system/btrfs-progs/Documentation/Interoperability.rst
- File type: ASCII text
- File size: 3166 bytes
- Line count: 109
