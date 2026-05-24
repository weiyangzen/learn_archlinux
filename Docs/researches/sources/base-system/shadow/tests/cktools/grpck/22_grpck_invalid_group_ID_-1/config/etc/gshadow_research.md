# Research: sources/base-system/shadow/tests/cktools/grpck/22_grpck_invalid_group_ID_-1/config/etc/gshadow

Source group: `group-004898-c12761dcf71a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `config/etc/group`
- **Purpose**: Primary fixture for this test case; injects an invalid group numeric ID for `grpck` validation.
- **Key symbols/config**:
  - Standard system groups with expected non-negative GIDs.
  - Deliberate fault: `foo:x:-1:` (negative GID).
  - `foo` exists as a group name in both `group` and `gshadow`, so the targeted error is numeric GID validity, not missing-name sync.
- **Dependencies**:
  - Parsed by `grpck` as the authoritative group database.
  - Cross-checked against `gshadow` by group name.
  - Indirectly related to `passwd` user primary GIDs, though this case is centered on group-field validity.
- **Integration role**: Core trigger for scenario `22_grpck_invalid_group_ID_-1`; all other files mostly keep consistency to isolate this one defect.
- **Risks**:
  - Signed/unsigned parsing bugs may incorrectly accept `-1`.
  - Error-path ambiguity if tool reports generic corruption instead of specific invalid GID.
- **Study notes**:
  - Confirm expected diagnostic references `foo` and invalid GID syntax/range.
  - Check whether tool exits non-zero and whether it proposes or applies repair behavior.

## `config/etc/gshadow`
- **Purpose**: Companion secure group database, kept mostly aligned with `group` names.
- **Key symbols/config**:
  - Contains `foo:*::` so name presence matches the faulty `group` entry.
  - Most entries use locked password marker `*`; some use `x` (`crontab`, `Debian-exim`), reflecting varied realistic fixtures.
- **Dependencies**:
  - `grpck` compares `group` and `gshadow` membership/name consistency.
- **Integration role**: Prevents false positives from missing `foo` in `gshadow`; keeps test focused on numeric GID error in `group`.
- **Risks**:
  - If `grpck` prioritizes file-sync issues, this file design reduces that interference.
- **Study notes**:
  - Verify no extra mismatch diagnostics are emitted; expected primary failure should remain invalid GID in `group`.

## `config/etc/passwd`
- **Purpose**: User account fixture for environment realism and potential cross-checks.
- **Key symbols/config**:
  - `foo:x:1000:1000:::/bin/false` user exists, but no `group` entry with GID `1000`.
  - Many service accounts map to existing system GIDs.
- **Dependencies**:
  - `grpck` mainly targets group files, but account/group relationships can affect broader checker behavior in some tools.
- **Integration role**: Provides a near-normal `/etc` state while leaving the intentional `group` defect isolated.
- **Risks**:
  - Potential secondary warning in tools that validate user primary-group existence; could add noise depending on test harness expectations.
- **Study notes**:
  - If harness expects only one failure, confirm whether missing GID `1000` mapping is ignored in this specific `grpck` mode.

## `config/etc/shadow`
- **Purpose**: Password-shadow fixture for account completeness.
- **Key symbols/config**:
  - Includes `foo` and standard users; locked service accounts (`*`/`!`) are typical test data.
  - No fields here are directly tied to group ID parsing.
- **Dependencies**:
  - Paired with `passwd` for account consistency in a full `/etc` dataset.
- **Integration role**: Background realism; unlikely to be the direct source of this test’s expected failure.
- **Risks**:
  - Minimal for this scenario; mostly prevents unrelated “missing shadow entry” noise.
- **Study notes**:
  - Treat as support fixture; focus assertions on `group`/`gshadow` handling unless harness indicates broader account checks.

