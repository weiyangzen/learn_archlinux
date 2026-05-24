# Research: sources/multimedia/gstreamer/subprojects/gst-docs/markdown/frequently-asked-questions/troubleshooting.md

Source group: `group-023940-ac30525cc16c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `dependencies.md`
- **Purpose:** FAQ entry clarifying GStreamer’s dependency model and dispelling assumptions (X11/GNOME hard deps, MIDI status, plugin ecosystem interoperability).
- **Important symbols/config:** Mandatory deps explicitly named (`GLib 2.0`, `liborc`, toolchain basics). Mentions runtime-discovered wrapper plugins (`LADSPA`, `LV2`), MIDI-related elements (`alsamidisrc`, `midiparse`, `fluiddec`, `wildmidi`, `timidity`), caps format `audio/x-midi-events`.
- **Dependencies:** Distinguishes hard core deps from optional plugin-level deps; emphasizes modular optionality.
- **Integration role:** Sets architectural expectations for users evaluating install footprint and headless/server use; links to plugin docs and external standards.
- **Risks:** “Rudimentary MIDI support” signals partial feature coverage; users may over-assume completeness. External LV2 link is plain HTTP.
- **Study notes:** Treat as policy-level guidance; verify actual plugin availability per build/package using `gst-inspect-1.0`.

### `developing.md`
- **Purpose:** Developer FAQ for building, debugging, versioning, contribution workflow, and translation process.
- **Important symbols/config:** `pkg-config` usage (`--cflags --libs gstreamer-1.0`), legacy `libtool` invocation, Meson-based development env reference, `gst-indent-1.0`, GitLab `main` branch MR target, semver interpretation incl. odd/even MINOR policy and NANO=1 git snapshots.
- **Dependencies:** Build-tool dependencies (`pkg-config`, compiler, optionally `libtool`, Meson); community tooling dependencies (Matrix, GitLab, Discourse, Translation Project).
- **Integration role:** Bridges local app development with project governance (style, MR process, communication channels).
- **Risks:** Contains explicit FIXME markers (Windows/macOS/meson updates, deprecated GConf note), so some operational instructions are historical.
- **Study notes:** Separate stable process guidance (GitLab/main/style) from older autotools/libtool-era details.

### `general.md`
- **Purpose:** High-level positioning FAQ (what GStreamer is/isn’t, language choice rationale, platform/community relationships, licensing overview at a glance).
- **Important symbols/config:** High-level APIs/elements named (`GstPlayer`, `playbin`, `playbin3`); diagnostic command `gst-inspect-1.0 <plugin name>`.
- **Dependencies:** Conceptual dependency on plugin availability for format support; notes toolkit/OS independence.
- **Integration role:** Onboarding context document that frames architectural decisions before technical deep-dive.
- **Risks:** Some historical/community references may age (app list URL, KDE/GNOME relationship specifics).
- **Study notes:** Useful for communicating project scope to newcomers and stakeholders; less suitable for precise implementation details.

### `getting.md`
- **Purpose:** Acquisition/install FAQ: binaries, distro packages, source, git; version-series guidance (0.10 vs 1.x).
- **Important symbols/config:** `PKG_CONFIG_PATH` example, `sudo ldconfig`, versioned tool naming (`gst-launch-1.0`, `gst-inspect-1.0`), plugin module naming conventions.
- **Dependencies:** Heavy focus on package/source dependency coordination across modules and prefixes.
- **Integration role:** Entry point for environment setup; directs users to preferred install paths by use case.
- **Risks:** Contains legacy references to 0.10 and old module names; one anchor likely incorrect (`git` bullet points to `#getting-gstreamer-packages`).
- **Study notes:** For modern setups, prioritize the “1.x only” and packaging caution; treat 0.10 content as historical compatibility context.

### `git.md`
- **Purpose:** Minimal redirect page for “build from git”.
- **Important symbols/config:** Single link target: `installing/building-from-source-using-meson.md`.
- **Dependencies:** Depends entirely on target build-from-source page.
- **Integration role:** Navigation shim in FAQ structure.
- **Risks:** If target path changes, this page becomes a dead-end.
- **Study notes:** No substantive guidance here; use linked Meson doc for real procedures.

### `index.md`
- **Purpose:** FAQ landing page and navigation map.
- **Important symbols/config:** Front matter `render-subpages: false`; links to General, Getting, Git FAQs.
- **Dependencies:** Depends on relative links remaining valid.
- **Integration role:** Primary entry routing for docs readers.
- **Risks:** Navigation quality is only as good as downstream page freshness.
- **Study notes:** Good place to assess documentation information architecture quickly.

### `legal.md`
- **Purpose:** Historical legal Q&A around GPL/LGPL/patents and distribution scenarios.
- **Important symbols/config:** Explicit hypothetical bundling scenarios (GPL app + LGPL framework + proprietary codec), references GPL/LGPL sections conceptually.
- **Dependencies:** Depends on FSF legal interpretation framing and patent-jurisdiction assumptions.
- **Integration role:** Supplemental legal context linked from licensing guidance.
- **Risks:** Marked by FIXME as likely outdated; legal advice is jurisdiction- and time-sensitive; includes typo (“fictituous”).
- **Study notes:** Treat as historical/community position, not current legal counsel.

### `licensing.md`
- **Purpose:** Detailed licensing policy/guidance for contributors, plugin authors, and application developers using GStreamer.
- **Important symbols/config:** Core policy points: core/module contributions should be LGPL-compatible; nuanced plugin acceptance rules (LGPL/MIT/BSD exceptions, GPL-library-linking cases), module placement implications (`good/base/core` vs `ugly`, incubation in `bad`), suggested GPL exception text, LGPL recommendation.
- **Dependencies:** Depends conceptually on GPL/LGPL compatibility and patent landscape; cross-links `legal.md`.
- **Integration role:** Normative policy document influencing contribution acceptance and downstream app licensing strategy.
- **Risks:** Contains opinion/community-consensus framing, not authoritative legal determination; explicit FIXME suggests planned consolidation/update.
- **Study notes:** Key doc for policy interpretation during contribution review and packaging decisions.

### `mono-repository.md`
- **Purpose:** Migration FAQ for 2021 monorepo transition and contributor workflow updates.
- **Important symbols/config:** Transition date (28 Sep 2021), branch shift (`master` → `main`), migration scripts (`scripts/move_mrs_to_monorepo.py`, `scripts/rebase-branch-from-old-module.py`), token env var `GITLAB_API_TOKEN`, subtree cherry-pick hint `--strategy=subtree`, module exceptions (Rust bindings/plugins, cerbero separate).
- **Dependencies:** Strong dependency on GitLab workflows, scripts availability, and contributor permissions/tokens.
- **Integration role:** Operational playbook for moving MRs/issues/branches and adapting CI/build workflows post-monorepo.
- **Risks:** Highly time-bound; branch/archive expectations and script behavior may drift; includes credential example strings that must never be treated as real secrets.
- **Study notes:** Valuable historical migration reference; verify current repository policies before executing workflow steps.

### `troubleshooting.md`
- **Purpose:** FAQ for missing plugins and segmentation fault triage/reporting.
- **Important symbols/config:** `gst-inspect-1.0`, gdb workflow (`set args`, `run`, `bt`, `info threads`, thread switching), mentions `config.log`.
- **Dependencies:** Debugging requires symbolized builds and proper plugin install/build dependency chain.
- **Integration role:** Support path from user symptom to actionable diagnostics for app/GStreamer maintainers.
- **Risks:** Some advice is autotools-era (“configure” in source/git builds) and may mismatch Meson-centric workflows; minor typo (“Mayb”).
- **Study notes:** Keep as incident-response checklist, but adapt build-system-specific steps per current tooling.

### `using.md`
- **Purpose:** Practical “first-use” FAQ with verification, playback, plugin inspection, CLI recipes, and bug-report pointers.
- **Important symbols/config:** Core commands: `gst-inspect-1.0`, `gst-launch-1.0`, `gst-play-1.0`; example elements (`fakesrc`, `fakesink`, `videotestsrc`, `decodebin`, `playbin`, sink variants like `pulsesink`, `autovideosink`, `autoaudiosink`).
- **Dependencies:** Relies on installed plugin sets and platform-specific sinks; bug reporting depends on GitLab account.
- **Integration role:** Hands-on bridge between installation and real pipeline usage; complements `getting.md` and `troubleshooting.md`.
- **Risks:** Contains stale/broken internal anchors (`#chapter-getting`, `#using-bugs-where`, placeholder `[???]`), and some sink examples are platform-specific/legacy (`xvimagesink`).
- **Study notes:** Good command cookbook; cross-check links/anchors during docs maintenance.

