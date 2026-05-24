# Research: sources/base-system/shadow/tests/usertools/usermod/36_usermod_move_homedir_existing_dir/data/usermod.err

Source group: `group-008157-d27a4a5fc4b2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/usermod/36_usermod_move_homedir_existing_dir/data/home_ls-a`

- **Purpose**
  - Fixture snapshot of `ls -a`-style state for `/home/foo` before/around `usermod` home-move behavior.
- **Important symbols / configuration**
  - Entry `foo:foo /home/foo/toto` shows user-owned file content exists in source home.
  - `.` is owned by `foo:foo`; `..` is `root:root`, matching normal parent ownership semantics.
- **Dependencies**
  - Depends on test harness interpreting this as expected directory listing text.
  - Coupled to username `foo` and source home path `/home/foo`.
- **Integration role**
  - Provides baseline evidence that source homedir is populated and user-owned prior to attempted move.
- **Risks**
  - Text fixtures are brittle to formatting differences (`ls` output style, quoting/backticks).
  - Ownership/path assumptions can break if harness locale/output normalization changes.
- **Study notes**
  - Key assertion signal is presence of user-owned payload file (`toto`) and expected ownership split (`.` vs `..`).

---

### FILE: `sources/base-system/shadow/tests/usertools/usermod/36_usermod_move_homedir_existing_dir/data/home_ls-a2`

- **Purpose**
  - Fixture snapshot of `ls -a`-style state for destination path `/home/foo2`.
- **Important symbols / configuration**
  - Only `.` and `..` entries, both `root:root`; no migrated user content shown.
- **Dependencies**
  - Depends on test setup where `/home/foo2` pre-exists.
- **Integration role**
  - Supports expected failure path: destination exists, so move should not proceed/populate destination.
- **Risks**
  - Minimal-content fixture may miss regressions where partial files are created unless other checks exist.
- **Study notes**
  - Empty-ish destination listing is consistent with “existing directory blocks move” scenario.

---

### FILE: `sources/base-system/shadow/tests/usertools/usermod/36_usermod_move_homedir_existing_dir/data/passwd`

- **Purpose**
  - `/etc/passwd` fixture for this test case.
- **Important symbols / configuration**
  - Target account line: `foo:x:1000:1000::/home/foo2:/bin/false`.
  - Home directory for `foo` is `/home/foo2` in this snapshot, indicating attempted/declared new home target.
- **Dependencies**
  - Consumed by test harness and shadow tooling parsing passwd-format fields.
  - Interacts with homedir fixtures (`/home/foo`, `/home/foo2`) and expected `usermod` stderr.
- **Integration role**
  - Encodes account state used to validate `usermod` behavior when target homedir already exists.
- **Risks**
  - If fixture represents post-action state, ordering assumptions in test logic must be precise.
  - Full passwd file includes many system users; unrelated changes can create noisy diffs.
- **Study notes**
  - Focus on `foo` line; remaining users are mostly ambient realism for parser/system compatibility.

---

### FILE: `sources/base-system/shadow/tests/usertools/usermod/36_usermod_move_homedir_existing_dir/data/usermod.err`

- **Purpose**
  - Expected stderr output from `usermod` in this failure scenario.
- **Important symbols / configuration**
  - Exact message: `usermod: directory /home/foo2 exists`.
- **Dependencies**
  - Tied to specific `usermod` error wording and path interpolation.
- **Integration role**
  - Primary oracle for command failure reason in this test: reject move to pre-existing directory.
- **Risks**
  - Highly sensitive to upstream wording/punctuation changes in shadow; can cause false negatives.
- **Study notes**
  - This fixture confirms semantic failure cause, not just non-zero exit status.

