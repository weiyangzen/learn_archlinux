# Research: sources/security/gnupg/build-aux/git-hooks/commit-msg

Source group: `group-026427-07d73391fbb5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/security/gnupg/build-aux/git-hooks/commit-msg`

### Purpose
Perl `commit-msg` Git hook that validates commit message format before commit finalization. It is intended for local hook installation (`~/.git/hooks/commit-msg`) and enforces a ChangeLog-friendly style.

### Important symbols / configuration
- `my $editor = $ENV{EDITOR} || 'vi';`
  - Editor fallback for potential re-edit flow (currently unused due to early `exit 1`).
- `$ENV{PATH} = '/bin:/usr/bin';`
  - Restricts command lookup for predictable execution.
- `check_msg($log_file, \@line)`
  - Core validator; reads message file and returns `''` on success or error text on failure.
- Validation rules in `check_msg`:
  - Message must exist (`@line != 0`).
  - First line length must be `> 8`.
  - First line cannot start with `*` or `#`.
  - Second line must be blank (if present).
  - Non-comment lines must be `<= 72` chars (until scissors marker).
  - Stops checking at marker:
    - `# ------------------------ >8 ------------------------`
- `rewrite` / `re_edit`
  - Support for writing diagnostic into message and reopening editor exists but is commented out in main loop.

### Dependencies
- Runtime: Perl with `strict` and `warnings`.
- External tool: `sh -c "$editor $log_file"` in `re_edit`.
- Execution context: Git hook calling with exactly one arg (commit message file).

### Integration role
Located under GnuPG `build-aux/git-hooks`, this is repository tooling for developer workflow hygiene, not product/runtime code. It enforces commit discipline likely aligned with downstream ChangeLog import or style conventions.

### Risks / edge cases
- Current control flow always `warn` + `exit 1` on failure; interactive repair path is disabled.
- Length check ignores lines beginning with `#`, assuming Git comment semantics; nonstandard commit templates may interact unexpectedly.
- Uses raw shell interpolation in `re_edit` (`"$editor $log_file"`), which would be shell-sensitive if that path were re-enabled.
- Strict single-argument expectation (`@ARGV == 1 or die;`) can fail hard in atypical invocations.

### Study notes
- This hook is intentionally stricter than common Git defaults (blank second line + 72-char wrapping).
- The commented “don’t filter comments/blanks” note indicates deliberate trust in Git’s own cleanup behavior.
- The disabled rewrite/re-edit path suggests historical UX change: fail-fast currently preferred over guided correction.

