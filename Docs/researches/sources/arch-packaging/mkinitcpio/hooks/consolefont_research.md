# Research: sources/arch-packaging/mkinitcpio/hooks/consolefont

## Purpose
Implements an initramfs runtime hook that loads a pre-bundled console font early in boot so prompt/output readability is correct before root filesystem handoff.

## Important Symbols and Config
- `run_hook()`: entrypoint executed by mkinitcpio hook framework.
- Font probes:
  - `/consolefont.psfu` preferred.
  - `/consolefont.psf` fallback.
- Console operation:
  - `setfont -C /dev/console <font>` applies the font.
  - `echo -en "a\010 \010"` forces visible console refresh behavior in `ash` context.
- Logging helpers: `msg -n`, `msg`.

## Dependencies
- Runtime commands: `setfont`, shell builtins, mkinitcpio-provided `msg` function.
- Artifacts produced by corresponding install hook or image build process: `consolefont.psfu/psf` in initramfs root.

## Integration Role
- Participates in normal `run_hook` phase.
- Mostly independent; cooperates with `keymap` and other user-input hooks by ensuring readable/expected tty presentation during passphrase prompts.

## Risks
- Missing font files produce warning-only path; no hard boot failure.
- If `setfont` is absent/broken in image, console appearance degrades but boot can continue.
- The control-character console poke is fragile for unusual consoles, though common in early userspace.

## Study Notes
- This hook is intentionally minimal and defensive.
- It demonstrates mkinitcpio convention: check for packaged artifact, apply, log status, avoid hard-stop unless essential.
