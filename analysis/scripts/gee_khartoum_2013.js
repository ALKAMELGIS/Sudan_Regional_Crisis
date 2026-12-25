// Khartoum State, Landsat 8, April 2013 - December 2026: monthly indices by locality and land cover, monthly maps, winter cropland, rainfall grid
var U=ee.FeatureCollection('YOUR_ASSET/Khartoum_Localty').map(function(f){return f.set('lc',ee.Number.parse(f.getString('Loc_code')));}),g=U.geometry(1000),mk=ee.Image().paint(U,1).mask(),bb=ee.Geometry.Rectangle([31.52,15.06,34.46,16.74],null,false);
var wc=ee.ImageCollection('ESA/WorldCover/v200').first(),loc=ee.Image(0).toInt().paint(U,'lc'),zone=loc.multiply(10).add(wc.eq(40)).add(wc.eq(50).multiply(2)).updateMask(mk).rename('z').toInt();   // 51 = cropland of locality 5
var em=ee.ImageCollection([ee.Image.constant([0,0,0]).rename(['ndvi','ndmi','ndwi']).toFloat().updateMask(0)]);
function l8(r,a,b){return ee.ImageCollection('LANDSAT/LC08/C02/T1_L2').filterBounds(r).filterDate(a,b).map(function(i){var q=i.select('QA_PIXEL'),s=i.select(['SR_B3','SR_B4','SR_B5','SR_B6']).multiply(0.0000275).add(-0.2);
  return ee.Image.cat([s.normalizedDifference(['SR_B5','SR_B4']),s.normalizedDifference(['SR_B5','SR_B6']),s.normalizedDifference(['SR_B3','SR_B5'])]).rename(['ndvi','ndmi','ndwi']).toFloat().updateMask(q.bitwiseAnd(31).eq(0).and(q.rightShift(8).bitwiseAnd(3).lte(1)));});}
function month(y,m){var d=ee.Date.fromYMD(y,m,1);return l8(g,d,d.advance(1,'month')).merge(em).median();}
// sums by zone: cells, clear cells, NDVI, NDMI, NDWI -> data/landsat8_locality_cover_monthly_2013_2026.csv
function sums(y,m){var v=month(y,m);return ee.Image.cat([ee.Image(1),v.select(0).mask(),v.unmask(0)]).toFloat().updateMask(mk).addBands(zone).reduceRegion({reducer:ee.Reducer.sum().repeat(5).group(5,'z'),geometry:g,scale:100,crs:'EPSG:32636',maxPixels:1e10,tileScale:4});}
print(sums(2024,9));    // loop 2013-04 to 2026-11
// maps, 260 pixels wide -> data/khartoum_monthly_landsat8.npz
print(month(2024,9).updateMask(mk).visualize({min:[-0.2,-0.5,-0.8],max:[0.8,0.5,0.2]}).getThumbURL({region:bb,dimensions:260,format:'png',crs:'EPSG:4326'}));
// active winter cropland by locality -> data/winter_active_cropland_landsat8_locality.csv
function winter(y){var p=l8(g,y+'-12-01',(y+1)+'-03-01').select('ndvi').reduce(ee.Reducer.percentile([90,50])),a=ee.Image.pixelArea().divide(1e6).updateMask(mk),c=a.updateMask(wc.eq(40)),q=p.select(0);
  return ee.Image.cat([c,c.updateMask(q.gt(.25)),c.updateMask(q.gt(.3)),c.updateMask(q.gt(.35)),c.updateMask(q.gt(.4)),c.updateMask(p.select(1).gt(.3)),a.updateMask(wc.neq(80).and(wc.neq(10))).updateMask(q.gt(.3))]).unmask(0).toFloat().updateMask(mk).addBands(loc).reduceRegion({reducer:ee.Reducer.sum().repeat(7).group(7,'z'),geometry:g,scale:100,crs:'EPSG:32636',maxPixels:1e10,tileScale:4});}
print(winter(2013));    // loop 2013 to 2025; for River Nile, Northern and Gezira the same rule was run in cells of 0.5 degrees
// rainfall grid, 0.1 mm -> data/rain_monthly_grid.npz
var C=ee.ImageCollection('UCSB-CHC/CHIRPS/V3/PENTAD').select('precipitation'),pr=C.first().projection();
print(C.filterDate('2024-08-01','2024-09-01').sum().setDefaultProjection(pr).multiply(10).round().toInt().sampleRectangle(ee.Geometry.Rectangle([31.5,15.0,34.5,16.8],null,false),null,-9999));
// check of the near-infrared bands of Sentinel-2 -> data/s2_band8_band8a_check.csv
function s2(y,m){var d=ee.Date.fromYMD(y,m,1);return ee.ImageCollection('COPERNICUS/S2_SR_HARMONIZED').filterBounds(g).filterDate(d,d.advance(1,'month')).map(function(i){var s=i.select('SCL');return ee.Image.cat([i.normalizedDifference(['B8','B4']),i.normalizedDifference(['B8A','B4']),i.normalizedDifference(['B8','B11']),i.normalizedDifference(['B8A','B11'])]).rename(['v8','v8a','m8','m8a']).toFloat().updateMask(s.gte(4).and(s.lte(7)));}).median().updateMask(mk).reduceRegion({reducer:ee.Reducer.mean(),geometry:g,scale:300,crs:'EPSG:32636',maxPixels:1e10,tileScale:4});}
print(s2(2022,8));
