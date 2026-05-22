# Research: sources/base-system/acl/tools/do_set.c

## Purpose
Core mutation engine for `setfacl`: applies parsed ACL commands to one filesystem object, validates/recalculates ACLs, and writes results.

## Important symbols/config
- Lookup/edit primitives: `find_entry`, `set_perm`, `clone_entry`, `remove_extended_entries`.
- Retrieval and fallback: `retrieve_acl` lazily loads ACLs; falls back to mode-derived ACL or empty ACL when unsupported.
- Main worker: `do_set(path, st, walk_flags, args)` interprets `seq_t` commands.
- Special handling:
  - Conditional execute (`X`) via `has_execute_perms` + file type.
  - Mask management controlled by `opt_recalculate` and explicit mask presence.
  - Default ACL completion by cloning owner/group/other from access ACL.
  - `opt_test` prints simulated result (`print_test`) without writing.

## Dependencies
- `sequence` command list, `parse` permission flags, `walk_tree` flags.
- libacl APIs for compare/check/calc/apply/delete operations.

## Integration role
Acts as the execution backend invoked by `walk_tree` from `setfacl` normal mode and restore mode.

## Risks
- Complex state transitions across access/default ACLs can hide edge-case regressions.
- Uses global options (`opt_test`, `opt_recalculate`) and stderr reporting side effects.
- Handles ENOSYS/ENOTSUP with mode fallback; semantics differ by filesystem capability.

## Study notes
- Good file to study mask semantics and ACL normalization behavior; it contains the real policy decisions behind user-facing options.
