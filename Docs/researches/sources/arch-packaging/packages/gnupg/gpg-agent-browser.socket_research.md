# Research: sources/arch-packaging/packages/gnupg/gpg-agent-browser.socket

## Purpose
Socket exposing browser-access gpg-agent channel in default user instance.

## Important Symbols/Config
- `ListenStream=%t/gnupg/S.gpg-agent.browser`
- `FileDescriptorName=browser`
- `Service=gpg-agent.service`

## Dependencies
- Base gpg-agent service.

## Integration Role
Dedicated endpoint for restricted browser integration use-cases.

## Risks
- Misconfiguration could broaden access surface if permissions/path altered.

## Study Notes
- Kept separate from standard socket for principle-of-least-privilege segmentation.
