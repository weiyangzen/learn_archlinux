# Research: sources/base-system/btrfs-progs/libbtrfsutil/python/README.md

## Purpose
Authoritative high-level documentation for `libbtrfsutil` C API and Python bindings: capabilities, usage examples, error model, and development/extension checklist.

## Important Symbols / Config
- Core Python error class: `BtrfsUtilError` (subclass of `OSError`, with `btrfsutilerror` code).
- Key operation families:
  - Filesystem sync: `sync`, `start_sync`, `wait_sync`.
  - Subvolume lifecycle/introspection: create, snapshot, delete, read-only flag, default subvolume, list deleted, info/path/id lookup.
  - Iteration: `SubvolumeIterator` (`info`, `post_order`, `fileno`, context manager behavior).
  - Qgroup inheritance: `QgroupInherit`.
- Development checklist references code touchpoints: `btrfsutil.h`, `errors.c`, `*.c`, `libbtrfsutil.sym`, `python/*.c`, `python/module.c`, tests, docs.

## Dependencies
- Depends on kernel Btrfs ioctl capabilities and privilege model (`CAP_SYS_ADMIN` notes throughout).
- Maps directly to wrappers implemented in `filesystem.c`, `subvolume.c`, `qgroup.c`, and registration in `module.c`.

## Integration Role
Acts as the contract/spec against which the Python C extension implementation and tests are expected to align.

## Risks
- Capability and kernel-version caveats can be overlooked by users and test authors, causing false assumptions (especially iteration/info behavior).
- Some operations are explicitly non-atomic when recursive; this can affect automation reliability.

## Study Notes
- API design principles are explicit: paired path/fd variants, detailed errors, ABI stability, and parity between C and Python interfaces.
- Useful as a change-impact map when extending bindings.
