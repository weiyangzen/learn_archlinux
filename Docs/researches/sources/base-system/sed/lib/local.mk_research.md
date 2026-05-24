# Research: sources/base-system/sed/lib/local.mk

Source group: `group-004415-5aa15d41dee9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/sed/lib/.gitignore`

**Purpose**
- Ignores a very large set of files under `lib/`, mostly gnulib-provided C sources/headers and portability shims, plus generated support directories (`glthread/`, `malloc/`, `selinux/`, `sys/`, `unicase`, `unictype`).
- Keeps the `sed` repo clean when gnulib import/sync steps materialize files in `lib/`.

**Important symbols / configuration**
- Pattern style is explicit path entries like `/foo.c` and `/foo.h`, meaning “ignore exactly this file at `lib/` root.”
- Also includes wildcard `*.bak` and a few directory-level ignores (`/glthread/`, `/selinux/`, etc.).
- No comments, no negation rules (`!`), no glob-heavy logic beyond `*.bak`.

**Dependencies**
- Implicitly tied to gnulib machinery that generates or copies these files into `lib/`.
- Depends on Git ignore semantics; exact leading `/` anchors to this directory level.

**Integration role**
- Acts as build/import hygiene for `sed`’s gnulib-managed `lib` subtree.
- Prevents noisy `git status` output when portability modules are regenerated.

**Risks**
- Broad explicit ignore list can hide accidental/manual edits to tracked intent if contributors expect visibility in `git status`.
- Drift risk: if gnulib module set changes but `.gitignore` is not refreshed, new generated files may appear as untracked noise.
- Hard to maintain manually due to list size; likely intended to be tool-maintained.

**Study notes**
- Treat as generated/managed metadata, not hand-curated source logic.
- To understand why specific files are listed, inspect gnulib module selection in `gnulib.mk`/bootstrap tooling rather than this file alone.

---

## `sources/base-system/sed/lib/local.mk`

**Purpose**
- Minimal make fragment that integrates gnulib build rules into `lib/` by including `lib/gnulib.mk`.

**Important symbols / configuration**
- Single operative line: `include lib/gnulib.mk`.
- Header is GPL license boilerplate; no additional variables, targets, or conditionals.

**Dependencies**
- Hard dependency on `lib/gnulib.mk` existing and being up to date.
- Build behavior for this subtree is delegated almost entirely to gnulib-generated make rules.

**Integration role**
- Bridge file connecting sed’s Automake/Make build to gnulib’s generated library definitions.
- Central handoff point: without this include, gnulib sources in `lib/` would not be wired into the build as intended.

**Risks**
- If `gnulib.mk` is stale/missing, build integration breaks despite `local.mk` appearing valid.
- Because logic is delegated, troubleshooting requires following into generated `gnulib.mk`, not this file.

**Study notes**
- For real build behavior, inspect `lib/gnulib.mk` and top-level make/bootstrapping flow.
- This file is intentionally thin; it signals architecture (“gnulib owns lib build rules”) more than implementation detail.

