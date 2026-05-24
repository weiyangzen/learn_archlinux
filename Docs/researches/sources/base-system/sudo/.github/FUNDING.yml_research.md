# Research: sources/base-system/sudo/.github/FUNDING.yml

Source group: `group-008228-0afa3284b478`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/sudo/.github/FUNDING.yml`

- **Purpose**
  - Declares sponsor/funding channels for the repository’s GitHub UI (used by the **Sponsor** button and funding metadata).

- **Important Symbols / Configuration**
  - `github: sudo-project`
    - Points to GitHub Sponsors account/organization `sudo-project`.
  - `open_collective: sudo-project`
    - Points to Open Collective slug `sudo-project`.

- **Dependencies**
  - Relies on GitHub’s recognized `.github/FUNDING.yml` schema and platform handling.
  - External dependency on the existence/validity of the two funding profiles.

- **Integration Role**
  - Non-runtime, repository-meta configuration.
  - Affects contributor-facing funding surfaces; does not affect build, test, packaging, or sudo runtime behavior.

- **Risks**
  - If handles/slugs become invalid or renamed, funding links may silently break or misdirect.
  - Potential governance risk if funding targets no longer match project ownership.

- **Study Notes**
  - Verify both destinations are active and owned by the intended sudo project maintainers.
  - Track alongside other community metadata files (`CODEOWNERS`, `SECURITY.md`, `README`) for maintenance hygiene.

