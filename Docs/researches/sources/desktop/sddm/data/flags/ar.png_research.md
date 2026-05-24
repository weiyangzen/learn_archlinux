# Research: sources/desktop/sddm/data/flags/ar.png

Source group: `group-017517-4cb6d165958b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

Common integration anchor (applies to every file in this group):
- Loader: [LayoutBox.qml#L50](/home/sansha/Github/learn_archlinux/sources/desktop/sddm/components/2.0/LayoutBox.qml#L50) uses `source: "${DATA_INSTALL_DIR}/flags/%1.png".arg(...shortName...)`, fallback text/code `zz`.
- Install path: [data/CMakeLists.txt#L1](/home/sansha/Github/learn_archlinux/sources/desktop/sddm/data/CMakeLists.txt#L1) installs the whole `flags/` directory.

### `ae.png`
- Purpose/config/deps/role: keyboard-layout flag asset keyed by `shortName=ae`; PNG `60x40`, `2-bit colormap`, non-interlaced; rendered in layout selector row image.
- Risks/study: very low palette depth; verify `ae` is emitted by keyboard model as expected.

### `am.png`
- Purpose/config/deps/role: `shortName=am`; PNG `60x40`, `2-bit colormap`, non-interlaced; used by layout dropdown image.
- Risks/study: low-color quantization; ensure naming matches runtime short code.

### `ar.png`
- Purpose/config/deps/role: `shortName=ar`; PNG `60x40`, `8-bit RGBA`, non-interlaced; shown for matching layout entry.
- Risks/study: alpha edges depend on theme background contrast.

### `at.png`
- Purpose/config/deps/role: `shortName=at`; PNG `60x40`, `8-bit RGBA`, non-interlaced.
- Risks/study: standard asset; main risk is short-name mismatch.

### `az.png`
- Purpose/config/deps/role: `shortName=az`; PNG `60x40`, `8-bit colormap`, non-interlaced.
- Risks/study: palette asset; confirm no visible banding in scaled rendering.

### `bd.png`
- Purpose/config/deps/role: `shortName=bd`; PNG `60x40`, `8-bit RGB`, non-interlaced.
- Risks/study: no alpha channel; opaque edges/background must be intentional.

### `be.png`
- Purpose/config/deps/role: `shortName=be`; PNG `60x40`, `8-bit RGBA`, non-interlaced.
- Risks/study: standard.

### `bg.png`
- Purpose/config/deps/role: `shortName=bg`; PNG `60x40`, `8-bit RGB`, non-interlaced.
- Risks/study: opaque-only icon; check background assumptions.

### `bh.png`
- Purpose/config/deps/role: `shortName=bh`; PNG `60x40`, `8-bit colormap`, non-interlaced.
- Risks/study: palette constraints may affect crisp symbols.

### `br.png`
- Purpose/config/deps/role: `shortName=br`; PNG `60x40`, `8-bit RGBA`, non-interlaced.
- Risks/study: standard.

### `by.png`
- Purpose/config/deps/role: `shortName=by`; PNG `60x40`, `8-bit colormap`, non-interlaced.
- Risks/study: palette-based quality tradeoff.

### `ca.png`
- Purpose/config/deps/role: `shortName=ca`; PNG `60x40`, `8-bit RGBA`, non-interlaced.
- Risks/study: standard.

### `ch.png`
- Purpose/config/deps/role: `shortName=ch`; PNG `60x40`, `8-bit RGBA`, non-interlaced.
- Risks/study: standard.

### `cu.png`
- Purpose/config/deps/role: `shortName=cu`; PNG `60x40`, `8-bit RGBA`, non-interlaced.
- Risks/study: code-to-layout semantics may be ambiguous; verify upstream mapping.

### `cz.png`
- Purpose/config/deps/role: `shortName=cz`; PNG `60x40`, `8-bit RGBA`, non-interlaced.
- Risks/study: standard.

### `de.png`
- Purpose/config/deps/role: `shortName=de`; PNG `60x40`, `8-bit RGBA`, non-interlaced.
- Risks/study: standard.

### `dj.png`
- Purpose/config/deps/role: `shortName=dj`; PNG `59x40`, `4-bit colormap`, non-interlaced.
- Risks/study: nonstandard width (`59`) can create slight visual inconsistency vs `60x40` peers.

### `dk.png`
- Purpose/config/deps/role: `shortName=dk`; PNG `60x40`, `8-bit RGBA`, non-interlaced.
- Risks/study: standard.

### `dz.png`
- Purpose/config/deps/role: `shortName=dz`; PNG `60x40`, `2-bit colormap`, non-interlaced.
- Risks/study: very limited colors; inspect icon legibility at UI scale.

### `ee.png`
- Purpose/config/deps/role: `shortName=ee`; PNG `60x40`, `8-bit RGBA`, non-interlaced.
- Risks/study: standard.

### `eg.png`
- Purpose/config/deps/role: `shortName=eg`; PNG `60x40`, `8-bit colormap`, non-interlaced.
- Risks/study: palette-heavy file; verify emblem details remain clear.

### `es.png`
- Purpose/config/deps/role: `shortName=es`; PNG `60x40`, `8-bit RGBA`, non-interlaced.
- Risks/study: standard.

### `eu.png`
- Purpose/config/deps/role: `shortName=eu`; PNG `60x40`, `8-bit RGBA`, non-interlaced.
- Risks/study: non-country code in many contexts; confirm intended keyboard code usage.

### `fi.png`
- Purpose/config/deps/role: `shortName=fi`; PNG `60x40`, `8-bit RGBA`, non-interlaced.
- Risks/study: standard.

### `fr.png`
- Purpose/config/deps/role: `shortName=fr`; PNG `60x40`, `8-bit RGBA`, non-interlaced.
- Risks/study: standard.

### `gb.png`
- Purpose/config/deps/role: `shortName=gb`; PNG `60x40`, `8-bit RGBA`, non-interlaced.
- Risks/study: potential duplication/overlap with `uk.png`; keep both mapping expectations clear.

### `ge.png`
- Purpose/config/deps/role: `shortName=ge`; PNG `60x40`, `2-bit colormap`, non-interlaced.
- Risks/study: low color depth.

### `gr.png`
- Purpose/config/deps/role: `shortName=gr`; PNG `60x40`, `8-bit RGBA`, non-interlaced.
- Risks/study: standard.

### `hr.png`
- Purpose/config/deps/role: `shortName=hr`; PNG `60x40`, `8-bit colormap`, non-interlaced.
- Risks/study: palette asset, likely optimized for size over fidelity.

### `hu.png`
- Purpose/config/deps/role: `shortName=hu`; PNG `60x40`, `8-bit RGBA`, non-interlaced.
- Risks/study: standard.

### `il.png`
- Purpose/config/deps/role: `shortName=il`; PNG `60x40`, `8-bit RGBA`, non-interlaced.
- Risks/study: standard.

### `in.png`
- Purpose/config/deps/role: `shortName=in`; PNG `60x40`, `8-bit RGBA`, non-interlaced.
- Risks/study: standard.

### `iq.png`
- Purpose/config/deps/role: `shortName=iq`; PNG `60x40`, `4-bit colormap`, non-interlaced.
- Risks/study: lower palette may impact fine script details.

### `is.png`
- Purpose/config/deps/role: `shortName=is`; PNG `60x40`, `8-bit RGBA`, non-interlaced.
- Risks/study: standard.

### `it.png`
- Purpose/config/deps/role: `shortName=it`; PNG `60x40`, `8-bit RGBA`, non-interlaced.
- Risks/study: standard.

### `jo.png`
- Purpose/config/deps/role: `shortName=jo`; PNG `60x40`, `8-bit colormap`, non-interlaced.
- Risks/study: palette compression vs detail tradeoff.

### `jp.png`
- Purpose/config/deps/role: `shortName=jp`; PNG `60x40`, `8-bit RGBA`, non-interlaced.
- Risks/study: standard.

### `km.png`
- Purpose/config/deps/role: `shortName=km`; PNG `60x40`, `1-bit colormap`, non-interlaced.
- Risks/study: extremely constrained color depth; likely stylized/minimal rendering only.

### `kr.png`
- Purpose/config/deps/role: `shortName=kr`; PNG `60x40`, `8-bit RGBA`, non-interlaced.
- Risks/study: standard.

### `kw.png`
- Purpose/config/deps/role: `shortName=kw`; PNG `60x40`, `2-bit colormap`, non-interlaced.
- Risks/study: low-bit palette.

### `la.png`
- Purpose/config/deps/role: `shortName=la`; PNG `60x40`, `4-bit colormap`, non-interlaced.
- Risks/study: ambiguous semantic code (`la` can mean multiple things in keyboard contexts); validate actual producer.

### `lb.png`
- Purpose/config/deps/role: `shortName=lb`; PNG `60x40`, `8-bit colormap`, non-interlaced.
- Risks/study: palette asset; check symbol clarity.

### `lt.png`
- Purpose/config/deps/role: `shortName=lt`; PNG `60x40`, `8-bit RGBA`, **interlaced**.
- Risks/study: only interlaced file in set; keep for compatibility/perf consistency review.

### `lv.png`
- Purpose/config/deps/role: `shortName=lv`; PNG `60x40`, `8-bit RGBA`, non-interlaced.
- Risks/study: standard.

### `ly.png`
- Purpose/config/deps/role: `shortName=ly`; PNG `60x40`, `2-bit colormap`, non-interlaced.
- Risks/study: low-bit palette.

### `ma.png`
- Purpose/config/deps/role: `shortName=ma`; PNG `60x40`, `2-bit colormap`, non-interlaced.
- Risks/study: low-bit palette.

### `mk.png`
- Purpose/config/deps/role: `shortName=mk`; PNG `60x40`, `8-bit RGB`, non-interlaced.
- Risks/study: no alpha channel.

### `mn.png`
- Purpose/config/deps/role: `shortName=mn`; PNG `60x40`, `8-bit RGB`, non-interlaced.
- Risks/study: no alpha; ensure opaque fill is intended.

### `mx.png`
- Purpose/config/deps/role: `shortName=mx`; PNG `69x40`, `8-bit RGBA`, non-interlaced.
- Risks/study: widest asset in set (`69x40`); visual scaling/padding may differ from `60x40` baseline.

### `nl.png`
- Purpose/config/deps/role: `shortName=nl`; PNG `60x40`, `8-bit RGBA`, non-interlaced.
- Risks/study: standard.

### `no.png`
- Purpose/config/deps/role: `shortName=no`; PNG `60x40`, `8-bit RGBA`, non-interlaced.
- Risks/study: standard.

### `om.png`
- Purpose/config/deps/role: `shortName=om`; PNG `60x40`, `8-bit colormap`, non-interlaced.
- Risks/study: palette detail limits.

### `pl.png`
- Purpose/config/deps/role: `shortName=pl`; PNG `60x40`, `8-bit RGBA`, non-interlaced.
- Risks/study: standard.

### `ps.png`
- Purpose/config/deps/role: `shortName=ps`; PNG `60x40`, `2-bit colormap`, non-interlaced.
- Risks/study: low-bit icon; confirm intended code (`ps`) from keyboard model.

### `pt.png`
- Purpose/config/deps/role: `shortName=pt`; PNG `60x40`, `8-bit RGBA`, non-interlaced.
- Risks/study: standard.

### `qa.png`
- Purpose/config/deps/role: `shortName=qa`; PNG `60x40`, `4-bit colormap`, non-interlaced.
- Risks/study: palette precision may affect serrated edge rendering.

### `qc.png`
- Purpose/config/deps/role: `shortName=qc`; PNG `60x40`, `8-bit RGBA`, non-interlaced.
- Risks/study: regional/non-ISO style code; keep if keyboard model emits `qc`.

### `ro.png`
- Purpose/config/deps/role: `shortName=ro`; PNG `60x40`, `8-bit RGBA`, non-interlaced.
- Risks/study: standard.

### `ru.png`
- Purpose/config/deps/role: `shortName=ru`; PNG `60x40`, `8-bit RGBA`, non-interlaced.
- Risks/study: standard.

### `sa.png`
- Purpose/config/deps/role: `shortName=sa`; PNG `60x40`, `4-bit colormap`, non-interlaced.
- Risks/study: lower palette for emblem/script detail.

### `sd.png`
- Purpose/config/deps/role: `shortName=sd`; PNG `60x40`, `4-bit colormap`, non-interlaced.
- Risks/study: code ambiguity possible; verify upstream short-name source.

### `se.png`
- Purpose/config/deps/role: `shortName=se`; PNG `64x40`, `8-bit RGBA`, non-interlaced.
- Risks/study: nonstandard width (`64`) may alter spacing balance in row layout.

### `si.png`
- Purpose/config/deps/role: `shortName=si`; PNG `60x40`, `8-bit RGBA`, non-interlaced.
- Risks/study: standard.

### `sk.png`
- Purpose/config/deps/role: `shortName=sk`; PNG `60x40`, `8-bit RGBA`, non-interlaced.
- Risks/study: standard.

### `so.png`
- Purpose/config/deps/role: `shortName=so`; PNG `60x40`, `4-bit colormap`, non-interlaced.
- Risks/study: palette-limited asset.

### `sr.png`
- Purpose/config/deps/role: `shortName=sr`; PNG `60x40`, `8-bit RGBA`, non-interlaced.
- Risks/study: standard.

### `sy.png`
- Purpose/config/deps/role: `shortName=sy`; PNG `60x40`, `4-bit colormap`, non-interlaced.
- Risks/study: palette-limited asset.

### `th.png`
- Purpose/config/deps/role: `shortName=th`; PNG `60x40`, `8-bit RGBA`, non-interlaced.
- Risks/study: standard.

### `tn.png`
- Purpose/config/deps/role: `shortName=tn`; PNG `60x40`, `1-bit colormap`, non-interlaced.
- Risks/study: very coarse palette; verify recognizable shape at target size.

### `tr.png`
- Purpose/config/deps/role: `shortName=tr`; PNG `60x40`, `8-bit RGBA`, non-interlaced.
- Risks/study: standard.

### `ua.png`
- Purpose/config/deps/role: `shortName=ua`; PNG `60x40`, `2-bit colormap`, non-interlaced.
- Risks/study: low-bit palette.

### `uk.png`
- Purpose/config/deps/role: `shortName=uk`; PNG `60x40`, `8-bit RGBA`, non-interlaced.
- Risks/study: overlaps conceptually with `gb`; keep both only if both short codes are possible in keyboard data.

### `un.png`
- Purpose/config/deps/role: `shortName=un`; PNG `60x40`, `8-bit RGBA`, non-interlaced.
- Risks/study: nonstandard code; validate producer mapping.

### `us.png`
- Purpose/config/deps/role: `shortName=us`; PNG `60x40`, `8-bit RGBA`, non-interlaced.
- Risks/study: standard, likely high-hit asset.

### `uy.png`
- Purpose/config/deps/role: `shortName=uy`; PNG `60x40`, `8-bit RGBA`, non-interlaced.
- Risks/study: standard.

### `vn.png`
- Purpose/config/deps/role: `shortName=vn`; PNG `60x40`, `4-bit colormap`, non-interlaced.
- Risks/study: palette-limited.

### `ye.png`
- Purpose/config/deps/role: `shortName=ye`; PNG `60x40`, `4-bit colormap`, non-interlaced.
- Risks/study: palette-limited.

### `yu.png`
- Purpose/config/deps/role: `shortName=yu`; PNG `60x40`, `8-bit RGBA`, non-interlaced.
- Risks/study: legacy/deprecated geopolitical code risk; confirm still needed for active keyboard short names.

### `zz.png`
- Purpose/config/deps/role: `shortName=zz`; PNG `60x40`, `4-bit colormap`, non-interlaced; explicit fallback target when no concrete layout item/code is available.
- Risks/study: critical fallback asset; deleting/renaming breaks graceful degradation path in layout selector.

