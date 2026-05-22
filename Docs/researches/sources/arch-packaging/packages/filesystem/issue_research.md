# Research: sources/arch-packaging/packages/filesystem/issue

## Purpose
Pre-login banner template shown by getty on virtual terminals.

## Important symbols/config
- Content: `\S{PRETTY_NAME} \r (\l)` using escape expansion.

## Dependencies
- Uses values from OS identity (e.g., `PRETTY_NAME` in `os-release`) and getty escape parsing.

## Integration role
Displays concise distro/kernel/tty context before authentication prompt.

## Risks
- Custom banners may leak unnecessary system details in hardened environments.

## Study notes
- Simple dynamic template, not static literal distro string.
