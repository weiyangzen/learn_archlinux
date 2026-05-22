# Research: sources/arch-packaging/archinstall/archinstall/lib/menu/util.py

## Purpose
Utility functions for common interactive prompts in menu flows: password collection/confirmation, directory path prompting, abort confirmation, and delayed irreversible-action warning.

## Important Symbols / Config
- `get_password(...) -> Password | None`:
  - Uses `Input` helper with password mode.
  - Inline `password_hint` computes `PasswordStrength` and returns `InputInfo` with translated weak/moderate/strong feedback.
  - Supports skip/preset/no-confirmation.
  - Confirmation step re-prompts via validator comparing repeated input against initial plaintext.
- `prompt_dir(...) -> Path | None`:
  - Optional validation callback ensures path is a directory; `must_exist` controls existence requirement.
  - Uses `Input` and maps result types to `Path`/`None`.
- `confirm_abort() -> bool`:
  - Translation-backed yes/no confirmation using `Confirmation` helper.
- `delayed_warning(message: str) -> bool`:
  - Prints warning then short countdown (characters from `"\n5...4...3...2...1\n"`, 0.25s per char).
  - On `KeyboardInterrupt`, runs `confirm_abort` via global `tui.run`; exits process with `sys.exit(1)` when confirmed.

## Dependencies
- Menu helper wrappers: `Confirmation`, `Input`.
- User/password model: `Password`, `PasswordStrength`.
- TUI types/runtime: `InputInfo`, `InputInfoType`, `tui`, `ResultType`.
- i18n: `tr()`.
- Stdlib: `sys`, `time`, `pathlib.Path`.

## Integration Role
Central helper module for sensitive/high-friction prompts reused in installation flows, especially credential input and safe-abort handling for irreversible operations.

## Risks
- Confirmation validator accesses `password._plaintext` (private attribute), coupling to internals of `Password` model.
- `delayed_warning` performs process termination (`sys.exit`) inside utility code, which can surprise callers and complicate testability.
- Countdown timing is per character, not per number step, so total delay differs from comment intent.

## Study Notes
- Uses immediate inline callbacks to keep prompt logic close to usage site.
- Skip semantics are deliberately permissive in several branches when `allow_skip=True`.
