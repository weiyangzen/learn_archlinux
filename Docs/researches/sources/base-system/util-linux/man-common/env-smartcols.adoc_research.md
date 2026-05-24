# Research: sources/base-system/util-linux/man-common/env-smartcols.adoc

Source group: `group-009280-f409bb3adecc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/util-linux/man-common/Makemodule.am`
- **Purpose:** Automake fragment that defines `ADOCFILES_COMMON`, the shared AsciiDoc include/man-fragment set for util-linux manpage generation.
- **Important symbols/configuration:** `ADOCFILES_COMMON += ...` with 12 common `.adoc` files (including `translation.adoc`).
- **Dependencies:** Automake-based build logic and the listed files existing under `man-common/`.
- **Integration role:** Central source list for make/autotools pipeline; keeps common manpage snippets discoverable and install/build-consistent.
- **Risks:** Drift with Meson list (`meson.build`) can cause backend-specific missing docs or packaging inconsistencies.
- **Study notes:** Compare this list against Meson whenever adding/removing common snippets.

### `sources/base-system/util-linux/man-common/README.md`
- **Purpose:** Contributor guidance for rendering AsciiDoc manpages with `asciidoctor`.
- **Important symbols/configuration:** Example attributes: `release-version`, `adjtime_path`, `docdir`, `runstatedir`, optional `-a translation`.
- **Dependencies:** Requires `asciidoctor` manpage backend and files that consume those attributes.
- **Integration role:** Human-facing build recipe for local verification and translation-inclusive output.
- **Risks:** Attribute examples may age if source attributes change; contributors may assume all flags are globally required.
- **Study notes:** Confirms unused `-a` attributes are tolerated; footers already use relative `man-common` includes.

### `sources/base-system/util-linux/man-common/annotate.adoc`
- **Purpose:** Reusable option text for `--annotate[=when]`.
- **Important symbols/configuration:** `when` values: `always|never|auto`, default `auto`.
- **Dependencies:** Consuming manpages that include this fragment; terminal support for tooltip annotations.
- **Integration role:** Standardizes wording for annotate behavior across commands.
- **Risks:** Behavior claims depend on terminal capabilities and command implementation matching docs.
- **Study notes:** Pairs conceptually with `hyperlink.adoc` (same `when` pattern).

### `sources/base-system/util-linux/man-common/bugreports.adoc`
- **Purpose:** Shared “REPORTING BUGS” section.
- **Important symbols/configuration:** Hardcoded GitHub issue tracker URL.
- **Dependencies:** External tracker availability.
- **Integration role:** Single canonical bug-report pointer embedded in many manpages.
- **Risks:** URL ownership/location changes would require one-file update but impact all consumers.
- **Study notes:** Good example of why shared fragments reduce repetitive edits.

### `sources/base-system/util-linux/man-common/colors.adoc`
- **Purpose:** Shared `COLORS` section describing terminal color control.
- **Important symbols/configuration:** `/etc/terminal-colors.d/{command}.disable`, `/etc/terminal-colors.d/disable`, `$NO_COLOR` (since 2.41), user overrides via `$XDG_CONFIG_HOME`/`$HOME/.config`.
- **Dependencies:** `terminal-colors.d(5)` behavior and environment variables.
- **Integration role:** Documents global/per-command/user-level color policy consistently for tools that support colorization.
- **Risks:** Version-specific statement (`since 2.41`) must stay accurate across releases/branches.
- **Study notes:** Explicitly clarifies that directories may not exist even when default coloring is on.

### `sources/base-system/util-linux/man-common/env-smartcols.adoc`
- **Purpose:** Shared environment variable docs for libsmartcols-related behavior.
- **Important symbols/configuration:** `LIBSMARTCOLS_DEBUG`, `LIBSMARTCOLS_DEBUG_PADDING`, conditional `LIBSMARTCOLS_JSON=compact|lines`.
- **Dependencies:** libsmartcols runtime and AsciiDoc conditional `ifdef::smartcols-json[]`.
- **Integration role:** Injects consistent env-var docs into commands using smartcols output.
- **Risks:** Conditional block can silently disappear if `smartcols-json` attribute is not set as expected.
- **Study notes:** JSON formatting fallback is “pretty-printed” for unset/invalid values.

### `sources/base-system/util-linux/man-common/footer-config.adoc`
- **Purpose:** Shared AVAILABILITY footer for configuration files.
- **Important symbols/configuration:** Placeholder `*{configfile}*`; translator guard comment.
- **Dependencies:** Caller must define `configfile` attribute.
- **Integration role:** Reusable package-origin statement for config-file manpages.
- **Risks:** Missing attribute substitution yields broken/manually odd output.
- **Study notes:** Translation comment indicates placeholders must remain untranslated.

### `sources/base-system/util-linux/man-common/footer-lib.adoc`
- **Purpose:** Shared AVAILABILITY footer for libraries.
- **Important symbols/configuration:** Placeholders `{lib}` and `{firstversion}`.
- **Dependencies:** Caller-defined attributes for library name and introduction version.
- **Integration role:** Standardized library provenance/version statement.
- **Risks:** Incorrect `firstversion` metadata propagates to all including pages.
- **Study notes:** Also includes translator directive to preserve placeholder tokens.

### `sources/base-system/util-linux/man-common/footer.adoc`
- **Purpose:** Shared AVAILABILITY footer for commands.
- **Important symbols/configuration:** Placeholder `{command}`.
- **Dependencies:** Command manpage attribute setup.
- **Integration role:** Default package-origin footer for executable manpages.
- **Risks:** If `{command}` is unset/mismatched, footer text degrades.
- **Study notes:** Most generic of the three footer variants (`command`/`config`/`lib`).

### `sources/base-system/util-linux/man-common/help-version.adoc`
- **Purpose:** Shared option docs for `--help` and `--version`.
- **Important symbols/configuration:** `-h, --help` and `-V, --version` definition list entries.
- **Dependencies:** Including command actually supports these options.
- **Integration role:** Eliminates duplicate boilerplate across manpages.
- **Risks:** Commands with nonstandard behavior could become incorrectly documented if this is included blindly.
- **Study notes:** Demonstrated in `manpage-stub.adoc` as common-options include.

### `sources/base-system/util-linux/man-common/hyperlink.adoc`
- **Purpose:** Reusable option text for `--hyperlink[=when]`.
- **Important symbols/configuration:** `always|never|auto`, default `auto`, terminal-only behavior in `auto`.
- **Dependencies:** Terminal hyperlink support and command implementation.
- **Integration role:** Consistent documentation for hyperlink-capable commands.
- **Risks:** Terminal ecosystem differences may cause user-visible behavior variance.
- **Study notes:** Structure mirrors `annotate.adoc`, useful for consistency checks.

### `sources/base-system/util-linux/man-common/in-bytes.adoc`
- **Purpose:** Shared explanatory text for “sizes in bytes” mode.
- **Important symbols/configuration:** Binary base (1024), shorthand unit letters (`K, M, G` for KiB/MiB/GiB).
- **Dependencies:** Command output formatting behavior.
- **Integration role:** Standard wording for size-unit semantics across tools.
- **Risks:** Could conflict with commands that use SI (1000-based) units if misapplied.
- **Study notes:** Fragment appears intended to follow an option line in host manpage.

### `sources/base-system/util-linux/man-common/manpage-stub.adoc`
- **Purpose:** Template/example manpage demonstrating util-linux AsciiDoc conventions.
- **Important symbols/configuration:** Front-matter attrs (`:doctype: manpage`, `:man source: util-linux {release-version}`, `:command:`), include usage (`help-version`, `bugreports`, `footer`, conditional `translation`), po4a translation hints/comments.
- **Dependencies:** AsciiDoc include resolution, `release-version` attribute, po4a translation workflow.
- **Integration role:** Style/reference artifact for authors; not meant as production manpage.
- **Risks:** If template diverges from current best practices, new docs may copy outdated patterns.
- **Study notes:** Explicit guidance: avoid wrapping lines in paragraphs due to po4a behavior; test generated roff.

### `sources/base-system/util-linux/man-common/meson.build`
- **Purpose:** Meson-side file list for common manpage AsciiDoc fragments.
- **Important symbols/configuration:** `man_common_adocs = files(...)` containing same logical set as Automake list.
- **Dependencies:** Meson build definitions and listed file presence.
- **Integration role:** Build-system parity with autotools for shared manpage resources.
- **Risks:** List skew vs `Makemodule.am` causes backend-specific build/package mismatch.
- **Study notes:** Contains `translation.adoc`; parity checks should be automated if possible.

### `sources/base-system/util-linux/man-common/translation.adoc`
- **Purpose:** Shared TRANSLATION section and bug-report contact placeholder for translated manpages.
- **Important symbols/configuration:** GNU Translation Project URL; placeholder `<%1>` for translation-team mailing list.
- **Dependencies:** Translation pipeline/tooling to substitute `%1`; inclusion guarded by `translation` attribute in callers.
- **Integration role:** Standard translation-credit/reporting block across localized manpages.
- **Risks:** Unsubstituted `%1` leaks placeholder into published docs if pipeline misses replacement.
- **Study notes:** Includes translator-only comment block clarifying `%1` replacement requirement.

