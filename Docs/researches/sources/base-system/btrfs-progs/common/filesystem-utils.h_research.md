# Research: sources/base-system/btrfs-progs/common/filesystem-utils.h

- Purpose: Public declarations for filesystem rootid/label operations.
- Important symbols/config: `lookup_path_rootid`, `get_label`, `set_label`, and mounted/unmounted label helper APIs.
- Dependencies: `kerncompat.h` for integer types.
- Integration role: Shared utility header for command modules requiring label/root metadata actions.
- Risks: Caller must provide buffers of at least `BTRFS_LABEL_SIZE` for label outputs.
- Study notes: API exposes both high-level (`get_label`) and explicit mode-specific functions for finer control.
