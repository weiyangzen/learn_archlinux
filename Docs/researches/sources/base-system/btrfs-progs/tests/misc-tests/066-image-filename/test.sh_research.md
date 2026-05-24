# Research: sources/base-system/btrfs-progs/tests/misc-tests/066-image-filename/test.sh

Source group: `group-001088-e6ca7a75487d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/btrfs-progs/tests/misc-tests/066-image-filename/test.sh`

### Purpose
Validates `btrfs-image` filename sanitization behavior:
- Regular image dump should still contain original filenames.
- Sanitized dump (`-s`) should not contain those sensitive filenames.

### Important symbols and configuration
- `filenames`: test payload array with unusual/sensitive-looking names (`%%top_secret%%`, `@@secret@@`, `||confidential||`).
- `tmp=$(_mktemp "image-filename")`: temporary output image path.
- Test framework/environment variables and helpers:
  - `TEST_TOP`, `TOP`, `TEST_DEV`, `TEST_MNT`, `RESULTS`, `SUDO_HELPER`
  - `run_check_*` wrappers for setup, commands, mount/umount, and failure handling.

### Dependencies
- Sourced framework scripts:
  - `"$TEST_TOP/common"`
  - `"$TEST_TOP/common.convert"`
- External tools/commands:
  - `btrfs-image`, `mkfs`/mount stack via helpers, `touch`, `grep`, `strings`, `rm`, shell runtime.
- Requires privilege escalation path via `setup_root_helper`/`SUDO_HELPER`.

### Integration role
- Part of `btrfs-progs` misc tests.
- Acts as a regression/safety check for data-redaction semantics in `btrfs-image -s`.
- Uses framework-standard flow: device prep -> filesystem creation/mount -> create files -> unmount -> image generation -> content assertions -> cleanup.

### Risks and limitations
- Uses `grep` directly on image file (`$tmp`) rather than `strings` output for assertions; this is intentional but may depend on binary layout/encoding details.
- Filename list is small and character-set coverage is limited.
- Assertions are substring-based, so edge cases around escaped/encoded forms are not exercised.
- If cleanup paths fail unexpectedly, temp artifact could remain (though explicit `rm -f` is present).

### Study notes
- Test has a two-phase oracle:
  - Phase 1 ensures baseline visibility in non-sanitized dump.
  - Phase 2 ensures absence in sanitized dump.
- Logging with `strings >> "$RESULTS"` provides postmortem visibility without affecting pass/fail logic.
- Good example of negative-security testing: proving both “can leak without `-s`” and “does not leak with `-s`”.

