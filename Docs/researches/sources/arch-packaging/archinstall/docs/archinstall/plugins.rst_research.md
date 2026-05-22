# Research: sources/arch-packaging/archinstall/docs/archinstall/plugins.rst

## Purpose
Documents the plugin model for `archinstall`, including two loading strategies (`--plugin` argument and Python entry-point discovery), and explains hook-style behavior where plugin functions can intercept/transform installer operations.

## Important Symbols / Config
- ReST target: `.. _archinstall.Plugins:` for internal doc linking.
- CLI config path: `--plugin` (explicit local/remote path) and persistence through `--conf` state for reruns.
- Entry-point group: `archinstall.plugin` for discovery-based loading.
- Hook naming convention: `on_*` callbacks (example: `on_pacstrap`) discovered dynamically by core routines.
- Behavioral example: `archinstall.Pacman().strap([...])` checks plugin for `on_pacstrap` and can replace package list with plugin result.
- External references:
  - Python packaging entry points spec.
  - `importlib.metadata.entry_points` docs.
  - Source search guidance for `plugin.on_` call sites.

## Dependencies
- Runtime plugin loader in `archinstall` core (`archinstall/lib/plugins.py` and hook invocation points across modules).
- Python packaging metadata for installed distributions exposing `archinstall.plugin` entry points.
- CLI argument/config handling to persist plugin path and reload on rerun.

## Integration Role
Provides operator/developer guidance for extending installer behavior without patching core code. It connects CLI UX, persistent configuration, and runtime hook dispatch semantics used by package/bootstrap workflows.

## Risks
- Documentation explicitly notes sparse coverage; unsupported/undocumented hooks can cause trial-and-error integration.
- Dynamic hook replacement of inputs (e.g., package list) can create non-obvious side effects and reproducibility issues.
- `--plugin` path reliance can be cumbersome and fragile in automated environments unless path distribution is managed.
- Remote/local plugin loading raises trust and supply-chain concerns if provenance controls are weak.

## Study Notes
- Build and maintain a canonical hook inventory from code (`on_*` call sites) to reduce ambiguity.
- Document hook contracts: expected args, return types, error handling, and idempotency expectations.
- Add security guidance for plugin sourcing, pinning, and validation in custom ISO/toolchain pipelines.
- Consider examples for both entry-point packaging and direct `--plugin` usage with reproducible test cases.
