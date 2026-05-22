# Research: sources/arch-packaging/aurweb/test/test_votereminder.py

## Purpose
Integration tests for vote reminder email script, ensuring notifications target PM users with active proposals nearing expiry.

## Important symbols/config
- Helpers: `create_vote`, `create_user`, `email_pieces` subject/body factory.
- Fixture `voteinfo` sets `End` into reminder window using `votereminder.range_start` config.
- `test_vote_reminders`: all PMs without votes receive reminders.
- `test_vote_reminders_only_unvoted`: users with existing `Vote` records are excluded.

## Dependencies
- `aurweb.scripts.votereminder.main`.
- Email harness (`Email`) for output assertions.
- Models: `User`, `Vote`, `VoteInfo`.

## Integration role
Protects communication workflow for governance participation reminders.

## Risks and gaps
- Assumes fixed email wording and link format (sensitive to template text changes).
- Focuses on PM account type only.

## Study notes
- Good reference for expected reminder message content and recipient filtering logic.
