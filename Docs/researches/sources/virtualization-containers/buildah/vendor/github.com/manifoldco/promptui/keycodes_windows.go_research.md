# Research: sources/virtualization-containers/buildah/vendor/github.com/manifoldco/promptui/keycodes_windows.go

Source group: `group-027728-6ecf57e5f0b9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/buildah/vendor/github.com/manifoldco/promptui/.gitignore`
- Purpose: Excludes local/developer artifacts from VCS (`vendor`, coverage aggregate, built binaries).
- Important config: `all-cover.txt` aligns with coverage flow in `Makefile`; `bin/` aligns with local lint tool install.
- Dependencies: Indirectly tied to `make bootstrap` and `make cover`.
- Integration role: Keeps vendored promptui subtree clean in upstream development.
- Risks/study notes: Ignoring `vendor` is notable in a Go module context; in this vendored copy, contents are already committed from upstream.

## `sources/virtualization-containers/buildah/vendor/github.com/manifoldco/promptui/.golangci.yml`
- Purpose: Lint policy for upstream promptui.
- Important config: `disable-all: true` then explicit allowlist (`gofmt`, `goimports`, `govet`, `megacheck`, etc.); unlimited issue caps; `deadline: 5m`.
- Dependencies: Requires `golangci-lint` (installed in `Makefile` bootstrap).
- Integration role: Defines static quality bar for code that Buildah vendors.
- Risks/study notes: Includes older linters (`golint`, `deadcode`, `structcheck`, `varcheck`, `megacheck`) that may be deprecated in newer ecosystems.

## `sources/virtualization-containers/buildah/vendor/github.com/manifoldco/promptui/.travis.yml`
- Purpose: Legacy CI matrix for Go versions and coverage upload.
- Important config: Tests on `1.12.x`, `1.13.x`; only `master` branch; `dist: bionic`.
- Dependencies: Travis CI and Codecov upload bash script.
- Integration role: Historical CI metadata, useful for maintenance provenance.
- Risks/study notes: `after_success` checks `1.11` though matrix no longer includes it, so coverage upload condition is stale.

## `sources/virtualization-containers/buildah/vendor/github.com/manifoldco/promptui/CHANGELOG.md`
- Purpose: Release history and compatibility evolution.
- Important symbols/config: Milestones include configurable stdin/stdout, cursor position, search mode, masking behavior, windows key handling, Go version support changes.
- Dependencies: Documents dependency fixes (e.g., tabwriter/license issue, readline/ansiterm-era fixes).
- Integration role: Explains why current APIs/behaviors exist in vendored code.
- Risks/study notes: Best source for behavior regressions when upgrading vendored promptui.

## `sources/virtualization-containers/buildah/vendor/github.com/manifoldco/promptui/CODE_OF_CONDUCT.md`
- Purpose: Community behavior and enforcement policy.
- Important config: Contributor Covenant v1.4 adaptation; reporting contact.
- Dependencies: None (governance document).
- Integration role: Upstream project governance metadata.
- Risks/study notes: Non-runtime; relevant for contribution workflows, not execution.

## `sources/virtualization-containers/buildah/vendor/github.com/manifoldco/promptui/LICENSE.md`
- Purpose: BSD-3-Clause licensing terms.
- Important config: Redistribution conditions and warranty disclaimer.
- Dependencies: None.
- Integration role: Legal basis for vendoring into Buildah.
- Risks/study notes: Confirm compatibility with parent project distribution obligations.

## `sources/virtualization-containers/buildah/vendor/github.com/manifoldco/promptui/Makefile`
- Purpose: Upstream dev automation for lint/test/coverage/module maintenance.
- Important symbols/config: `GO111MODULE=on`; local `bin` in `PATH`; `bootstrap` installs `golangci-lint v1.21.0`; coverage stitched into `all-cover.txt` via per-package targets.
- Dependencies: `go`, `curl`, `find`, `grep`, `sort`, `golangci-lint`.
- Integration role: Reproducible local CI equivalent for upstream promptui.
- Risks/study notes: Toolchain versions are old; dynamic curl-install of linter is supply-chain sensitive if used as-is.

## `sources/virtualization-containers/buildah/vendor/github.com/manifoldco/promptui/README.md`
- Purpose: High-level library usage guide (`Prompt`, `Select`).
- Important symbols/config: Shows `Prompt.Run()` with validation and `Select.Run()` with item selection.
- Dependencies: Mentions integration targets (`cobra`, `urfave/cli`).
- Integration role: Entry documentation for consumers of vendored library.
- Risks/study notes: Badges/links are historical; API examples still useful for call patterns.

## `sources/virtualization-containers/buildah/vendor/github.com/manifoldco/promptui/codes.go`
- Purpose: ANSI styling and cursor control primitives plus template helper map.
- Important symbols/config: `attribute` enums; `ResetCode`; `hideCursor/showCursor/clearLine`; `FuncMap`; `Styler(attrs...)`.
- Dependencies: `text/template` helpers consumed by prompt/select template rendering.
- Integration role: Shared formatting backend for all terminal UI output.
- Risks/study notes: ANSI escape assumptions may vary by terminal; `Styler` auto-appends reset unless string already ends with `ResetCode`.

## `sources/virtualization-containers/buildah/vendor/github.com/manifoldco/promptui/cursor.go`
- Purpose: Editable rune-buffer cursor model for prompt/select input.
- Important symbols/config: `Pointer` type and built-ins (`DefaultCursor`, `BlockCursor`, `PipeCursor`); `Cursor` fields (`input`, `Position`, `erase`); mutation methods (`Update`, `Backspace`, `Move`, `Listen`).
- Dependencies: Key constants (`KeyEnter`, `KeyBackspace`, etc.) from keycode files.
- Integration role: Core input-state engine used by `Prompt` and search mode in `Select`.
- Risks/study notes: Rune-based editing handles UTF-8 better than byte slicing; `blockCursor` uses literal `\e` sequence text, which may be intentional/stylistic but worth verifying in terminals.

## `sources/virtualization-containers/buildah/vendor/github.com/manifoldco/promptui/keycodes.go`
- Purpose: Default key bindings and display labels.
- Important symbols/config: Global mutable runes (`KeyEnter`, `KeyCtrlH`, navigation keys) and human-readable arrows.
- Dependencies: `github.com/chzyer/readline` character constants.
- Integration role: Central keymap consumed by cursor and select navigation.
- Risks/study notes: Variables are mutable for remapping; global mutation can affect behavior process-wide.

## `sources/virtualization-containers/buildah/vendor/github.com/manifoldco/promptui/keycodes_other.go`
- Purpose: Non-Windows backspace key definition.
- Important symbols/config: Build tag `!windows`; `KeyBackspace = readline.CharBackspace`.
- Dependencies: `readline`.
- Integration role: OS-specific key normalization.
- Risks/study notes: Correct split with Windows file avoids cross-platform key mismatch.

## `sources/virtualization-containers/buildah/vendor/github.com/manifoldco/promptui/keycodes_windows.go`
- Purpose: Windows-specific backspace code.
- Important symbols/config: Build tag `windows`; `KeyBackspace rune = 8`.
- Dependencies: None beyond Go runtime.
- Integration role: Completes platform key abstraction.
- Risks/study notes: Hardcoded ASCII control value; tied to classic console key behavior.

## `sources/virtualization-containers/buildah/vendor/github.com/manifoldco/promptui/prompt.go`
- Purpose: Implements single-line prompt workflow with validation, masking, confirm mode, and templating.
- Important symbols/config: `Prompt` struct options (`Default`, `AllowEdit`, `Validate`, `Mask`, `HideEntered`, `IsConfirm`, `Pointer`, I/O overrides); `PromptTemplates`; `Run`; `prepareTemplates`.
- Dependencies: `readline` for terminal input, `screenbuf` for controlled redraw, shared style/template helpers and errors.
- Integration role: One of two primary public interaction modes; exported API used by CLI apps and `SelectWithAdd`.
- Risks/study notes: Cursor hide/show and cleanup paths are critical; interrupt normalization relies partly on string matching `"Interrupt"`; confirm logic is strict (`y` acceptance rules).

## `sources/virtualization-containers/buildah/vendor/github.com/manifoldco/promptui/promptui.go`
- Purpose: Package-level public types and sentinel errors.
- Important symbols/config: `ErrEOF`, `ErrInterrupt`, `ErrAbort`, `ValidateFunc`.
- Dependencies: `errors` stdlib.
- Integration role: Common contract used across prompt/select codepaths.
- Risks/study notes: `ErrAbort` is `errors.New("")` (empty message), so callers should compare error value, not message.

## `sources/virtualization-containers/buildah/vendor/github.com/manifoldco/promptui/select.go`
- Purpose: Implements selectable list UI, optional search mode, paging, templates, and add-new-item flow.
- Important symbols/config: `Select`, `SelectKeys`, `Key`, `SelectTemplates`, `SearchPrompt`, `Run/RunCursorAt/innerRun`, `SelectWithAdd`, `SelectedAdd`.
- Dependencies: `readline`, internal `list` package, `screenbuf`, `tabwriter`, shared cursor/style/helpers.
- Integration role: Second primary public interaction mode; supports menu/search UX and composes with `Prompt` in `SelectWithAdd`.
- Risks/study notes: Listener drives all rendering state; search depends on `Searcher` callback presence; global key vars and per-instance keys can both influence behavior.

## `sources/virtualization-containers/buildah/vendor/github.com/manifoldco/promptui/styles.go`
- Purpose: Non-Windows default icon glyphs with color styling.
- Important symbols/config: Build tag `!windows`; `IconInitial/IconGood/IconWarn/IconBad/IconSelect`.
- Dependencies: `Styler` from `codes.go`.
- Integration role: Shared UX defaults for prompt/select templates.
- Risks/study notes: Uses Unicode glyphs; terminal/font support can affect display fidelity.

## `sources/virtualization-containers/buildah/vendor/github.com/manifoldco/promptui/styles_windows.go`
- Purpose: Windows icon fallback set using ASCII-friendly symbols.
- Important symbols/config: `IconGood="v"`, `IconBad="x"`, `IconSelect=">"`.
- Dependencies: `Styler`.
- Integration role: Platform-specific UX compatibility.
- Risks/study notes: Avoids Unicode rendering issues common in older Windows terminals.

