# Research: sources/base-system/attr/test/root/getfattr.test

## Purpose
This file is a root-required functional test script for `getfattr` symlink traversal semantics. It validates how extended attributes are read from regular files vs symbolic links under different flag combinations, including recursive traversal and symlink-loop handling.

## Important Symbols / Config
- `require_root`: hard precondition; test must run with root privileges.
- `setfattr -n user.test -v test f`: sets file xattr on regular file.
- `setfattr -h -n trusted.test -v test l`: sets xattr on symlink inode itself (requires `-h`).
- `getfattr -m- -d <path>`: dump all attribute namespaces.
- `-h`: do not dereference symlinks; operate on link itself.
- `-R`: recurse directories.
- `-L`: logical traversal (follow symlinks in recursion).
- `-P`: physical traversal (never follow symlinks in recursion).
- `sort-getfattr-output`: normalizes output order for deterministic assertions.

## Dependencies
- Runtime tools: `getfattr`, `setfattr`, `ln`, `mkdir`, `mv`, `rm`, `sort` and the test harness directives (`$`, `>`, `require_root`, `sort-getfattr-output`).
- Kernel/filesystem support for xattrs in `user.*` and `trusted.*` namespaces.
- Root privileges for trusted namespace operations and test contract.

## Integration Role
- Located under `sources/base-system/attr/test/root/`, indicating integration in attr package root-level test suite.
- Serves as regression coverage for command-line and recursive symlink behavior:
  - default dereference behavior,
  - explicit non-dereference with `-h`,
  - recursive traversal modes (`-R`, `-RL`, `-RP`),
  - command-line symlink root behavior,
  - directory symlink traversal,
  - loop detection robustness.
- Ensures behavior consistency across direct targets and discovered nodes in hierarchy walks.

## Risks
- Environment-sensitive: fails on filesystems lacking needed xattr support or namespace permissions.
- Root-only execution can mask non-root behavior divergences.
- Relies on harness-specific helper `sort-getfattr-output`; missing helper can produce false failures.
- Output-format coupling (exact lines and blank lines) can break if upstream tool output formatting changes.

## Study Notes
- Test intentionally contrasts `user.test` (target file) vs `trusted.test` (symlink inode) to prove dereference boundaries.
- Two no-output invocations (`-Rhd here`, `-RPhd here`, similar on `sub2`) assert absence of traversed results, not command failure.
- Loop section (`sub/up -> ..`) verifies recursion safety while still returning unique reachable entries.
