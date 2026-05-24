# Research: sources/desktop/qtbase/util/update_public_suffix_list.sh

Source group: `group-017462-74fdab314131`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/util/update_public_suffix_list.sh`

### Purpose
Automates a full vendor-data refresh of Qt’s public suffix list inputs by:
1. Downloading upstream `public_suffix_list.dat`.
2. Regenerating Qt/libpsl-derived outputs (`psl_data.cpp` and binary `.dafsa` test data).
3. Updating attribution metadata (`qt_attribution.json` version + commit in PURL).
4. Staging files and creating a prefilled Git commit (with `Pick-to` branches).

### Important symbols / configuration
- `PICK_TO_BRANCHES`: target backport branches embedded into commit message.
- `UPSTREAM`: authoritative PSL source URL (`publicsuffix.org`).
- `MAKE_DAFSA`: required generator tool path (`src/3rdparty/libpsl/src/psl-make-dafsa`).
- Output targets:
  - `PSL_DATA_CPP`
  - `PUBLIC_SUFFIX_LIST_DAFSA`
  - `ATTRIBUTION_JSON`
- `VERSION` / `GITSHA`: extracted from `// VERSION:` and `// COMMIT:` headers in downloaded dat file.

### Dependencies
- Runtime tools: `bash`, `mktemp`, `wget`, `sed`, `git`, `test`, `rm`.
- Build artifact prerequisite: executable `psl-make-dafsa` must already exist at the expected path.
- Assumes execution from `qtbase` source root (path checks enforce this).

### Integration role
This script is the maintenance bridge between upstream PSL data and Qt’s checked-in third-party/generated artifacts. It ensures code, test fixture, and attribution metadata are updated together and committed atomically.

### Risks / sharp edges
- Network dependency on upstream URL availability/content format.
- Parsing is brittle to header format drift (`// VERSION:` / `// COMMIT:` exact patterns).
- Uses `sed -i -E` in-place edits; behavior is GNU/BSD-sensitive across environments.
- Temporary directory is created via `mktemp -d` but not explicitly removed (only `.dat` is deleted).
- Auto-commit step can fail or misbehave in unusual Git states (hooks, permissions, partial index policy).

### Study notes
- `run_or_die` centralizes command execution + fail-fast semantics; stderr logs are intentional.
- Attribution updates are scoped to the *first* matching `Version` and `PURL` entries via range-limited `sed`.
- Commit is opened with `--edit`, so operator is expected to review/finalize message before completing.

