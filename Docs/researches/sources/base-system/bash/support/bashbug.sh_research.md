# Research: sources/base-system/bash/support/bashbug.sh

## Purpose
Generated bug-report helper script that opens an editor with a template and mails report to correct address based on release status.

## Important symbols/config
- Build-time placeholders already concretized as `!MACHINE!`, `!RELEASE!`, etc. in this copy.
- Core vars: `RELSTATUS`, `BUGBASH`, `BUGADDR`, `TEMPDIR`, `TEMPFILE1/2`, `EDITOR`, `RMAIL`, `SMARGS`.
- CLI: `--help`, `--version`, optional explicit destination email.
- Flow:
  - Secure tempdir creation (`umask 077`, `mkdir`).
  - Determine bug address (`chet@cwru.edu` for test statuses; otherwise `bug-bash@gnu.org`).
  - Populate report template with machine/build/version metadata.
  - Enforce non-default subject prompt.
  - Confirm send; fallback append to `$HOME/dead.bashbug` on mail failure.

## Dependencies
- External tools: `uname`, `grep`, `sed`, `cmp`, `sendmail` or `rmail`, chosen editor.
- Environment vars: `TMPDIR`, `EDITOR`, `LOGNAME`, `HOME`.

## Integration role
Operational support tool for maintainers/users; not part of shell execution path, but part of QA/feedback loop.

## Risks
- Uses `TEMPDIR=$TMPDIR/bbug.$$` (predictable component) though protected by mode 0700 directory creation.
- Mail transport assumptions (`/usr/lib/sendmail` etc.) may fail on modern systems; fallback exists.
- Script contains concrete maintainer/testing addresses that can age.

## Study notes
- Compare with `.in` template for authoritative configurable source.
- Useful reference for packaging post-configure generated scripts.
