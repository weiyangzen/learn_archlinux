# Research: sources/arch-packaging/packages/polkit/0002-meson-Detect-Arch-Linux-and-set-the-UID-and-GID.patch

## Purpose
Teaches Meson logic to detect Arch Linux and default `polkitd` UID/GID to `102`, while keeping other distributions on dynamic/default behavior.

## Important symbols/config
- Adds `/etc/arch-release` detection path (`os_type = 'arch'`).
- Changes option defaults: `polkitd_uid` and `polkitd_gid` from `'-'` to empty string, enabling conditional assignment.
- Assigns UID/GID `102` when `os_type == 'arch'`; otherwise fallback `'-'`.
- Extends PAM include path selection comment/branch to include `arch` in non-SUSE family branch.

## Dependencies
Builds on capability from patch `0001` (`polkitd_gid` option exists). Interacts with upstream distro autodetection and PAM configuration code.

## Integration role
Encodes Arch packaging policy into build configuration, eliminating manual UID/GID configuration per build.

## Risks
- Distro detection via filesystem marker can fail in atypical chroots/containers.
- Hardcoded numeric IDs assume Arch policy stability; policy changes require patch updates.

## Study notes
Together with `0001`, this yields deterministic account IDs during build/install without local account discovery.
