# Research: sources/base-system/e2fsprogs/lib/ext2fs/tdb/build-tdb

Source group: `group-001538-11c663486a4b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/e2fsprogs/lib/ext2fs/tdb/build-tdb`

### Purpose
Build helper script that vendors Samba TDB sources into a local standalone snapshot for `ext2fs` by generating a single `tdb.c`, copying public headers/tools, then applying local quilt patches.

### Important symbols / configuration
- `BASE_DIR`: hardcoded source location for upstream TDB checkout (`/usr/projects/samba/tdb`).
- `FILES`: ordered list of TDB source files merged into `tdb.c`:
  `error.c lock.c io.c transaction.c freelist.c freelistcheck.c traverse.c dump.c tdb.c open.c`.
- `rm -rf .pc`: resets quilt metadata before patch application.
- Subversion metadata embedding:
  - `(cd $BASE_DIR/common; svn info) > .svninfo`
  - extracts `URL`, `Last Changed Rev`, `Last Changed Date` into a C comment header in generated `tdb.c`.
- Source merge rule:
  - appends `tdb_private.h` first;
  - for each source file, strips everything through `#include "tdb_private.h"` via:
    `sed -e '1,/#include "tdb_private.h"/d'`
  - inserts file marker comments `/* file: ... */`.

### Dependencies
- Runtime tools: `sh`, `rm`, `grep`, `sed`, `tail`, `wc`, `cat`, `cp`.
- SCM/tooling: `svn` (for metadata extraction), `quilt` (`quilt push -a`).
- External source tree layout assumptions:
  - `$BASE_DIR/common/*`
  - `$BASE_DIR/include/tdb.h`
  - `$BASE_DIR/tools/tdbtool.c`.

### Integration role
Acts as a local import/sync pipeline between Samba TDB upstream sources and this repository’s `ext2fs/lib/ext2fs/tdb` copy, with downstream patch stack reapplied after regeneration.

### Risks
- Hardcoded `BASE_DIR` is environment-specific; script is not portable as-is.
- Assumes SVN checkout and exact `svn info` output keys.
- Fragile merge heuristic depends on presence/format of `#include "tdb_private.h"` in each file.
- Unquoted variable expansions (`$BASE_DIR`) can break on paths with spaces.
- `rm -rf .pc` + `quilt push -a` can disrupt in-progress patch workflows.
- Minimal error handling; failures in copy/merge/patch steps may leave partial outputs.

### Study notes
- Treat this as a generated-source bootstrap script, not normal build logic.
- Verify whether repository still uses SVN-era provenance; migration to Git metadata may be needed.
- Check resulting `tdb.c` diff boundaries when upstream file include structure changes.
- Confirm quilt series ordering and compatibility after any upstream TDB file list updates.

