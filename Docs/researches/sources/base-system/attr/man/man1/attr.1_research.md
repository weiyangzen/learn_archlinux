# Research: sources/base-system/attr/man/man1/attr.1

## Purpose
Groff manpage for `attr(1)`, documenting XFS-focused extended attribute manipulation (`get`, `list`, `remove`, `set/create`) with IRIX compatibility framing.

## Important Symbols / Config
- Document heading: `TH ATTR 1 ... "XFS Compatibility API"`.
- Main operations:
  - `-g attrname`: read attribute value.
  - `-l`: list attribute names (and size metadata; or names-only with `-q`).
  - `-r attrname`: remove attribute.
  - `-s attrname` with optional `-V attrvalue`: set/create attribute value.
- Scope/behavior flags:
  - `-L`: follow symlink target instead of link inode.
  - `-R`: operate in `root` namespace (privileged).
  - `-S`: operate in `security` namespace.
  - `-q`: quiet output mode (stderr errors still emitted).
- Notes namespace model: `root` vs `user`; `root` restricted to superuser.
- States size expectations (XFS context): names up to 256 bytes, values up to 64KB.

## Dependencies
- CLI behavior depends on xattr-capable filesystem semantics, especially XFS.
- References companion tools/APIs: `getfattr(1)`, `setfattr(1)`, `attr_get(3)`, `attr_set(3)`, `attr_multi(3)`, `attr_remove(3)`, `xattr(7)`, `xfsdump(8)`.

## Integration Role
Provides primary end-user operational guidance for the `attr` utility and bridges users toward more filesystem-independent tools (`getfattr`/`setfattr`). It also preserves historical compatibility intent with IRIX users.

## Risks
- Documentation caveat notes IRIX list behavior mismatch; users expecting parity can misinterpret results.
- XFS-centric wording may be over-applied by users on non-XFS filesystems.
- Archive tooling note (`tar`/`cpio` not preserving attrs; `xfsdump` does) is operationally critical and easy to miss.

## Study Notes
- This manpage is policy/behavior documentation, not implementation; still high-impact for admin workflows.
- Quiet mode details are scripting-relevant: value-only output and reduced status chatter.
- Good cross-reference anchor when mapping namespace/permission expectations.
