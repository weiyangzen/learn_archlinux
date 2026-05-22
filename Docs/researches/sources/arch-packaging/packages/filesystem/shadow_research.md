# Research: sources/arch-packaging/packages/filesystem/shadow

## Purpose
Minimal shadow password database seed.

## Important symbols/config
- Entry: `root:*:14871::::::` (`*` indicates locked password hash by default).

## Dependencies
- Used by PAM/authentication and shadow utilities.

## Integration role
Provides secure default root password state until admin sets credentials.

## Risks
- Incorrect permissions/content can break authentication or reduce account security.

## Study notes
- Installed with mode `600` and marked as pacman backup file.
