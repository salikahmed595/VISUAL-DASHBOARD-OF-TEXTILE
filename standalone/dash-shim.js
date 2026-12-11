// Minimal stand-in for the Claude dashboard runtime, so dashboard/index.html
// runs as a plain web page (GitHub Pages or any static server).
// Supports what the page uses: dash.data, dash.calc, dash.draw, dash.colors.
(function () {
  'use strict';
  var SOURCES = {
    summary: 'data/summary.json',
    metrics: 'data/metrics.json',
    findings: 'data/findings.json',
    losses: 'data/losses.json',
    consumption: 'data/consumption.json'
  };
  var raw = {};
  var calcs = {};
  var memo = {};
  var draws = [];
  var status = 'loading';

  function data(id) {
    if (Object.prototype.hasOwnProperty.call(SOURCES, id)) {
      return status === 'ok' ? { status: 'ok', data: raw[id] } : { status: status, data: [] };
    }
    if (Object.prototype.hasOwnProperty.call(calcs, id)) {
      if (status !== 'ok') return { status: status, data: null };
      if (!Object.prototype.hasOwnProperty.call(memo, id)) {
        var inputs = calcs[id].inputs.map(function (i) { return data(i).data; });
        memo[id] = calcs[id].fn.apply(null, inputs);
      }
      return { status: 'ok', data: memo[id] };
    }
    return { status: 'missing', data: [] };
  }

  function runDraws() {
    draws.forEach(function (d) {
      document.querySelectorAll('[data-draw="' + d[0] + '"]').forEach(function (el) {
        try { d[1](el); } catch (e) { console.error('Drawing "' + d[0] + '" failed:', e); }
      });
    });
  }

  window.dash = {
    colors: ['var(--series-1)'],
    data: data,
    calc: function (id, opts) { calcs[id] = opts; },
    draw: function (name, fn) { draws.push([name, fn]); },
    // Not part of Claude's runtime: reruns one drawing (used by the unit switch).
    rerun: function (name) {
      draws.filter(function (d) { return d[0] === name; }).forEach(function (d) {
        document.querySelectorAll('[data-draw="' + name + '"]').forEach(function (el) {
          try { d[1](el); } catch (e) { console.error('Drawing "' + name + '" failed:', e); }
        });
      });
    },
    onData: function (fn) { fn(); },
    params: function () { return {}; }
  };

  window.dashStart = function () {
    runDraws();
    Promise.all(Object.keys(SOURCES).map(function (k) {
      return fetch(SOURCES[k], { cache: 'no-cache' }).then(function (r) {
        if (!r.ok) throw new Error(SOURCES[k] + ': HTTP ' + r.status);
        return r.json();
      }).then(function (json) { raw[k] = json; });
    })).then(function () {
      status = 'ok';
      runDraws();
    }, function (err) {
      console.error(err);
      status = 'error';
      runDraws();
    });
    var timer;
    var lastWidth = window.innerWidth;
    window.addEventListener('resize', function () {
      if (window.innerWidth === lastWidth) return;
      lastWidth = window.innerWidth;
      clearTimeout(timer);
      timer = setTimeout(runDraws, 150);
    });
  };
})();
