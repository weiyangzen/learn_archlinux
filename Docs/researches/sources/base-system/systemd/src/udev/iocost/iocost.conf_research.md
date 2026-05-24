# Research: sources/base-system/systemd/src/udev/iocost/iocost.conf

Source group: `group-008875-4c326b517bf7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: [sources/base-system/systemd/src/udev/iocost/iocost.c](/home/sansha/Github/learn_archlinux/sources/base-system/systemd/src/udev/iocost/iocost.c)

- **Purpose**
  - Implements a small `udev`/systemd CLI tool with verbs to `query` and `apply` io.cost configurations for a block device, based on udev device properties (typically from hwdb) and optional config preference.
  - Reads target policy from config (`TargetSolution`) and maps it to per-device `io.cost.qos` and `io.cost.model` writes.

- **Important symbols and behavior**
  - `arg_target_solution`: global config-selected preferred solution, defaulting to `"naive"` if unset.
  - `parse_config()`: parses `/etc/udev/iocost.conf`, section `[IOCost]`, key `TargetSolution`.
  - `get_known_solutions()`: reads `IOCOST_SOLUTIONS`, splits whitespace list, picks preferred entry if present, otherwise first entry.
  - `query_named_solution()`: transforms solution name to uppercase with `-` -> `_`, then reads:
    - `IOCOST_QOS_<NAME>`
    - `IOCOST_MODEL_<NAME>`
  - `apply_solution_for_path()`:
    - resolves device + devnum from path
    - chooses solution (explicit CLI arg or discovered)
    - formats strings for cgroup attrs:
      - `io.cost.qos`: `<devnum> enable=1 ctrl=user ...`
      - `io.cost.model`: `<devnum> model=linear ctrl=user ...`
    - writes both via `cg_set_attribute(NULL, ...)`.
  - `query_solutions_for_path()`: prints model name, preferred/selected solution, and params for each known solution.
  - Verbs:
    - `query PATH`
    - `apply PATH [SOLUTION]`

- **Dependencies**
  - `sd-device` API for device/property/devnum lookup.
  - systemd utility layers: config parsing, string/strv helpers, logging, option parser, verb dispatcher.
  - cgroup attribute writing via `cg_set_attribute` (`cgroup-util.h`).

- **Integration role**
  - Sits between static device metadata (`IOCOST_*` udev properties) and runtime kernel cgroup io controller knobs.
  - Enables policy selection (`TargetSolution`) while tolerating missing capability/data by often treating `-ENOENT` as non-fatal no-op.

- **Risks / edge cases**
  - If `IOCOST_SOLUTIONS` exists but is empty, execution errors (`EINVAL`).
  - Missing `IOCOST_QOS_*` or `IOCOST_MODEL_*` for a selected solution silently skips iocost logic (`-ENOENT` path).
  - Writes may fail depending on kernel/cgroup support or permissions; `-ENOENT` is downgraded to debug/no-op, other failures propagate.
  - If preferred solution is absent, fallback to first listed solution may hide config drift.
  - Solution-name normalization (`-` to `_`, uppercase) must match property naming exactly.

- **Study notes**
  - Track expected provenance/format of `IOCOST_*` properties in hwdb rules.
  - Verify runtime prerequisites: io controller enabled and `io.cost.*` files available.
  - Compare `query` output with actual cgroup files to validate end-to-end behavior.

---

### FILE: [sources/base-system/systemd/src/udev/iocost/iocost.conf](/home/sansha/Github/learn_archlinux/sources/base-system/systemd/src/udev/iocost/iocost.conf)

- **Purpose**
  - Template/default configuration file for iocost tool behavior under section `[IOCost]`.

- **Important configuration**
  - `TargetSolution` (commented default shown): `naive`.
  - Comments describe override strategy via `/etc/udev/iocost.conf` and drop-ins in `/etc/udev/iocost.conf.d/`.

- **Dependencies and integration**
  - Consumed by `parse_config()` in `iocost.c` to set `arg_target_solution`.
  - Operational effect: biases solution selection in `get_known_solutions()`.

- **Risks**
  - Mis-typed `TargetSolution` does not hard-fail; runtime will fall back to first available solution from device properties.
  - Effective config may differ due to drop-ins; troubleshooting should inspect merged config output.

- **Study notes**
  - Use `systemd-analyze cat-config udev/iocost.conf` (as noted in file) to inspect resolved config.
  - Cross-check with `iocost.conf(5)` for semantics and deployment patterns.

