# Research: sources/multimedia/sof/.agent/rules/topology2_design.md

Source group: `group-025668-9564af004086`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/sof/.agent/rules/commit_style.md`

- **Purpose:** Defines mandatory commit message structure and sign-off requirements for agent-authored commits.
- **Important symbols/configuration:**
  - Front matter: `trigger: always_on` (rule applies universally).
  - Required format:
    - Subject: ``<feature/subsystem>: <one line description>``
    - Body: at least one descriptive sentence.
  - Mandatory trailer: `Signed-off-by: <author name> <author email>`.
- **Dependencies:** Relies on local Git identity (`user.name`, `user.email`) to populate sign-off correctly.
- **Integration role:** Acts as a global policy gate for commit hygiene, traceability, and likely DCO/compliance workflows.
- **Risks:** Missing/incorrect sign-off, empty body, or malformed subject can break contribution policy and block upstream acceptance.
- **Study notes:** Treat as a strict commit template; validate subject prefix, non-empty body, and exact sign-off format before commit finalization.

## FILE: `sources/multimedia/sof/.agent/rules/documentation.md`

- **Purpose:** Enforces Doxygen-quality documentation for new features and in-code changes, plus nearby directory-doc synchronization.
- **Important symbols/configuration:**
  - Mandatory Doxygen comments for new functions/structures/features.
  - Required tags: `@brief`, `@param`, `@return` (or backslash variants).
  - Constraint: no new Doxygen build warnings/errors.
  - Directory-level rule: check/update `architecture.md` / `readme.md` / `README.md` when code changes impact them.
- **Dependencies:** Depends on Doxygen tooling and existing codebase documentation conventions.
- **Integration role:** Connects code changes to both API-level docs and local architectural/readme docs to prevent drift.
- **Risks:** Superficial comments, stale architecture/readme files, or warning-generating doc syntax can degrade maintainability and CI doc quality.
- **Study notes:** Include doc impact review in change workflow: API comment completeness + local markdown sync + Doxygen clean build check.

## FILE: `sources/multimedia/sof/.agent/rules/topology2_design.md`

- **Purpose:** Redirects all work under `tools/topology/topology2/**` to a canonical design instruction source.
- **Important symbols/configuration:**
  - Front matter trigger type: `glob`.
  - Scope: `glob: tools/topology/topology2/**`.
  - Canonical reference: `.github/instructions/topology2-design.instructions.md`.
  - Declared concern areas: topology structure, ID assignment, routing, platform overrides, topology target registration.
- **Dependencies:** Depends on the referenced canonical instruction file being present and authoritative.
- **Integration role:** Prevents duplicated/fragmented rules by centralizing topology2 design policy in one instruction document.
- **Risks:** If contributors skip or cannot access the canonical file, topology inconsistencies (IDs/routing/targets) are likely.
- **Study notes:** For any topology2 change, first open and apply `.github/instructions/topology2-design.instructions.md`; this rule is a pointer, not the detailed spec itself.

