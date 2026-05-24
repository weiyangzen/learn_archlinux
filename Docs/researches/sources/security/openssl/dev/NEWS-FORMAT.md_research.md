# Research: sources/security/openssl/dev/NEWS-FORMAT.md

Source group: `group-026966-e1e85c357e95`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/openssl/dev/NEWS-FORMAT.md`
- **Purpose**: Editorial style guide for `NEWS.md` from OpenSSL 3.2 onward; standardizes release-note structure and phrasing.
- **Important structure/config**:
  - Release-line hierarchy (`OpenSSL x.y` section, newest entries first).
  - Release-entry template: title with date, opener paragraph, ordered optional blocks, trailing advice.
  - Block-specific rules (incompatible changes, features, known issues, docs, bug fixes/mitigations).
  - Formatting conventions: `*` bullets with blank lines, `RFC 9000` spacing, links as references at file end.
- **Dependencies**: No runtime dependency; process dependency on maintainers/authors following this template and cross-file references to `CHANGES.md` and issue tracker links.
- **Integration role**: Serves as policy for contributor/release communication consistency; aligns release notes with blog messaging and severity ordering.
- **Risks**:
  - “Recommendation, not requirement” can lead to inconsistent application.
  - Manual ordering by severity/significance is subjective and may drift.
  - Link-at-end convention requires discipline to avoid stale references.
- **Study notes**:
  - Distinguish sentence style by block (feature bullets typically no trailing period; incompatible-change bullets are full sentences).
  - Security patch opener explicitly includes “most severe CVE” severity, which is important for release comms.

---

### `sources/security/openssl/dev/README.md`
- **Purpose**: Minimal index/descriptor for `dev/` contents intended for OpenSSL developers.
- **Important symbols/config**: None; plain descriptive text.
- **Dependencies**: None directly.
- **Integration role**: Entry-point documentation signaling that this directory mixes infrastructure-bound and practical developer utilities.
- **Risks**:
  - Very sparse; discoverability depends on browsing files rather than guided documentation.
- **Study notes**:
  - Treat as a signpost, not an operational guide; real behavior is in scripts/docs under `dev/`.

---

### `sources/security/openssl/dev/release.sh`
- **Purpose**: End-to-end automation script for OpenSSL release workflows (pre-release/final), including version transitions, tagging, artifacts, signing, upload, and post-release branch state updates.
- **Important symbols/configuration**:
  - CLI modes: `--alpha`, `--beta`, `--final`, `--next-beta`, `--branch`, `--no-upload`, `--no-update`, `--force`, `--reviewer`, `--local-user`.
  - State variables: `next_method`, `next_method2`, `do_branch`, `do_upload`, `do_update`, `force`, `tagkey`, `gpgkey`, `upload_address`.
  - Branch model: source branch (`master`/stable/release), temp branches `OSSL--...`, release branch `openssl-$SERIES`.
  - Release metadata built from sourced version/state helpers (`VERSION`, `SERIES`, `PRE_LABEL`, `RELEASE_DATE`, etc.).
- **Dependencies**:
  - Shell/tools: `git`, `getopt`, `sed`, `grep`, `mkfifo`, `make`, `perl`, `openssl`, `gpg`, `sftp`, `pod2man`, `man`.
  - OpenSSL-local helpers: `dev/release-aux/release-version-fn.sh`, `dev/release-aux/release-state-fn.sh`, `fixup-*-release.pl`, `fixup-*-postrelease.pl`, templates, `util/mktar.sh`, `addrev`.
- **Integration role**:
  - Operates as canonical release orchestrator tying together versioning, source updates, artifact generation/signing, and downstream manual instructions for repo/server branch actions.
  - Encodes branch/tag naming compatibility across pre-3.0 and 3.x conventions (via accepted branch patterns and manual text).
- **Risks / notable issues**:
  - `--no-update` appears ineffective: script sets `do_update=false` but still runs `make update`, `make renumber`, `make update-fips-checksums` unconditionally.
  - End-of-script upload summary checks `if $do_release; then ...` but `do_release` is never defined; likely intended `do_upload`.
  - Uses `git reset ...` and `git checkout -- .` internally in temp clone; safe by design there, but destructive if assumptions fail.
  - Heavy reliance on environment/toolchain and OpenSSL infra access (signing keys, upload host).
- **Study notes**:
  - Lifecycle is two-phase: release commit/tag/artifacts, then post-release state bump commits (plus optional update-branch bump on branching releases).
  - Verbosity is piped through FIFO fd `42` to avoid noisy command output unless requested.
  - Manual (`--manual`) is embedded POD in same file, making script self-documenting but also increasing maintenance coupling between behavior and docs.

