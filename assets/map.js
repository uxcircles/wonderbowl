/* Wonderbowl map: MapLibre + OpenFreeMap vector tiles (OpenStreetMap data) in the shop's colours:
   frosted-glass white, steel grey, sign blue and the 正 seal red. Data from #map-data on the page. */
(function () {
  var C = {
    land: '#EEF2F6', building: '#DDE3EA', buildingLine: '#C5CED8', park: '#DDE8DA', water: '#CFE0F2',
    road: '#FFFFFF', roadCase: '#CBD3DD', major: '#FFFFFF', majorCase: '#AEB9C6', path: '#B9C3CE', rail: '#AEB9C6',
    label: '#0F1E33', labelSoft: '#56637A', halo: '#EEF2F6', blue: '#1B5EC7', red: '#CF2E28'
  };
  var name = ['coalesce', ['get', 'name:en'], ['get', 'name_en'], ['get', 'name']];
  var width = function (a, b, c) { return ['interpolate', ['exponential', 1.6], ['zoom'], 14, a, 16, b, 18, c]; };
  var major = ['match', ['get', 'class'], ['motorway', 'trunk', 'primary', 'secondary'], true, false];
  var minor = ['match', ['get', 'class'], ['tertiary', 'minor', 'service', 'street', 'residential', 'living_street', 'pedestrian'], true, false];
  function style(routes) {
    return {
      version: 8,
      glyphs: 'https://tiles.openfreemap.org/fonts/{fontstack}/{range}.pbf',
      sources: { omt: { type: 'vector', url: 'https://tiles.openfreemap.org/planet' }, routes: { type: 'geojson', data: routes } },
      layers: [
        { id: 'land', type: 'background', paint: { 'background-color': C.land } },
        { id: 'park', type: 'fill', source: 'omt', 'source-layer': 'park', paint: { 'fill-color': C.park } },
        { id: 'green', type: 'fill', source: 'omt', 'source-layer': 'landuse', filter: ['match', ['get', 'class'], ['park', 'grass', 'cemetery', 'pitch', 'playground', 'garden'], true, false], paint: { 'fill-color': C.park } },
        { id: 'water', type: 'fill', source: 'omt', 'source-layer': 'water', paint: { 'fill-color': C.water } },
        { id: 'building', type: 'fill', source: 'omt', 'source-layer': 'building', minzoom: 14, paint: { 'fill-color': C.building, 'fill-outline-color': C.buildingLine } },
        { id: 'rail', type: 'line', source: 'omt', 'source-layer': 'transportation', filter: ['match', ['get', 'class'], ['rail', 'transit'], true, false], paint: { 'line-color': C.rail, 'line-width': 1.4, 'line-dasharray': [3, 2] } },
        { id: 'road-case', type: 'line', source: 'omt', 'source-layer': 'transportation', filter: minor, layout: { 'line-cap': 'round', 'line-join': 'round' }, paint: { 'line-color': C.roadCase, 'line-width': width(2.5, 7, 22) } },
        { id: 'major-case', type: 'line', source: 'omt', 'source-layer': 'transportation', filter: major, layout: { 'line-cap': 'round', 'line-join': 'round' }, paint: { 'line-color': C.majorCase, 'line-width': width(4, 11, 32) } },
        { id: 'road', type: 'line', source: 'omt', 'source-layer': 'transportation', filter: minor, layout: { 'line-cap': 'round', 'line-join': 'round' }, paint: { 'line-color': C.road, 'line-width': width(1.5, 5, 18) } },
        { id: 'major', type: 'line', source: 'omt', 'source-layer': 'transportation', filter: major, layout: { 'line-cap': 'round', 'line-join': 'round' }, paint: { 'line-color': C.major, 'line-width': width(2.5, 8.5, 28) } },
        { id: 'home-street', type: 'line', source: 'omt', 'source-layer': 'transportation', filter: ['==', ['get', 'name'], 'Baxter Gate'], layout: { 'line-cap': 'round', 'line-join': 'round' }, paint: { 'line-color': C.blue, 'line-opacity': 0.18, 'line-width': width(3, 9, 26) } },
        { id: 'route-case', type: 'line', source: 'routes', layout: { 'line-cap': 'round', 'line-join': 'round' }, paint: { 'line-color': '#fff', 'line-width': 7 } },
        { id: 'route', type: 'line', source: 'routes', layout: { 'line-cap': 'round', 'line-join': 'round' }, paint: { 'line-color': ['get', 'color'], 'line-width': 3.5, 'line-dasharray': [0.6, 1.8] } },
        { id: 'road-label', type: 'symbol', source: 'omt', 'source-layer': 'transportation_name', minzoom: 15,
          layout: { 'symbol-placement': 'line', 'text-field': name, 'text-font': ['Noto Sans Regular'], 'text-size': ['interpolate', ['linear'], ['zoom'], 15, 10, 18, 13] },
          paint: { 'text-color': ['case', ['==', ['get', 'name'], 'Baxter Gate'], C.blue, C.labelSoft], 'text-halo-color': C.halo, 'text-halo-width': 1.5 } }
      ]
    };
  }
  function el(cls, html) { var n = document.createElement('div'); n.className = cls; n.innerHTML = html; return n; }
  var BOWL = '<svg viewBox="0 0 40 40" aria-hidden="true"><path d="M3 15h34a17 17 0 0 1-34 0z" fill="currentColor"/><rect x="11.5" y="13" width="17" height="17" rx="2.5" fill="#cf2e28" stroke="#fff" stroke-width="1.6"/><path d="M14.5 16.5h11M20 16.5v10.5M20 21.5h4.5M16.2 21.5v5.5M14 27h12" stroke="#fff" stroke-width="1.7" stroke-linecap="round" fill="none"/></svg>';

  window.wonderbowlMap = function (container, data, colors) {
    var maplibregl = window.maplibregl;
    var home = [data.home.lng, data.home.lat];
    var routes = { type: 'FeatureCollection', features: data.routes.map(function (r) {
      return { type: 'Feature', properties: { color: colors[r.from] }, geometry: { type: 'LineString', coordinates: r.path } };
    }) };
    var narrow = container.clientWidth < 520;
    var map = new maplibregl.Map({ container: container, style: style(routes), center: home, zoom: 15.5, maxZoom: 19, minZoom: 12,
      pitchWithRotate: false, dragRotate: false, cooperativeGestures: true, attributionControl: { compact: true } });
    map.touchZoomRotate.disableRotation();
    if (!narrow) map.addControl(new maplibregl.NavigationControl({ showCompass: false }), 'top-left');
    map.once('load', function () { var a = container.querySelector('.maplibregl-ctrl-attrib'); if (a) a.classList.remove('maplibregl-compact-show'); });
    data.places.forEach(function (p) {
      // the station is north-east (label to its left); Market Place is just south-west (label below-left)
      var left = p.id === 'station';
      new maplibregl.Marker({ element: el('map-place', left ? '<span class="name">' + p.name + '<small>' + p.walk + '</small></span><span class="dot" style="background:' + colors[p.id] + '"></span>'
                                                         : '<span class="dot" style="background:' + colors[p.id] + '"></span><span class="name">' + p.name + '<small>' + p.walk + '</small></span>'),
        anchor: left ? 'right' : 'left', offset: left ? [8, 0] : [-8, 0] }).setLngLat([p.lng, p.lat]).addTo(map);
    });
    new maplibregl.Marker({ element: el('map-home', '<span class="pin">' + BOWL + '</span><span class="pin-label">' + data.home.label + '<small>' + data.home.note + '</small></span>'), anchor: 'left', offset: [-23, -30] })
      .setLngLat(home).addTo(map);
    var bounds = new maplibregl.LngLatBounds(home, home);
    data.places.forEach(function (p) { bounds.extend([p.lng, p.lat]); });
    var touched = false;
    function fit() {
      if (touched) return;
      var w = container.clientWidth;
      map.fitBounds(bounds, { padding: w < 420 ? { top: 70, bottom: 50, left: 30, right: 30 } : { top: 70, bottom: 50, left: 60, right: 60 }, duration: 0 });
    }
    fit(); map.once('load', fit);
    map.on('dragstart', function (e) { if (e.originalEvent) touched = true; });
    map.on('zoomstart', function (e) { if (e.originalEvent) touched = true; });
    if ('ResizeObserver' in window) new ResizeObserver(function () { map.resize(); fit(); }).observe(container);
    return map;
  };
})();
