# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/frontend/dockerfile/linter/ruleset.go

Source group: `group-033582-f92693fb6106`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

**FILE 1: [linter.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/frontend/dockerfile/linter/linter.go)**

- **Purpose:** Core lint engine for Dockerfile frontend. It holds runtime lint config, decides whether a rule should execute, emits warnings through a callback, and can optionally aggregate violations into a returned error.
- **Important symbols/config:**
  - `Config`: user-facing options (`SkipAll`, `SkipRules`, `ExperimentalAll`, `ExperimentalRules`, `ReturnAsError`, `Warn`).
  - `Linter`: runtime form of `Config` with set-like maps and `CalledRules` tracking.
  - `New(*Config)`: initializes maps and applies config.
  - `Run(rule, location, txt...)`: gating logic (skip deprecated, skip/allow experimental, skip normal rules) then executes `rule.Run`.
  - `WithMergedConfig` / `WithMergedConfigFromComments`: overlay config, including `#check=...` directive parsing.
  - `Error()`: returns aggregated lint failure if `ReturnAsError` and any rules ran.
  - `ParseLintOptions(checkStr)`: parses `skip=...;experimental=...;error=...`.
  - `LinterRuleI`, generic `LinterRule[F]`, `LintWarnFunc`: rule abstraction and warning contract.
- **Dependencies:**
  - `github.com/moby/buildkit/frontend/dockerfile/parser` for `Range` and directive parsing.
  - `github.com/pkg/errors` for wrapped/annotated errors.
  - Go stdlib `maps`, `strings`, `strconv`, `fmt`.
- **Integration role:** Acts as the control plane between rule definitions and rule call sites in Dockerfile analysis code; rule logic invokes this linter, and diagnostics flow via `Warn`.
- **Risks/edge cases:**
  - `ParseLintOptions` uses `SplitN(..., 3)`: more than 3 semicolon-separated options can collapse and misparse.
  - `Error()` deduplicates via map and does not sort, so rule order in error text is nondeterministic.
  - `WithMergedConfig` shallow-copies struct; `CalledRules` pointer is shared, and map sharing can persist when no override clone occurs.
  - `WithMergedConfigFromComments` applies only the first valid `check` directive and silently ignores parse failures by returning original linter.
- **Study notes:** Read `Run` first (actual gating behavior), then `ParseLintOptions` (user-facing syntax), then `WithMergedConfigFromComments` (directive precedence/merge semantics).

---

**FILE 2: [ruleset.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/frontend/dockerfile/linter/ruleset.go)**

- **Purpose:** Catalog of built-in Dockerfile lint rules as typed `LinterRule[...]` values with stable names, descriptions, docs URLs, and human-readable message formatters.
- **Important symbols/config:**
  - Global vars like `RuleStageNameCasing`, `RuleUndefinedVar`, `RuleCopyIgnoredFile`, etc.
  - Each rule sets `Name`, `Description`, optional `URL`, `Format` function, and optional flags (`Experimental` on `RuleInvalidDefinitionDescription`).
  - Message generation is centralized in each rule’s `Format(...)`.
- **Dependencies:** Only `fmt`; no parser/runtime dependencies here.
- **Integration role:** Serves as the rule metadata/message source consumed by rule execution paths in the linter package; runtime calls typically pass `rule.Format(...)` output into `Linter.Run(...)`.
- **Risks/edge cases:**
  - Rules are individual globals, not a single registry in this file; discoverability/completeness depends on external enumeration.
  - One rule (`RuleExposeInvalidFormat`) includes TODO about future deprecation/error behavior, signaling pending behavior change.
  - `RuleInvalidBaseImagePlatform` lacks a `URL` unlike most others (inconsistent docs linkage).
- **Study notes:** Treat this file as authoritative rule naming and user-facing messaging; for behavior, pair each rule with its checker implementation elsewhere.

