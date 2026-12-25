// Landsat 8 daytime LST, monthly means for Khartoum State (Figs 6-9, Table 3). Bytes 1-255 = 15-65 degC, 0 = no data; 260 pixels wide
var U=ee.FeatureCollection('YOUR_ASSET/Khartoum_Localty'),g=U.geometry(1000),mk=ee.Image().paint(U,1).mask(),bb=ee.Geometry.Rectangle([31.52,15.06,34.46,16.74],null,false);
var em=ee.ImageCollection([ee.Image.constant(0).rename('t').updateMask(0).toFloat()]);
function lst(y,m){var d=ee.Date.fromYMD(y,m,1);return ee.ImageCollection('LANDSAT/LC08/C02/T1_L2').filterBounds(g).filterDate(d,d.advance(1,'month')).filter(ee.Filter.lte('CLOUD_COVER',30))
  .map(function(i){var q=i.select('QA_PIXEL');return i.select('ST_B10').multiply(0.00341802).subtract(124.15).rename('t').toFloat()
    .updateMask(q.bitwiseAnd(31).eq(0).and(q.rightShift(8).bitwiseAnd(3).lte(1)).and(i.select('ST_CDIST').gte(100)));}).merge(em).mean().updateMask(mk);}
print(lst(2024,9).subtract(15).divide(50).multiply(254).add(1).clamp(1,255).unmask(0).toByte().getThumbURL({region:bb,dimensions:260,format:'png',crs:'EPSG:4326',min:0,max:255}));  // loop 2013-04 to 2026-12
