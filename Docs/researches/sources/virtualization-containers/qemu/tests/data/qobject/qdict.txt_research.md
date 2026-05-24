# Research: sources/virtualization-containers/qemu/tests/data/qobject/qdict.txt

Source group: `group-036811-f5e288014cfd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: [`sources/virtualization-containers/qemu/tests/data/qobject/qdict.txt`](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tests/data/qobject/qdict.txt)

- **Purpose**
  - Large static fixture for QEMU `QDict` stress testing.
  - Encodes many key/value pairs in plain text (`<key>:` `<value>`), currently 4,989 lines and 90,381 bytes.

- **Important symbols/configuration (consumer-side)**
  - Consumed by `qdict_stress_test()` in [`tests/unit/check-qdict.c`](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tests/unit/check-qdict.c:284).
  - `test_file_path` is hardcoded as `tests/data/qobject/qdict.txt`.
  - `read_line()` uses `fscanf(file, "%127s%127s", key, value)` and `remove_dots()` strips at first `:` from the key.
  - Stress test is only registered under `if (g_test_slow())`.

- **Dependencies**
  - Runtime dependency on QEMU qobject APIs (`QDict`, `QString`, `qdict_put/get/del/haskey/size`).
  - Parsing dependency on exact whitespace/token format expected by `fscanf`.
  - Path dependency on test working directory (relative path open).

- **Integration role**
  - Provides deterministic bulk input to validate:
  - insert-all (`qdict_put`)
  - read-back equality (`qdict_get_str`)
  - delete-all correctness (`qdict_del` + `qdict_haskey`)
  - size accounting (`qdict_size` before/after operations)

- **Risks**
  - **Format fragility:** parser requires exactly two whitespace-separated tokens per line; spaces in keys/values would break parsing.
  - **Length truncation risk:** keys/values longer than 127 chars are truncated by `fscanf` buffers.
  - **Key normalization coupling:** first `:` is removed from key; unexpected extra `:` in key token could cause unintended truncation/collisions.
  - **Duplicate-key sensitivity:** duplicates would reduce final `qdict_size` vs `lines` and fail the stress assertion.
  - **Execution coverage:** because it is under `g_test_slow()`, this dataset may be skipped in normal quick test runs.

- **Study notes**
  - Treat this file as a parser contract fixture, not general data.
  - When modifying, preserve `key:` + `value` token shape and avoid long tokens/embedded spaces.
  - If extending coverage, add explicit malformed-line tests in unit code instead of changing this fixture’s “clean” format.

