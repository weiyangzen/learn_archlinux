# Research: sources/graphics/mesa/docs/drivers/kosmickrisp/workarounds.rst

Source group: `group-020592-5a17d8abed0f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/mesa/docs/drivers/kosmickrisp/workarounds.rst`

**Purpose**
- Canonical registry of all KosmicKrisp (`Metal` backend) Vulkan-conformance workarounds.
- Defines a strict documentation policy: code should only reference `KK_WORKAROUND_#`; full rationale lives here and is retained even after code removal.

**Important Symbols / Configuration**
- Workaround IDs: `KK_WORKAROUND_1` through `KK_WORKAROUND_10`.
- Required metadata template fields:
  - `macOS version`
  - `Metal ticket`
  - `Metal ticket status`
  - `CTS test failure/crash`
  - `Comments`
  - `Log`
- Process constraints:
  - Date format must be `yyyy-mm-dd`.
  - Ticket status values are constrained (`Fixed in macOS ...`, `Waiting resolution`, or empty if unreported; `[Untested]` suffix when applicable).

**Dependencies**
- External behavior and tooling:
  - Apple `Metal` runtime/compiler and MSL semantics.
  - Vulkan CTS (`dEQP-VK.*`) for reproducibility and conformance signal.
  - Apple feedback loop (`FB...` tickets) and Mesa MR discussion links (e.g., workaround 10 note).
- Internal dependency:
  - KosmicKrisp codebase must carry matching `KK_WORKAROUND_#` markers.

**Integration Role**
- Acts as traceability layer between CTS failures/crashes and concrete compiler/runtime mitigations in driver code.
- Serves release/readiness triage input: which issues are unresolved vs fixed/untested across macOS versions (15.4.x, 26.0.1, 26.4.1, Rosetta-specific behavior).
- Provides historical audit trail for workaround lifecycle via `Log` entries.

**Key Risk Patterns Captured**
- Compiler/control-flow miscompilations: loop break reordering, infinite-loop crash patterns, always-discard optimization.
- Subgroup/ballot semantic violations under conditionals.
- Fragment/helper-thread semantic mismatch (`simd_is_helper_thread`).
- Memory coherence mismatch against stated MSL model.
- Platform-mode divergence (native ARM vs Rosetta 2 heap alignment/capture behavior).
- Potential operational risk: many items remain “Not reported” or “Waiting resolution,” increasing long-term workaround carry cost.

**Study Notes**
- Recurring mitigation strategy is to introduce runtime-true conditions to prevent aggressive/incorrect compiler optimizations.
- Workarounds are tightly CTS-driven; each entry links to specific failing families, useful for regression targeting.
- Documentation quality is generally strong, but consistency checks are worthwhile (some entries have sparse ticketing/log completeness).

