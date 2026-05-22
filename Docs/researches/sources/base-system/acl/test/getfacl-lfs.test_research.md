# Research: sources/base-system/acl/test/getfacl-lfs.test

## Purpose
Smoke test for `getfacl` large-file handling by creating a sparse large file and ensuring ACL retrieval does not fail.

## Important Symbols / Config
- Sparse file creation: `dd bs=65536 seek=32768 if=/dev/null of=large-file`.
- Guarded invocation: `if test -f large-file; then getfacl large-file >/dev/null; fi`.

## Dependencies
- `dd`, shell conditionals, `getfacl`.
- Filesystem with large-file support for meaningful execution.

## Integration Role
Covers non-functional compatibility path (file-size handling) rather than ACL content semantics.

## Risks
- If sparse allocation fails silently on unusual filesystems, test becomes near-noop.

## Study Notes
- Intent is failure detection (crash/error) only; no output assertions.
