# Group Research Trace: group-000887-16f3e6caf54e

## Group summary
This group covers the `sources/base-system/btrfs-progs/tests` harness internals: top-level runners, shared shell libraries (`common`, `common.convert`, `common.local`), support utilities, and standalone C test/stress binaries (`fsstress`, `fssum`, ABI/unit checks). The suite architecture is script-driven with centralized wrappers for privilege, command logging, argument injection, and cleanup semantics.

Key integration observations:
- `common` is the critical control plane; all category runners depend on it.
- Test categories follow consistent runner templates with per-category prerequisites.
- `fsstress.c` and `fssum.c` are substantial standalone tools used for stress and state verification respectively.
- Export/packaging path is managed by `testsuite-files` + `export-testsuite.sh`.

## Per-file research docs written
- `Docs/researches/sources/base-system/btrfs-progs/tests/Makefile_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/tests/README.md_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/tests/array-test.c_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/tests/btree-test.c_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/tests/build-tests.sh_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/tests/check-setup.sh_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/tests/clean-tests.sh_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/tests/cli-tests.sh_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/tests/common_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/tests/common.convert_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/tests/common.local_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/tests/convert-tests.sh_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/tests/export-testsuite.sh_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/tests/fsck-tests.sh_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/tests/fsstress.c_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/tests/fssum.c_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/tests/fuzz-tests.sh_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/tests/hash-tests.sh_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/tests/ioctl-test.c_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/tests/json-formatter-test.c_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/tests/library-test.c_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/tests/misc-tests.sh_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/tests/mkfs-tests.sh_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/tests/nullb_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/tests/scan-results.sh_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/tests/string-table-test.c_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/tests/test-console.sh_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/tests/testsuite-files_research.md`
