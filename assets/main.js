/* Wonderbowl concept: loads the map when it scrolls near, and lists the walking times from the same data. */
(function () {
  var box = document.querySelector('.map-box');
  var dataEl = document.getElementById('map-data');
  if (!box || !dataEl) return;
  var data = JSON.parse(dataEl.textContent);
  var COLORS = { station: '#1b5ec7', market: '#cf2e28' };
  var list = document.getElementById('walks');
  if (list) {
    list.innerHTML = data.places.map(function (p) {
      return '<li><i style="background:' + COLORS[p.id] + '"></i><span>' + p.walk + ' · ' + p.name + '</span></li>';
    }).join('');
  }
  function addScript(src) {
    return new Promise(function (res, rej) { var s = document.createElement('script'); s.src = src; s.onload = res; s.onerror = rej; document.head.appendChild(s); });
  }
  var started = false;
  function start() {
    if (started) return; started = true;
    var css = document.createElement('link'); css.rel = 'stylesheet'; css.href = box.dataset.lib + 'maplibre-gl.css'; document.head.appendChild(css);
    addScript(box.dataset.lib + 'maplibre-gl.js').then(function () { return addScript(box.dataset.map); }).then(function () {
      var m = window.wonderbowlMap(document.getElementById('map'), data, COLORS);
      m.once('load', function () { box.classList.add('ready'); });
    }).catch(function () { /* keep the sketch fallback */ });
  }
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (e) { if (e[0].isIntersecting) { io.disconnect(); start(); } }, { rootMargin: '400px' });
    io.observe(box);
  } else start();
})();
