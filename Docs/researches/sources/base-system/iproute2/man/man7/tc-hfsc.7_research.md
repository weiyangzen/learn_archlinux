# Research: sources/base-system/iproute2/man/man7/tc-hfsc.7

Source group: `group-003345-ac8bccc35d90`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/iproute2/man/man7/Makefile`
- **Purpose**: Build/install/check rules for section-7 manpages in this directory (`*.7`), including `tc-hfsc.7`.
- **Important symbols/config**:
  - `MAN7PAGES = $(wildcard *.7)`: dynamically includes all section-7 pages.
  - `install`: creates `$(DESTDIR)$(MANDIR)/man7` and installs all `$(MAN7PAGES)` there.
  - `check`: runs `$(MAN_CHECK)` on each page; fails fast with `Error in <page>` on first non-zero result.
  - `.PHONY`: `install clean distclean check`.
- **Dependencies**:
  - External make vars/tools expected from higher-level build system: `INSTALLDIR`, `INSTALLMAN`, `MANDIR`, `DESTDIR`, `MAN_CHECK`, `MAN_REDIRECT`.
- **Integration role**: Leaf makefile under `man/man7`; participates in repo-wide manpage install and lint/check flow.
- **Risks**:
  - Silent no-op `all/clean` can hide expectations if called directly.
  - `check` quality depends entirely on correctness/availability of `$(MAN_CHECK)` plumbing from parent makefiles.
- **Study notes**:
  - This file is orchestration-only; substantive behavior is in shared build macros and the `.7` sources.

## FILE: `sources/base-system/iproute2/man/man7/tc-hfsc.7`
- **Purpose**: Conceptual and practical reference for HFSC (`tc-hfsc`) queueing behavior, with emphasis on RT/LS/UL criteria, service-curve math intuition, and operational caveats.
- **Important symbols/configuration**:
  - Abbreviations: `RT`, `LS`, `UL`, `SC`.
  - Core functions: `E()` (eligible time), `D()` (deadline), `V()` (virtual time), `F()` (fit-time).
  - Key relation: service guarantee condition over backlogged periods; recursive `X()` definition and inverse `X^(-1)(w)`.
  - Curve semantics: linear and two-piece linear (convex vs concave) behavior materially changes scheduling dynamics.
- **Dependencies**:
  - Userland tooling: `tc` commands (`tc qdisc`, `tc class`), references `tc(8)`, `tc-hfsc(8)`, `tc-stab(8)`.
  - Kernel/runtime behavior: timer model (`tickless`, high-res timers, `HZ`) directly affects throttling accuracy and perceived guarantees.
- **Integration role**:
  - Man7 explanatory document complements command manpages by explaining *why* HFSC behaves as configured.
  - Bridges algorithm theory to Linux operational tuning and troubleshooting.
- **Risks and caveats highlighted by the text**:
  - Separate LS/RT curves can conflict, causing virtual-time drift and unfairness for non-RT classes.
  - Nonlinear curves plus activation timing can make simultaneous guarantees/fairness impossible in portions of hierarchy.
  - UL overuse (especially on many nodes) is discouraged; can undermine intended linksharing behavior.
  - Poor timer resolution can invalidate practical RT guarantees and induce bursty dequeue behavior.
- **Study notes**:
  - Treat RT as precision guarantee path, LS as hierarchy fairness path, UL as rate ceiling gate over LS.
  - Validate configurations with corner-case thinking (idle/active transitions, subtree contention, convex/concave mixes).
  - For real deployments, pair HFSC design with kernel timer capabilities; documentation explicitly ties algorithmic guarantees to system timing fidelity.

