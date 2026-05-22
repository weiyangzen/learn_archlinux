# Research: bko-97271-btrfs-image.raw.txt

## Purpose
Document bug 97271: malformed tree level causes out-of-bounds write in path node array, leading to heap corruption.

## Important Symbols / Config
- Initial runtime symptom: `double free or corruption (!prev)` / `malloc(): memory corruption`.
- Valgrind fault: invalid write in `btrfs_search_slot (ctree.c:1119)`.
- Core issue: `level = btrfs_header_level(b)` used directly as index (`p->nodes[level] = b`) without ensuring level is in array bounds.
- Report notes repeated `btrfs_header_level()` calls appear redundant/noisy and do not protect against overflowed level.

## Dependencies
- btrfs-progs tree-search logic in `ctree.c`.
- Companion image: `bko-97271-btrfs-image.raw.xz`.

## Integration Role
- Canonical regression test input for level-bound checking in B-tree traversal.
- Helps tie allocator corruption symptoms back to a deterministic out-of-bounds write.

## Risks
- Heap metadata corruption from attacker-controlled disk metadata.
- Crashes are immediate in check path; exploitability uncertain but non-zero due to write primitive.

## Study Notes
- This report provides the clearest minimal root-cause statement among the early 97xxx issues.
- Strong case for centralizing tree-level validation at extent-buffer parse boundaries.
