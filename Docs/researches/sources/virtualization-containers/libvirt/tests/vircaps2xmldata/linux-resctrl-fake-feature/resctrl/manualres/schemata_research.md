# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-fake-feature/resctrl/manualres/schemata

Source group: `group-030518-e076062dc0dd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-fake-feature/resctrl/manualres/cpus`

**Purpose**
- Test fixture file representing the CPU list assigned to a manual resctrl resource group (`manualres`) in libvirt’s fake resctrl tree.

**Important symbols / configuration**
- Content: `000`
- This is likely intentionally synthetic/non-standard test data rather than a real kernel-style CPU list (real lists are usually like `0`, `0-3`, `0,2`).

**Dependencies**
- Consumed by libvirt test logic under `vircaps2xmldata` when reading fake `resctrl` filesystem state.
- Semantics depend on parser behavior in the test target, not on live kernel enforcement.

**Integration role**
- Helps simulate resource group metadata for capability-to-XML conversion tests.
- Paired with sibling files (`schemata`, `tasks`) to form one mock resctrl group directory.

**Risks**
- If parser behavior changes to require strictly valid CPU list syntax, `000` could become brittle or ambiguous.
- Minimal content may hide edge cases around ranges, separators, and multi-CPU masks.

**Study notes**
- Verify in code whether `cpus` is parsed as list/range text or treated as opaque content in this specific test path.
- Compare with other fixtures using realistic CPU list formats to infer intent.

---

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-fake-feature/resctrl/manualres/schemata`

**Purpose**
- Mock CAT/L3 allocation schema for the `manualres` group in fake resctrl test data.

**Important symbols / configuration**
- Content: `L3:0=e0000;1=e0000`
- `L3:` indicates last-level cache allocation section.
- `0=` and `1=` appear to represent per-cache-ID entries (two cache domains).
- `e0000` is a cache bitmask value (hex-like mask string).

**Dependencies**
- Parsed by libvirt resctrl/capability code during test execution.
- Format mirrors Linux resctrl `schemata` style expected by parsing logic.

**Integration role**
- Provides cache allocation input for capability modeling and XML generation assertions.
- Critical for testing multi-domain L3 schema handling (domain `0` and `1`).

**Risks**
- Hardcoded mask may not exercise parser branches for varied masks or mixed domain values.
- If expected schemata grammar tightens (prefixes, separators, mask width), this fixture can fail.

**Study notes**
- Check whether tests assert exact mask propagation into XML or only presence/parse success.
- Useful anchor fixture for understanding domain-to-mask mapping in libvirt internals.

---

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-fake-feature/resctrl/manualres/tasks`

**Purpose**
- Mock task membership file for the `manualres` resctrl group.

**Important symbols / configuration**
- File is empty.

**Dependencies**
- Read by test code that inspects resctrl group task assignments.
- Empty state likely represents “no tasks currently assigned.”

**Integration role**
- Ensures test fixture includes full expected resctrl group file set, even when no PIDs are present.
- Supports scenarios where configuration exists independently of active task binding.

**Risks**
- Empty file can be interpreted differently if parser distinguishes missing vs empty vs newline-only.
- Does not cover multi-task parsing behavior (PID list handling).

**Study notes**
- Confirm whether test logic checks emptiness explicitly or ignores `tasks` for this case.
- Pair with non-empty `tasks` fixtures elsewhere to study assignment parsing paths.

