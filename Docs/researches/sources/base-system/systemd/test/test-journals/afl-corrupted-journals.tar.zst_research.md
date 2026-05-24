# Research: sources/base-system/systemd/test/test-journals/afl-corrupted-journals.tar.zst

Source group: `group-009131-042233357f68`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/systemd/test/test-journals/afl-corrupted-journals.tar.zst`

- **Purpose**
  - Binary test fixture: a Zstandard-compressed tar archive containing many AFL-generated corrupted journal samples.
  - Used to stress `journalctl` and related journal parsing/import paths for crash/hang resistance.

- **Important symbols / configuration**
  - Filename itself is the key contract: `afl-corrupted-journals.tar.zst`.
  - Archive members follow AFL corpus naming patterns like `id:000xxx,...` (many ending in `.journal`), encoding fuzz provenance (`src`, `op`, `rep`, `sync`, `+cov`, etc.).
  - Observed file metadata: ~93 KB; SHA-256 `ea53d6e9add475adb33a834d1e8e8c5a2491b65c16507ea42d06d9b7ef1c96ab`.

- **Dependencies**
  - Consumed by shell test logic that relies on `unzstd` + `tar` extraction.
  - Downstream execution paths use `journalctl` (`--verify`, `--output=export`, `--list-boots`, etc.) and optionally `systemd-journal-remote`.

- **Integration role**
  - Referenced directly in:
    - `test/units/TEST-04-JOURNAL.corrupted-journals.sh` (extracts this archive into temp journal dir and runs parser/verify/export flows with timeouts).
  - Part of `test-journals` testdata payload wired through systemd test packaging/build.

- **Risks**
  - If missing/renamed/corrupted, corrupted-journal regression tests fail early.
  - Corpus growth or pathological samples can increase runtime; test already mitigates by timeout and skipping per-file loop on plain QEMU.
  - As binary fixture, opaque diffs reduce review visibility; integrity checks (hash/size) are useful for change control.

- **Study notes**
  - Treat as data, not source: inspect with `zstd -dc ... | tar -tf -`.
  - When updating, validate both extraction and consuming test behavior (`TEST-04-JOURNAL.corrupted-journals.sh`) to ensure failures indicate parser regressions, not fixture-format breakage.

