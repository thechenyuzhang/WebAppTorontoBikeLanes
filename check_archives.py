"""Verify the workshop downloads without extracting or running bundled code."""
from pathlib import Path
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parent
SHAPE = "bikeways_wgs84/CENTRELINE_BIKEWAY_OD_WGS84"
REQUIRED = {
    "ArcGISOnlineTutorialData.zip": ["bikeways.mxd", *(SHAPE + ext for ext in (".shp", ".shx", ".dbf", ".prj"))],
    "Toronto Schools App.zip": ["index.html", "config.json", "config-readme.txt"],
}


def check(path, required):
    with ZipFile(path) as archive:
        missing = sorted(set(required) - set(archive.namelist()))
        if missing:
            raise ValueError(f"{path.name} is missing {missing}")
        bad = archive.testzip()
        if bad:
            raise ValueError(f"{path.name} failed CRC for {bad}")
        return len(archive.infolist())


if __name__ == "__main__":
    for name, entries in REQUIRED.items():
        print(f"{name}: {check(ROOT / name, entries)} entries, CRC OK")
