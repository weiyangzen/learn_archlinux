## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-13-2.png`
- Purpose/integration: Offline OSM tile asset consumed by Plasma `timezoneselector` fallback tile loader.
- Config/symbols: indexed PNG, `256x256`, `bd=8`, `ct=3`, `PLTE=49`, `IDAT=520`, file `736B`.
- Risks/study notes: low-detail tile; check seam continuity against neighboring `13-*` tiles.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-13-3.png`
- Purpose/integration: Same role; tile in the same x-band (`13`) with higher visual detail.
- Config/symbols: indexed PNG, `PLTE=89`, `IDAT=1652`, file `1988B`.
- Risks/study notes: medium decode cost; likely mixed land/water boundary.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-13-4.png`
- Purpose/integration: Offline fallback tile.
- Config/symbols: indexed PNG, `bd=1`, `ct=3`, `PLTE=1`, `IDAT=31`, file `103B`.
- Risks/study notes: placeholder/flat tile (duplicate class); verify expected for out-of-coverage area.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-13-5.png`
- Purpose/integration: Offline tile for same coordinate strip.
- Config/symbols: indexed PNG, `PLTE=33`, `IDAT=455`, file `623B`.
- Risks/study notes: sparse-content tile; low risk except edge alignment.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-13-6.png`
- Purpose/integration: Offline tile with dense map geometry.
- Config/symbols: indexed PNG, `PLTE=103`, `IDAT=2646`, file `3024B`.
- Risks/study notes: high compressed payload; potential hot spot if many similar tiles decode at once.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-13-7.png`
- Purpose/integration: Same fallback role.
- Config/symbols: indexed PNG, `PLTE=113`, `IDAT=2539`, file `2947B`.
- Risks/study notes: dense visual content; likely urban/coast complexity.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-13-8.png`
- Purpose/integration: Offline tile, high-detail peer of `13-6/7`.
- Config/symbols: indexed PNG, `PLTE=115`, `IDAT=3051`, file `3465B`.
- Risks/study notes: largest in this sub-block; watch memory churn on repeated redraw.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-13-9.png`
- Purpose/integration: Offline fallback tile.
- Config/symbols: indexed PNG, `PLTE=92`, `IDAT=1048`, file `1393B`.
- Risks/study notes: moderate complexity; confirm palette consistency with neighbors.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-14-0.png`
- Purpose/integration: Offline tile in next x-band.
- Config/symbols: indexed PNG, `bd=1`, `PLTE=1`, `IDAT=31`, file `103B`.
- Risks/study notes: shared placeholder hash family (`dup31`); intentional blank likely.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-14-1.png`
- Purpose/integration: Offline fallback tile.
- Config/symbols: same minimal placeholder profile as `14-0`.
- Risks/study notes: duplicate blank tile; acceptable if ocean/empty region.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-14-10.png`
- Purpose/integration: Offline tile (y=10).
- Config/symbols: indexed PNG, `PLTE=43`, `IDAT=373`, file `571B`.
- Risks/study notes: very sparse; verify no accidental data loss.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-14-11.png`
- Purpose/integration: Offline tile.
- Config/symbols: indexed PNG, `bd=8`, `PLTE=27`, `IDAT=165`, file `315B`.
- Risks/study notes: tiny payload; likely nearly empty.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-14-12.png`
- Purpose/integration: Offline tile.
- Config/symbols: indexed PNG, `PLTE=77`, `IDAT=862`, file `1162B`.
- Risks/study notes: moderate detail.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-14-13.png`
- Purpose/integration: Offline fallback.
- Config/symbols: minimal placeholder (`103B`, `bd=1`, `PLTE=1`).
- Risks/study notes: duplicate placeholder family (`dup27`).

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-14-14.png`
- Purpose/integration: Offline fallback.
- Config/symbols: same minimal placeholder profile (`dup27`).
- Risks/study notes: same as above.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-14-15.png`
- Purpose/integration: Offline fallback.
- Config/symbols: same minimal placeholder profile (`dup27`).
- Risks/study notes: same as above.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-14-2.png`
- Purpose/integration: High-detail tile for x=14,y=2.
- Config/symbols: indexed PNG, `PLTE=105`, `IDAT=1479`, file `1863B`.
- Risks/study notes: moderate/high detail.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-14-3.png`
- Purpose/integration: Offline map tile.
- Config/symbols: indexed PNG, `PLTE=104`, `IDAT=1563`, file `1944B`.
- Risks/study notes: similar complexity to `14-2`; seam checks recommended.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-14-4.png`
- Purpose/integration: Offline tile.
- Config/symbols: indexed PNG, `PLTE=91`, `IDAT=1168`, file `1510B`.
- Risks/study notes: medium complexity.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-14-5.png`
- Purpose/integration: Dense tile for x=14,y=5.
- Config/symbols: indexed PNG, `PLTE=142`, `IDAT=3100`, file `3595B`.
- Risks/study notes: heaviest in this x-band; potential decode hotspot.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-14-6.png`
- Purpose/integration: Offline tile.
- Config/symbols: indexed PNG, `PLTE=74`, `IDAT=799`, file `1090B`.
- Risks/study notes: moderate/light detail.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-14-7.png`
- Purpose/integration: Offline fallback tile.
- Config/symbols: minimal placeholder (`103B`, `bd=1`, `PLTE=1`, `dup31`).
- Risks/study notes: expected if this coordinate is empty.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-14-8.png`
- Purpose/integration: Dense fallback map tile.
- Config/symbols: indexed PNG, `PLTE=104`, `IDAT=2295`, file `2676B`.
- Risks/study notes: high compressed ratio; consider decode batching.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-14-9.png`
- Purpose/integration: Offline tile.
- Config/symbols: indexed PNG, `PLTE=98`, `IDAT=1503`, file `1866B`.
- Risks/study notes: moderate/high detail.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-15-0.png`
- Purpose/integration: Offline placeholder tile.
- Config/symbols: `103B`, `bd=1`, `PLTE=1`, `dup31`.
- Risks/study notes: repetitive placeholder asset.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-15-1.png`
- Purpose/integration: Offline placeholder tile.
- Config/symbols: same as above (`dup31`).
- Risks/study notes: same.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-15-10.png`
- Purpose/integration: Offline tile.
- Config/symbols: indexed PNG, `PLTE=63`, `IDAT=759`, file `1017B`.
- Risks/study notes: medium detail.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-15-11.png`
- Purpose/integration: Offline tile (reduced bit depth).
- Config/symbols: indexed PNG, `bd=4`, `PLTE=10`, `IDAT=78`, file `177B`.
- Risks/study notes: highly simplified; watch for visible block/flat regions.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-15-12.png`
- Purpose/integration: Offline tile.
- Config/symbols: indexed PNG, `PLTE=90`, `IDAT=1135`, file `1474B`.
- Risks/study notes: medium complexity.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-15-13.png`
- Purpose/integration: Offline tile.
- Config/symbols: indexed PNG, `PLTE=93`, `IDAT=1332`, file `1680B`.
- Risks/study notes: moderate/high detail.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-15-14.png`
- Purpose/integration: Placeholder.
- Config/symbols: minimal (`103B`, `dup27`).
- Risks/study notes: repeated blank class.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-15-15.png`
- Purpose/integration: Placeholder.
- Config/symbols: minimal (`103B`, `dup27`).
- Risks/study notes: repeated blank class.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-15-2.png`
- Purpose/integration: Placeholder.
- Config/symbols: minimal (`103B`, `dup31`).
- Risks/study notes: repeated blank class.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-15-3.png`
- Purpose/integration: Offline tile.
- Config/symbols: indexed PNG, `PLTE=96`, `IDAT=1144`, file `1501B`.
- Risks/study notes: medium complexity.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-15-4.png`
- Purpose/integration: Dense map tile.
- Config/symbols: indexed PNG, `PLTE=114`, `IDAT=1919`, file `2330B`.
- Risks/study notes: higher decode cost.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-15-5.png`
- Purpose/integration: Offline tile.
- Config/symbols: indexed PNG, `PLTE=49`, `IDAT=588`, file `804B`.
- Risks/study notes: light detail.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-15-6.png`
- Purpose/integration: Placeholder tile.
- Config/symbols: minimal (`dup31`).
- Risks/study notes: none beyond expected reuse.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-15-7.png`
- Purpose/integration: Placeholder tile.
- Config/symbols: minimal (`dup31`).
- Risks/study notes: same.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-15-8.png`
- Purpose/integration: Offline tile.
- Config/symbols: indexed PNG, `PLTE=60`, `IDAT=702`, file `951B`.
- Risks/study notes: medium-light detail.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-15-9.png`
- Purpose/integration: Offline tile.
- Config/symbols: indexed PNG, `PLTE=72`, `IDAT=718`, file `1003B`.
- Risks/study notes: medium-light detail.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-2-0.png`
- Purpose/integration: Placeholder tile.
- Config/symbols: minimal (`dup31`).
- Risks/study notes: expected blank.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-2-1.png`
- Purpose/integration: Placeholder tile.
- Config/symbols: minimal (`dup31`).
- Risks/study notes: same.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-2-10.png`
- Purpose/integration: Placeholder tile.
- Config/symbols: minimal (`dup31`).
- Risks/study notes: same.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-2-11.png`
- Purpose/integration: Placeholder tile.
- Config/symbols: minimal (`dup31`).
- Risks/study notes: same.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-2-12.png`
- Purpose/integration: Offline tile.
- Config/symbols: indexed PNG, `PLTE=63`, `IDAT=426`, file `684B`.
- Risks/study notes: sparse tile.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-2-13.png`
- Purpose/integration: Offline tile.
- Config/symbols: indexed PNG, `PLTE=66`, `IDAT=587`, file `854B`.
- Risks/study notes: light-to-medium detail.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-2-14.png`
- Purpose/integration: Placeholder tile.
- Config/symbols: minimal (`dup27`).
- Risks/study notes: repeated blank class.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-2-15.png`
- Purpose/integration: Placeholder tile.
- Config/symbols: minimal (`dup27`).
- Risks/study notes: repeated blank class.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-2-2.png`
- Purpose/integration: Dense tile.
- Config/symbols: indexed PNG, `PLTE=112`, `IDAT=2233`, file `2638B`.
- Risks/study notes: high decode weight.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-2-3.png`
- Purpose/integration: Very dense tile.
- Config/symbols: indexed PNG, `PLTE=123`, `IDAT=2834`, file `3272B`.
- Risks/study notes: highest complexity in this sub-block.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-2-4.png`
- Purpose/integration: Medium tile.
- Config/symbols: indexed PNG, `PLTE=51`, `IDAT=895`, file `1117B`.
- Risks/study notes: moderate detail.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-2-5.png`
- Purpose/integration: Dense tile.
- Config/symbols: indexed PNG, `PLTE=97`, `IDAT=2133`, file `2493B`.
- Risks/study notes: high complexity.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-2-6.png`
- Purpose/integration: Offline tile.
- Config/symbols: indexed PNG, `PLTE=93`, `IDAT=1101`, file `1449B`.
- Risks/study notes: medium detail.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-2-7.png`
- Purpose/integration: Placeholder tile.
- Config/symbols: minimal (`dup31`).
- Risks/study notes: expected.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-2-8.png`
- Purpose/integration: Placeholder tile.
- Config/symbols: minimal (`dup31`).
- Risks/study notes: expected.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-2-9.png`
- Purpose/integration: Placeholder tile.
- Config/symbols: minimal (`dup31`).
- Risks/study notes: expected.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-3-0.png`
- Purpose/integration: Placeholder tile.
- Config/symbols: minimal (`dup31`).
- Risks/study notes: repeated empty asset.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-3-1.png`
- Purpose/integration: Dense tile.
- Config/symbols: indexed PNG, `PLTE=109`, `IDAT=1773`, file `2169B`.
- Risks/study notes: moderate/high complexity.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-3-10.png`
- Purpose/integration: Placeholder.
- Config/symbols: minimal (`dup31`).
- Risks/study notes: none.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-3-11.png`
- Purpose/integration: Placeholder.
- Config/symbols: minimal (`dup31`).
- Risks/study notes: none.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-3-12.png`
- Purpose/integration: Offline tile.
- Config/symbols: indexed PNG, `PLTE=72`, `IDAT=698`, file `983B`.
- Risks/study notes: medium-light detail.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-3-13.png`
- Purpose/integration: Offline tile.
- Config/symbols: indexed PNG, `PLTE=59`, `IDAT=786`, file `1032B`.
- Risks/study notes: medium-light detail.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-3-14.png`
- Purpose/integration: Placeholder.
- Config/symbols: minimal (`dup27`).
- Risks/study notes: repeated blank class.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-3-15.png`
- Purpose/integration: Placeholder.
- Config/symbols: minimal (`dup27`).
- Risks/study notes: repeated blank class.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-3-2.png`
- Purpose/integration: Very dense tile (largest group).
- Config/symbols: indexed PNG, `PLTE=119`, `IDAT=4835`, file `5261B`.
- Risks/study notes: highest decode/memory cost among provided files.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-3-3.png`
- Purpose/integration: Very dense tile.
- Config/symbols: indexed PNG, `PLTE=129`, `IDAT=4964`, file `5420B`.
- Risks/study notes: extremely detailed; similar performance caveat to `3-2`.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-3-4.png`
- Purpose/integration: Offline tile.
- Config/symbols: indexed PNG, `PLTE=67`, `IDAT=896`, file `1166B`.
- Risks/study notes: medium-light.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-3-5.png`
- Purpose/integration: Placeholder.
- Config/symbols: minimal (`dup27`).
- Risks/study notes: none.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-3-6.png`
- Purpose/integration: Offline tile.
- Config/symbols: indexed PNG, `PLTE=69`, `IDAT=1098`, file `1374B`.
- Risks/study notes: medium detail.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-3-7.png`
- Purpose/integration: Offline tile.
- Config/symbols: indexed PNG, `PLTE=94`, `IDAT=921`, file `1272B`.
- Risks/study notes: medium detail with richer palette.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-3-8.png`
- Purpose/integration: Tiny sparse tile.
- Config/symbols: indexed PNG, `PLTE=17`, `IDAT=156`, file `276B`.
- Risks/study notes: may be intentional near-empty region.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-3-9.png`
- Purpose/integration: Placeholder.
- Config/symbols: minimal (`dup31`).
- Risks/study notes: none.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-4-0.png`
- Purpose/integration: Offline tile.
- Config/symbols: indexed PNG, `PLTE=81`, `IDAT=1000`, file `1312B`.
- Risks/study notes: medium detail.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-4-1.png`
- Purpose/integration: Very dense tile.
- Config/symbols: indexed PNG, `PLTE=139`, `IDAT=4532`, file `5018B`.
- Risks/study notes: high memory/decode pressure.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-4-10.png`
- Purpose/integration: Dense tile.
- Config/symbols: indexed PNG, `PLTE=80`, `IDAT=2533`, file `2842B`.
- Risks/study notes: heavy content despite moderate palette count.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-4-11.png`
- Purpose/integration: Placeholder tile.
- Config/symbols: minimal (`dup31`).
- Risks/study notes: expected empty cell.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-4-12.png`
- Purpose/integration: Dense tile.
- Config/symbols: indexed PNG, `PLTE=103`, `IDAT=1931`, file `2309B`.
- Risks/study notes: medium/high decode cost.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-4-13.png`
- Purpose/integration: Placeholder tile.
- Config/symbols: minimal (`dup27`).
- Risks/study notes: repeated blank class.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-4-14.png`
- Purpose/integration: Placeholder tile.
- Config/symbols: minimal (`dup27`).
- Risks/study notes: repeated blank class.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-4-15.png`
- Purpose/integration: Placeholder tile.
- Config/symbols: minimal (`dup27`).
- Risks/study notes: repeated blank class.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-4-2.png`
- Purpose/integration: Very dense tile.
- Config/symbols: indexed PNG, `PLTE=128`, `IDAT=4881`, file `5334B`.
- Risks/study notes: high decode overhead.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-4-3.png`
- Purpose/integration: Very dense tile.
- Config/symbols: indexed PNG, `PLTE=125`, `IDAT=4984`, file `5428B`.
- Risks/study notes: one of heaviest in this set.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-4-4.png`
- Purpose/integration: Dense tile.
- Config/symbols: indexed PNG, `PLTE=115`, `IDAT=3369`, file `3783B`.
- Risks/study notes: high detail.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-4-5.png`
- Purpose/integration: Offline tile.
- Config/symbols: indexed PNG, `PLTE=94`, `IDAT=1328`, file `1679B`.
- Risks/study notes: moderate detail.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-4-6.png`
- Purpose/integration: Dense tile.
- Config/symbols: indexed PNG, `PLTE=87`, `IDAT=1640`, file `1970B`.
- Risks/study notes: medium/high complexity.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-4-7.png`
- Purpose/integration: Dense tile.
- Config/symbols: indexed PNG, `PLTE=112`, `IDAT=2501`, file `2906B`.
- Risks/study notes: heavy decode relative to size.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-4-8.png`
- Purpose/integration: Offline tile.
- Config/symbols: indexed PNG, `PLTE=88`, `IDAT=1024`, file `1357B`.
- Risks/study notes: medium detail.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-4-9.png`
- Purpose/integration: Offline tile.
- Config/symbols: indexed PNG, `PLTE=76`, `IDAT=869`, file `1166B`.
- Risks/study notes: medium-light detail.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-5-0.png`
- Purpose/integration: Offline tile.
- Config/symbols: indexed PNG, `PLTE=71`, `IDAT=750`, file `1032B`.
- Risks/study notes: medium-light detail.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-5-1.png`
- Purpose/integration: Dense tile.
- Config/symbols: indexed PNG, `PLTE=134`, `IDAT=3593`, file `4064B`.
- Risks/study notes: high decode cost.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-5-10.png`
- Purpose/integration: Offline tile.
- Config/symbols: indexed PNG, `PLTE=69`, `IDAT=909`, file `1185B`.
- Risks/study notes: medium detail.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-5-11.png`
- Purpose/integration: Offline tile.
- Config/symbols: indexed PNG, `PLTE=74`, `IDAT=1228`, file `1519B`.
- Risks/study notes: medium/high detail.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-5-12.png`
- Purpose/integration: Offline tile.
- Config/symbols: indexed PNG, `PLTE=90`, `IDAT=1193`, file `1532B`.
- Risks/study notes: medium/high detail.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-5-13.png`
- Purpose/integration: Offline tile.
- Config/symbols: indexed PNG, `PLTE=76`, `IDAT=974`, file `1271B`.
- Risks/study notes: medium detail.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-5-14.png`
- Purpose/integration: Placeholder.
- Config/symbols: minimal (`dup27`).
- Risks/study notes: repeated empty class.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-5-15.png`
- Purpose/integration: Placeholder.
- Config/symbols: minimal (`dup27`).
- Risks/study notes: repeated empty class.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-5-2.png`
- Purpose/integration: Offline tile.
- Config/symbols: indexed PNG, `PLTE=70`, `IDAT=1257`, file `1536B`.
- Risks/study notes: medium/high detail.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-5-3.png`
- Purpose/integration: Dense tile.
- Config/symbols: indexed PNG, `PLTE=99`, `IDAT=2843`, file `3209B`.
- Risks/study notes: heavy.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-5-4.png`
- Purpose/integration: Dense tile.
- Config/symbols: indexed PNG, `PLTE=94`, `IDAT=2662`, file `3013B`.
- Risks/study notes: heavy.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-5-5.png`
- Purpose/integration: Dense tile.
- Config/symbols: indexed PNG, `PLTE=100`, `IDAT=2418`, file `2787B`.
- Risks/study notes: heavy.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-5-6.png`
- Purpose/integration: Placeholder.
- Config/symbols: minimal (`dup31`).
- Risks/study notes: none.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-5-7.png`
- Purpose/integration: Offline tile.
- Config/symbols: indexed PNG, `PLTE=98`, `IDAT=903`, file `1266B`.
- Risks/study notes: medium detail.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-5-8.png`
- Purpose/integration: Very small simplified tile.
- Config/symbols: indexed PNG, `bd=4`, `PLTE=13`, `IDAT=245`, file `353B`.
- Risks/study notes: likely low-feature region; check abrupt visual transitions.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-5-9.png`
- Purpose/integration: Offline tile.
- Config/symbols: indexed PNG, `PLTE=82`, `IDAT=1081`, file `1396B`.
- Risks/study notes: medium detail.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-6-0.png`
- Purpose/integration: Dense tile.
- Config/symbols: indexed PNG, `PLTE=106`, `IDAT=1940`, file `2327B`.
- Risks/study notes: medium/high decode cost.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-6-1.png`
- Purpose/integration: Offline tile.
- Config/symbols: indexed PNG, `PLTE=101`, `IDAT=1542`, file `1914B`.
- Risks/study notes: moderate/high detail.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-6-10.png`
- Purpose/integration: Tiny sparse tile.
- Config/symbols: indexed PNG, `PLTE=18`, `IDAT=160`, file `283B`.
- Risks/study notes: likely near-empty.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-6-11.png`
- Purpose/integration: Minimal tile (non-standard tiny variant).
- Config/symbols: indexed PNG, `bd=1`, `PLTE=2`, `IDAT=38`, file `113B`.
- Risks/study notes: rare tiny profile; validate loader tolerance.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-6-12.png`
- Purpose/integration: Sparse tile.
- Config/symbols: indexed PNG, `PLTE=20`, `IDAT=144`, file `273B`.
- Risks/study notes: low detail.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-6-13.png`
- Purpose/integration: Offline tile.
- Config/symbols: indexed PNG, `PLTE=93`, `IDAT=1158`, file `1506B`.
- Risks/study notes: medium detail.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-6-14.png`
- Purpose/integration: Placeholder.
- Config/symbols: minimal (`dup27`).
- Risks/study notes: repeated blank class.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-6-15.png`
- Purpose/integration: Placeholder.
- Config/symbols: minimal (`dup27`).
- Risks/study notes: repeated blank class.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-6-2.png`
- Purpose/integration: Placeholder.
- Config/symbols: minimal (`dup27`).
- Risks/study notes: repeated blank class.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-6-3.png`
- Purpose/integration: Dense tile.
- Config/symbols: indexed PNG, `PLTE=105`, `IDAT=2403`, file `2787B`.
- Risks/study notes: high complexity.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-6-4.png`
- Purpose/integration: Dense tile.
- Config/symbols: indexed PNG, `PLTE=71`, `IDAT=1523`, file `1805B`.
- Risks/study notes: moderate/high complexity.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-6-5.png`
- Purpose/integration: Placeholder.
- Config/symbols: minimal (`dup31`).
- Risks/study notes: none.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-6-6.png`
- Purpose/integration: Tiny sparse tile.
- Config/symbols: indexed PNG, `PLTE=20`, `IDAT=138`, file `267B`.
- Risks/study notes: low detail.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-6-7.png`
- Purpose/integration: Tiny sparse tile.
- Config/symbols: indexed PNG, `bd=4`, `PLTE=5`, `IDAT=92`, file `176B`.
- Risks/study notes: simplified mask-like data; confirm no banding artifacts.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-6-8.png`
- Purpose/integration: Offline tile.
- Config/symbols: indexed PNG, `PLTE=94`, `IDAT=975`, file `1326B`.
- Risks/study notes: medium detail.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-6-9.png`
- Purpose/integration: Tiny sparse tile.
- Config/symbols: indexed PNG, `bd=4`, `PLTE=12`, `IDAT=131`, file `236B`.
- Risks/study notes: low-detail edge case.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-7-0.png`
- Purpose/integration: Sparse tile.
- Config/symbols: indexed PNG, `PLTE=20`, `IDAT=188`, file `317B`.
- Risks/study notes: likely mostly empty.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-7-1.png`
- Purpose/integration: Dense tile.
- Config/symbols: indexed PNG, `PLTE=122`, `IDAT=2274`, file `2709B`.
- Risks/study notes: high detail content.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-7-10.png`
- Purpose/integration: Placeholder.
- Config/symbols: minimal (`dup31`).
- Risks/study notes: none.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-7-11.png`
- Purpose/integration: Placeholder.
- Config/symbols: minimal (`dup31`).
- Risks/study notes: none.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-7-12.png`
- Purpose/integration: Offline tile.
- Config/symbols: indexed PNG, `PLTE=87`, `IDAT=931`, file `1261B`.
- Risks/study notes: medium detail.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-7-13.png`
- Purpose/integration: Small simplified tile.
- Config/symbols: indexed PNG, `bd=4`, `PLTE=14`, `IDAT=193`, file `304B`.
- Risks/study notes: low-detail region marker.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-7-14.png`
- Purpose/integration: Placeholder.
- Config/symbols: minimal (`dup27`).
- Risks/study notes: repeated blank class.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-7-15.png`
- Purpose/integration: Placeholder.
- Config/symbols: minimal (`dup27`).
- Risks/study notes: repeated blank class.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-7-2.png`
- Purpose/integration: Dense tile.
- Config/symbols: indexed PNG, `PLTE=104`, `IDAT=2309`, file `2690B`.
- Risks/study notes: high complexity.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-7-3.png`
- Purpose/integration: Offline tile.
- Config/symbols: indexed PNG, `PLTE=58`, `IDAT=603`, file `846B`.
- Risks/study notes: medium-light detail.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-7-4.png`
- Purpose/integration: Dense tile.
- Config/symbols: indexed PNG, `PLTE=85`, `IDAT=1711`, file `2035B`.
- Risks/study notes: high decode ratio.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-7-5.png`
- Purpose/integration: Dense tile.
- Config/symbols: indexed PNG, `PLTE=96`, `IDAT=1986`, file `2343B`.
- Risks/study notes: high complexity.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-7-6.png`
- Purpose/integration: Dense tile.
- Config/symbols: indexed PNG, `PLTE=105`, `IDAT=1459`, file `1843B`.
- Risks/study notes: medium/high detail.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-7-7.png`
- Purpose/integration: Offline tile.
- Config/symbols: indexed PNG, `PLTE=78`, `IDAT=975`, file `1278B`.
- Risks/study notes: medium detail.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-7-8.png`
- Purpose/integration: Placeholder.
- Config/symbols: minimal (`dup31`).
- Risks/study notes: none.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-7-9.png`
- Purpose/integration: Placeholder.
- Config/symbols: minimal (`dup31`).
- Risks/study notes: none.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-8-0.png`
- Purpose/integration: Placeholder.
- Config/symbols: minimal (`dup31`).
- Risks/study notes: none.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-8-1.png`
- Purpose/integration: Dense tile.
- Config/symbols: indexed PNG, `PLTE=107`, `IDAT=1692`, file `2082B`.
- Risks/study notes: moderate/high complexity.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-8-10.png`
- Purpose/integration: Placeholder.
- Config/symbols: minimal (`dup31`).
- Risks/study notes: none.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-8-11.png`
- Purpose/integration: Placeholder.
- Config/symbols: minimal (`dup31`).
- Risks/study notes: none.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-8-12.png`
- Purpose/integration: Offline tile.
- Config/symbols: indexed PNG, `PLTE=66`, `IDAT=788`, file `1055B`.
- Risks/study notes: medium-light detail.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-8-13.png`
- Purpose/integration: Placeholder.
- Config/symbols: minimal (`dup27`).
- Risks/study notes: repeated blank class.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-8-14.png`
- Purpose/integration: Placeholder.
- Config/symbols: minimal (`dup27`).
- Risks/study notes: repeated blank class.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-8-15.png`
- Purpose/integration: Placeholder.
- Config/symbols: minimal (`dup27`).
- Risks/study notes: repeated blank class.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-8-2.png`
- Purpose/integration: Dense tile.
- Config/symbols: indexed PNG, `PLTE=112`, `IDAT=2067`, file `2472B`.
- Risks/study notes: high complexity.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-8-3.png`
- Purpose/integration: Dense tile.
- Config/symbols: indexed PNG, `PLTE=61`, `IDAT=1340`, file `1592B`.
- Risks/study notes: medium/high detail.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-8-4.png`
- Purpose/integration: Very dense tile.
- Config/symbols: indexed PNG, `PLTE=88`, `IDAT=2982`, file `3315B`.
- Risks/study notes: heavy decode workload.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-8-5.png`
- Purpose/integration: Dense tile.
- Config/symbols: indexed PNG, `PLTE=110`, `IDAT=2594`, file `2993B`.
- Risks/study notes: heavy content.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-8-6.png`
- Purpose/integration: Dense tile.
- Config/symbols: indexed PNG, `PLTE=112`, `IDAT=1960`, file `2365B`.
- Risks/study notes: medium/high complexity.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-8-7.png`
- Purpose/integration: Offline tile.
- Config/symbols: indexed PNG, `PLTE=68`, `IDAT=680`, file `953B`.
- Risks/study notes: light-to-medium.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-8-8.png`
- Purpose/integration: Offline tile.
- Config/symbols: indexed PNG, `PLTE=68`, `IDAT=915`, file `1188B`.
- Risks/study notes: medium detail.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-8-9.png`
- Purpose/integration: Offline tile.
- Config/symbols: indexed PNG, `PLTE=62`, `IDAT=686`, file `941B`.
- Risks/study notes: medium-light detail.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-9-0.png`
- Purpose/integration: Placeholder tile.
- Config/symbols: minimal (`dup31`).
- Risks/study notes: none.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-9-1.png`
- Purpose/integration: Offline tile.
- Config/symbols: indexed PNG, `PLTE=63`, `IDAT=707`, file `965B`.
- Risks/study notes: medium-light.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-9-10.png`
- Purpose/integration: Tiny minimal tile.
- Config/symbols: indexed PNG, `bd=1`, `PLTE=2`, `IDAT=37`, file `112B`.
- Risks/study notes: edge-case tiny payload; ensure robust decoder path.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-9-11.png`
- Purpose/integration: Placeholder tile.
- Config/symbols: minimal (`dup31`).
- Risks/study notes: none.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-9-12.png`
- Purpose/integration: Offline tile.
- Config/symbols: indexed PNG, `PLTE=69`, `IDAT=988`, file `1264B`.
- Risks/study notes: medium detail.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-9-13.png`
- Purpose/integration: Placeholder tile.
- Config/symbols: minimal (`dup27`).
- Risks/study notes: repeated blank class.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-9-14.png`
- Purpose/integration: Placeholder tile.
- Config/symbols: minimal (`dup27`).
- Risks/study notes: repeated blank class.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-9-15.png`
- Purpose/integration: Placeholder tile.
- Config/symbols: minimal (`dup27`).
- Risks/study notes: repeated blank class.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-9-2.png`
- Purpose/integration: Offline tile.
- Config/symbols: indexed PNG, `PLTE=72`, `IDAT=532`, file `817B`.
- Risks/study notes: sparse/light.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-9-3.png`
- Purpose/integration: Dense tile.
- Config/symbols: indexed PNG, `PLTE=100`, `IDAT=1871`, file `2240B`.
- Risks/study notes: medium/high complexity.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-9-4.png`
- Purpose/integration: Dense tile.
- Config/symbols: indexed PNG, `PLTE=96`, `IDAT=1736`, file `2093B`.
- Risks/study notes: medium/high complexity.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-9-5.png`
- Purpose/integration: Offline tile.
- Config/symbols: indexed PNG, `PLTE=93`, `IDAT=1394`, file `1742B`.
- Risks/study notes: medium detail.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-9-6.png`
- Purpose/integration: Dense tile.
- Config/symbols: indexed PNG, `PLTE=118`, `IDAT=2574`, file `2997B`.
- Risks/study notes: high complexity.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-9-7.png`
- Purpose/integration: Offline tile.
- Config/symbols: indexed PNG, `PLTE=99`, `IDAT=1196`, file `1562B`.
- Risks/study notes: medium detail.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-9-8.png`
- Purpose/integration: Offline tile.
- Config/symbols: indexed PNG, `PLTE=81`, `IDAT=1211`, file `1523B`.
- Risks/study notes: medium detail.

## `sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-9-9.png`
- Purpose/integration: Offline tile.
- Config/symbols: indexed PNG, `PLTE=77`, `IDAT=797`, file `1097B`.
- Risks/study notes: medium-light detail.

---

### Cross-file study summary
- Naming (`osm_100-l-1-4-X-Y.png`) strongly suggests tile-grid addressing (inference), and these files are data-only assets with no code symbols beyond PNG chunks (`IHDR/PLTE/IDAT/IEND`).
- Dependency chain is external to each file: `timezoneselector` offline map renderer, PNG decoder, palette/indexed-color pipeline.
- Major risk cluster: many repeated tiny placeholders (`103B` families and a few `112–113B` variants). Good for size, but can cause visual discontinuities if wrong tile coordinates map to placeholders.
- Performance risk cluster: very dense files (`IDAT` ~2.5–5.0KB compressed) in `3-*`, `4-*`, `5-*`, `8-*`, `9-*`; these dominate decode/paint cost.
