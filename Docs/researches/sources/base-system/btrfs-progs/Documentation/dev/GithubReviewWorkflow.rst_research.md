# Research: sources/base-system/btrfs-progs/Documentation/dev/GithubReviewWorkflow.rst

## Purpose
Defines practical pull-request review flow in GitHub for `btrfs-progs`, including reviewer and submitter responsibilities.

## Important symbols/config
- Target branch preference: `devel` (with caveat about `master`).
- Merge strategy expectation: rebase-and-merge.
- Review states: approve vs changes requested.
- Checklist: milestone assignment, post-merge branch verification, careful follow-up fixes.

## Dependencies
- Depends on GitHub PR UI concepts (file comments, review submission, resolved/unresolved threads).
- Complements mailing-list based contribution practices documented elsewhere.

## Integration role
Bridges formal mailing-list culture with web-based contribution flow for teams using GitHub-hosted review.

## Risks
- Platform workflow details can change over time.
- Ambiguity between mailing-list and PR-first expectations may confuse new contributors.

## Study notes
- Most critical operational point: comments are not visible to submitter until review is submitted.
