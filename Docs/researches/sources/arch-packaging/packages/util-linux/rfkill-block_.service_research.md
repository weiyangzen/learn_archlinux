# Research: sources/arch-packaging/packages/util-linux/rfkill-block_.service

## Purpose
Templated systemd oneshot service to block RF devices via `rfkill`.

## Important Symbols / Config
- Unit description template uses `%I` instance token.
- Ordering: `After=rfkill-unblock@all.service`.
- Action: `ExecStart=/usr/bin/rfkill block %I`.
- Install target: `multi-user.target`.

## Dependencies
- Requires `rfkill` binary (provided by util-linux package output).
- Paired operationally with `rfkill-unblock@.service`.

## Integration Role
Provides systemd-manageable RF state transitions (e.g., specific interface or `all`) from boot/automation.

## Risks
- Cross-ordering with unblock service could create sequencing surprises if both are enabled.
- Instance naming mistakes can cause no-op or unintended device targeting.

## Study Notes
- Works with udev/group permission setup but runs as systemd unit (typically privileged context).
