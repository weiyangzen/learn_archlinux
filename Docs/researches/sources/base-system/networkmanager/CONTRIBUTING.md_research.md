# Research: sources/base-system/networkmanager/CONTRIBUTING.md

Source group: `group-003881-9ef856adcae8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/networkmanager/.clang-format`
- **Purpose:** Canonical C/C++ formatting policy for NetworkManager sources.
- **Important symbols/configuration:** `IndentWidth: 4`, `UseTab: Never`, `ColumnLimit: 100`, custom `BraceWrapping`, `PointerAlignment: Right`, `SortIncludes: false`, and a long `ForEachMacros` whitelist so clang-format treats project-specific iterator macros as loops.
- **Dependencies:** `clang-format` behavior is version-sensitive; this file is consumed by local tooling and CI formatting checks.
- **Integration role:** Enforces consistent style across daemon/libnm code and reduces review churn; aligned with `check-tree` CI job and `contrib/scripts/nm-code-format.sh`.
- **Risks:** Upgrading clang-format can change output unexpectedly; missing iterator macros can cause malformed formatting in macro-heavy code.
- **Study notes:** Treat this as authoritative style config, not guideline prose.

### `sources/base-system/networkmanager/.dir-locals.el`
- **Purpose:** Emacs per-directory settings.
- **Important symbols/configuration:** Enables `show-trailing-whitespace` for `c-mode`.
- **Dependencies:** Emacs `dir-locals` support only.
- **Integration role:** Editor-level hygiene for C contributors.
- **Risks:** Limited scope (`c-mode` only), so other modes may not surface whitespace issues.
- **Study notes:** Complements, but does not replace, formatter/lint checks.

### `sources/base-system/networkmanager/.git`
- **Purpose:** Gitdir indirection file indicating this directory is a Git submodule working tree.
- **Important symbols/configuration:** `gitdir: ../../../.git/modules/sources/base-system/networkmanager`.
- **Dependencies:** Parent superproject Git metadata layout.
- **Integration role:** Connects this checkout to the superproject’s submodule object store/config.
- **Risks:** Moving/copying the directory without preserving parent `.git/modules/...` breaks repository operations.
- **Study notes:** Confirms submodule-managed source import.

### `sources/base-system/networkmanager/.git-blame-ignore-revs`
- **Purpose:** Lists commits to ignore in `git blame`, mainly mass reformatting commits.
- **Important symbols/configuration:** Contains specific commit SHAs, including the documented clang-format sweep.
- **Dependencies:** Git 2.23+ blame ignore support and local config (`blame.ignoreRevsFile`).
- **Integration role:** Improves historical attribution by skipping mechanical commits.
- **Risks:** If incomplete, blame still points to non-semantic changes; if overused, can hide relevant refactors.
- **Study notes:** Referenced directly in `CONTRIBUTING.md`.

### `sources/base-system/networkmanager/.gitignore`
- **Purpose:** Ignore generated artifacts, build outputs, packaging products, and legacy path residues.
- **Important symbols/configuration:** Extensive coverage for autotools/meson outputs, docs, test binaries/logs, generated DBus/introspection files, RPM artifacts, and historical renamed paths.
- **Dependencies:** Build systems (meson/autotools), distro packaging scripts, and repo history conventions.
- **Integration role:** Keeps working trees clean across many workflows and branch switches.
- **Risks:** Broad patterns can accidentally hide useful untracked files; stale entries may mask new build/layout issues.
- **Study notes:** Includes explicit “old branch names” block to reduce noise when switching branches.

### `sources/base-system/networkmanager/.gitlab-ci.yml`
- **Purpose:** Main CI pipeline definition for build/test/release/triage/coverity.
- **Important symbols/configuration:** Generated file (from `.gitlab-ci/ci.template`), imports freedesktop CI templates pinned by `.templates_sha`, stage model (`prep`, `tier1..3`, `deploy`, `triage`, `coverity`), distro-tagged container prep jobs, test matrix (`t_fedora:42` with multiple `NM_TEST_SELECT_RUN` variants), `check-tree` style/regen validation, scheduled jobs (`triage:issues`, `clean-images`, `coverity`), and workflow rules.
- **Dependencies:** GitLab CI, freedesktop shared templates, distro install scripts under `.gitlab-ci/`, ci-fairy tooling, meson/ninja/formatters.
- **Integration role:** Central quality gate and release-support automation across multiple distros and branch/event types.
- **Risks:** File is generated so manual edits are lost; template SHA drift or external template changes can break pipeline reproducibility; many manual tier2/3 jobs can reduce routine coverage.
- **Study notes:** For durable CI changes, edit `.gitlab-ci/ci.template` and regenerate.

### `sources/base-system/networkmanager/.mailmap`
- **Purpose:** Canonicalize contributor identities across historical email/name variants.
- **Important symbols/configuration:** `Canonical Name <canonical@...> <alias@...>` mappings for many contributors.
- **Dependencies:** Git mailmap support.
- **Integration role:** Cleans up `git shortlog`, attribution, and author stats.
- **Risks:** Incorrect mappings can misattribute contributions; needs periodic maintenance with contributor changes.
- **Study notes:** Includes typo/legacy aliases from old VCS eras (CVS/SVN/GitHub/GitLab noreply forms).

### `sources/base-system/networkmanager/.triage-policies.yml`
- **Purpose:** `gitlab-triage` automation policy for issue/MR labeling, stale handling, and contributor classification.
- **Important symbols/configuration:** `host_url`, `resource_rules` for `issues` and `merge_requests`, workflow label exclusivity, auto add/remove `help-needed::*` and `unassigned`, stale thresholds (4 months issues, 2 months MRs), core vs community contributor labeling, CI reminder thread for community MRs.
- **Dependencies:** `gitlab-triage` gem, GitLab API token, scheduled pipeline job (`triage:issues` in CI).
- **Integration role:** Encodes project workflow governance and reduces maintainer triage toil.
- **Risks:** Rule interactions/order can produce unexpected label churn; stale auto-comments may create noise; relies on scheduled CI and token health.
- **Study notes:** Policy mirrors triage semantics documented in `MAINTAINERS.md`.

### `sources/base-system/networkmanager/AUTHORS`
- **Purpose:** Minimal authorship pointer.
- **Important symbols/configuration:** Single team identity: `The NetworkManager Team <networkmanager@lists.freedesktop.org>`.
- **Dependencies:** None.
- **Integration role:** High-level attribution file for packaging/legal conventions.
- **Risks:** Not granular; individual attribution depends on Git history and `.mailmap`.
- **Study notes:** Intentional simplification vs legacy per-person author lists.

### `sources/base-system/networkmanager/CONTRIBUTING.md`
- **Purpose:** Comprehensive contributor guide spanning community process, coding style, build/test workflow, licensing, and architecture orientation.
- **Important symbols/configuration:** GitLab issue/MR process, logging guidance, triage label usage, licensing requirement for new contributions (`LGPL-2.1-or-later`), clang-format/checkpatch workflow, meson build/test commands, assertion policy (`g_return_*`, `nm_assert`, etc.), header/include conventions, git notes (`refs/notes/bugs`), code structure overview.
- **Dependencies:** Project scripts in `contrib/scripts`, CI conventions, meson/ninja, glib/GObject coding practices.
- **Integration role:** Primary human contract for how changes are proposed, formatted, tested, and legally contributed.
- **Risks:** Large document can drift from actual CI/tooling behavior; contributors may miss critical legal/style constraints without CI feedback.
- **Study notes:** Strongly coupled with `.clang-format`, `.git-blame-ignore-revs`, CI checks, and maintainer docs.

### `sources/base-system/networkmanager/COPYING`
- **Purpose:** Full GNU GPL v2 license text for GPL-covered project parts.
- **Important symbols/configuration:** Standard GPL-2.0 terms, redistribution/modification conditions, warranty disclaimer.
- **Dependencies:** Legal compliance in distribution workflows.
- **Integration role:** License anchor for daemon/historically GPL-covered components.
- **Risks:** Mixing GPL and LGPL components requires careful boundary handling.
- **Study notes:** No project-specific clauses visible here.

### `sources/base-system/networkmanager/COPYING.GFDL`
- **Purpose:** Full GNU Free Documentation License v1.1 text for documentation licensing.
- **Important symbols/configuration:** Standard GFDL terms on invariant sections, transparent copies, and modification/distribution rules.
- **Dependencies:** Documentation publishing/distribution processes.
- **Integration role:** Governs docs where this license applies.
- **Risks:** GFDL requirements can be cumbersome for downstream doc repackaging.
- **Study notes:** Generic FSF license text, no local custom amendments shown.

### `sources/base-system/networkmanager/COPYING.LGPL`
- **Purpose:** Full GNU LGPL v2.1 license text.
- **Important symbols/configuration:** Standard LGPL-2.1 terms for library linking/distribution and reverse-engineering allowance for relinking scenarios.
- **Dependencies:** Legal model for library components (notably libnm).
- **Integration role:** Enables broader linking use while preserving copyleft requirements on the library itself.
- **Risks:** Incorrect static/dynamic linking distribution practices can violate section 6 obligations.
- **Study notes:** CONTRIBUTING states new contributions must be `LGPL-2.1-or-later`.

### `sources/base-system/networkmanager/ChangeLog`
- **Purpose:** Deprecated changelog stub.
- **Important symbols/configuration:** Explicitly states changelog is no longer maintained since 2008; points to historical blob, commit history, and `NEWS`.
- **Dependencies:** Git history and `NEWS` as canonical change records.
- **Integration role:** Redirects users/tools away from legacy flat changelog expectations.
- **Risks:** Consumers expecting traditional changelog may miss release notes unless they follow links.
- **Study notes:** Useful indicator of project process maturity and source-of-truth shift.

### `sources/base-system/networkmanager/MAINTAINERS`
- **Purpose:** Legacy minimal maintainer contact file.
- **Important symbols/configuration:** Lists Lubomir Rintel with obfuscated email and user ID.
- **Dependencies:** None.
- **Integration role:** Simple metadata for maintainership identification.
- **Risks:** Can become stale or incomplete versus active maintainer set.
- **Study notes:** Superseded in practice by richer `MAINTAINERS.md` process doc.

### `sources/base-system/networkmanager/MAINTAINERS.md`
- **Purpose:** Maintainer playbook for triage, MR merging, backports, release process, and CI/release operational practices.
- **Important symbols/configuration:** Workflow labels (`workflow::*`, `help-needed::*`, `triaged::*`), merge strategy (`--no-ff` for multi-patch MRs), mandatory full URLs in commit messages, backport strategy (`git cherry-pick -x`, conflict handling by prerequisite backports), API symbol-versioning backport rules, release automation via `contrib/fedora/rpm/release.sh`, tier pass expectations, token/GPG prerequisites, versioning scheme.
- **Dependencies:** GitLab workflow, release scripts, CI pipeline behavior, contributor policy.
- **Integration role:** Operational source of truth for maintainers and release engineers.
- **Risks:** Process complexity increases human error risk (rebases, force-push timing, backport chain correctness); stale procedures can misalign with current infra.
- **Study notes:** Complements `CONTRIBUTING.md`; together they define contributor-to-maintainer lifecycle end to end.

