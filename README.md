# Sudan: war, people and land

**Live site:** https://alkamelgis.github.io/Sudan_Regional_Crisis/  
**Data, code and geodatabase (Zenodo):** https://doi.org/10.5281/zenodo.25626844

**People displaced from Khartoum State and the land they left, 2013–2026**
Mohamed A. Alkamel, Ahmed M. A. Ali, Afrah I. A. Ahmed, Sayed Himatt

War displaced **3.77 million** people from Khartoum State. By October 2026 **1,485,295** were still displaced inside Sudan and **2,884,725** had returned. Satellite averages for the whole state show nothing of this. The irrigated fields do: active winter cropland was **58% smaller** in the first two winters of the war and is still 48% below its pre-war mean.

| Page | What it is |
|---|---|
| [`/`](index.html) | Landing page |
| [`/story/`](story/) | A guided story in fifteen steps |
| [`/web/`](web/) | Interactive map: displacement and return between all 18 states (27 October 2026), flows from and to Khartoum by date, monthly vegetation, moisture, water, temperature and rain, night light over Greater Khartoum (96 months and 12 other layers), winter cropland, 200 checked points |
| [`/data/`](data/) | Tables and layers to download |
| [`/paper/`](paper/) | Summary, answers, key figures, citation |

Every page is in English and Arabic (`?lang=ar`), in a light and a dark theme (`?theme=dark`), and is laid out for phone, tablet and desktop.

## Run locally
```
python -m http.server 8000   # then open http://localhost:8000
```
The site is static: plain JavaScript and Canvas, no build step and no external library. Only the optional satellite background needs another server (Esri World Imagery).

## Folders
- `data/` files of the site; `data/csv/` tables; `data/raster/` monthly maps as class images (grey level 1–9 = class, 10 = no data; class limits in `app.json`, key `pal`)
- `analysis/` data and code of the study: Earth Engine scripts, statistics, figures (see `analysis/README.txt`)
- `scripts/build_site_data.py` rebuilds `data/app.json`, `data/dtm_flows.json` and the rasters: `cd analysis && python3 ../scripts/build_site_data.py`

## Limits
Numbers of displaced people are field estimates of the IOM and count people inside Sudan only. Flow lines show direction, not routes. IOM records the state of origin, not the locality, so lines start at the centre of a state. The effects of fighting, displacement and shortages cannot be separated. There is no field validation: the 200 check points were read on Sentinel-2 images by an AI model (Claude, Anthropic). The manuscript is in preparation and not peer reviewed. Boundaries do not imply any opinion on their legal status.

## Sources
IOM Displacement Tracking Matrix (https://dtm.iom.int/sudan); USGS Landsat 8; Copernicus Sentinel-2; CHIRPS v3.0; NASA Black Marble VNP46A2; night light layers on the map from [Khartoum_Robust](https://github.com/ALKAMELGIS/Khartoum_Robust) (NASA GIBS, VIIRS); Earth Observation Group; ESA WorldCover 2021; geoBoundaries; Natural Earth. Fonts: Source Serif 4, Source Sans 3, IBM Plex Sans Arabic, Noto Naskh Arabic (SIL OFL 1.1). The flow lines follow the idea of [Leaflet.Canvas-Flowmap-Layer](https://github.com/jwasilgeo/Leaflet.Canvas-Flowmap-Layer); the code here is independent.

## Licence
Code: MIT. Derived data and figures: CC BY 4.0. The terms of each original source apply to its data. Cite as in `CITATION.cff`.
