// Delamina — site JS (no dependencies)
(function () {
  // Mobile nav: animated full-screen panel
  var toggle = document.querySelector('.nav-toggle');
  var mobile = document.querySelector('.mobile-nav');
  var siteHeader = document.querySelector('.site-header');
  if (toggle && mobile && siteHeader) {
    var setMenu = function (open) {
      if (!open && typeof closeSubs === 'function') closeSubs(null);
      if (open) mobile.style.height = Math.max(0, window.innerHeight - siteHeader.getBoundingClientRect().bottom) + 'px';
      mobile.classList.toggle('open', open);
      siteHeader.classList.toggle('menu-open', open);
      document.body.classList.toggle('menu-lock', open);
      toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
      toggle.setAttribute('aria-label', open ? 'Close menu' : 'Menu');
    };
    toggle.addEventListener('click', function () { setMenu(!mobile.classList.contains('open')); });
    // Dropdowns inside the phone menu: one open at a time
    var mnItems = mobile.querySelectorAll('.mn-item');
    var closeSubs = function (except) {
      mnItems.forEach(function (it) {
        if (it === except) return;
        it.classList.remove('open');
        var b = it.querySelector('button.mn-top'); if (b) b.setAttribute('aria-expanded', 'false');
      });
    };
    mobile.querySelectorAll('button.mn-top').forEach(function (b) {
      b.addEventListener('click', function () {
        var it = b.parentNode, open = !it.classList.contains('open');
        closeSubs(it);
        it.classList.toggle('open', open);
        b.setAttribute('aria-expanded', open ? 'true' : 'false');
      });
    });
    mobile.addEventListener('click', function (e) { if (e.target.closest('a')) setMenu(false); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape') setMenu(false); });
    window.addEventListener('resize', function () { if (window.innerWidth > 960) setMenu(false); });
  }

  // Films with sound: play on click, then hand over to the normal controls
  document.querySelectorAll('.tour').forEach(function (t) {
    var v = t.querySelector('video'), b = t.querySelector('.tour-play');
    if (!v || !b) return;
    b.addEventListener('click', function () {
      t.classList.add('playing');
      v.controls = true;
      var p = v.play(); if (p && p.catch) p.catch(function () {});
    });
    v.addEventListener('ended', function () { t.classList.remove('playing'); v.controls = false; });
  });

  // Scroll reveal
  var els = document.querySelectorAll('.reveal');
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); }
      });
    }, { rootMargin: '0px 0px -8% 0px' });
    els.forEach(function (el) { io.observe(el); });
  } else {
    els.forEach(function (el) { el.classList.add('in'); });
  }
  // Safety net: never leave content hidden
  setTimeout(function () { els.forEach(function (el) { el.classList.add('in'); }); }, 1500);

  // Films. Phones get the vertical cut. The still shows first and the film starts as soon as the page
  // is interactive (it used to wait for the whole page to finish loading, which on a slow phone
  // connection could mean it never seemed to start). Films are muted, looping and inline, so iPhones
  // allow them; where a phone still refuses (Low Power Mode), the first tap or scroll starts them.
  var mqv = window.matchMedia('(max-width: 760px)');
  var conn = navigator.connection || {};
  var slow = !!conn.saveData || /(^|-)2g$/.test(conn.effectiveType || '');
  var wanted = [];                       // videos that should be playing right now
  var want = function (v, on) {
    var i = wanted.indexOf(v);
    if (on && i < 0) wanted.push(v); else if (!on && i > -1) wanted.splice(i, 1);
  };
  var play = function (v) {
    v.muted = true; v.defaultMuted = true; v.playsInline = true;
    v.setAttribute('muted', ''); v.setAttribute('playsinline', ''); v.setAttribute('webkit-playsinline', '');
    var p = v.play(); if (p && p.catch) p.catch(function () {});
  };
  var kick = function () { wanted.forEach(function (v) { if (v.paused && v.src) play(v); }); };
  ['touchend', 'click', 'keydown'].forEach(function (ev) { document.addEventListener(ev, kick, { passive: true }); });
  window.addEventListener('scroll', kick, { passive: true });
  window.addEventListener('pageshow', kick);
  document.addEventListener('visibilitychange', function () { if (!document.hidden) kick(); });

  document.querySelectorAll('video[data-desktop]').forEach(function (v) {
    var pick = function () {
      var src = mqv.matches ? v.dataset.mobile : v.dataset.desktop;
      if (v.getAttribute('data-current') !== src) {
        v.setAttribute('data-current', src);
        v.src = src;
        want(v, true); play(v);
      }
    };
    if (mqv.matches && v.dataset.posterMobile) v.poster = v.dataset.posterMobile;
    if (slow) { v.removeAttribute('autoplay'); return; }
    pick();
    v.addEventListener('canplay', function () { if (v.paused) play(v); });
    if (mqv.addEventListener) mqv.addEventListener('change', function () { if (v.getAttribute('data-current')) pick(); });
  });
  document.querySelectorAll('video[autoplay][src]').forEach(function (v) { want(v, true); play(v); });

  // Reels: load and play only while on screen
  var lazyVids = document.querySelectorAll('video[data-lazy]');
  if (lazyVids.length && 'IntersectionObserver' in window && !slow) {
    var vio = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        var v = e.target;
        if (e.isIntersecting) {
          if (!v.src) v.src = v.dataset.lazy;
          want(v, true); play(v);
        } else if (v.src) { want(v, false); v.pause(); }
      });
    }, { rootMargin: '150px 0px', threshold: 0.15 });
    lazyVids.forEach(function (v) { vio.observe(v); });
  }

  // Restaurants page: with a mouse, a restaurant's film plays while its panel is hovered.
  // On phones and tablets there is no hover, so the film plays while its panel is on screen.
  var panels = document.querySelectorAll('.rpanel');
  if (panels.length && !slow) {
    var pstart = function (p, pv) {
      if (!pv.src) pv.src = pv.dataset.hover;
      want(pv, true); play(pv);
      p.classList.add('playing');
    };
    var pstop = function (p, pv) { p.classList.remove('playing'); want(pv, false); pv.pause(); };
    if (window.matchMedia('(hover: hover)').matches) {
      panels.forEach(function (p) {
        var pv = p.querySelector('video[data-hover]');
        if (!pv) return;
        p.addEventListener('mouseenter', function () { pstart(p, pv); });
        p.addEventListener('mouseleave', function () { pstop(p, pv); });
      });
    } else if ('IntersectionObserver' in window) {
      var pio = new IntersectionObserver(function (entries) {
        entries.forEach(function (e) {
          var pv = e.target.querySelector('video[data-hover]');
          if (!pv) return;
          if (e.isIntersecting) pstart(e.target, pv); else pstop(e.target, pv);
        });
      }, { threshold: 0.35 });
      panels.forEach(function (p) { pio.observe(p); });
    }
  }

  // Phones: start fetching a page the moment a link is touched, so it opens faster after the tap
  var warmed = {};
  document.addEventListener('touchstart', function (e) {
    var l = e.target.closest && e.target.closest('a[href]');
    if (!l || slow) return;
    var h = l.getAttribute('href');
    if (!/^[a-z0-9-]+\.html(#.*)?$/i.test(h)) return;
    h = h.split('#')[0];
    if (warmed[h] || h === location.pathname.split('/').pop()) return;
    warmed[h] = 1;
    try { fetch(h, { credentials: 'same-origin' }).catch(function () {}); } catch (err) {}
  }, { passive: true });

  // Restaurant pages: show today's booking times (London time)
  document.querySelectorAll('[data-today]').forEach(function (el) {
    try {
      var hrs = JSON.parse(el.getAttribute('data-today'));
      var day = new Date().toLocaleDateString('en-GB', { weekday: 'short', timeZone: 'Europe/London' });
      var i = ['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat'].indexOf(day);
      if (i > -1 && hrs[i]) el.textContent = (el.getAttribute('data-today-prefix') || '') + hrs[i];
    } catch (err) {}
  });

  // Homepage: header turns olive after the hero
  if (document.body.classList.contains('home')) {
    var hdr = document.querySelector('.site-header');
    var onScroll = function () { hdr.classList.toggle('scrolled', window.scrollY > window.innerHeight * 0.75); };
    window.addEventListener('scroll', onScroll, { passive: true }); onScroll();
  }

  // Drag to scroll the rooms rail
  var rail = document.querySelector('.rooms-rail');
  if (rail) {
    var down = false, sx = 0, sl = 0;
    rail.addEventListener('mousedown', function (e) { down = true; sx = e.pageX; sl = rail.scrollLeft; rail.style.scrollSnapType = 'none'; });
    window.addEventListener('mouseup', function () { if (down) { down = false; rail.style.scrollSnapType = ''; } });
    rail.addEventListener('mousemove', function (e) { if (!down) return; e.preventDefault(); rail.scrollLeft = sl - (e.pageX - sx); });
  }

  // Menu tabs (venue pages)
  var tabs = document.querySelectorAll('[data-menu-tab]');
  var panes = document.querySelectorAll('[data-menu-pane]');
  var activate = function (t, fromClick) {
      var id = t.getAttribute('data-menu-tab');
      if (t.hasAttribute('data-hash') && fromClick && history.replaceState) history.replaceState(null, '', '#' + id);
      tabs.forEach(function (x) { x.removeAttribute('aria-current'); });
      t.setAttribute('aria-current', 'true');
      panes.forEach(function (p) { p.hidden = p.getAttribute('data-menu-pane') !== id; });
      var photo = document.getElementById('menu-photo'), src = t.getAttribute('data-img');
      if (photo && src && photo.getAttribute('src') !== src) {
        photo.classList.add('swap');
        setTimeout(function () { photo.src = src; photo.onload = function () { photo.classList.remove('swap'); }; }, 200);
      }
    };
  tabs.forEach(function (t) {
    t.addEventListener('click', function (ev) { ev.preventDefault(); activate(t, true); });
  });
  // Open the menu named in the address (menu-marylebone.html#brunch)
  var openFromHash = function () {
    var h = location.hash.slice(1);
    if (!h) return;
    tabs.forEach(function (t) {
      if (t.hasAttribute('data-hash') && t.getAttribute('data-menu-tab') === h) {
        activate(t, false);
        var bar = document.querySelector('.mp-head');
        if (bar) window.scrollTo(0, bar.offsetTop + bar.offsetHeight - 80);
      }
    });
  };
  openFromHash();
  window.addEventListener('hashchange', openFromHash);

  // Private dining: floating brochure shortcut, hidden while a form is on screen
  var broFloat = document.querySelector('.bro-float');
  if (broFloat && 'IntersectionObserver' in window) {
    var onScreen = new Set(), broTop = document.getElementById('brochure');
    var broSync = function () {
      var past = broTop ? broTop.getBoundingClientRect().bottom < 0 : window.scrollY > 600;
      broFloat.classList.toggle('show', past && onScreen.size === 0);
    };
    var broIO = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) onScreen.add(e.target); else onScreen.delete(e.target); });
      broSync();
    });
    document.querySelectorAll('#brochure, #enquire, .site-footer').forEach(function (el) { broIO.observe(el); });
    window.addEventListener('scroll', broSync, { passive: true });
  }

  // The old site linked to /#our-story
  if (location.hash === '#our-story') { var os = document.getElementById('story'); if (os) os.scrollIntoView(); }

  // Book a table: choose a restaurant
  document.querySelectorAll('.hdr-book').forEach(function (hb) {
    var b = hb.querySelector('button'), m = hb.querySelector('.book-menu');
    var setBook = function (open) { m.hidden = !open; b.setAttribute('aria-expanded', open ? 'true' : 'false'); };
    b.addEventListener('click', function (e) { e.stopPropagation(); setBook(m.hidden); });
    document.addEventListener('click', function (e) { if (!hb.contains(e.target)) setBook(false); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape') setBook(false); });
  });

  // Newsletter pop-up: appears after a scroll, stays until closed, remembers being closed
  var nl = document.querySelector('.nl-pop');
  if (nl && !document.querySelector('.bro-float')) {
    var nlSeen = false;
    try { nlSeen = !!localStorage.getItem('delamina-nl'); } catch (err) {}
    var nlClose = function () {
      nl.classList.remove('show');
      setTimeout(function () { nl.hidden = true; }, 400);
      try { localStorage.setItem('delamina-nl', '1'); } catch (err) {}
    };
    nl.querySelector('.nl-x').addEventListener('click', nlClose);
    var nlForm = nl.querySelector('.nl-form');
    if (nlForm) nlForm.addEventListener('submit', function (ev) {
      // Placeholder until the SevenRooms sign-up code is added: nothing is sent anywhere yet
      ev.preventDefault();
      nl.classList.add('done');
      nl.querySelector('.nl-msg').textContent = 'Thank you. You are on the list.';
      setTimeout(nlClose, 2400);
    });
    if (!nlSeen) {
      var nlShow = function () {
        if (window.scrollY < 500) return;
        window.removeEventListener('scroll', nlShow);
        nl.hidden = false;
        requestAnimationFrame(function () { requestAnimationFrame(function () { nl.classList.add('show'); }); });
      };
      window.addEventListener('scroll', nlShow, { passive: true });
    }
  }

  // Menus: pick a restaurant, then a menu, and show that restaurant's real menu (pulled from its menu page)
  document.querySelectorAll('[data-mpick]').forEach(function (root) {
    var live = root.querySelector('.mlive'), more = root.querySelector('.mlive-more');
    var fixed = root.getAttribute('data-fixed') || '';
    var openLink = root.querySelector('[data-mpick-open]'), bookLink = root.querySelector('[data-mpick-book]');
    var firstV = root.querySelector('.mpick-v[aria-pressed="true"]') || root.querySelector('.mpick-v');
    var pages = {}, venue = firstV ? firstV.getAttribute('data-venue') : 'east', pane = fixed || 'a-la-carte', run = 0, started = false;
    var getPage = function (url) {
      if (!pages[url]) {
        pages[url] = fetch(url).then(function (r) { if (!r.ok) throw new Error('menu'); return r.text(); })
          .then(function (t) { return new DOMParser().parseFromString(t, 'text/html'); });
      }
      return pages[url];
    };
    var show = function () {
      var vb = root.querySelector('.mpick-v[data-venue="' + venue + '"]');
      var url = vb.getAttribute('data-page'), mine = ++run;
      openLink.href = url + '#' + pane;
      bookLink.href = vb.getAttribute('data-book');
      live.classList.add('loading');
      getPage(url).then(function (doc) {
        if (mine !== run) return;
        var src = doc.getElementById(pane);
        if (!src) throw new Error('pane');
        live.innerHTML = src.innerHTML;
        live.classList.remove('loading', 'clamp');
        var tall = (!fixed || root.hasAttribute('data-clamp')) && live.scrollHeight > 820;
        live.classList.toggle('clamp', tall);
        if (more) { more.hidden = !tall; more.querySelector('button').textContent = 'Show the whole menu'; }
      }).catch(function () { if (mine === run) live.classList.remove('loading'); });
    };
    root.querySelectorAll('.mpick-v').forEach(function (b) {
      b.addEventListener('click', function () {
        venue = b.getAttribute('data-venue');
        root.querySelectorAll('.mpick-v').forEach(function (x) { x.setAttribute('aria-pressed', x === b ? 'true' : 'false'); });
        if (!fixed) {
          var mine = null;
          root.querySelectorAll('.mpick-menus').forEach(function (g) {
            g.hidden = g.getAttribute('data-for') !== venue;
            if (!g.hidden) mine = g;
          });
          var same = mine.querySelector('[data-pane="' + pane + '"]') || mine.querySelector('.mpick-m');
          pane = same.getAttribute('data-pane');
          mine.querySelectorAll('.mpick-m').forEach(function (x) { x.setAttribute('aria-pressed', x === same ? 'true' : 'false'); });
        }
        show();
      });
    });
    root.querySelectorAll('.mpick-m').forEach(function (b) {
      b.addEventListener('click', function () {
        pane = b.getAttribute('data-pane');
        b.parentNode.querySelectorAll('.mpick-m').forEach(function (x) { x.setAttribute('aria-pressed', x === b ? 'true' : 'false'); });
        show();
      });
    });
    if (more) {
      more.querySelector('button').addEventListener('click', function () {
        var closed = live.classList.toggle('clamp');
        this.textContent = closed ? 'Show the whole menu' : 'Show less';
        if (closed) root.scrollIntoView({ block: 'start' });
      });
    }
    var begin = function () { if (!started) { started = true; show(); } };
    if ('IntersectionObserver' in window) {
      var mio = new IntersectionObserver(function (es) { if (es[0].isIntersecting) { begin(); mio.disconnect(); } }, { rootMargin: '700px 0px' });
      mio.observe(root);
    } else { begin(); }
  });

  // Forms: placeholder handler until a form endpoint is wired up
  document.querySelectorAll('form[data-demo]').forEach(function (f) {
    f.addEventListener('submit', function (ev) {
      ev.preventDefault();
      var msg = f.querySelector('.form-msg');
      if (msg) { msg.textContent = 'Thank you — we’ll be in touch shortly.'; }
      f.reset();
    });
  });
})();
