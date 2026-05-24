# Research: sources/base-system/shadow/tests/system/framework/topology.py

Source group: `group-007264-67940715416d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/system/framework/__init__.py`
- **Purpose:** Package marker for `framework`; currently no executable content.
- **Important symbols/configuration:** None defined (`__all__` not set, no imports).
- **Dependencies:** None directly.
- **Integration role:** Enables Python package imports like `framework.config`, `framework.markers`, etc.
- **Risks:** Minimal; empty module means no central re-export layer, so callers must import submodules directly.
- **Study notes:** If API surface should be stabilized, this is a natural place to re-export canonical framework objects.

---

### `sources/base-system/shadow/tests/system/framework/config.py`
- **Purpose:** Defines multihost test framework configuration for Shadow system tests.
- **Important symbols/configuration:**
  - `ShadowMultihostConfig.id_to_domain_class` maps all domains (`"*"` wildcard) to `ShadowMultihostDomain`.
  - `ShadowMultihostDomain.role_to_host_class` maps role `"shadow"` to `ShadowHost`.
  - `ShadowMultihostDomain.role_to_role_class` maps role `"shadow"` to role object `Shadow`.
- **Dependencies:** `pytest_mh` core abstractions (`MultihostConfig`, `MultihostDomain`, `MultihostHost`, `MultihostRole`), plus local lazy imports from `.hosts.shadow` and `.roles.shadow`.
- **Integration role:** Central binding layer between topology/role names used in tests and concrete host/role implementations consumed by pytest-mh runtime.
- **Risks:** Wildcard domain mapping can mask domain-name mistakes; role map is strict and only supports `"shadow"` unless extended.
- **Study notes:** Lazy imports inside properties likely avoid import cycles and reduce import-time coupling.

---

### `sources/base-system/shadow/tests/system/framework/fixtures.py`
- **Purpose:** Provides shared pytest fixtures for test data directory resolution at session/module/function scope.
- **Important symbols/configuration:**
  - `datadir` (session): `(root-pytest-dir)/data`
  - `moduledatadir` (module): `.../data/$module_name`
  - `testdatadir` (function): `.../data/$module_name/$test_name`
  - Guard in `testdatadir` enforces `request.node` is `pytest.Function`.
- **Dependencies:** `pytest`, `os.path.join`.
- **Integration role:** Standardizes test data path conventions across system tests, reducing per-test path boilerplate.
- **Risks:** `request.node.path`/`request.node.originalname` behavior can vary with parametrization/plugins; typo in exception message (`Excepted`) suggests low-impact polish issue.
- **Study notes:** Paths are computed only, not validated/created; tests likely need to create/read directories explicitly.

---

### `sources/base-system/shadow/tests/system/framework/markers.py`
- **Purpose:** Implements custom marker handling for feature-gated execution (`@pytest.mark.builtwith(...)`).
- **Important symbols/configuration:**
  - `pytest_configure` registers marker docs for `builtwith(feature)`.
  - `builtwith(...)` validates fixture roles/features against `BaseRole.features`; returns pytest `require`-style pass/fail tuple.
  - `pytest_runtest_setup` parses marker argument forms:
    - single feature string (defaults to `shadow`)
    - keyword role→feature mapping
    - topology-scoped form with `Topology` / `KnownTopology` / `KnownTopologyGroup` + kwargs
  - Adds runtime requirement marker via `pytest.mark.require(partial(...))`.
- **Dependencies:** `pytest`, `pytest_mh` (`MultihostItemData`, `Topology`), local `to_list_of_strings`, `BaseRole`, `KnownTopology`, `KnownTopologyGroup`.
- **Integration role:** Connects build-feature capability metadata on role fixtures to topology-aware test gating before execution.
- **Risks:**
  - Strict type checks raise hard errors (not skip) on misconfiguration.
  - Assumes multihost metadata/topology mark always present; plugin ordering issues can fail setup.
  - Feature names must exist in `BaseRole.features`; unknown names error early.
- **Study notes:** This is policy-heavy and worth targeted tests for all supported marker signatures and topology combinations.

---

### `sources/base-system/shadow/tests/system/framework/topology.py`
- **Purpose:** Declares canonical, reusable topology markers for Shadow system tests.
- **Important symbols/configuration:**
  - `KnownTopology` enum-like class (`@unique`, `@final`) with:
    - `Shadow`: one `shadow` host in domain `"shadow"`.
    - `ShadowPrivileged`: one `shadow` host in domain `"shadow-privileged"`.
  - Each uses `TopologyMark(..., fixtures=dict(shadow="...shadow[0]"))` to bind pytest fixture name to host slot.
  - `KnownTopologyGroup.AnyProvider = [KnownTopology.Shadow]`.
- **Dependencies:** `pytest_mh` topology primitives (`Topology`, `TopologyDomain`, `TopologyMark`, base known-topology classes).
- **Integration role:** Shared contract between test decorators (`@pytest.mark.topology(...)`), fixture resolution, and marker logic in `markers.py`.
- **Risks:** Group naming (`AnyProvider`) currently maps to a single topology, which may be misleading if users expect broader coverage.
- **Study notes:** Topology names/fixture paths must remain consistent with domain/role mappings in `config.py` and host-role implementations.

