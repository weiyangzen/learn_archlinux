# Research: sources/base-system/coreutils/tests/groups/groups-process-all.sh

Source group: `group-001192-023e92063e29`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/coreutils/tests/groups/groups-dash.sh`

- **Purpose:** Regression test that `groups` handles `--` as an end-of-options marker without skipping earlier positional usernames, even when the username is invalid.
- **Important symbols/configuration:**  
  - `user=:invalid` creates a guaranteed-invalid username.  
  - `exp` contains exact expected stderr: `groups: ':invalid': no such user`.  
  - `returns_ 1 groups $user --` asserts non-zero exit (`1`) while still emitting the right diagnostic.  
  - `compare exp out` enforces exact output match.
- **Dependencies:** Test harness from `tests/init.sh` (`path_prepend_`, `print_ver_`, `returns_`, `compare`, `framework_failure_`, `Exit`) plus local built binary via `./src`.
- **Integration role:** Guards CLI argument parsing behavior in `groups`; specifically protects against historical bug (coreutils 6.9 and earlier) where a later `--` interfered with processing of the first argument.
- **Risks covered / remaining:**  
  - Covered: option terminator handling with invalid user operand.  
  - Remaining: does not validate mixed valid+invalid users, locale-dependent diagnostics, or alternate NSS backends.
- **Study notes:** Error text is asserted literally, so message-format changes can break this test even if behavior is otherwise correct.

---

### `sources/base-system/coreutils/tests/groups/groups-process-all.sh`

- **Purpose:** Confirms `groups` processes all user arguments before exiting, rather than stopping at first failure.
- **Important symbols/configuration:**  
  - `returns_ 1 groups :1 :2 :3 2> err` expects overall failure.  
  - `test $(wc -l < err) = 3` verifies one error line per invalid operand.
- **Dependencies:** Same `tests/init.sh` harness and `./src` path injection.
- **Integration role:** Regression protection for bug present through coreutils 8.27 and earlier where execution terminated on first invalid user.
- **Risks covered / remaining:**  
  - Covered: full-argument traversal in failing scenarios.  
  - Remaining: only counts lines, not exact per-argument diagnostics; could miss incorrect wording/order if line count still matches.
- **Study notes:** This test emphasizes control-flow correctness (continue-on-error) over exact message content.

---

### `sources/base-system/coreutils/tests/groups/groups-version.sh`

- **Purpose:** Ensures `groups --version` header/body format tracks `id --version` format (with program name normalization).
- **Important symbols/configuration:**  
  - `groups --version | sed 's/^groups/id/; /^$/q' > out` rewrites first token `groups`→`id`, then truncates at first blank line.  
  - `id --version | sed '/^$/q' > exp` captures comparable prefix from `id`.  
  - `compare exp out` checks normalized equivalence.
- **Dependencies:** `tests/init.sh`, `sed`, `compare`, and binaries `groups`/`id` from current build path.
- **Integration role:** Keeps version-output conventions aligned across related utilities, reducing divergence in metadata/help surfaces.
- **Risks covered / remaining:**  
  - Covered: structural consistency of preamble/version block.  
  - Remaining: only checks text up to first blank line; differences after that point are intentionally ignored.
- **Study notes:** The `sed` normalization shows intentional coupling to shared version-format machinery while allowing program-name difference.

