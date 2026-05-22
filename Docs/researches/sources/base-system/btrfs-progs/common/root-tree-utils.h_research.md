# Research: sources/base-system/btrfs-progs/common/root-tree-utils.h

- Purpose: Declares helper APIs for root dir setup, subvolume creation/linking, and UUID tree rebuild.
- Important symbols/config: public prototypes for four high-level operations.
- Dependencies: `kerncompat.h` and forward declarations for btrfs structs.
- Integration role: Exposes metadata-creation primitives to command and repair layers.
- Risks: API consumers must wrap calls in correct transaction lifecycle where required.
- Study notes: Header cleanly separates declaration from heavy implementation details.
