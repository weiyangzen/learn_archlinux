# Group Research: group-000598-afdd08577d69

## Scope summary
This group covers six ACL include/build-interface files in `sources/base-system/acl/include`, spanning:
- Public POSIX ACL API surface (`acl.h`).
- Libacl extension API layer (`libacl.h`).
- Kernel/xattr ACL wire format (`acl_ea.h`).
- Internal support helpers (`misc.h`).
- Internal traversal callback API (`walk_tree.h`).
- Header installation/transform build rules (`Makemodule.am`).

Together they define API boundaries (public vs internal), serialization format contracts, and build-time header export behavior.

## Cross-file integration notes
- `Makemodule.am` enforces export policy by installing transformed versions of `acl.h` and `libacl.h` only.
- `libacl.h` depends directly on `acl.h` (`<sys/acl.h>`) and extends functionality rather than replacing baseline APIs.
- `acl_ea.h` is format-level glue likely consumed by source modules implementing `acl_copy_ext`/`acl_copy_int` paths declared in `acl.h`.
- `misc.h` and `walk_tree.h` are internal scaffolding, intentionally excluded from public install targets.

## Main risks across the group
- ABI stability risk on public headers if constants/signatures drift.
- Install-time `EXPORT` substitution in `Makemodule.am` is a build pipeline single point of failure.
- Traversal and serialization headers encode low-level behavior where subtle semantic mismatches can break ACL tooling.

## Per-file research docs written
- `Docs/researches/sources/base-system/acl/include/Makemodule.am_research.md`
- `Docs/researches/sources/base-system/acl/include/acl.h_research.md`
- `Docs/researches/sources/base-system/acl/include/acl_ea.h_research.md`
- `Docs/researches/sources/base-system/acl/include/libacl.h_research.md`
- `Docs/researches/sources/base-system/acl/include/misc.h_research.md`
- `Docs/researches/sources/base-system/acl/include/walk_tree.h_research.md`
