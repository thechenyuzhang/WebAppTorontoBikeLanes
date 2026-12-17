# Toronto bike lanes · ArcGIS workshop archive

How can a line on a map keep its attributes when a dataset moves between tools? The bikeway layer here is a useful small example. Its geometry, index, tabular attributes and coordinate reference are stored in separate files with a common stem.

## What breaks if a file goes missing?

| Component | What it contributes |
| --- | --- |
| `.shp` | The geometry of the line |
| `.shx` | The index into the geometry file |
| `.dbf` | Values attached to the feature |
| `.prj` | The coordinate reference needed to place it on a map |

A workshop exercise can begin with a single line. Select it, find its record and inspect the coordinate system. That shows why a shape that draws successfully may still be a poor starting point for analysis. The historical layer cannot establish the current cycling network.

## Choose an archive

| File | What to inspect |
| --- | --- |
| [ArcGISOnlineTutorialData.zip](ArcGISOnlineTutorialData.zip) | `bikeways.mxd` and the `bikeways_wgs84` directory. Keep the `.shp`, `.shx`, `.dbf` and `.prj` sidecars together. |
| [Toronto Schools App.zip](Toronto%20Schools%20App.zip) | A separate web app export with `index.html`, `config.json` and configuration notes. Inspect referenced services before running it. |

<details>
<summary>Validate both archives without opening a hosted map</summary>

## Verify the download

Run `python3 check_archives.py` from a checkout. The [standard library checker](check_archives.py) reads the ZIP directories and validates file checksums without extracting files or contacting a map service. On this snapshot it reports 11 and 6,174 entries respectively, including directory records.

For a GIS exercise, open the bikeway shapefile in a compatible desktop viewer, select one line and look for its matching attribute row. Consult the accompanying metadata for field meanings. These historical files cannot establish current bike lane availability, and a valid ZIP does not guarantee that hosted map layers still respond.

</details>

Original resource reference · [University of Toronto map workshops](https://maps.library.utoronto.ca/workshops/ArcGISOnline/).
