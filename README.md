# Toowong Creek: three design floods from one study

Brisbane City Council's Toowong Creek Flood Study (2023) for three of its design events, the 5%, 1% and 0.2% annual exceedance probability (AEP) events: how much ground is under water, how deep, the hazard classes from Australian Rainfall and Runoff 2019, and the residential address points inside each extent.

The showcase page: https://www.getplotlay.com/showcase/toowong-creek-flood/

> **For flood awareness only.** These are a council flood study's modelled design events. They are not a flood warning, not current river or creek levels and not emergency advice. In a flood, follow the SES and emergency services: 132 500 for SES help, 000 in a life-threatening emergency. For a property, Brisbane City Council's Flood Awareness Map and flood search are the places to look.

## The numbers

| Event | Under water | Deeper than 1 m | Deepest | Residential address points inside | Of them at H3 or above |
|---|---|---|---|---|---|
| 5% AEP | 17.4 ha | 6.8 ha | 4.20 m | 66 | 22 |
| 1% AEP | 22.7 ha | 8.5 ha | 4.85 m | 105 | 38 |
| 0.2% AEP | 31.4 ha | 11.7 ha | 5.53 m | 186 | 83 |

By suburb, the address points inside the extent are in Toowong (52, 67, 94) and Taringa (14, 38, 92).

![The 1% AEP event by depth](visuals/depth_1pc_16x9.jpg)

## What is here

| Path | What it is |
|---|---|
| `data/tables/events.csv` | Each event's area under water, area deeper than 1 m, deepest and mean depth, fastest velocity, residential address points inside the extent and those at hazard H3 or above |
| `data/tables/hazard_area_ha.csv` | Hectares in each hazard class, H1 to H6, per event |
| `data/tables/addresses_by_hazard.csv` | Residential address points inside each extent by the hazard class at the point |
| `data/tables/addresses_by_suburb.csv` | The same points by suburb |
| `data/geometry/flood_extents.geojson` | Each event's extent, traced from the depth grid at 4 m (pieces under 40 m² left out), WGS 84. A 4 m cell counts when any metre in it is wet, so these outlines cover more ground than the 1 m areas in `events.csv` (21.2 ha against 17.4 ha at 5% AEP): use the tables for areas |
| `data/geometry/flood_extents.topojson` | The same, as TopoJSON for Power BI's Shape Map |
| `data/geometry/flood_extents_wkt.csv` | The same, as a CSV with WKT for Azure Maps or Excel |
| `visuals/` | The map pictures of each event (depth and hazard) and the chart, made in Plotlay |
| `scripts/check_counts.py` | Recounts every number above from the study's own ASCII grids, separately from Plotlay |

In Power BI, load `flood_extents.topojson` into a Shape Map as a custom map (key: `key`, which is the event's name), or `flood_extents_wkt.csv` into Azure Maps; the tables join on `event`.

## How the numbers were made

- **The study's grids.** Peak depth (`d_Max`) and velocity (`V_Max`) for the existing floodplain condition, ASCII grids at 1 m in MGA zone 56 (GDA94), from the dataset's depth and velocity attachments.
- **Under water** is a cell with depth over 0.
- **Hazard** is worked out for every wet cell from depth (D), velocity (V) and D×V with the curves in ARR 2019, Book 6, Chapter 7, Table 6.7.4 (Smith, Davey and Cox 2014): H1 for D×V ≤ 0.3, D ≤ 0.3 m and V ≤ 2 m/s; H2 for D×V ≤ 0.6, D ≤ 0.5 m, V ≤ 2 m/s; H3 for D×V ≤ 0.6, D ≤ 1.2 m, V ≤ 2 m/s; H4 for D×V ≤ 1.0, D ≤ 2 m, V ≤ 2 m/s; H5 for D×V ≤ 4.0, D ≤ 4 m, V ≤ 4 m/s; H6 beyond. The council's own hazard mapping may differ.
- **Residential address points** are G-NAF August 2026 principal addresses in Brisbane in a mesh block the ABS classes as Residential (2021), with a bare street number left out where the same number, street and locality has unit addresses. A point counts when its 1 m cell is wet. The list of addresses is not published here.

To recount, download the study's depth and velocity zips (links below), unzip the `05PC`, `01PC` and `0P20` grids into one folder, make a CSV of address points with `lat` and `lon` columns, and run:

```
python scripts/check_counts.py <folder with the .asc files> <addresses.csv>
```

It needs `numpy` and `pyproj` and prints each event's area, depth and address counts by hazard class.

## Limits

- **Design events, not a record or a forecast.** The study builds climate change into all design events (rainfall for the year 2100 under RCP 4.5, with 0.8 m of sea level rise), so the extents are larger than today's climate would give.
- **An address point is not a flooded home.** G-NAF places a point on its parcel, often in the yard; units in a block share a position. Floor levels are not known. The address points and the grid may differ by a couple of metres in position.
- **Why Brisbane.** This showcase was meant to use a South Australian river flood study. South Australia's flood maps are released on request rather than under an open licence, and its open data has River Murray flood extents without depth. Brisbane City Council publishes its flood studies' grids under CC BY 4.0.

## Sources and licences

- [Flood Study: Toowong Creek](https://data.brisbane.qld.gov.au/explore/dataset/flood-study-toowong-creek/), © Brisbane City Council, CC BY 4.0. Toowong Creek Flood Study 2023, lead consultant ARUP (URBS hydrology, TUFLOW hydraulics, 2019 LiDAR, ARR 2019 and BCC rainfall). Grid files dated 16 July 2024; dataset updated 11 February 2026. The council asks that the study's report be read before using its data.
- G-NAF August 2026: incorporates or developed using G-NAF © Geoscape Australia, licensed by the Commonwealth of Australia under the Open Geo-coded National Address File (G-NAF) End User Licence Agreement.
- ABS mesh block categories and suburb boundaries (ASGS Edition 3), © Commonwealth of Australia, CC BY 4.0.
- Map pictures: Plotlay's Paper base map, © OpenStreetMap contributors (ODbL), tiles Protomaps.

The tables and geometry here are CC BY 4.0 (`LICENSE-DATA`); the script is MIT (`LICENSE`). Independent work using open data, not endorsed by Brisbane City Council, ARUP, Geoscape or the Queensland SES.

Made with [Plotlay](https://www.getplotlay.com).
