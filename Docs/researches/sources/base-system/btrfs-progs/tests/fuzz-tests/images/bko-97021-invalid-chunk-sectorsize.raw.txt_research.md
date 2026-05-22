# Research: bko-97021-invalid-chunk-sectorsize.raw.txt

## Purpose
Record bug 97021 where malformed image drives `btrfs check` into `abort()`/`SIGABRT`.

## Important Symbols / Config
- Tool version context: btrfs-progs `v3.19.1`.
- Repro command: `btrfs check btrfs_fukked_abort_cmds-check:5919.bin`.
- Observed failure: program receives `SIGABRT`, stack traces into `run_next_block` (`cmds-check.c:5908`) and `deal_root_from_list`/`check_chunks_and_extents`.
- Signals an invariant violation in chunk/extent traversal logic when consuming crafted metadata.

## Dependencies
- btrfs-progs `cmds-check.c` traversal/readahead logic.
- Companion image: `bko-97021-invalid-chunk-sectorsize.raw.xz`.

## Integration Role
- Fuzz regression reference for non-graceful userspace termination path.
- Helps track transition from `abort()`-style assertions to explicit corruption error handling.

## Risks
- Abrupt checker termination prevents safe diagnostics on malformed images.
- Indicates potential hidden state inconsistencies before abort point.

## Study Notes
- Filename suggests chunk/sectorsize inconsistency class; stack indicates failure occurs in traversal orchestration rather than simple parse rejection.
- Useful to audit any remaining `abort()`/`BUG_ON` in check mode.
