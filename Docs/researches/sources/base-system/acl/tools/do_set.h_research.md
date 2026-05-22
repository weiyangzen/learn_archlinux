# Research: sources/base-system/acl/tools/do_set.h

## Purpose
Declares the shared ACL-application callback contract used by `setfacl` traversal/restore paths.

## Important symbols/config
- `struct do_set_args { seq_t seq; mode_t mode; }`
  - `seq`: parsed command sequence to apply.
  - `mode`: propagated resulting mode bits (used by restore/chmod logic).
- `int do_set(const char *path_p, const struct stat *stat_p, int flags, void *arg);`
- Extern globals imported from `setfacl.c`:
  - `progname`
  - `opt_recalculate`
  - `opt_test`

## Dependencies
- Depends on `sequence.h` for `seq_t` and command model.
- Requires `<sys/stat.h>` types indirectly via signature usage.

## Integration role
Defines the seam between CLI/parsing orchestration (`setfacl.c`) and filesystem ACL mutation logic (`do_set.c`).

## Risks
- Cross-file reliance on extern globals couples `do_set.c` to `setfacl.c` runtime state.
- `void *arg` callback style is flexible but weakly typed at call sites.

## Study notes
- This header is small but central: almost all nontrivial ACL mutation behavior funnels through `do_set` using this ABI.
