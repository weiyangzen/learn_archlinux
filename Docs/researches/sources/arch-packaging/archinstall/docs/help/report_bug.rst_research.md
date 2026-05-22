# Research: sources/arch-packaging/archinstall/docs/help/report_bug.rst

## Purpose
This page defines the preferred bug-report/help-report channel for `archinstall` and standardizes what diagnostic logs should be shared, with explicit sensitivity guidance.

## Important Symbols / Config
- RST anchor: `.. _help.issues:`.
- Primary issue tracker URL: `https://github.com/archlinux/archinstall/issues`.
- Log sharing workflow:
  - Preferred file: `/var/log/archinstall/install.log`.
  - Convenience command: `archinstall share-log` (uploads to paste.rs).
- Additional diagnostic files documented:
  - `user_configuration.json`
  - `user_credentials.json`
  - `user_disk_layouts.json`
  - `install.log`
  - `cmd_history.txt`
  - `cmd_output.txt`

## Dependencies
- Depends on GitHub Issues as central async triage system.
- Depends on archinstall runtime log generation under `/var/log/archinstall/`.
- Depends on external paste service availability (`paste.rs`) for quick sharing.

## Integration Role
- Core support process documentation in `docs/help/`, complementary to Discord quick-help and known-issues triage.
- Establishes safe-reporting baseline for maintainers and users, reducing back-and-forth during incident analysis.

## Risks
- Users may accidentally disclose secrets by sharing files other than `install.log`.
- External paste service reliance can create availability/privacy concerns.
- If log schema/paths change in archinstall, this page can become partially inaccurate.

## Study Notes
- Security posture is explicit: only `install.log` is claimed sanitized for public posting.
- The page is pragmatic and process-first; it optimizes issue quality and response time rather than deep technical troubleshooting.
