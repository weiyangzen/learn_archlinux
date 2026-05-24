# Research: sources/desktop/gnome-shell/tools/eslint.config.js

Source group: `group-010361-eb17dd2c5634`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gnome-shell/tools/eslint.config.js`

- **Purpose**: Flat ESLint config for GNOME Shell JS tooling; composes shared GNOME presets with project-specific overrides and file-scope rules.
- **Important symbols/config**:
  - `defineConfig([...])` aggregates multiple config blocks.
  - Base presets: `gnome.configs.recommended`, `gnome.configs.jsdoc`.
  - Global ignore set excludes build/docs/man/C subprojects and most non-linted trees.
  - Rule customizations include strict returns/const usage, smart `eqeqeq`, spacing, callback style, and JSDoc policy.
  - File-targeted blocks:
    - `js/**`, `tests/shell/**`: GNOME i18n globals (`_`, `C_`, `N_`, `ngettext`) and `global`.
    - `tests/unit/**`: disables JSDoc requirement, enables `globals.jasmine`.
    - `subprojects/extensions-app/js/**`: subset i18n globals.
    - `tmp.*/*.js`: disables context-sensitive rules for doc snippets.
- **Dependencies**: `@eslint/config-helpers`, `globals`, `eslint-config-gnome` (plus transitive ESLint/JSDoc plugin stack).
- **Integration role**: Central lint policy consumed by `ci-run-eslint` from `tools/package.json`/`run-eslint.sh`, ensuring consistent checks across shell JS and test code.
- **Risks**:
  - Broad ignores (`src`, extension dirs, subprojects) can hide lint regressions in significant code.
  - `camelcase` with `properties: 'never'` may permit inconsistent external-style property naming internally.
  - Relaxed tmp-snippet rules can mask real issues if file patterns overlap unintended files.
- **Study notes**: Priority for deeper review is mapping ignored paths vs actual ownership boundaries and validating whether `js/portalHelper/*` and `js/extensions/*` are intentionally lint-exempt long-term.

## FILE: `sources/desktop/gnome-shell/tools/package-lock.json`

- **Purpose**: Reproducible dependency lock for `gnome-shell-dev-scripts` tooling workspace (npm lockfile v3).
- **Important symbols/config**:
  - Root package is private tooling module (`name/version/license`).
  - Pins Git dependencies by commit:
    - `ci-run-eslint#f94b...`
    - `eslint-config-gnome#c479...`
  - Pins `eslint` ecosystem around `9.38.0` and `eslint-formatter-junit@9.0.1`.
  - Includes integrity hashes and engine constraints for each package.
- **Dependencies**:
  - Core stack: `eslint`, `eslint-plugin-jsdoc`, config helpers, formatter.
  - Runtime requirements trend to modern Node (`>=18.18`, some packages require `>=20` via `commander`).
  - Mixed source origins: npm registry plus GNOME GitLab git URLs.
- **Integration role**: Stabilizes CI/local lint behavior so `run-eslint.sh` + `npm run lint` execute against deterministic versions.
- **Risks**:
  - Git URL dependencies can break if upstream repo/commit availability changes.
  - Node engine constraints may fail on older distro toolchains.
  - Large transitive graph increases supply-chain and maintenance surface.
- **Study notes**: Verify repo CI image Node version compatibility and whether lock refresh cadence is documented for security updates.

## FILE: `sources/desktop/gnome-shell/tools/package.json`

- **Purpose**: Minimal npm manifest for GNOME Shell dev lint scripts.
- **Important symbols/config**:
  - `"type": "module"` enables ESM config/import style.
  - `"private": true` prevents accidental publish.
  - `scripts.lint`: `cd .. && ci-run-eslint` runs lint from project root context.
  - Direct deps mirror lockfile root set (2 git deps + junit formatter).
- **Dependencies**: `ci-run-eslint`, `eslint-config-gnome`, `eslint-formatter-junit`.
- **Integration role**: Entry point for `npm run lint` invoked by `tools/run-eslint.sh`; provides lint command abstraction for developers and CI.
- **Risks**:
  - No version ranges for git deps (fixed commits) means manual updates required.
  - `cd ..` assumption ties script to current directory layout.
- **Study notes**: Confirm whether additional scripts (format/check subsets) are intentionally omitted in favor of centralized `ci-run-eslint`.

## FILE: `sources/desktop/gnome-shell/tools/run-eslint.sh`

- **Purpose**: Bootstrap-and-run wrapper for linting without requiring preinstalled local `node_modules`.
- **Important symbols/config**:
  - `srcdir=$(dirname -- "$0")`, then `cd $srcdir`.
  - Installs deps lazily with `npm clean-install` when `node_modules` is absent.
  - Creates `../node_modules` symlink to tool-local modules so root-level imports resolve.
  - Executes `npm run lint -- "$@"` forwarding caller args.
- **Dependencies**: POSIX shell, npm, filesystem symlink support, package manifest/lock.
- **Integration role**: Convenience bridge between repository root tooling expectations and `tools/` npm workspace.
- **Risks**:
  - Unquoted variables (`cd $srcdir`, `ln -s $srcdir/node_modules ...`) can misbehave with spaces/special chars.
  - Symlink strategy may conflict with existing root `node_modules` management.
  - First-run network/install step can fail in offline or restricted environments.
- **Study notes**: Check whether quoting hardening is needed and whether symlink lifecycle/cleanup is documented.

## FILE: `sources/desktop/gnome-shell/tools/shell-lg.sh`

- **Purpose**: Interactive terminal client for GNOME Shell Looking Glass evaluation/inspection via D-Bus (`org.gnome.Shell Eval`), with readline UX, autocomplete, and inspector trigger.
- **Important symbols/config**:
  - UI control: `PROMPT_LINES`, `init_terminal`, custom scroll region via `tput csr`, status/prompt line management.
  - Core evaluator: `eval_javascript_in_gnome_shell()` uses `busctl` JSON output + `jq` parsing.
  - Looking Glass eval path: `eval_javascript_in_looking_glass()` hex-encodes input, injects into LG entry, fetches encoded result from `Main.lookingGlass._lastEncodedResult`.
  - Safety gate: `check_for_unsafe_mode` enforces `global.context.unsafe_mode == true`.
  - Productivity features:
    - `autocomplete()` via dynamic import of `jsParse.js` and completion set synthesis.
    - `inspect()` bound to `Ctrl-G`, launching LG inspector and re-evaluating generated `inspect(x,y)`.
    - `bind -x` hooks: `Ctrl-G` inspect, `Tab` autocomplete, `Ctrl-L` clear.
  - Signal/exit handling: `trap SIGINT -> quit_message`, `trap EXIT -> restore_terminal`.
- **Dependencies**: `bash`, `busctl`, `jq`, `tput`, `hexdump`, `sed`, `pr`, GNOME Shell D-Bus API/Looking Glass internals.
- **Integration role**: Developer-facing diagnostics/debug REPL for live GNOME Shell state, complementing static lint tooling in same `tools/` directory.
- **Risks**:
  - Heavy reliance on private internals (`Main.lookingGlass._*`) may break across GNOME Shell changes.
  - Timing assumptions (`sleep .250`, timeout callback delay) can cause race/flaky output retrieval.
  - Uses dynamic `Eval` in unsafe mode; high-impact if misused.
  - Terminal state manipulations can leave display odd if abnormal termination bypasses cleanup paths.
- **Study notes**: Key learning path is understanding GNOME Shell’s `Eval` contract (`data[0]` success flag, `data[1]` payload) and how LG internals are orchestrated for history, completion, and inspector workflows.

