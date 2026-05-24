# Research: sources/base-system/shadow/tests/libsubid/01_list_ranges/list_ranges.test

Source group: `group-006300-9b74382a5ac2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/libsubid/01_list_ranges/config.txt`

**Purpose**
- Per-test configuration payload file, likely consumed by `change_config` from shared test helpers.

**Important symbols/configuration**
- File is empty in this work item (no explicit overrides/data).

**Dependencies**
- Indirect only: behavior depends on how shared helper scripts interpret an empty config.

**Integration role**
- Acts as the local config anchor for the `01_list_ranges` test case directory, even when no custom data is defined.

**Risks**
- Empty file can be ambiguous: “intentionally no overrides” vs “missing expected fixture content.”
- If helper logic expects content, failures may be non-obvious.

**Study notes**
- Confirm in `tests/common/config.sh` how `change_config` handles empty per-test config files.

---

### `sources/base-system/shadow/tests/libsubid/01_list_ranges/list_ranges.test`

**Purpose**
- End-to-end shell test validating `getsubids` range listing for user (`subuid`) and group (`subgid`) lookups.

**Important symbols/configuration**
- `set -e`: fail fast on any command error.
- `. ../../common/config.sh`, `. ../../common/log.sh`: shared test infra.
- `save_config`, `change_config`, `restore_config`: config lifecycle around test mutation.
- `trap 'log_status "$0" "FAILURE"; restore_config' 0`: cleanup + failure logging on exit unless cleared.
- `${build_path}/src/getsubids nobody` and `${build_path}/src/getsubids -g nobody`: commands under test.
- Expected exact outputs:
  - subuid: 3 lines with indexes `0..2` and ranges `200000/300000/400000` size `10000`.
  - subgid: 2 lines with indexes `0..1` and ranges `200000/210000` size `10000`.

**Dependencies**
- Built binary at `${build_path}/src/getsubids`.
- Standard tools: `wc`, `awk`, `grep`, shell, writable `/tmp`.
- Presence/meaning of identity `nobody` in test fixture context.

**Integration role**
- Regression guard for libsubid range enumeration formatting, ordering, and count.
- Verifies both UID and GID code paths (`default` vs `-g` mode).

**Risks**
- Uses fixed temp files (`/tmp/subuidlistout`, `/tmp/subgidlistout`): collision/race risk in parallel runs.
- Strict line/order/value assertions may fail on benign format/order changes.
- Assumes deterministic fixture state for `nobody`; environment leakage can break test.

**Study notes**
- Check whether test harness serializes tests or should migrate to `mktemp`.
- If failures occur, inspect fixture setup in shared config helpers to confirm where expected `nobody` ranges are injected.

