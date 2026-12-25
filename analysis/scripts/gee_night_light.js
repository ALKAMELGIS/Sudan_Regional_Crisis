// Monthly night-time light by locality (Fig. 10d) and period medians (Fig. 10a-c)
var U=ee.FeatureCollection('YOUR_ASSET/Khartoum_Localty');
var L=ee.FeatureCollection(['01','02','03','04','05','06','07'].map(function(c){return ee.Feature(U.filter(ee.Filter.eq('Loc_code',c)).union(100).first().geometry(),{c:c});}));
var CT=ee.FeatureCollection('WM/geoLab/geoBoundaries/600/ADM1').filter(ee.Filter.eq('shapeGroup','SDN')).filter(ee.Filter.inList('shapeName',['River Nile','Northern']));
L=L.merge(ee.FeatureCollection([ee.Feature(CT.union(500).first().geometry(),{c:'comparison'})]));
var EOG=ee.ImageCollection('NOAA/VIIRS/DNB/MONTHLY_V1/VCMSLCFG').select('avg_rad'),BM=ee.ImageCollection('NASA/VIIRS/002/VNP46A2').select('Gap_Filled_DNB_BRDF_Corrected_NTL');
var lit=EOG.filterDate('2022-01-01','2023-04-01').median().gt(1.5);
function month(y,m){var a=ee.Date.fromYMD(y,m,1);return BM.filterDate(a,a.advance(1,'month')).median().rename('t').updateMask(lit);}
print('2024',ee.List.sequence(1,12).map(function(m){return month(2024,m).reduceRegions({collection:L,reducer:ee.Reducer.mean(),scale:500,tileScale:4}).aggregate_array('mean');}));
[['2022-01-01','2023-04-01'],['2024-03-01','2025-03-01'],['2025-10-01','2026-10-01']].forEach(function(p){Map.addLayer(EOG.filterDate(p[0],p[1]).median(),{min:1,max:60,palette:['14131f','42358f','f42f95','ffd166','fffbe6']},p[0]);});
