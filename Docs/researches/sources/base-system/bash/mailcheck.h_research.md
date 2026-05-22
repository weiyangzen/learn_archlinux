# Research: sources/base-system/bash/mailcheck.h

## Purpose
Declares mail-check subsystem API exported by `mailcheck.c`.

## Important symbols
- Scheduler/state control: `time_to_check_mail`, `reset_mail_timer`, `reset_mail_files`, `free_mail_files`.
- Path/date initialization: `make_default_mailpath`, `remember_mail_dates`, `init_mail_dates`.
- Notification execution: `check_mail`.

## Dependencies and integration role
Included by shell control flow that decides when to poll mail status and emit interactive notifications.

## Risks and study notes
- Header is intentionally minimal; behavior depends on global shell variables and runtime context in implementation.
