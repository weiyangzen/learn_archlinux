# Research: sources/base-system/util-linux/tests/ts/build-sys/config

Source group: `group-009400-d52605cd3524`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/util-linux/tests/ts/build-sys/config`

### Purpose
Optional build-system test script that validates how util-linux binaries are linked across one or more configure profiles (`*.conf`). It rebuilds with each config, inspects produced executables, and records whether binaries are dynamically linked (with needed libs) or static.

### Important symbols / configuration
- `TS_TOPDIR`, `TS_DESC="config"`, `TS_OPTIONAL="yes"`: test-suite metadata; requires explicit `--force`.
- `ts_check_prog "readelf"`, `ts_check_prog "file"`: hard prerequisites for ELF/static inspection.
- `config_gen_dir="$top_srcdir/tools"` + `. config-gen-functions.sh`: imports config profile helpers.
- `wanted=$(ts_option_argument "conf" "$*")`: optional single-profile selector via `--conf`.
- `make_conf(conf)`:
  - `opts=$(ul_get_configuration "$conf" | sed 's/--enable-asan//')`: gets configure flags, explicitly strips ASAN.
  - Runs `./configure`, `make`, scans executables via `find ... -perm`.
  - Uses `readelf --dynamic` + `awk/sed` pipeline to extract `NEEDED` libs, normalizing names and removing `libc`/loader noise.
  - Falls back to `file` to label static binaries as `STATIC`.
  - Appends results to `"$TS_OUTPUT"`.

### Dependencies
- Test framework: `functions.sh` (`ts_init`, `ts_cd`, `ts_finalize`, subtest helpers).
- Build helper: `tools/config-gen-functions.sh` (`ul_get_configuration`).
- External tools: `make`, `find`, `readelf`, `file`, `awk`, `sed`, `sort`, `tr`, `basename`.

### Integration role
Part of util-linux `tests/ts/build-sys` coverage. It exercises many configure variants from `tools/config-gen.d/*.conf` and produces link-footprint evidence per binary, helping catch packaging/toolchain/config regressions in produced artifacts.

### Risks / caveats
- Very expensive: full reconfigure/rebuild/clean per profile.
- Output stability may vary by toolchain/platform (different `NEEDED` sets).
- Stripping `--enable-asan` means ASAN-specific configs are not actually validated.
- Executable detection is permission-based; may include non-ELF executables/scripts (partially filtered later).
- Uses `make -j` without explicit job count; runtime/load is environment-dependent.
- Moves `tests/diff` and `tests/output` out/in around clean; unusual directory states could still risk test artifact handling.

### Study notes
- `TS_OPTIONAL="yes"` indicates maintainers expect this for targeted verification, not default CI smoke.
- The lib-normalization pipeline intentionally focuses on meaningful dependency deltas, not full ELF fidelity.
- Preservation of `tests/{diff,output}` around `make clean` shows this test coexists with expected-output artifacts in-tree.

