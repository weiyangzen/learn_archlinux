# Group Research Trace: group-000608-ea0e0e6e8da1

## Scope
Processed all manifest files for worker slot 47 in this group, limited to local repository sources and writing only under `Docs/researches/`.

## Group Summary
- Theme: ACL regression coverage on NFS-mounted exports.
- Source set includes two manual test specifications:
- One targets a historical stale-handle/I/O regression under root-squash plus named-user ACL traversal.
- One targets `nfsacl` protocol behavior for ACL/xattr preservation and mode outcomes during `cp -rp`.
- Both files are plain ASCII text and fully readable; no binary/provenance-only report was required.

## Per-file Research Docs Written
- `Docs/researches/sources/base-system/acl/test/nfs/nfs-dir.test_research.md`
- `Docs/researches/sources/base-system/acl/test/nfs/nfsacl.test_research.md`

## Notes
- Source tree shape was preserved in output paths (`sources/base-system/acl/test/nfs/..._research.md`).
- No non-`Docs/researches` files were modified.
