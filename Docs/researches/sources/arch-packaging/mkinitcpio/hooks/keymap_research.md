# Research: sources/arch-packaging/mkinitcpio/hooks/keymap

## Purpose
Loads a keyboard map in initramfs so early console input (notably encryption passphrases) matches user keyboard layout.

## Important Symbols and Config
- `run_hook()`: hook entrypoint.
- Input artifacts:
  - `/keymap.bin` required for load.
  - `/keymap.utf8` flag toggles Unicode mode behavior.
- Mode selection:
  - UTF-8: `kbd_mode -u`, control marker `G`.
  - Non-UTF-8: `kbd_mode -a`, control marker `@`.
- Commands:
  - `kbd_mode ... -C /dev/console`.
  - `printf "\033%%$ctrl" >> /dev/console` to set console translation.
  - `loadkmap < /keymap.bin`.

## Dependencies
- Runtime tools: `kbd_mode`, `loadkmap`, mkinitcpio `msg`.
- Requires keymap assets staged into image by corresponding install logic.

## Integration Role
- Runs during normal hook phase before user input is requested by hooks like `encrypt`.
- Pairs naturally with `consolefont` for usable early tty environment.

## Risks
- Missing `/keymap.bin` is silent no-op; can lead to confusing passphrase entry failures if layout differs.
- Incorrect UTF-8 marker file could set wrong console mode.

## Study Notes
- Compact implementation with clear UTF-8 branch.
- The escape-sequence write to `/dev/console` is low-level but standard in initramfs keyboard setup flows.
