# Research: sources/base-system/lvm2/test/api/dbustest.sh

Source group: `group-003862-15c6fa6b2aba`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/lvm2/test/api/dbustest.sh`

### Purpose
Shell test harness that prepares the LVM2 test environment and launches the Python D-Bus API test suite (`dbus/lvmdbustest.py`) in verbose mode. It acts as a wrapper to enforce required preconditions before running DBus-facing tests.

### Important symbols / configuration
- `SKIP_WITH_LVMPOLLD=1`, `SKIP_WITH_CLVMD=1`: marks this test as incompatible with those daemon modes.
- `. lib/inittest --skip-with-lvmlockd`: imports shared test framework setup and skips when `lvmlockd` is active.
- `LVM_VALGRIND` gate: skips under valgrind (`Unsupported with valgrind`).
- `aux prepare_pvs 6 6400`: provisions 6 PVs with larger size (comment notes vdo/cache-related tests need this).
- `aux extend_filter_LVMTEST`: required for nested test scenarios (`test_nesting`).
- `aux prepare_profiles "lvmdbusd"`: ensures `lvmdbusd.profile` is available so daemon uses JSON output.
- `export TMPDIR=$PWD`: forces temp artifacts into current test directory.
- `aux prepare_lvmdbusd`: initializes lvmdbusd-specific test prerequisites.
- Final execution: `"$TESTOLDPWD/dbus/lvmdbustest.py" -v`.

### Dependencies
- Test framework helpers from `lib/inittest` and `aux` functions.
- Python test runner script: `dbus/lvmdbustest.py`.
- LVM2 test environment variables (`TESTOLDPWD`, optional `LVM_VALGRIND`).
- Working lvmdbusd profile/mechanism and storage test devices.

### Integration role
This file is the API test entrypoint in the LVM2 test suite for DBus behavior. It bridges low-level test environment provisioning and high-level Python DBus test cases.

### Risks / fragility
- Environment-sensitive: depends on daemon mode, device provisioning, and profile setup.
- Hard skip under valgrind reduces coverage in memory-check runs.
- Fixed PV sizing/count may be insufficient if future tests require more space/devices.
- Relies on external helper contracts (`aux`, `inittest`) without local validation.

### Study notes
- To debug specific failures, the comments show direct invocation of individual unittest methods.
- The main value is in pre-test setup sequencing; actual DBus assertions live in `lvmdbustest.py`.
- `TMPDIR=$PWD` is useful for preserving reproducible artifacts inside test output scope.

