# Research: sources/base-system/dbus/test/data/installable/meson.build

Source group: `group-001445-f531579b2516`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/dbus/test/data/installable/meson.build`

**Purpose**
- Prepares and installs configured test data files for D-Bus *installed-tests* mode, with runtime paths adjusted for installed locations rather than build-tree testing.

**Important symbols / configuration**
- `installed_tests_config = configuration_data()`: fresh config object for installed-tests substitutions.
- `installed_tests_config.merge_from(data_config)`: inherits baseline test data substitutions from existing `data_config`.
- Overrides:
  - `DBUS_TEST_DATA = <prefix>/<test_exec_dir>/data`
  - `DBUS_TEST_EXEC = <prefix>/<test_exec_dir>`
  - `EXEEXT = exe_ext`
  - `TEST_LAUNCH_HELPER_BINARY = /bin/false`
- `foreach file : data_in_to_install`: iterates template stems, reads `../<file>.in`, emits configured output.
- `file.underscorify()`: workaround for Meson output-name restriction (no subdir output names).
- `install_data(..., rename: file, install_dir: test_exec_dir / 'data')` guarded by `if install_tests`.

**Dependencies**
- Meson primitives: `configuration_data`, `configure_file`, `install_data`, `files`, `get_option`.
- Externally provided variables/options: `data_config`, `data_in_to_install`, `test_exec_dir`, `exe_ext`, `install_tests`, `prefix` option.

**Integration role**
- Bridges generic test templates and deployable installed-test artifacts.
- Ensures installed tests resolve executables/data via installation prefix instead of build-time paths.
- Participates in packaging/layout of D-Bus test assets under test exec data dir.

**Risks / caveats**
- Hardcoded `TEST_LAUNCH_HELPER_BINARY='/bin/false'` can intentionally disable helper behavior; if assumptions change, tests may silently lose coverage.
- Path correctness depends on `test_exec_dir`/`prefix` consistency across build, install, and test runner environments.
- `underscorify` + `rename` requires stable mapping; name collisions or unexpected stems could misinstall files.
- Missing `.in` templates listed in `data_in_to_install` fail configuration at build time.

**Study notes**
- Verify where `data_in_to_install` is defined and whether entries can collide after `underscorify()`.
- Check consumers of `DBUS_TEST_DATA`/`DBUS_TEST_EXEC` in installed test scripts to confirm runtime assumptions.
- Confirm packaging enables `install_tests`; otherwise this file only configures outputs without installation.

