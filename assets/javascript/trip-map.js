/**
 * Trip detail route map (Leaflet + Esri Light Gray Canvas). Loaded only on trip_detail.
 */
import '@awesome.me/webawesome/dist/components/carousel/carousel.js';
import '@awesome.me/webawesome/dist/components/carousel-item/carousel-item.js';
import 'leaflet/dist/leaflet.css';
import L from 'leaflet';

function readStops() {
  const el = document.getElementById('trip-route-stops');
  if (!el) {
    return [];
  }
  try {
    return JSON.parse(el.textContent);
  } catch {
    return [];
  }
}

function tokenColor(name, fallback) {
  const raw = getComputedStyle(document.documentElement).getPropertyValue(name).trim();
  return raw || fallback;
}

function routeColor() {
  return tokenColor('--wa-color-brand-fill-loud', '#4c8dff');
}

function initTripMap() {
  const mapEl = document.getElementById('trip-map');
  const stops = readStops();
  if (!mapEl || stops.length < 2) {
    return;
  }

  const latlngs = stops.map((stop) => [stop.lat, stop.lng]);
  const map = L.map(mapEl, { scrollWheelZoom: false });
  // Esri Light Gray Canvas: muted land/water, no API key for this prototype.
  // (Stadia Alidade Smooth and CARTO Positron both require a key outside their auth setups.)
  L.tileLayer(
    'https://server.arcgisonline.com/ArcGIS/rest/services/Canvas/World_Light_Gray_Base/MapServer/tile/{z}/{y}/{x}',
    {
      attribution:
        'Tiles &copy; <a href="https://www.esri.com/" target="_blank" rel="noreferrer">Esri</a> &mdash; Esri, HERE, Garmin, &copy; <a href="https://www.openstreetmap.org/copyright" target="_blank" rel="noreferrer">OpenStreetMap</a> contributors, GIS User Community',
      maxZoom: 16,
    },
  ).addTo(map);

  const color = routeColor();
  const startColor = tokenColor('--wa-color-success-fill-loud', '#22c55e');
  const endColor = tokenColor('--wa-color-danger-fill-loud', '#ef4444');
  const line = L.polyline(latlngs, { color, weight: 3, opacity: 0.9 }).addTo(map);

  function addStop(stop, options) {
    L.circleMarker([stop.lat, stop.lng], options)
      .bindTooltip(stop.name, { direction: 'top' })
      .addTo(map);
  }

  stops.forEach((stop, i) => {
    const isStart = i === 0;
    const isEnd = i === stops.length - 1;
    if (isStart || isEnd) {
      const fill = isEnd && !isStart ? endColor : startColor;
      addStop(stop, {
        radius: 8,
        color: '#fff',
        weight: 2,
        fillColor: fill,
        fillOpacity: 1,
      });
      return;
    }
    addStop(stop, {
      radius: 6,
      color,
      weight: 2,
      fillColor: '#fff',
      fillOpacity: 1,
    });
  });
  map.fitBounds(line.getBounds(), { padding: [24, 24] });
}

initTripMap();
