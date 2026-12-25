Supplementary Data 1 - data and code for the study of Khartoum State and Sudan, April 2013 - December 2026 (extracted from Google Earth Engine, 24-25 December 2026)

Run from this folder (create fig/ first): python3 scripts/NAME.py. Requires pandas, numpy, scipy, statsmodels, matplotlib, shapely, Pillow.
Order: landsat_lst.py, tables.py (Tables 3, S2-S11, S15; Figs S1, S3-S5), then the figures.

Scripts
 core.py           series, interrupted time-series regression, correlation test (used by all)
 tests.py          all tests of H1-H3 printed in full          displaced_series.py -> data/dtm_khartoum_origin_idps.csv (80 dated values with report); displacement_tests.py  H3 with onset and within the war (Table S15)
 winters.py  active winter cropland, ratio to other states
 sudan_states.py   the same regression for the 18 states       tables.py   tables of the article and supplement (data/tables.json)
 Fig. 1 study_area.py; 2 sudan_figure.py; 3 state_maps.py; 4 state_flows.py; 5 night_light.py; 6, 7, S6-S8 monthly_pages.py; 8 corr_figure.py; 9 compare_page.py; 10 cropland_figure.py; 11 cell_checks.py; S2 monthly_summary.py; S9 validation_figure.py; Table S13 validate_points.py; Table S14 validation_sensitivity.py
 gee_*.js          Earth Engine extraction (Code Editor; loop over months as commented; set the path of the boundary asset)

Data (LST is from Landsat 8 only, for Khartoum and for Sudan)
 landsat8_locality_cover_monthly_2013_2026.csv   means of clear cells at 100 m by locality and cover (cropland, built-up, other), cells and clear cells
 khartoum_monthly_landsat8.npz                   monthly maps as classes 1-9 (limits in monthly_pages.py, 0 = no data) and May-October change (D_*)
 lst_landsat8_pixels.npz                         LST, 1-255 = 15-65 degC, 0 = no data; lst_landsat8_monthly_2013_2026.csv and lst_landsat8_maps.npz come from landsat_lst.py
 rain_monthly_grid.npz, rain_monthly_2012_2026.csv   CHIRPS v3.0 (also PERSIANN-CDR and IMERG)
 winter_active_cropland_landsat8_*.csv           13 winters, localities and three other states; winter_active_cropland.csv: Sentinel-2, eight winters
 winter_lst_cropland_groups.csv, winter_agreement_landsat8_sentinel2.csv   cell checks of Fig. 11
 validation_points.csv                          200 points: stratum, class read for three winters (ref_*: A active, F not active, N not farmland), confidence, second reading of 50 points, NDVI of both maps.
                                                Read by an AI model (Claude, Anthropic) on Sentinel-2 images; not field data, not a human reading (Text S5)
 validation_chips.npy                           the images that were read (200 points x 6 periods, 41 x 41 pixels of 10 m, bands 8-4-3); validation_accuracy_*.csv: results
 winter_cropland_ndvi_by_state_landsat8.csv      18 states, 13 winters
 sudan_annual_change_classes_2013_2026.npz, sudan_state_change_2013_2026.csv, sudan_state_monthly_anomaly.csv   Fig. 2 and state means
 s2_*.csv, monthly_indices_state_cropland.csv    Sentinel-2 checks
 ntl_*.csv/npz                                   night-time light; returnees.csv, dtm_*: IOM DTM (https://dtm.iom.int/datasets)
 sudan_adm2.json                                 centers of localities and neighboring countries for Fig. 3
 map.json, study_area.json, halaib_triangle.json boundaries (geoBoundaries, Natural Earth, state asset) and land cover
Reference period: April 2013 - March 2023. December 2026 is incomplete (Landsat images of 1 and 8 December) and enters the maps only.
Fig. 4 needs the IOM DTM snapshot 11 (dtm_raw.json, not redistributed here): the locality tables can be downloaded from the address above.
dtm_khartoum_origin_by_locality.json: people displaced from Khartoum State by locality, 36 dates, May 2024 - October 2026 (used by the website); dtm_returns_by_round.json: returnees by origin and by locality, 11 dates.
