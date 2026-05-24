# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-good/README.static-linking

Source group: `group-024927-d846f3eac742`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/.gitignore`
- **Purpose:** Excludes editor backups, IDE artifacts, OS metadata, and Meson build directories from VCS.
- **Important symbols/configuration:** `*~`, `*.bak`, `Build`, `*.user`, `*.suo`, `*.ipch`, `*.sdf`, `*.opensdf`, `*.DS_Store`, `/build`, `/_build`, `/subprojects`.
- **Dependencies:** Implicitly tied to Meson out-of-tree builds and common IDEs (Visual Studio/QtCreator-style files).
- **Integration role:** Keeps the plugin module clean in monorepo/subproject workflows where Meson may vendor dependencies into `subprojects/`.
- **Risks:** Ignoring `/subprojects` can hide local wrap/subproject changes if someone expects them to be tracked.
- **Study notes:** Confirm whether this subtree is always consumed as vendored source (ignore is appropriate) or also as a development repo (may need tighter exceptions).

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/COPYING`
- **Purpose:** Full GNU LGPL v2.1 license text for this component.
- **Important symbols/configuration:** Core redistribution/modification/linking terms (Sections 1–6), patent/conflict clauses (11–12), warranty disclaimer (15–16).
- **Dependencies:** Legal dependency for all distribution modes, especially static linking and modified binary redistribution.
- **Integration role:** Governs licensing for plugin code and derivative distributions; referenced by compliance docs and packaging obligations.
- **Risks:** Non-compliance risk is high for static linking/proprietary redistribution if relinkability/source-offer duties are missed.
- **Study notes:** Cross-read with `README.static-linking` to map legal text to operational compliance steps.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/MAINTAINERS`
- **Purpose:** Defines project governance source-of-truth and support channel.
- **Important symbols/configuration:** Maintainers are the GitLab group members; contact is `gstreamer-devel@lists.freedesktop.org`.
- **Dependencies:** External dependency on GitLab group membership page for current maintainer list.
- **Integration role:** Routes maintainer-related issues away from static file ownership to dynamic group ownership.
- **Risks:** File intentionally avoids named maintainers; offline readers may not know current owners without network access.
- **Study notes:** For contributor workflows, pair this with issue tracker metadata in `gst-plugins-good.doap`.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/README.static-linking`
- **Purpose:** Practical compliance guidance for LGPL when distributing statically linked GStreamer binaries (draft, non-legal advice).
- **Important symbols/configuration:** Required actions: disclose LGPL use, provide LGPL source changes, provide relink path/object files/toolchain instructions; warns about mixing with stricter licenses (e.g., GPL libraries).
- **Dependencies:** Depends on LGPL interpretation from `COPYING`; references platform constraints (notably historical iOS/App Store constraints) and real-world compliance bundle example (Cisco Jabber).
- **Integration role:** Bridges legal text and engineering release process for distributors of apps embedding these plugins.
- **Risks:** Marked “DRAFT, April 2013”; may contain outdated platform-policy assumptions and should not be treated as authoritative legal counsel.
- **Study notes:** Use as checklist seed, then validate against current distribution channel terms and legal review.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst-plugins-good.doap`
- **Purpose:** DOAP metadata: project identity, repository links, license, bug tracker, and release history.
- **Important symbols/configuration:**  
  - `<shortname>gst-plugins-good</shortname>`, LGPL license, bug DB URL, Git repo location.  
  - Extensive `<release>` list; latest shown here includes `1.29.1` (created `2026-03-22`).
- **Dependencies:** Consumed by tooling/scripts; Meson later references this file for release-date extraction in stable release builds.
- **Integration role:** Machine-readable project metadata for ecosystem tooling and release automation.
- **Risks:** Mixed `http`/`https` and legacy links may age; metadata drift can break scripts relying on exact release entries.
- **Study notes:** Verify consistency with `meson.build` version (`1.29.1.1`) and release automation scripts in `scripts/`.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/meson.build`
- **Purpose:** Primary build orchestration for `gst-plugins-good` (project config, feature detection, deps, subdirs, packaging, dist scripts).
- **Important symbols/configuration:**  
  - Project version `1.29.1.1`; stable/dev computed from minor/micro.  
  - Core requirements: `glib >= 2.64.0`, `orc >= 0.4.34`, GStreamer deps by module (`gstreamer-1.0`, base/net/controller/check/pbutils/etc.).  
  - Compiler/linker tuning: MSVC warning policy, `-fvisibility=hidden`, `-fno-strict-aliasing`, optional `-Wl,-z,nodelete`, warning flag sets.  
  - Generated config macros in `cdata` (`HAVE_*`, sizes, `GST_LICENSE`, package strings, debug/check toggles).  
  - Optional subsystems: OpenGL split deps, Orc/orcc regeneration targets, NASM path for x86_64 asm, NLS/po, docs/tests/examples.  
  - Build flow: enters `gst/`, `sys/`, `ext/`, `tests/`, `docs/`; generates `config.h`; declares plugin deps and optional per-plugin `.pc` generation (shared vs static behavior differs).
- **Dependencies:** Meson `>=1.4`, C (optional C++/ObjC/ObjC++), Python scripts, pkg-config ecosystem, platform-specific toolchains/libraries.
- **Integration role:** Central contract between options (`meson.options`), source tree subdirs, external libraries, and packaging output.
- **Risks:**  
  - Platform complexity (Darwin/iOS/Windows/MSVC/OpenGL variants) can cause config skew.  
  - Auto-detection may produce non-reproducible feature matrices across hosts.  
  - Scripted steps (release-date extraction, changelog/dist scripts) can fail if metadata/scripts drift.
- **Study notes:** Next pass should inspect subdir `meson.build` files (`gst`, `sys`, `ext`) to map each option/dependency to concrete plugin targets.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/meson.options`
- **Purpose:** Declares user-facing Meson feature/options matrix for plugins, platform integrations, and common build behavior.
- **Important symbols/configuration:**  
  - Large set of plugin feature toggles (mostly `feature=auto`), split between no-external-dep and external-dep plugins.  
  - Specialized knobs: `hls-crypto` backend selector, `soup-version`, Qt detection method/features, V4L2 probes/libv4l2/gudev, Raspberry Pi include/lib paths.  
  - Common infra toggles: `examples`, `tests`, `nls`, `orc`, `orc-compiler`, `asm`, docs, package metadata strings, GLib debug/assert/check behavior.  
  - Backward-compat deprecated aliases (`gobject-cast-checks`, `glib-asserts`, `glib-checks`) mapped to newer options.
- **Dependencies:** Option values are consumed in `meson.build` and deeper subdir build files to gate dependency resolution and target creation.
- **Integration role:** Main ABI/feature surface for distributors and CI build profiles.
- **Risks:** `auto` defaults can hide missing deps until runtime expectations fail; deprecated options may mask migration debt in downstream build scripts.
- **Study notes:** Build-profile research should define explicit “minimal”, “desktop-full”, and “compliance/static” option sets to reduce nondeterminism.

