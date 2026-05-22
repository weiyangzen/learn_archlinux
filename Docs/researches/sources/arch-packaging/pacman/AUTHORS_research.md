# Research: sources/arch-packaging/pacman/AUTHORS

## Purpose
Declares how to obtain contributor listings.

## Important Symbols / Config
- Single directive: `Use git shortlog -s for a list of contributors.`

## Dependencies
- Git history availability.

## Integration Role
Avoids static, quickly stale contributor lists in favor of generated provenance.

## Risks
- Requires full history; shallow clones can under-report contributors.

## Study Notes
- Very intentional minimalism; attribution policy is delegated to VCS metadata.
