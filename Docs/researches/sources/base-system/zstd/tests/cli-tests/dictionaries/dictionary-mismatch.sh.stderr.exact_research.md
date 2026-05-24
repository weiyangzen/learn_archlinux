# Research: sources/base-system/zstd/tests/cli-tests/dictionaries/dictionary-mismatch.sh.stderr.exact

Source group: `group-009618-30ceb656fc2e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/zstd/tests/cli-tests/dictionaries/dictionary-mismatch.sh`

**Purpose**
- CLI regression test for dictionary-bound decoding behavior.
- Verifies that data compressed with one dictionary:
  - passes decode test with the same dictionary,
  - fails with a different dictionary,
  - fails with no dictionary.

**Important symbols / configuration**
- `. "$COMMON/platform.sh"`: imports shared test helpers (`die`, platform vars like `$MD5SUM`).
- `set -e`: abort on unexpected command failure.
- `set -v`: prints executed commands (used with `.stderr.exact` matching).
- `if [ false ]; then ... fi`: disabled block showing how fixture files/dicts could be generated ad hoc.
- Active assertions:
  - `zstd files/0 -D dicts/0 -q`
  - `zstd -t files/0.zst -D dicts/0`
  - `zstd -t files/0.zst -D dicts/1 && die "Must fail" ||:`
  - `zstd -t files/0.zst && die "Must fail" ||:`

**Dependencies**
- `zstd` CLI with `--train`, `-D`, `-t`.
- Test fixture dirs `files/` and `dicts/` (from setup scripts).
- Shared harness file via `$COMMON/platform.sh`.
- `datagen`, `seq`, and checksum tool (`$MD5SUM`) only in disabled scaffold block.

**Integration role**
- Works with `setup` / `setup_once` fixture creation.
- Paired with `.stderr.exact` to validate command trace and specific mismatch error text.

**Risks**
- Error-message text coupling (`Dictionary mismatch`) can break on wording changes/localization.
- Relies on deterministic fixture preparation outside this file.
- `set -e` + `&& die ... ||:` pattern is subtle; easy to break if refactored incorrectly.

**Study notes**
- The `&& die ... ||:` idiom encodes “expected failure” under `set -e`.
- Disabled generation block documents reproducible fixture logic without rerunning expensive setup each test.

---

## `sources/base-system/zstd/tests/cli-tests/dictionaries/dictionary-mismatch.sh.stderr.exact`

**Purpose**
- Golden stderr/verbose-output snapshot for `dictionary-mismatch.sh`.
- Confirms both command sequence and exact decode failure diagnostics.

**Important symbols / configuration**
- Captures `set -v` echoed commands plus zstd outputs.
- Key expected lines:
  - success line for correct dictionary (`1000 bytes`)
  - two `Decoding error (36) : Dictionary mismatch` failures.

**Dependencies**
- Depends on stable CLI verbosity format and error strings from `zstd`.
- Tied tightly to `dictionary-mismatch.sh` command ordering.

**Integration role**
- Acts as oracle in CLI test harness for exact-output matching.

**Risks**
- Brittle to formatting/version changes (spacing, wording, error code text).
- May require updates when zstd output conventions evolve even if behavior is correct.

**Study notes**
- Useful for distinguishing “fails for wrong reason” vs “fails with expected dictionary mismatch”.

---

## `sources/base-system/zstd/tests/cli-tests/dictionaries/golden.sh`

**Purpose**
- Validates compatibility of a checked-in “golden” dictionary with golden input data.
- Ensures compress-then-test-decode works with a specific historical dictionary artifact.

**Important symbols / configuration**
- `GOLDEN_COMP_DIR="$ZSTD_REPO_DIR/tests/golden-compression/"`
- `GOLDEN_DICT_DIR="$ZSTD_REPO_DIR/tests/golden-dictionaries/"`
- Commands:
  - compress `http` using `http-dict-missing-symbols`
  - test decode `http.zst` with same dictionary.

**Dependencies**
- Environment var `ZSTD_REPO_DIR`.
- Repository assets under `tests/golden-compression/` and `tests/golden-dictionaries/`.
- `zstd` CLI.

**Integration role**
- Guards golden artifacts and dictionary decode path against regressions.

**Risks**
- Fails if repo layout/env var not set by harness.
- Implicit trust that golden files exist and remain unchanged.

**Study notes**
- Focus is functional compatibility, not output-text matching.

---

## `sources/base-system/zstd/tests/cli-tests/dictionaries/setup`

**Purpose**
- Per-test setup: copies prepared fixtures into test working directory.

**Important symbols / configuration**
- `cp -r ../files .`
- `cp -r ../dicts .`
- `set -e` for hard failure on missing source fixtures/copy errors.

**Dependencies**
- Requires sibling fixture directories (`../files`, `../dicts`) to already exist.

**Integration role**
- Lightweight staging hook likely run before each test invocation.

**Risks**
- Re-copy cost for large fixtures (minor here).
- Directory structure assumptions are rigid.

**Study notes**
- Complements `setup_once` by separating expensive generation from cheap per-test copy.

---

## `sources/base-system/zstd/tests/cli-tests/dictionaries/setup_once`

**Purpose**
- One-time fixture generation for dictionary tests.
- Produces two distinct trained dictionaries plus sample files.

**Important symbols / configuration**
- `. "$COMMON/platform.sh"` for `die` and platform helpers.
- Creates `files/` and `dicts/`.
- Training workflow:
  - seeds `1..50` -> train `dicts/0`
  - seeds `51..100` -> train `dicts/1`
- `cmp dicts/0 dicts/1 && die "dictionaries must not match!"`
- Generates baseline payload: `datagen -g1000 > files/0`.

**Dependencies**
- `datagen`, `zstd --train`, `cmp`, `seq`.
- Shared platform script for test helpers.

**Integration role**
- Canonical source of deterministic-ish fixtures consumed by `setup` and test scripts.

**Risks**
- Assumes dictionary training yields different outputs for split corpora; if determinism/input handling changes, uniqueness check may fail.
- Tool/version changes in `datagen` or `zstd --train` can alter fixture characteristics.

**Study notes**
- Encodes test invariant explicitly: decoding should depend on correct dictionary identity, not just “any dictionary”.

