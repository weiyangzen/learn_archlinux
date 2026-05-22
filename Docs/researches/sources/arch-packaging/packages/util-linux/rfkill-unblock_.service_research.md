# Research: sources/arch-packaging/packages/util-linux/rfkill-unblock_.service

## Purpose
Templated systemd oneshot service to unblock RF devices via `rfkill`.

## Important Symbols / Config
- Description uses `%I` instance identifier.
- Ordering: `After=rfkill-block@all.service`.
- Action: `ExecStart=/usr/bin/rfkill unblock %I`.
- Install target: `multi-user.target`.

## Dependencies
- Requires `/usr/bin/rfkill` from util-linux package.
- Complementary to `rfkill-block@.service`.

## Integration Role
Supports declarative re-enable of radios through systemd instance units.

## Risks
- Enabling both block/unblock unit instances without clear intent can create conflicting boot behavior.
- Incorrect instance values reduce predictability of RF state.

## Study Notes
- Together with block unit forms a small control plane for RF policy automation.
