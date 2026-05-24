# Research: sources/multimedia/gstreamer/subprojects/gst-devtools/validate/gst/validate/doc/meta-expected-issues.md

Source group: `group-023769-4b9b6434b0e2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-devtools/validate/gst/validate/doc/meta-configs.md`

**Purpose**
- Documents the `configs` metadata field used inside validate test metadata, embedding standard gst-validate config entries inline.

**Important symbols / configuration**
- Field: `configs`
- Type: array of config structures expressed as **quoted strings** (because parsed as GstStructure syntax).
- Example entries:
  - `action=set-property` targeting an element/property.
  - `$(validateflow)`-style config macro/selector plus pad/caps properties.

**Dependencies**
- Depends conceptually on normal config file format documented in `gst-validate-config.md`.
- Relies on GstStructure string parsing rules.

**Integration role**
- Lets a `.validatetest` carry config behavior locally instead of external config files.
- Useful for per-test setup (property forcing, caps constraints, flow tuning).

**Risks / gotchas**
- Quoting is mandatory; unquoted structures will parse incorrectly.
- Scope warning: valid for `.validatetest`, not `.scenario`.
- Inline string syntax can hide parse errors until runtime.

**Study notes**
- Compare this with external config files to understand exact field parity and precedence.
- Verify whether multiple entries are applied in-order and how conflicts resolve (not specified here).


### FILE: `sources/multimedia/gstreamer/subprojects/gst-devtools/validate/gst/validate/doc/meta-expected-issues.md`

**Purpose**
- Defines `expected-issues` metadata so tests can declare known/accepted validate issues.

**Important symbols / configuration**
- Field: `expected-issues`
- Element type: `expected-issue` GstStructure entries in quoted strings.
- Key fields:
  - `issue-id` or `summary` (one required)
  - Optional filters/context: `details` (regex), `detected-on`, `level`
  - Behavior control: `sometimes` (default `false`)
  - Tracking link: `issue-url`
- Tooling: `gst-validate-1.0 --print-issue-types` to discover valid issue IDs/types.

**Dependencies**
- Depends on gst-validate issue taxonomy and GstStructure parsing.
- Regex behavior depends on validate matcher implementation.

**Integration role**
- Stabilizes CI/test outcomes by distinguishing expected failures from regressions.
- Encodes bug knowledge directly in test metadata.

**Risks / gotchas**
- Overbroad `summary`/regex can mask real regressions.
- `sometimes=false` means missing expected issue becomes an error; can make flaky expectations fail hard.
- `.validatetest`-only applicability; not for `.scenario`.

**Study notes**
- Build a strict convention: prefer precise `issue-id` over loose `summary/details`.
- Periodically prune stale expected issues to prevent permanent debt.


### FILE: `sources/multimedia/gstreamer/subprojects/gst-devtools/validate/gst/validate/doc/meta-features-rank.md`

**Purpose**
- Documents `features-rank` metadata for overriding `GstPluginFeature::rank` during test setup.

**Important symbols / configuration**
- Field: `features-rank`
- Entries look like structured tuples, e.g.:
  - `[mandatory, glvideomixer=9999]`
  - `[optional, someoptionalfeature=0]`
- Semantic goal: force or suppress feature selection by rank manipulation.

**Dependencies**
- Depends on GStreamer plugin feature discovery and rank-based autoplugging behavior.
- Alternative mechanism referenced: `set-feature-rank` scenario action.

**Integration role**
- Enables deterministic plugin/element selection early, before initialization side effects.
- Critical when late scenario actions are too late to influence component startup decisions.

**Risks / gotchas**
- Artificial ranks can diverge from production behavior and hide real-world selection issues.
- Requires accurate feature naming; wrong names silently reduce effect (behavior not clarified here).
- Potential portability differences if plugins differ across environments.

**Study notes**
- Use minimally and document rationale per override.
- Validate with plugin inventories across CI images to avoid environment-specific drift.


### FILE: `sources/multimedia/gstreamer/subprojects/gst-devtools/validate/gst/validate/doc/meta-overrides.md`

**Purpose**
- Defines `overrides` metadata to adjust issue severity handling in validate runs.

**Important symbols / configuration**
- Field: `overrides`
- Supported override type: `change-severity` (currently the only one).
- Mandatory fields per override:
  - `issue-id`
  - `new-severity` (`critical`, `warning`, `issue`, `ignore`)
- Discovery support: `gst-validate-1.0 --print-issue-types`.

**Dependencies**
- Depends on validate issue ID catalog and severity model.
- Parsed as structured override entries in metadata.

**Integration role**
- Allows temporary policy tuning so known issues do not fail entire test suites.
- Acts as a gatekeeper between raw issue detection and pass/fail policy.

**Risks / gotchas**
- Downgrading critical issues can hide regressions and reduce test signal.
- Long-lived overrides become technical debt if not reviewed.
- Applicable to `.validatetest` only, not `.scenario`.

**Study notes**
- Track overrides with owner/expiry policy outside metadata.
- Prefer narrow, issue-id-specific changes; avoid broad suppression patterns.

