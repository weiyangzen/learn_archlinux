# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-deconf-cpus/cpu/cpu14/online

Source group: `group-031031-4727d5e98cf5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-deconf-cpus/cpu/cpu14/online`

- **Purpose**
  - Fixture value for a single CPU’s sysfs `online` state in the `linux-deconf-cpus` test dataset.
  - Content is `0`, meaning CPU 14 is modeled as offline/deconfigured in this synthetic host snapshot.

- **Important symbols / configuration**
  - File path encodes the CPU index: `cpu/cpu14/online`.
  - Value domain is effectively boolean-like text (`0`/`1`); here it is `0`.
  - Works alongside dataset-wide bitmaps such as `cpu/online` (`16,24,40,48,72,104,112,120,128,136`) and `cpu/present` (`16-31,40-55,72-79,104-143`).

- **Dependencies**
  - Consumed through libvirt test code that reads sysfs-style fixtures under `virhostcpudata/linux-<case>` (see `tests/virhostcputest.c` path construction and `virFileReadValueBitmap(.../cpu/online)` usage).
  - Implicitly depends on parser behavior for per-CPU `online` files and bitmap-level online/present files staying consistent.

- **Integration role**
  - Part of a large per-CPU directory tree (`linux-deconf-cpus/cpu/cpu*/online`) used to emulate nontrivial host CPU availability/deconfiguration.
  - Contributes one datapoint to validating host CPU discovery and topology/signature handling for the `linux-ppc64-deconf-cpus` scenario.

- **Risks**
  - **Consistency risk:** if per-CPU `online` files and top-level `cpu/online` bitmap diverge, tests may become ambiguous or fail for the wrong reason.
  - **Semantic drift risk:** parser changes that alter interpretation of `0` for deconfigured/offline CPUs could silently change expected topology outcomes.
  - **Coverage risk:** single-value leaf files are easy to edit accidentally; one wrong bit can materially alter fixture meaning.

- **Study notes**
  - Treat this file as atomic test data, not logic.
  - When debugging failures, compare three layers together: `cpu/cpuN/online`, aggregate `cpu/online`, and `cpu/present`.
  - Nearby CPUs (e.g., `cpu13`, `cpu15`) also show `0`, indicating this is part of a deliberate patterned deconfiguration, not an isolated CPU 14 case.

