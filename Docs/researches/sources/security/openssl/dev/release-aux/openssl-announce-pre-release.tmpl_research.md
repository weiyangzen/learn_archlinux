# Research: sources/security/openssl/dev/release-aux/openssl-announce-pre-release.tmpl

Source group: `group-026967-e849a6b94ef5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/openssl/dev/release-aux/README.md`
- **Purpose**: Index of release helper assets used by `dev/release.sh`; defines responsibility split between state transitions, version I/O/update, announcement templates, and per-file fixup scripts.
- **Important symbols/config**: Names the core scripts (`release-state-fn.sh`, `release-version-fn.sh`), template files, and `fixup-*-release.pl` / `fixup-*-postrelease.pl` conventions.
- **Dependencies**: Implicit dependency on `dev/release.sh` orchestration and expected environment variables passed into fixup scripts.
- **Integration role**: Serves as operational map for release pipeline internals.
- **Risks**: Doc can drift from actual script behavior; no machine-checked linkage.
- **Study notes**: Treat this as the entrypoint for understanding release automation layering before reading implementation scripts.

### `sources/security/openssl/dev/release-aux/fix-title.pl`
- **Purpose**: Rewrites underline lines (`==========`) to match the length/indentation of the previous line, likely for heading formatting normalization.
- **Important symbols/config**: Uses `BEGIN { my $prev }`, pattern `m|==========|`, and substitution creating `'=' x length($2)`.
- **Dependencies**: Perl line-processing mode (usually via `-p`/`-pi` by caller); depends on input ordering (needs previous line).
- **Integration role**: Small formatting helper for release-doc touchups.
- **Risks**: Only targets lines containing `==========`; may miss other heading styles; behavior is stateful across lines.
- **Study notes**: Verify caller invocation flags and target files to understand exact scope.

### `sources/security/openssl/dev/release-aux/fixup-CHANGES.md-postrelease.pl`
- **Purpose**: After a release, rewrites top `CHANGES.md` “between … [xx XXX xxxx]” section into a new empty development section and archives previous section date.
- **Important symbols/config**: Env vars `RELEASE`, `RELEASE_TEXT`, `PREV_RELEASE_DATE`, `PREV_RELEASE_TEXT`; single-application guard `our $count = 1`; prerelease skip for `alpha|beta`.
- **Dependencies**: Perl `-pi` in-place editing, exact heading regex format, release env from orchestrator.
- **Integration role**: Initializes next development cycle notes immediately post-release.
- **Risks**: Regex is strict; format drift in `CHANGES.md` breaks rewrite silently. Placeholder date fallback (`xx XXX xxxx`) may leak if env missing.
- **Study notes**: Confirm release pipeline sets `PREV_RELEASE_*` consistently, especially when no override text is supplied.

### `sources/security/openssl/dev/release-aux/fixup-CHANGES.md-release.pl`
- **Purpose**: During release, stamps the first top pending `CHANGES.md` heading with concrete release text/date.
- **Important symbols/config**: Env vars `RELEASE_TEXT`, `RELEASE_DATE`; one-shot replacement via `$count-- > 0`; preserves trailing content via Perl special `$'`.
- **Dependencies**: Input heading must match `^### Changes between ... [xx XXX xxxx]`.
- **Integration role**: Converts placeholder heading into finalized release record.
- **Risks**: Reliance on `$'` (post-match) and strict heading syntax; only first match updated.
- **Study notes**: Check whether downstream linting enforces heading format to keep this robust.

### `sources/security/openssl/dev/release-aux/fixup-NEWS.md-postrelease.pl`
- **Purpose**: Post-release reset of top `NEWS.md` section to a fresh “under development” block, moving the prior block to dated history.
- **Important symbols/config**: Env vars `RELEASE`, `RELEASE_TEXT`, `PREV_RELEASE_DATE` (default `under development`), `PREV_RELEASE_TEXT`; prerelease skip logic.
- **Dependencies**: Perl in-place edit; exact NEWS heading pattern.
- **Integration role**: Keeps NEWS front matter ready for new cycle while preserving previous release context.
- **Risks**: Strict regex coupling to markdown heading text; placeholder/defaults can produce misleading output if env is incomplete.
- **Study notes**: Compare behavior with `CHANGES` fixup; both share similar two-block rewrite pattern but different placeholders.

### `sources/security/openssl/dev/release-aux/fixup-NEWS.md-release.pl`
- **Purpose**: Replaces first “under development” NEWS heading with release-specific label/date.
- **Important symbols/config**: Env `RELEASE`, `RELEASE_TEXT`, `RELEASE_DATE`; maps prerelease (`alpha|beta`) date to literal `in pre-release`.
- **Dependencies**: Perl `-p`, heading regex `Major changes between OpenSSL ... [under development]`.
- **Integration role**: Finalizes NEWS heading for released/pre-released artifacts.
- **Risks**: Hardcoded prerelease date phrase may be semantically surprising; only first matching heading updated.
- **Study notes**: Date label policy differs between final vs prerelease; worth checking against public release communication norms.

### `sources/security/openssl/dev/release-aux/openssl-announce-pre-release.tmpl`
- **Purpose**: Template for prerelease announcement emails/messages.
- **Important symbols/config**: Placeholders `$release_text`, `$series`, `$label`, `$tarfile`, `$length`, `$sha1hash`, `$sha256hash`.
- **Dependencies**: A template renderer in release tooling that substitutes shell-style variables; availability of generated tarball metadata.
- **Integration role**: Standardized external communication for alpha/beta/testing drops.
- **Risks**: Contains FTP links and `docs.openssl.org/master` migration URL; stale URLs/wording can persist if not reviewed.
- **Study notes**: Compare with final-release template to understand messaging deltas (testing-only warning, issue reporting guidance).

### `sources/security/openssl/dev/release-aux/openssl-announce-release.tmpl`
- **Purpose**: Template for final release announcements.
- **Important symbols/config**: `$release`, `$series`, tarball/checksum placeholders; release notes URL pattern `news/openssl-$series-notes.html`.
- **Dependencies**: Same rendering/metadata path as prerelease template.
- **Integration role**: Public final-release communication artifact generated by release process.
- **Risks**: URL patterns assume stable site structure; SHA1 still listed (legacy compatibility vs modern preference).
- **Study notes**: Verify template variables align with those produced by `dev/release.sh` to avoid unsubstituted tokens.

### `sources/security/openssl/dev/release-aux/release-state-fn.sh`
- **Purpose**: Core state machine driving release transitions (dev/alpha/beta/final/minor/default) and release-date toggling.
- **Important symbols/config**: Function `next_release_state(next)`; state key `before="$PRE_LABEL$TYPE"`; transitions via `case "$before+$next"`; invokes `fixup_version`; uses `RELEASE_DATE`, `PATCH`, `TYPE`, `PRE_LABEL`, `PRE_NUM`; debug through `$DEBUG`.
- **Dependencies**: POSIX shell, `date`, external `fixup_version()` (from version module), preloaded version vars.
- **Integration role**: “Policy engine” for permissible transitions and error guards in `dev/release.sh`.
- **Risks**: Transition logic encoded as string-pattern matrix is compact but easy to regress; hard exits (`exit 1`) couple function to script lifecycle; branch policy (`PATCH=0` disallow default release) is strict and may surprise.
- **Study notes**: Build a transition table from case arms for auditability; test edge paths like `alpha+beta`, `*+minor`, and implicit retry loops (`alpha*+` / `beta*+`).

### `sources/security/openssl/dev/release-aux/release-version-fn.sh`
- **Purpose**: Version data adapter for OpenSSL 3.x+: read from `VERSION.dat`, mutate counters/labels, write back normalized data.
- **Important symbols/config**:
  - `get_version()`: `git cat-file blob HEAD:VERSION.dat`, derives `VERSION`, `SERIES`, `TYPE`, `PRE_LABEL`, `PRE_NUM` from `PRE_RELEASE_TAG`.
  - `fixup_version(mode)`: updates `PATCH`/`MINOR`, prerelease label/counter for `alpha|beta|final|""|minor`.
  - `set_version()`: reassembles `PRE_RELEASE_TAG`, writes `VERSION.dat` with `RELEASE_DATE`, `SHLIB_VERSION`, etc.
- **Dependencies**: `git`, `sed -E`, `expr`, writable `$SOURCEDIR`; expects caller-managed globals (`BUILD_METADATA`, `RELEASE_DATE`, `SHLIB_VERSION`).
- **Integration role**: Data/model layer under `release-state-fn.sh` state transitions.
- **Risks**: Reads version from `HEAD` blob (not working tree), which may ignore unstaged edits by design; global mutable vars increase coupling; regex parsing assumes limited prerelease tag grammar.
- **Study notes**: Validate whether `HEAD` read is intentional for reproducibility; map interactions with `next_release_state()` to ensure counter increments occur only in intended `TYPE=dev` phases.

