/**
 * Trip reserve: interactive Kufner 57 deck plan + order panel.
 * Hit geometry comes from the kufner-prototype branch.
 */
import '@awesome.me/webawesome/dist/components/number-input/number-input.js';

const SVG_NS = 'http://www.w3.org/2000/svg';
const MIN_PERSONS = 1;
const DEFAULT_PERSONS = 2;

function readZones() {
  const el = document.getElementById('trip-reserve-zones');
  if (!el) {
    return [];
  }
  try {
    return JSON.parse(el.textContent);
  } catch {
    return [];
  }
}

function staticUrl(path) {
  const base = document.body?.dataset?.staticBase || '/static/';
  if (!path) {
    return '';
  }
  return `${base}${path.replace(/^\/+/, '')}`;
}

function svgEl(name, attrs) {
  const node = document.createElementNS(SVG_NS, name);
  for (const [key, value] of Object.entries(attrs)) {
    node.setAttribute(key, value);
  }
  return node;
}

function renderHits(svg, zones) {
  for (const zone of zones) {
    const group = svgEl('g', {
      class: 'zone',
      id: `trip-reserve-zone-${zone.id}`,
      tabindex: '0',
      role: 'button',
      'aria-label': zone.title,
    });
    group.dataset.zone = zone.id;

    let shape;
    if (zone.rect) {
      const [x, y, w, h] = zone.rect;
      shape = svgEl('rect', { class: 'hit', x, y, width: w, height: h });
    } else {
      shape = svgEl('polygon', { class: 'hit', points: zone.points });
    }
    group.appendChild(shape);
    svg.appendChild(group);
  }
}

function formatPrice(amount) {
  return new Intl.NumberFormat('en-GB', {
    style: 'currency',
    currency: 'EUR',
    maximumFractionDigits: 0,
  }).format(amount);
}

function mountOrder(root, svg, byId) {
  const body = document.getElementById('trip-reserve-order');
  const card = root.querySelector('.trip-reserve__order');
  const rate = Number(root.dataset.rate) || 0;
  const emptyCopy = root.dataset.empty || '';
  const personsLabel = root.dataset.personsLabel || '';
  let selected = null;
  let persons = DEFAULT_PERSONS;
  let countEl = null;
  let priceEl = null;
  let media = null;

  function clearPhoto() {
    if (media) {
      media.remove();
      media = null;
    }
    card?.removeAttribute('with-media');
  }

  function paintEmpty() {
    selected = null;
    countEl = null;
    priceEl = null;
    clearPhoto();
    body.replaceChildren();
    const note = document.createElement('p');
    note.className = 'wa-body-m wa-color-text-quiet';
    note.textContent = emptyCopy;
    body.append(note);
  }

  function syncFigures() {
    if (!countEl || !priceEl) {
      return;
    }
    const next = Math.max(MIN_PERSONS, Number(countEl.value) || MIN_PERSONS);
    persons = next;
    if (String(countEl.value) !== String(next)) {
      countEl.value = String(next);
    }
    priceEl.textContent = formatPrice(persons * rate);
  }

  function paintSelection() {
    const zone = byId[selected];
    body.replaceChildren();
    clearPhoto();
    if (zone.photo && card) {
      media = document.createElement('div');
      media.slot = 'media';
      media.className = 'wa-frame:landscape';
      const img = document.createElement('img');
      img.src = staticUrl(zone.photo);
      img.alt = zone.title;
      media.append(img);
      card.setAttribute('with-media', '');
      card.prepend(media);
    }

    const name = document.createElement('h3');
    name.className = 'wa-heading-m';
    name.textContent = zone.title;

    countEl = document.createElement('wa-number-input');
    countEl.setAttribute('label', personsLabel);
    countEl.setAttribute('min', String(MIN_PERSONS));
    countEl.setAttribute('step', '1');
    countEl.setAttribute('value', String(persons));
    countEl.addEventListener('input', syncFigures);
    countEl.addEventListener('change', syncFigures);

    priceEl = document.createElement('p');
    priceEl.className = 'trip-reserve__price wa-heading-xl';

    body.append(name, countEl, priceEl);
    syncFigures();
  }

  function mark() {
    svg.querySelectorAll('.zone').forEach((node) => {
      node.classList.toggle('is-picked', node.dataset.zone === selected);
    });
  }

  function select(id) {
    if (!byId[id]) {
      return;
    }
    selected = id;
    persons = DEFAULT_PERSONS;
    mark();
    paintSelection();
  }

  paintEmpty();
  return { select };
}

function mountPopup(svg, byId, onPick) {
  const popup = document.getElementById('trip-reserve-popup');
  if (!popup) {
    return;
  }
  const photo = popup.querySelector('.trip-reserve__popup-photo');
  const titleEl = popup.querySelector('.trip-reserve__popup-title');
  const bodyEl = popup.querySelector('.trip-reserve__popup-body');

  function place(x, y) {
    const box = popup.getBoundingClientRect();
    const gutter = 8;
    let left = x + 16;
    let top = y + 18;
    if (left + box.width > window.innerWidth - gutter) {
      left = Math.max(gutter, x - box.width - 14);
    }
    if (top + box.height > window.innerHeight - gutter) {
      top = Math.max(gutter, y - box.height - 14);
    }
    popup.style.left = `${left}px`;
    popup.style.top = `${top}px`;
  }

  function show(id, x, y) {
    const zone = byId[id];
    if (!zone) {
      return;
    }
    if (photo) {
      photo.src = staticUrl(zone.photo);
      photo.alt = zone.title;
      photo.onclick = () => onPick(id);
    }
    if (titleEl) {
      titleEl.textContent = zone.title;
    }
    if (bodyEl) {
      bodyEl.textContent = zone.body;
    }
    popup.hidden = false;
    place(x, y);
    svg.querySelectorAll('.zone').forEach((node) => {
      node.classList.toggle('is-hot', node.dataset.zone === id);
    });
  }

  function hide() {
    popup.hidden = true;
    svg.querySelectorAll('.zone.is-hot').forEach((node) => node.classList.remove('is-hot'));
  }

  svg.addEventListener('mouseover', (event) => {
    const zone = event.target.closest('.zone');
    if (!zone) {
      return;
    }
    show(zone.dataset.zone, event.clientX, event.clientY);
  });

  svg.addEventListener('mousemove', (event) => {
    if (popup.hidden) {
      return;
    }
    place(event.clientX, event.clientY);
  });

  svg.addEventListener('mouseout', (event) => {
    const from = event.target.closest?.('.zone');
    const to = event.relatedTarget && event.relatedTarget.closest?.('.zone');
    if (from && from !== to && !to) {
      if (event.relatedTarget && popup.contains(event.relatedTarget)) {
        return;
      }
      hide();
    }
  });

  svg.addEventListener('focusin', (event) => {
    const zone = event.target.closest('.zone');
    if (!zone) {
      return;
    }
    const box = zone.getBoundingClientRect();
    show(zone.dataset.zone, box.left + box.width / 2, box.top + box.height / 2);
  });

  svg.addEventListener('focusout', (event) => {
    const to = event.relatedTarget && event.relatedTarget.closest?.('.zone');
    if (!to) {
      hide();
    }
  });

  popup.addEventListener('mouseout', (event) => {
    if (popup.contains(event.relatedTarget)) {
      return;
    }
    const back = event.relatedTarget && event.relatedTarget.closest?.('.zone');
    if (back) {
      return;
    }
    hide();
  });
}

function initTripReserve() {
  const root = document.getElementById('trip-reserve');
  const svg = document.getElementById('trip-reserve-hits');
  const zones = readZones();
  if (!root || !svg || !zones.length) {
    return;
  }

  const byId = Object.fromEntries(zones.map((zone) => [zone.id, zone]));
  renderHits(svg, zones);
  const order = mountOrder(root, svg, byId);
  mountPopup(svg, byId, (id) => order.select(id));

  svg.addEventListener('click', (event) => {
    const zone = event.target.closest('.zone');
    if (!zone) {
      return;
    }
    order.select(zone.dataset.zone);
  });

  svg.addEventListener('keydown', (event) => {
    if (event.key !== 'Enter' && event.key !== ' ') {
      return;
    }
    const zone = event.target.closest('.zone');
    if (!zone) {
      return;
    }
    event.preventDefault();
    order.select(zone.dataset.zone);
  });
}

initTripReserve();
