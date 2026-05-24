# Research: sources/virtualization-containers/moby/vendor/github.com/coreos/go-semver/LICENSE

Source group: `group-033259-bf8a39ea4d4b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/coreos/go-semver/LICENSE`

### Purpose
Defines the full Apache License 2.0 terms governing the vendored `coreos/go-semver` code.

### Important symbols / configuration
No code symbols. Key legal constructs:
- Definitions (`Work`, `Derivative Works`, `Contribution`, `Contributor`)
- Copyright grant (Section 2)
- Patent grant + patent-termination trigger on litigation (Section 3)
- Redistribution conditions (Section 4 a–d), including preserving notices and handling `NOTICE`
- Warranty disclaimer and liability limitation (Sections 7–8)

### Dependencies
- Normatively references Apache 2.0 text URL: `http://www.apache.org/licenses/`
- Operationally depends on downstream distributors preserving this license text and required notices.

### Integration role
Acts as the legal basis allowing Moby to vendor and redistribute `go-semver` under Apache-2.0 terms, including in source/binary distributions.

### Risks
- Compliance risk if redistribution conditions are missed (license copy, change notices, retained attributions).
- Patent risk if an entity initiates relevant patent litigation (license termination clause).
- Packaging risk if NOTICE handling is incorrect when redistributing derivatives.

### Study notes
For repo-wide compliance review, map Section 4 requirements to build/release artifacts (source tarballs, container images, docs bundles) and verify attribution propagation paths.

---

## FILE: `sources/virtualization-containers/moby/vendor/github.com/coreos/go-semver/NOTICE`

### Purpose
Provides third-party attribution text required/expected alongside Apache-2.0 distribution for this dependency.

### Important symbols / configuration
No code symbols. Contains:
- Project identity: `CoreOS Project`
- Copyright line: `Copyright 2018 CoreOS, Inc`
- Attribution statement and origin URL (`http://www.coreos.com/`)

### Dependencies
- Tied to Apache-2.0 Section 4(d) behavior for NOTICE propagation in derivative redistributions.

### Integration role
Supplies attribution material that should be preserved in downstream NOTICE/attribution outputs when this vendored component is redistributed.

### Risks
- Omission from distribution artifacts can create licensing/attribution noncompliance.
- Risk of stale or fragmented attribution if vendor sync/update processes do not preserve NOTICE files consistently.

### Study notes
Check whether top-level Moby attribution aggregation includes this NOTICE content or otherwise preserves equivalent third-party attribution in release outputs.

