// Sudan, April 2013 - December 2026 (Figs 2 and 3): monthly images as bytes 1-255 between the given limits, 344 pixels wide; 0 = no data
var bb=ee.Geometry.Rectangle([21.6,8.5,38.8,23.4],null,false);
// l8() as in gee_khartoum_2013.js: monthly median of NDVI (-0.2 to 0.8), NDMI (-0.5 to 0.5), NDWI (-0.8 to 0.2); LST (Landsat 8): monthly mean, 15 to 65 degC; rainfall: yearly sum
function lst(y,m){var d=ee.Date.fromYMD(y,m,1);return ee.ImageCollection('LANDSAT/LC08/C02/T1_L2').filterBounds(bb).filterDate(d,d.advance(1,'month')).filter(ee.Filter.lte('CLOUD_COVER',30)).map(function(i){var q=i.select('QA_PIXEL');return i.select('ST_B10').multiply(0.00341802).subtract(124.15).rename('t').toFloat()
  .updateMask(q.bitwiseAnd(31).eq(0).and(q.rightShift(8).bitwiseAnd(3).lte(1)).and(i.select('ST_CDIST').gte(100)));}).mean();}   // cells more than 10 degC below the 2013-2026 median of the calendar month are removed afterwards
function rain(y){return ee.ImageCollection('UCSB-CHC/CHIRPS/V3/PENTAD').filterDate(y+'-01-01',(y+1)+'-01-01').select('precipitation').sum();}
print(lst(2024,5).visualize({min:15,max:65}).getThumbURL({region:bb,dimensions:344,format:'png',crs:'EPSG:4326'}),rain(2024).visualize({min:0,max:2025}).getThumbURL({region:bb,dimensions:344,format:'png',crs:'EPSG:4326'}));
// For each cell and month: anomaly = value minus the mean of the same calendar month in April 2013 - March 2023 (at least 3 years); yearly change = mean anomaly (at least 4 months).
// Classes: indices -0.05,-0.03,-0.015,-0.005,0.005,0.015,0.03,0.05; LST -3,-2,-1,-0.5,0.5,1,2,3; rainfall -150,-75,-30,-10,10,30,75,150 mm (reference 2013-2022)
var adm=ee.FeatureCollection('WM/geoLab/geoBoundaries/600/ADM1').filter(ee.Filter.eq('shapeGroup','SDN')),crop=ee.ImageCollection('ESA/WorldCover/v200').first().eq(40);
// winter NDVI of mapped cropland by state: mean of December-February, cropland cells, 600 m -> data/winter_cropland_ndvi_by_state_landsat8.csv
