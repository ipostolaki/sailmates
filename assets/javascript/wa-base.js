/**
 * Shared Web Awesome public shell (wa_base).
 * Theme + chrome components only — no <wa-page> (that belongs in app_base).
 */
import './webawesome-theme.js';
import '@awesome.me/webawesome/dist/styles/utilities.css';
import '@awesome.me/webawesome/dist/styles/native.css';
import '@awesome.me/webawesome/dist/components/button/button.js';
import '@awesome.me/webawesome/dist/components/avatar/avatar.js';
import '@awesome.me/webawesome/dist/components/dropdown/dropdown.js';
import '@awesome.me/webawesome/dist/components/dropdown-item/dropdown-item.js';
import '@awesome.me/webawesome/dist/components/callout/callout.js';
import '@awesome.me/webawesome/dist/components/card/card.js';
import '@awesome.me/webawesome/dist/components/icon/icon.js';
import '@awesome.me/webawesome/dist/components/input/input.js';

import '../styles/wa/wa-base.css';
import '../styles/wa/wa-landing.css';

(function () {
  var accountUrls = window.__SAILMATES_ACCOUNT || {};

  var accountMenu = document.getElementById('account-menu');
  if (accountMenu) {
    accountMenu.addEventListener('wa-select', function (ev) {
      var item = ev.detail && ev.detail.item;
      var value = item && item.value;
      var href = value && accountUrls[value];
      if (href) {
        window.location.href = href;
      }
    });
  }
})();
