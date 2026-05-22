# Research: sources/base-system/bash/examples/startup-files/Bash_profile

## Purpose
Sample login-shell initializer (Brian Fox variant). It sets minimal login-shell state and then delegates most setup to a per-user or canonical bashrc file.

## Important Symbols and Config
- `default_dir=/usr/local/lib/`: fallback location for canonical startup files.
- Interactive guard: `if [ -n "$PS1" ]; then ... fi`.
- Prompt: `PS1='\u@\h(\#)\$ '` (user, host, command number).
- `IGNOREEOF=3`: requires multiple Ctrl-D presses to exit.
- `LOGIN_SHELL=true`: marker used by `Bashrc.bfox` to choose prompt behavior.
- Startup chain:
- source `~/.bashrc` if present;
- else source `${default_dir}Bashrc`.

## Dependencies
- Depends on sourced file existence: `~/.bashrc` or `/usr/local/lib/Bashrc`.
- Uses only shell builtins (`[`, variable assignment, `.`).

## Integration Role
Acts as the login entrypoint and hands off to runtime shell initialization. It links login-only preferences (prompt/EOF behavior) with shared interactive behavior defined in bashrc-style files.

## Risks and Caveats
- Hardcoded fallback path may not match modern distributions.
- Setting `LOGIN_SHELL=true` is convention-based; other scripts must honor it.
- `PS1`-based interactivity check is heuristic and can be bypassed/mis-set in unusual environments.

## Study Notes
- Shows canonical split: `profile` for login bootstrap, `bashrc` for interactive behavior.
- Demonstrates how early bash examples coordinated prompt behavior across profile/bashrc layers.
