/* 线性代数满分手册 · 四主线交互实验引擎（独立文件，零外部依赖）
 * 页面中的 <div class="lab" data-lab="..."> 会被自动初始化。
 * 约定：先显示对象如何变化，再给公式；每个实验的读数都能在纸上复算。
 */
(function () {
  'use strict';
  var W = 460, H = 320, S = 36;
  function h(tag, cls, html) {
    var n = document.createElement(tag);
    if (cls) n.className = cls;
    if (html !== undefined) n.innerHTML = html;
    return n;
  }
  function fmt(x, d) {
    if (typeof x !== 'number' || !isFinite(x)) return String(x);
    if (d === undefined) d = 2;
    var v = Number(x.toFixed(d));
    return Object.is(v, -0) ? '0' : String(v);
  }
  function clamp(v, a, b) { return Math.max(a, Math.min(b, v)); }
  function apply(A, v) { return [A[0] * v[0] + A[1] * v[1], A[2] * v[0] + A[3] * v[1]]; }
  function det2(A) { return A[0] * A[3] - A[1] * A[2]; }
  function mul2(A, B) {
    return [A[0] * B[0] + A[1] * B[2], A[0] * B[1] + A[1] * B[3],
            A[2] * B[0] + A[3] * B[2], A[2] * B[1] + A[3] * B[3]];
  }
  function inv2(A) {
    var d = det2(A); if (Math.abs(d) < 1e-9) return null;
    return [A[3] / d, -A[1] / d, -A[2] / d, A[0] / d];
  }
  function pow2(A, k) { var R = [1, 0, 0, 1]; for (var i = 0; i < k; i++) R = mul2(R, A); return R; }
  function lerp2(A, B, t) { return A.map(function (x, i) { return x + (B[i] - x) * t; }); }
  function matText(A) {
    // 对齐宽度，让两行数字列对齐，视觉上明确是一个矩阵
    var w = 7;
    function pad(x) { var s = fmt(x); return s.length < w ? ' '.repeat(w - s.length) + s : s; }
    return '⎡' + pad(A[0]) + '  ' + pad(A[1]) + ' ⎤\n' +
           '⎣' + pad(A[2]) + '  ' + pad(A[3]) + ' ⎦';
  }
  function vecText(v) { return '(' + fmt(v[0]) + ',  ' + fmt(v[1]) + ')'; }
  function rank2(A) { return Math.abs(det2(A)) < 1e-8 ? (Math.abs(A[0]) + Math.abs(A[1]) + Math.abs(A[2]) + Math.abs(A[3]) < 1e-8 ? 0 : 1) : 2; }
  function eig2(A) {
    var tr = A[0] + A[3], dt = det2(A), disc = tr * tr - 4 * dt;
    if (disc < -1e-9) return { real: false, tr: tr, dt: dt, disc: disc };
    disc = Math.max(0, disc);
    var s = Math.sqrt(disc), l1 = (tr + s) / 2, l2 = (tr - s) / 2;
    function vec(lam) {
      var v;
      if (Math.abs(A[1]) > 1e-8) v = [A[1], lam - A[0]];
      else if (Math.abs(A[2]) > 1e-8) v = [lam - A[3], A[2]];
      else v = [1, 0];
      var n = Math.hypot(v[0], v[1]) || 1;
      return [v[0] / n, v[1] / n];
    }
    return { real: true, tr: tr, dt: dt, disc: disc, l1: l1, l2: l2, v1: vec(l1), v2: vec(l2) };
  }
  function sx(x) { return W / 2 + x * S; }
  function sy(y) { return H / 2 - y * S; }
  function wx(px) { return (px - W / 2) / S; }
  function wy(py) { return (H / 2 - py) / S; }

  function canvasIn(wrap) {
    var c = document.createElement('canvas');
    var dpr = window.devicePixelRatio || 1;
    c.width = W * dpr; c.height = H * dpr;
    c.style.width = '100%'; c.style.height = 'auto';
    var ctx = c.getContext('2d'); ctx.scale(dpr, dpr);
    wrap.appendChild(c);
    return { canvas: c, ctx: ctx };
  }
  function base(ctx, grid) {
    ctx.clearRect(0, 0, W, H);
    ctx.fillStyle = '#fbfdfe'; ctx.fillRect(0, 0, W, H);
    if (grid !== false) {
      ctx.strokeStyle = '#e7eef2'; ctx.lineWidth = 1;
      for (var k = -8; k <= 8; k++) {
        ctx.beginPath(); ctx.moveTo(sx(k), 0); ctx.lineTo(sx(k), H); ctx.stroke();
        ctx.beginPath(); ctx.moveTo(0, sy(k)); ctx.lineTo(W, sy(k)); ctx.stroke();
      }
    }
    ctx.strokeStyle = '#9fb4c4'; ctx.lineWidth = 1.2;
    ctx.beginPath(); ctx.moveTo(0, sy(0)); ctx.lineTo(W, sy(0)); ctx.moveTo(sx(0), 0); ctx.lineTo(sx(0), H); ctx.stroke();
  }
  function arrow(ctx, from, to, color, width, label) {
    var x0 = sx(from[0]), y0 = sy(from[1]), x1 = sx(to[0]), y1 = sy(to[1]);
    ctx.strokeStyle = color; ctx.fillStyle = color; ctx.lineWidth = width || 2;
    ctx.beginPath(); ctx.moveTo(x0, y0); ctx.lineTo(x1, y1); ctx.stroke();
    var ang = Math.atan2(y1 - y0, x1 - x0), a = 8;
    ctx.beginPath(); ctx.moveTo(x1, y1);
    ctx.lineTo(x1 - a * Math.cos(ang - 0.4), y1 - a * Math.sin(ang - 0.4));
    ctx.lineTo(x1 - a * Math.cos(ang + 0.4), y1 - a * Math.sin(ang + 0.4));
    ctx.closePath(); ctx.fill();
    if (label) { ctx.font = '12px system-ui'; ctx.fillText(label, x1 + 6, y1 - 6); }
  }
  function dot(ctx, p, color, r) {
    ctx.fillStyle = color; ctx.beginPath(); ctx.arc(sx(p[0]), sy(p[1]), r || 5, 0, 7); ctx.fill();
  }
  function transformedGrid(ctx, A, color) {
    ctx.strokeStyle = color || 'rgba(11,125,120,.36)'; ctx.lineWidth = 1;
    for (var k = -8; k <= 8; k++) {
      var p1 = apply(A, [k, -8]), p2 = apply(A, [k, 8]);
      ctx.beginPath(); ctx.moveTo(sx(p1[0]), sy(p1[1])); ctx.lineTo(sx(p2[0]), sy(p2[1])); ctx.stroke();
      var q1 = apply(A, [-8, k]), q2 = apply(A, [8, k]);
      ctx.beginPath(); ctx.moveTo(sx(q1[0]), sy(q1[1])); ctx.lineTo(sx(q2[0]), sy(q2[1])); ctx.stroke();
    }
  }
  function unitCell(ctx, A, fill, stroke) {
    var p = [[0, 0], [1, 0], [1, 1], [0, 1]].map(function (v) { return apply(A, v); });
    ctx.beginPath(); ctx.moveTo(sx(p[0][0]), sy(p[0][1]));
    p.slice(1).forEach(function (v) { ctx.lineTo(sx(v[0]), sy(v[1])); });
    ctx.closePath();
    ctx.fillStyle = fill; ctx.fill();
    if (stroke) { ctx.strokeStyle = stroke; ctx.lineWidth = 1.6; ctx.stroke(); }
  }

  function scaffold(el, opts) {
    opts = opts || {};
    el.innerHTML = '';
    var stage = h('div', 'lab-stage' + (opts.dual ? ' dual' : ''));
    var wrapL = h('div', 'lab-canvas-wrap');
    var wrapR = opts.dual ? h('div', 'lab-canvas-wrap') : null;
    stage.appendChild(wrapL);
    if (wrapR) stage.appendChild(wrapR);
    var side = h('div', 'lab-side');
    side.appendChild(h('h4', '', opts.sideTitle || '当前数值（可复算）'));
    var readout = h('div', 'lab-readout'); side.appendChild(readout);
    var flag = h('div', 'lab-flag'); side.appendChild(flag);
    var step = opts.step ? h('div', 'lab-step') : null;
    if (step) side.appendChild(step);
    stage.appendChild(side);
    if (opts.titles && wrapR) {
      wrapL.appendChild(h('div', 'lab-note', opts.titles[0]));
      wrapR.appendChild(h('div', 'lab-note', opts.titles[1]));
    }
    var cL = canvasIn(wrapL), cR = wrapR ? canvasIn(wrapR) : null;
    var controls = h('div', 'lab-controls');
    var note = h('p', 'lab-note', opts.note || '拖动滑块或画布上的端点，观察对象如何变化。');
    el.appendChild(stage); el.appendChild(controls); el.appendChild(note);
    return {
      ctx: cL.ctx, ctxR: cR ? cR.ctx : null, canvas: cL.canvas, controls: controls,
      setReadout: function (t) { readout.textContent = t; },
      setFlag: function (t, warn) {
        flag.textContent = t;
        flag.classList.toggle('warn', !!warn);
        flag.style.display = t ? 'block' : 'none';
      },
      setStep: function (t) { if (step) step.textContent = t; }
    };
  }
  function slider(lab, label, min, max, step, val, cb) {
    var l = h('label'); l.appendChild(document.createTextNode(label));
    var i = h('input'); i.type = 'range'; i.min = min; i.max = max; i.step = step; i.value = val;
    var out = h('span', '', fmt(val));
    i.addEventListener('input', function () { out.textContent = fmt(Number(i.value)); cb(Number(i.value)); });
    l.appendChild(i); l.appendChild(out); lab.controls.appendChild(l);
    return { set: function (v) { i.value = v; out.textContent = fmt(Number(v)); }, get: function () { return Number(i.value); } };
  }
  function num(lab, label, val, cb) {
    var l = h('label'); l.appendChild(document.createTextNode(label));
    var i = h('input'); i.type = 'number'; i.step = '0.1'; i.value = val;
    i.addEventListener('input', function () { cb(Number(i.value) || 0); });
    l.appendChild(i); lab.controls.appendChild(l);
    return { set: function (v) { i.value = fmt(v); }, get: function () { return Number(i.value) || 0; } };
  }
  function button(lab, text, cb, primary) {
    var b = h('button', primary ? 'primary' : '', text); b.type = 'button';
    b.addEventListener('click', cb); lab.controls.appendChild(b); return b;
  }
  function presets(lab, list, cb) {
    var s = h('select');
    var o0 = h('option', '', '选择预设…'); o0.value = ''; s.appendChild(o0);
    list.forEach(function (p, idx) { var o = h('option', '', p.name); o.value = String(idx); s.appendChild(o); });
    s.addEventListener('change', function () { if (s.value !== '') cb(list[Number(s.value)]); });
    lab.controls.appendChild(s); return s;
  }
  function dragHandles(canvas, getHandles, onDrag) {
    var active = null;
    function pos(e) {
      var r = canvas.getBoundingClientRect();
      return [(e.clientX - r.left) * (W / r.width), (e.clientY - r.top) * (H / r.height)];
    }
    canvas.addEventListener('pointerdown', function (e) {
      var p = pos(e), best = 16;
      getHandles().forEach(function (hd) {
        var d = Math.hypot(p[0] - sx(hd.p[0]), p[1] - sy(hd.p[1]));
        if (d < best) { best = d; active = hd.id; }
      });
      if (active !== null) canvas.setPointerCapture(e.pointerId);
    });
    canvas.addEventListener('pointermove', function (e) {
      if (active === null) return;
      var p = pos(e);
      onDrag(active, clamp(wx(p[0]), -5, 5), clamp(wy(p[1]), -4, 4));
    });
    canvas.addEventListener('pointerup', function () { active = null; });
    canvas.addEventListener('pointercancel', function () { active = null; });
  }

  /* 1 线性组合与张成空间 */
  function labSpan(el) {
    var lab = scaffold(el, { note: '拖动 a₁、a₂ 的端点，或移动系数滑块。淡色区域是张成空间：两向量共线时只剩一条直线。' });
    var a1 = [2, .6], a2 = [-.8, 1.8], x1 = 1, x2 = 1, b = [2.4, 1.1];
    slider(lab, 'x₁', -3, 3, .1, 1, function (v) { x1 = v; draw(); });
    slider(lab, 'x₂', -3, 3, .1, 1, function (v) { x2 = v; draw(); });
    presets(lab, [
      { name: '无关（张成平面）', a1: [2, .6], a2: [-.8, 1.8] },
      { name: '共线（张成直线）', a1: [2, 1], a2: [-2, -1] },
      { name: '含零向量', a1: [0, 0], a2: [1.4, 1.2] },
      { name: '正交基', a1: [2, 0], a2: [0, 2] }
    ], function (p) { a1 = p.a1.slice(); a2 = p.a2.slice(); draw(); });
    function draw() {
      var ctx = lab.ctx; base(ctx);
      var d = a1[0] * a2[1] - a2[0] * a1[1];
      var r = Math.abs(d) < 1e-8 ? (Math.hypot(a1[0], a1[1]) < 1e-8 && Math.hypot(a2[0], a2[1]) < 1e-8 ? 0 : 1) : 2;
      if (r === 2) { ctx.fillStyle = 'rgba(11,125,120,.07)'; ctx.fillRect(0, 0, W, H); }
      else if (r === 1) {
        var v = Math.hypot(a1[0], a1[1]) > 1e-8 ? a1 : a2;
        ctx.strokeStyle = 'rgba(11,125,120,.45)'; ctx.setLineDash([6, 5]); ctx.lineWidth = 8;
        ctx.beginPath(); ctx.moveTo(sx(-9 * v[0]), sy(-9 * v[1])); ctx.lineTo(sx(9 * v[0]), sy(9 * v[1])); ctx.stroke(); ctx.setLineDash([]);
      }
      var combo = [x1 * a1[0] + x2 * a2[0], x1 * a1[1] + x2 * a2[1]];
      arrow(ctx, [0, 0], a1, '#0b7d78', 2.4, 'a₁');
      arrow(ctx, [0, 0], a2, '#c0563f', 2.4, 'a₂');
      ctx.strokeStyle = 'rgba(90,110,130,.55)'; ctx.setLineDash([4, 4]); ctx.lineWidth = 1.2;
      ctx.beginPath(); ctx.moveTo(sx(x1 * a1[0]), sy(x1 * a1[1])); ctx.lineTo(sx(combo[0]), sy(combo[1]));
      ctx.moveTo(sx(x2 * a2[0]), sy(x2 * a2[1])); ctx.lineTo(sx(combo[0]), sy(combo[1])); ctx.stroke(); ctx.setLineDash([]);
      arrow(ctx, [0, 0], combo, '#103452', 3, 'x₁a₁+x₂a₂');
      arrow(ctx, [0, 0], b, '#8a6cb0', 2, 'b');
      dot(ctx, a1, '#0b7d78'); dot(ctx, a2, '#c0563f');
      lab.setReadout('a₁ = ' + vecText(a1) + '   a₂ = ' + vecText(a2) +
        '\nx₁ = ' + fmt(x1) + '   x₂ = ' + fmt(x2) + '\ndet[a₁ a₂] = ' + fmt(d) + '   rank = ' + r +
        '\n组合向量 = ' + vecText(combo) + '\nb = ' + vecText(b));
      lab.setFlag(r === 2 ? '两列无关 ⇒ 任意 b 都可表示 ⇒ Ax=b 对任意右端有解。'
        : '两列相关 ⇒ 张成维数 ' + r + ' ⇒ 只有落在张成空间内的 b 才有解。', r < 2);
    }
    dragHandles(lab.canvas, function () { return [{ id: 1, p: a1 }, { id: 2, p: a2 }]; }, function (id, x, y) {
      if (id === 1) a1 = [x, y]; else a2 = [x, y]; draw();
    });
    draw();
  }

  /* 2 高斯消元 */
  function labGauss(el) {
    var lab = scaffold(el, { step: true, sideTitle: '阶梯形与解的结构', note: '选择预设后逐步消元；主元列与自由变量随过程更新，结论由 r(A) 与 r(A,b) 给出。' });
    var M = [[1, 2, -1, 3], [2, 4, 1, 8], [1, 2, 3, 6]], stepCount = 0;
    function rref(A) {
      var r = 0, piv = [], a = A.map(function (x) { return x.slice(); });
      for (var c = 0; c < 3 && r < 3; c++) {
        var best = r;
        for (var i = r + 1; i < 3; i++) if (Math.abs(a[i][c]) > Math.abs(a[best][c])) best = i;
        if (Math.abs(a[best][c]) < 1e-9) continue;
        var tmp = a[r]; a[r] = a[best]; a[best] = tmp;
        var p = a[r][c];
        for (var j = c; j < 4; j++) a[r][j] /= p;
        for (var i2 = 0; i2 < 3; i2++) if (i2 !== r && Math.abs(a[i2][c]) > 1e-9) {
          var f = a[i2][c];
          for (var j2 = c; j2 < 4; j2++) a[i2][j2] -= f * a[r][j2];
        }
        piv.push(c); r++;
      }
      return { a: a, piv: piv, rank: r };
    }
    function inconsistent(a) {
      for (var i = 0; i < 3; i++) if (Math.abs(a[i][0]) + Math.abs(a[i][1]) + Math.abs(a[i][2]) < 1e-9 && Math.abs(a[i][3]) > 1e-9) return true;
      return false;
    }
    presets(lab, [
      { name: '唯一解（满秩）', m: [[1, 2, -1, 3], [2, 4, 1, 8], [1, 2, 3, 6]] },
      { name: '无穷多解（秩亏）', m: [[1, 2, -1, 3], [2, 4, -2, 6], [1, 1, 1, 4]] },
      { name: '无解（矛盾行）', m: [[1, 2, -1, 3], [2, 4, -2, 6], [1, 1, 1, 9]] },
      { name: '含参数讨论结构', m: [[1, 1, 1, 1], [1, 2, 0, 2], [2, 3, 1, 4]] }
    ], function (p) { M = p.m.map(function (r) { return r.slice(); }); stepCount = 0; draw(); });
    button(lab, '下一步消元', function () { stepCount++; draw(); }, true);
    button(lab, '一次完成', function () { stepCount = 3; draw(); });
    button(lab, '重置', function () { stepCount = 0; draw(); });
    function showMatrix(a, piv) {
      return a.map(function (row, ri) {
        return '[' + row.map(function (v, ci) {
          var s = fmt(v, 2).padStart(6, ' ');
          return (piv && piv.indexOf(ci) >= 0 && ri === piv.indexOf(ci)) ? '[' + s.trim() + ']' : s;
        }).join(' ') + ' ]';
      }).join('\n');
    }
    function draw() {
      var ctx = lab.ctx; base(ctx, false);
      var res = rref(M), n = 3;
      ctx.font = '13px system-ui'; ctx.fillStyle = '#5b6d7e';
      ctx.fillText('消元后的行最简形（最右列为 b）', 16, 26);
      ctx.font = '13px Consolas, monospace';
      res.a.forEach(function (row, i) {
        ctx.fillStyle = i < res.rank ? '#103452' : '#9aabb8';
        ctx.fillText('[' + row.map(function (v) { return fmt(v, 2).padStart(6, ' '); }).join(' ') + ' ]', 22, 58 + i * 26);
      });
      res.piv.forEach(function (c) {
        ctx.fillStyle = '#0b7d78'; ctx.fillRect(26 + c * 84, 148, 68, 12);
        ctx.fillStyle = '#fff'; ctx.font = '11px system-ui'; ctx.fillText('主元 x' + (c + 1), 28 + c * 84, 158);
      });
      for (var c2 = 0; c2 < 3; c2++) if (res.piv.indexOf(c2) < 0) {
        ctx.fillStyle = '#c0563f'; ctx.fillRect(26 + c2 * 84, 172, 68, 12);
        ctx.fillStyle = '#fff'; ctx.font = '11px system-ui'; ctx.fillText('自由 x' + (c2 + 1), 28 + c2 * 84, 182);
      }
      var inc = inconsistent(res.a), rB = inc ? res.rank + 1 : res.rank;
      var state = inc ? '无解：r(A) < r(A,b)' : (res.rank === n ? '唯一解：r(A)=r(A,b)=n' : '无穷多解：r(A)=r(A,b)<n');
      ctx.fillStyle = '#103452'; ctx.font = '13px system-ui';
      ctx.fillText('r(A) = ' + res.rank + '，r(A,b) = ' + Math.min(rB, 3) + '，自由变量 ' + (n - res.rank) + ' 个', 16, 220);
      ctx.fillText(state, 16, 246);
      lab.setReadout('增广矩阵 [A | b]\n' + showMatrix(M) + '\n\n行最简形\n' + showMatrix(res.a, res.piv));
      lab.setFlag(state + '；对应齐次方程组基础解系含 ' + (n - res.rank) + ' 个向量。', inc || res.rank < n);
      lab.setStep('消元步数：' + stepCount + '\n主元列：' + (res.piv.map(function (c) { return 'x' + (c + 1); }).join('、') || '无') +
        '\n判定链：比较 r(A) 与 r(A,b) → 再看是否等于未知数个数 n=3');
    }
    draw();
  }

  /* 3 秩与张成维数 */
  function labRank(el) {
    var lab = scaffold(el, { note: '三维列向量用斜投影画在平面上。调整九个数字或选预设，观察张成的是整个空间、一个平面还是一条直线。' });
    var A = [[1, 0, 0], [0, 1, 0], [0, 0, 1]], inputs = [];
    for (var r = 0; r < 3; r++) for (var c = 0; c < 3; c++) {
      (function (r, c) {
        inputs.push(num(lab, 'a' + (r + 1) + (c + 1), A[r][c], function (v) { A[r][c] = v; draw(); }));
      })(r, c);
    }
    presets(lab, [
      { name: '满秩（整个空间）', a: [[1, 0, 0], [0, 1, 0], [0, 0, 1]] },
      { name: '秩 2（共面）', a: [[1, 0, 1], [0, 1, 1], [0, 0, 0]] },
      { name: '秩 1（共线）', a: [[1, 2, 3], [1, 2, 3], [1, 2, 3]] },
      { name: '全零', a: [[0, 0, 0], [0, 0, 0], [0, 0, 0]] }
    ], function (p) { A = p.a.map(function (x) { return x.slice(); }); sync(); draw(); });
    function sync() { var i = 0; for (var r = 0; r < 3; r++) for (var c = 0; c < 3; c++) inputs[i++].set(A[r][c]); }
    function det3(a) {
      return a[0][0] * (a[1][1] * a[2][2] - a[1][2] * a[2][1])
        - a[0][1] * (a[1][0] * a[2][2] - a[1][2] * a[2][0])
        + a[0][2] * (a[1][0] * a[2][1] - a[1][1] * a[2][0]);
    }
    function rank3(a) {
      if (Math.abs(det3(a)) > 1e-8) return 3;
      for (var i = 0; i < 3; i++) for (var j = 0; j < 3; j++)
        for (var k = i + 1; k < 3; k++) for (var l = j + 1; l < 3; l++)
          if (Math.abs(a[i][j] * a[k][l] - a[i][l] * a[k][j]) > 1e-8) return 2;
      for (var r2 = 0; r2 < 3; r2++) for (var c2 = 0; c2 < 3; c2++) if (Math.abs(a[r2][c2]) > 1e-8) return 1;
      return 0;
    }
    function p3(v) { return [v[0] - .42 * v[2], v[1] - .32 * v[2]]; }
    function draw() {
      var ctx = lab.ctx; base(ctx, true);
      var rk = rank3(A), d = det3(A);
      var cols = [[A[0][0], A[1][0], A[2][0]], [A[0][1], A[1][1], A[2][1]], [A[0][2], A[1][2], A[2][2]]];
      if (rk >= 2) {
        var c0 = cols[0], c1 = cols[1];
        ctx.strokeStyle = 'rgba(11,125,120,.28)'; ctx.lineWidth = 1;
        for (var t = -3; t <= 3; t += .5) {
          var q1 = p3([c0[0] * t - c1[0] * 3, c0[1] * t - c1[1] * 3, c0[2] * t - c1[2] * 3]);
          var q2 = p3([c0[0] * t + c1[0] * 3, c0[1] * t + c1[1] * 3, c0[2] * t + c1[2] * 3]);
          ctx.beginPath(); ctx.moveTo(sx(q1[0] * .34), sy(q1[1] * .34)); ctx.lineTo(sx(q2[0] * .34), sy(q2[1] * .34)); ctx.stroke();
        }
        for (var t2 = -3; t2 <= 3; t2 += .5) {
          var u1 = p3([c0[0] * 3 - c1[0] * t2, c0[1] * 3 - c1[1] * t2, c0[2] * 3 - c1[2] * t2]);
          var u2 = p3([c0[0] * -3 - c1[0] * t2, c0[1] * -3 - c1[1] * t2, c0[2] * -3 - c1[2] * t2]);
          ctx.beginPath(); ctx.moveTo(sx(u1[0] * .34), sy(u1[1] * .34)); ctx.lineTo(sx(u2[0] * .34), sy(u2[1] * .34)); ctx.stroke();
        }
      }
      ['#0b7d78', '#c0563f', '#4a6fa5'].forEach(function (color, i) {
        var p = p3(cols[i]);
        arrow(ctx, [0, 0], [p[0] * 1.5, p[1] * 1.5], color, 2.4, 'a' + (i + 1));
      });
      lab.setReadout('A =\n' + A.map(function (row) { return '[' + row.map(function (v) { return fmt(v, 1).padStart(5, ' '); }).join(' ') + ' ]'; }).join('\n') +
        '\n\ndet A = ' + fmt(d) + '\nrank A = ' + rk + '\n张成维数 = ' + rk);
      lab.setFlag(rk === 3 ? '满秩 ⇒ 列空间是 R³ ⇒ 任意 b 可表示，A 可逆。'
        : '秩为 ' + rk + ' ⇒ 三列共' + (rk === 2 ? '面' : '线') + '，输出空间只剩 ' + rk + ' 维；齐次方程组有 ' + (3 - rk) + ' 个自由变量。', rk < 3);
    }
    draw();
  }

  /* 4 矩阵对二维网格的变换 */
  function labGrid(el) {
    var lab = scaffold(el, { note: '调节四个矩阵元素，或直接拖动基向量的端点。e₁、e₂ 的像正是矩阵的第一列与第二列。' });
    var A = [1, 0, 0, 1];
    function sync() { ins.forEach(function (o, i) { o.set(A[i]); }); }
    var ins = [
      num(lab, 'a', 1, function (v) { A[0] = v; draw(); }),
      num(lab, 'b', 0, function (v) { A[1] = v; draw(); }),
      num(lab, 'c', 0, function (v) { A[2] = v; draw(); }),
      num(lab, 'd', 1, function (v) { A[3] = v; draw(); })
    ];
    presets(lab, [
      { name: '恒等 I', a: [1, 0, 0, 1] },
      { name: '旋转 30°', a: [.866, -.5, .5, .866] },
      { name: '剪切', a: [1, 1, 0, 1] },
      { name: '拉伸 + 压缩', a: [2, 0, 0, .5] },
      { name: '反射（det<0）', a: [1, 0, 0, -1] },
      { name: '压扁（det=0）', a: [1, 2, 2, 4] }
    ], function (p) { A = p.a.slice(); sync(); draw(); });
    function draw() {
      var ctx = lab.ctx; base(ctx, true);
      unitCell(ctx, A, 'rgba(11,125,120,.16)', '#0b7d78');
      transformedGrid(ctx, A);
      arrow(ctx, [0, 0], [A[0], A[2]], '#0b7d78', 3, 'Ae₁');
      arrow(ctx, [0, 0], [A[1], A[3]], '#c0563f', 3, 'Ae₂');
      dot(ctx, [A[0], A[2]], '#0b7d78'); dot(ctx, [A[1], A[3]], '#c0563f');
      var d = det2(A), r = rank2(A);
      lab.setReadout('A = ' + matText(A).replace('\n', ' / ') +
        '\nAe₁ = ' + vecText([A[0], A[2]]) + '   Ae₂ = ' + vecText([A[1], A[3]]) +
        '\ndet A = ' + fmt(d) + '   rank = ' + r + '\n' + (r === 2 ? '可逆：A⁻¹ = ' + matText(inv2(A)).replace('\n', ' / ') : '不可逆：平面被压扁'));
      lab.setFlag(Math.abs(d) < 1e-8 ? 'det A = 0：不同输入被压到同一输出，操作无法撤销，Ax=0 有非零解。'
        : (d < 0 ? 'det A < 0：方向发生翻转（镜像），面积倍率 |det A| = ' + fmt(Math.abs(d)) : '面积倍率 = |det A| = ' + fmt(Math.abs(d)) + '；网格保持定向。'), Math.abs(d) < 1e-8);
    }
    dragHandles(lab.canvas, function () { return [{ id: 1, p: [A[0], A[2]] }, { id: 2, p: [A[1], A[3]] }]; }, function (id, x, y) {
      if (id === 1) { A[0] = x; A[2] = y; } else { A[1] = x; A[3] = y; }
      sync(); draw();
    });
    draw();
  }

  /* 5 矩阵乘法顺序 */
  function labComposition(el) {
    var lab = scaffold(el, {
      dual: true, titles: ['左：先做 B，再做 A（复合为 AB）', '右：先做 A，再做 B（复合为 BA）'],
      note: '拖动动画进度看两次操作如何依次作用；两侧的最终网格一般不同，说明 AB ≠ BA。'
    });
    var ang = 45, k = 1, t = 1, timer = null;
    function rot(a) { var r = a * Math.PI / 180; return [Math.cos(r), -Math.sin(r), Math.sin(r), Math.cos(r)]; }
    function B() { return [1, k, 0, 1]; }
    var sa = slider(lab, 'A 旋转角', 0, 180, 1, 45, function (v) { ang = v; draw(); });
    var sk = slider(lab, 'B 剪切量', -2, 2, .1, 1, function (v) { k = v; draw(); });
    var st = slider(lab, '动画进度', 0, 1, .01, 1, function (v) { t = v; draw(); });
    button(lab, '播放', function () {
      if (timer) { clearInterval(timer); timer = null; return; }
      t = 0; st.set(0);
      timer = setInterval(function () { t += .02; if (t >= 1) { t = 1; clearInterval(timer); timer = null; } st.set(t); draw(); }, 28);
    }, true);
    presets(lab, [
      { name: '一般情形', a: 45, k: 1 }, { name: 'A 为恒等（可交换）', a: 0, k: 1 },
      { name: 'A 旋转 90°', a: 90, k: 1 }, { name: 'B 为恒等（可交换）', a: 45, k: 0 }
    ], function (p) { ang = p.a; k = p.k; sa.set(ang); sk.set(k); draw(); });
    function interp(first, second, tt) {
      if (tt <= .5) return lerp2([1, 0, 0, 1], first, tt * 2);
      return lerp2(first, mul2(second, first), (tt - .5) * 2);
    }
    function drawOne(ctx, first, second) {
      base(ctx, true);
      var cur = interp(first, second, t);
      unitCell(ctx, cur, 'rgba(11,125,120,.16)', '#0b7d78');
      transformedGrid(ctx, cur);
      arrow(ctx, [0, 0], [cur[0], cur[2]], '#0b7d78', 2.6, 'e₁→');
      arrow(ctx, [0, 0], [cur[1], cur[3]], '#c0563f', 2.6, 'e₂→');
    }
    function draw() {
      var A = rot(ang), Bm = B();
      drawOne(lab.ctx, Bm, A);
      drawOne(lab.ctxR, A, Bm);
      var AB = mul2(A, Bm), BA = mul2(Bm, A);
      var diff = Math.max.apply(null, AB.map(function (v, i) { return Math.abs(v - BA[i]); }));
      lab.setReadout('A(旋转 ' + fmt(ang, 0) + '°) = ' + matText(A).replace('\n', ' / ') +
        '\nB(剪切 ' + fmt(k) + ') = ' + matText(Bm).replace('\n', ' / ') +
        '\nAB = ' + matText(AB).replace('\n', ' / ') + '\nBA = ' + matText(BA).replace('\n', ' / ') +
        '\nmax |AB − BA| = ' + fmt(diff));
      lab.setFlag(diff < 1e-8 ? '本组参数下 AB = BA（出现了一个可交换的特例，例如其中一个为单位矩阵）。'
        : 'AB ≠ BA：先剪切再旋转与先旋转再剪切得到不同网格。结合律仍成立：(AB)C = A(BC)。', diff > 1e-8);
    }
    draw();
  }

  /* 6 [A|I] 逐步求逆 */
  function labRowReduce(el) {
    var lab = scaffold(el, { step: true, sideTitle: '增广矩阵 [A │ I]', note: '每次选一种初等行变换，观察左块逐步变成 I、右块同时变成 A⁻¹。也可一键自动消元。' });
    var A = [[2, 1], [1, 1]], R, history = [];
    function reset() { R = [A[0].concat([1, 0]), A[1].concat([0, 1])]; history = ['初始 [A | I]']; }
    function matStr() { return R.map(function (r) { return '[' + r.map(function (v) { return fmt(v, 2).padStart(6, ' '); }).join(' ') + ' ]'; }).join('\n'); }
    function push(label) { history.push(label + '\n' + matStr()); }
    function draw() {
      var ctx = lab.ctx; base(ctx, true);
      var M = [R[0][0], R[0][1], R[1][0], R[1][1]];
      unitCell(ctx, M, 'rgba(11,125,120,.14)', '#0b7d78');
      transformedGrid(ctx, M);
      arrow(ctx, [0, 0], [M[0], M[2]], '#0b7d78', 2.4, '左块第一列');
      arrow(ctx, [0, 0], [M[1], M[3]], '#c0563f', 2.4, '左块第二列');
      var leftIsI = Math.abs(R[0][0] - 1) < 1e-8 && Math.abs(R[0][1]) < 1e-8 && Math.abs(R[1][0]) < 1e-8 && Math.abs(R[1][1] - 1) < 1e-8;
      lab.setReadout('原 A = [' + A[0].join('  ') + ']\n        [' + A[1].join('  ') + ']\n\n' + matStr() +
        '\n\n右块（当前 P）= [' + R[0].slice(2).map(fmt).join('  ') + ']\n                 [' + R[1].slice(2).map(fmt).join('  ') + ']');
      lab.setStep(history.slice(-3).join('\n\n'));
      lab.setFlag(leftIsI ? '左块已化为 I ⇒ 右块就是 A⁻¹。验证 A·A⁻¹ = I。'
        : '继续消元：左块目标为 I，右块会同步累积出 A⁻¹。', !leftIsI);
    }
    presets(lab, [
      { name: 'A = [[2,1],[1,1]]', a: [[2, 1], [1, 1]] },
      { name: 'A = [[1,2],[3,4]]', a: [[1, 2], [3, 4]] },
      { name: 'A = [[3,1],[2,1]]', a: [[3, 1], [2, 1]] },
      { name: '奇异 A（不可逆）', a: [[1, 2], [2, 4]] }
    ], function (p) { A = p.a.map(function (x) { return x.slice(); }); reset(); draw(); });
    var kn = num(lab, '倍乘系数 k', 2, function () {});
    function swap() { var t = R[0]; R[0] = R[1]; R[1] = t; push('交换两行 R₁ ↔ R₂'); draw(); }
    function scale(row) { var v = Number(kn.get()) || 1; if (Math.abs(v) < 1e-9) return; R[row] = R[row].map(function (x) { return x * v; }); push('R' + (row + 1) + ' × ' + fmt(v)); draw(); }
    function add(row, src) { var v = Number(kn.get()) || 1; R[row] = R[row].map(function (x, i) { return x + v * R[src][i]; }); push('R' + (row + 1) + ' + ' + fmt(v) + ' R' + (src + 1)); draw(); }
    button(lab, 'R₁ ↔ R₂', swap);
    button(lab, 'R₁ × k', function () { scale(0); });
    button(lab, 'R₂ × k', function () { scale(1); });
    button(lab, 'R₁ + kR₂', function () { add(0, 1); });
    button(lab, 'R₂ + kR₁', function () { add(1, 0); });
    button(lab, '自动消元', function () {
      reset();
      var d = A[0][0] * A[1][1] - A[0][1] * A[1][0];
      if (Math.abs(d) < 1e-9) { push('det A = 0，无法化为单位矩阵'); draw(); return; }
      if (Math.abs(A[0][0]) < 1e-9) swap();
      var p = R[0][0]; if (Math.abs(p - 1) > 1e-9) { R[0] = R[0].map(function (x) { return x / p; }); push('R₁ ÷ ' + fmt(p)); }
      var q = R[1][0]; if (Math.abs(q) > 1e-9) { R[1] = R[1].map(function (x, i) { return x - q * R[0][i]; }); push('R₂ − ' + fmt(q) + ' R₁'); }
      var s = R[1][1]; if (Math.abs(s - 1) > 1e-9 && Math.abs(s) > 1e-9) { R[1] = R[1].map(function (x) { return x / s; }); push('R₂ ÷ ' + fmt(s)); }
      var u = R[0][1]; if (Math.abs(u) > 1e-9) { R[0] = R[0].map(function (x, i) { return x - u * R[1][i]; }); push('R₁ − ' + fmt(u) + ' R₂'); }
      draw();
    }, true);
    button(lab, '重置', function () { reset(); draw(); });
    reset(); draw();
  }

  /* 7 行列式与面积 */
  function labDet(el) {
    var lab = scaffold(el, { note: '拖动两列向量。平行四边形是有向面积；越过共线位置时符号翻转，共线时网格被压成一条线。' });
    var a1 = [2, .5], a2 = [.5, 1.8];
    presets(lab, [
      { name: '一般（正定向）', a: [[2, .5], [.5, 1.8]] },
      { name: '交换两列（负定向）', a: [[.5, 1.8], [2, .5]] },
      { name: '共线（det=0）', a: [[2, 1], [-1.5, -.75]] },
      { name: '单位正方形', a: [[1, 0], [0, 1]] }
    ], function (p) { a1 = p.a[0].slice(); a2 = p.a[1].slice(); draw(); });
    function draw() {
      var ctx = lab.ctx; base(ctx, true);
      var A = [a1[0], a2[0], a1[1], a2[1]], d = det2(A);
      unitCell(ctx, [1, 0, 0, 1], 'rgba(140,160,175,.10)', '#b9cede');
      unitCell(ctx, A, d >= 0 ? 'rgba(11,125,120,.24)' : 'rgba(192,86,63,.22)', d >= 0 ? '#0b7d78' : '#c0563f');
      if (Math.abs(d) < 1e-8) {
        ctx.strokeStyle = 'rgba(192,86,63,.55)'; ctx.lineWidth = 7;
        ctx.beginPath(); ctx.moveTo(sx(-8 * a1[0]), sy(-8 * a1[1])); ctx.lineTo(sx(8 * a1[0]), sy(8 * a1[1])); ctx.stroke();
      }
      arrow(ctx, [0, 0], a1, '#0b7d78', 2.8, 'a₁');
      arrow(ctx, [0, 0], a2, '#c0563f', 2.8, 'a₂');
      dot(ctx, a1, '#0b7d78'); dot(ctx, a2, '#c0563f');
      lab.setReadout('a₁ = ' + vecText(a1) + '   a₂ = ' + vecText(a2) +
        '\ndet A = a₁₁a₂₂ − a₁₂a₂₁ = ' + fmt(d) +
        '\n|det A| = ' + fmt(Math.abs(d)) + '（面积倍率）\nrank = ' + rank2(A) +
        '\n方向：' + (d > 1e-8 ? '保持' : d < -1e-8 ? '翻转' : '已被压扁'));
      lab.setFlag(Math.abs(d) < 1e-8 ? 'det A = 0 ⇔ A 不可逆 ⇔ r(A)<2 ⇔ Ax=0 有非零解 ⇔ 0 是特征值。'
        : (d < 0 ? 'det A < 0：两列交换了定向，公式 |AB|=|A||B| 仍成立。' : '面积 = |det A| 倍；这正是 |kA| = kⁿ|A| 的二维情形。'), Math.abs(d) < 1e-8);
    }
    dragHandles(lab.canvas, function () { return [{ id: 1, p: a1 }, { id: 2, p: a2 }]; }, function (id, x, y) {
      if (id === 1) a1 = [x, y]; else a2 = [x, y]; draw();
    });
    draw();
  }

  /* 8 特征方向与特征值 */
  function labEigen(el) {
    var lab = scaffold(el, { note: '单位圆经 A 作用变成椭圆；拖动探针方向，寻找作用后方向不变的两条直线。' });
    var A = [2, 1, 1, 2], theta = .4;
    function sync() { ins.forEach(function (o, i) { o.set(A[i]); }); }
    var ins = [
      num(lab, 'a', 2, function (v) { A[0] = v; draw(); }),
      num(lab, 'b', 1, function (v) { A[1] = v; draw(); }),
      num(lab, 'c', 1, function (v) { A[2] = v; draw(); }),
      num(lab, 'd', 2, function (v) { A[3] = v; draw(); })
    ];
    slider(lab, '探针角度', 0, 6.28, .01, .4, function (v) { theta = v; draw(); });
    presets(lab, [
      { name: '实对称（正交特征向量）', a: [2, 1, 1, 2] },
      { name: '剪切（重根不可对角化）', a: [1, 1, 0, 1] },
      { name: '旋转（无实特征方向）', a: [0, -1, 1, 0] },
      { name: '压扁（含 λ=0）', a: [1, 2, 2, 4] },
      { name: '对角阵', a: [2, 0, 0, -.5] }
    ], function (p) { A = p.a.slice(); sync(); draw(); });
    function draw() {
      var ctx = lab.ctx; base(ctx, true);
      var E = eig2(A);
      ctx.strokeStyle = '#9fb4c4'; ctx.lineWidth = 1.4; ctx.setLineDash([4, 4]);
      ctx.beginPath(); ctx.arc(sx(0), sy(0), S, 0, 7); ctx.stroke(); ctx.setLineDash([]);
      ctx.strokeStyle = '#0b7d78'; ctx.lineWidth = 2.2; ctx.beginPath();
      for (var i = 0; i <= 200; i++) {
        var t = i / 200 * Math.PI * 2, v = apply(A, [Math.cos(t), Math.sin(t)]);
        if (i === 0) ctx.moveTo(sx(v[0]), sy(v[1])); else ctx.lineTo(sx(v[0]), sy(v[1]));
      }
      ctx.closePath(); ctx.stroke();
      if (E.real) {
        [[E.l1, E.v1, '#c0563f'], [E.l2, E.v2, '#4a6fa5']].forEach(function (item) {
          var l = item[0], v = item[1];
          ctx.strokeStyle = item[2]; ctx.lineWidth = 1.6; ctx.setLineDash([7, 5]);
          ctx.beginPath(); ctx.moveTo(sx(-9 * v[0]), sy(-9 * v[1])); ctx.lineTo(sx(9 * v[0]), sy(9 * v[1])); ctx.stroke(); ctx.setLineDash([]);
          ctx.fillStyle = item[2]; ctx.font = '11.5px system-ui';
          ctx.fillText('λ=' + fmt(l), sx(2.2 * v[0]), sy(2.2 * v[1]));
        });
      }
      var u = [Math.cos(theta), Math.sin(theta)], Au = apply(A, u);
      arrow(ctx, [0, 0], u, '#103452', 2, 'x');
      arrow(ctx, [0, 0], Au, '#8a6cb0', 2, 'Ax');
      lab.setReadout('A = ' + matText(A).replace('\n', ' / ') +
        '\ntr A = ' + fmt(E.tr) + '   det A = ' + fmt(E.dt) + '\n判别式 tr² − 4det = ' + fmt(E.disc) +
        (E.real ? '\nλ₁ = ' + fmt(E.l1) + '   λ₂ = ' + fmt(E.l2) + '\nv₁ = ' + vecText(E.v1) + '   v₂ = ' + vecText(E.v2) : '\n无实特征值（旋转型矩阵）') +
        '\n探针 x = ' + vecText(u) + '，Ax = ' + vecText(Au));
      lab.setFlag(!E.real ? '无实特征值：所有方向都被旋转，考研范围内只需知道此时不能实对角化。'
        : (Math.abs(E.disc) < 1e-8 ? '重根：需检查几何重数 n − r(λI − A) 是否等于 2，才能判定可对角化。'
          : '两个互异特征值 ⇒ 一定可对角化；λ 之和为迹、之积为行列式。'), !E.real || Math.abs(E.disc) < 1e-8);
    }
    draw();
  }

  /* 9 对角化与高次幂 */
  function labPower(el) {
    var lab = scaffold(el, { note: '拖动 k 观察网格在 Aᵏ 作用下沿特征方向伸缩；读数同时给出 Λᵏ 与 PΛᵏP⁻¹ 的复算结果。' });
    var A = [2, 1, 1, 2], k = 2, timer = null;
    function sync() { ins.forEach(function (o, i) { o.set(A[i]); }); }
    var ins = [
      num(lab, 'a', 2, function (v) { A[0] = v; draw(); }),
      num(lab, 'b', 1, function (v) { A[1] = v; draw(); }),
      num(lab, 'c', 1, function (v) { A[2] = v; draw(); }),
      num(lab, 'd', 2, function (v) { A[3] = v; draw(); })
    ];
    var sk = slider(lab, 'k（次幂）', 0, 8, 1, 2, function (v) { k = Math.round(v); draw(); });
    button(lab, '播放 k', function () {
      if (timer) { clearInterval(timer); timer = null; return; }
      k = 0; timer = setInterval(function () { k++; if (k > 8) k = 0; sk.set(k); draw(); }, 480);
    }, true);
    presets(lab, [
      { name: '可对角化 [[2,1],[1,2]]', a: [2, 1, 1, 2] },
      { name: '含负特征值', a: [1, 2, 2, 1] },
      { name: '剪切（重根）', a: [1, 1, 0, 1] },
      { name: '投影（λ=0,1）', a: [1, 1, 0, 0] }
    ], function (p) { A = p.a.slice(); sync(); draw(); });
    function draw() {
      var ctx = lab.ctx; base(ctx, true);
      var E = eig2(A), Ak = pow2(A, k);
      unitCell(ctx, Ak, 'rgba(11,125,120,.16)', '#0b7d78');
      transformedGrid(ctx, Ak);
      if (E.real) {
        [[E.l1, E.v1, '#c0563f'], [E.l2, E.v2, '#4a6fa5']].forEach(function (item) {
          var lam = Math.pow(item[0], k);
          if (!isFinite(lam)) return;
          ctx.strokeStyle = item[2]; ctx.lineWidth = 1.5; ctx.setLineDash([6, 4]);
          ctx.beginPath(); ctx.moveTo(sx(-9 * item[1][0]), sy(-9 * item[1][1])); ctx.lineTo(sx(9 * item[1][0]), sy(9 * item[1][1])); ctx.stroke(); ctx.setLineDash([]);
          ctx.fillStyle = item[2]; ctx.font = '11.5px system-ui';
          ctx.fillText('λᵏ = ' + fmt(lam), sx(2 * item[1][0]), sy(2 * item[1][1]));
        });
      }
      arrow(ctx, [0, 0], [Ak[0], Ak[2]], '#0b7d78', 2.6, 'Aᵏe₁');
      arrow(ctx, [0, 0], [Ak[1], Ak[3]], '#c0563f', 2.6, 'Aᵏe₂');
      var recon = null;
      if (E.real && Math.abs(det2([E.v1[0], E.v2[0], E.v1[1], E.v2[1]])) > 1e-8) {
        var P = [E.v1[0], E.v2[0], E.v1[1], E.v2[1]], Pi = inv2(P);
        var Lk = [Math.pow(E.l1, k), 0, 0, Math.pow(E.l2, k)];
        recon = mul2(mul2(P, Lk), Pi);
      }
      var err = recon ? Math.max.apply(null, Ak.map(function (v, i) { return Math.abs(v - recon[i]); })) : null;
      lab.setReadout('A = ' + matText(A).replace('\n', ' / ') + '   k = ' + k +
        (E.real ? '\nλ₁ = ' + fmt(E.l1) + '   λ₂ = ' + fmt(E.l2) +
          '\nΛᵏ = [' + fmt(Math.pow(E.l1, k)) + '  0]\n     [0  ' + fmt(Math.pow(E.l2, k)) + ']' : '\n无实特征值') +
        '\nAᵏ = ' + matText(Ak).replace('\n', ' / ') +
        (recon ? '\nPΛᵏP⁻¹ = ' + matText(recon).replace('\n', ' / ') + '\n复算误差 = ' + fmt(err, 8) : '\n该矩阵无法用两个实特征向量对角化'));
      lab.setFlag(k === 0 ? 'k = 0：A⁰ = I，网格保持原状。'
        : '沿特征方向，Aᵏ 只是把长度乘 λᵏ；这就是高次幂题（如 2016-21 的 A⁹⁹）的全部原理。', false);
    }
    draw();
  }

  /* 10 二次型图形 */
  function labQuad(el) {
    var lab = scaffold(el, { note: '调节 a、b、c 观察 f = ax₁² + 2bx₁x₂ + cx₂² 的等高线：正定为椭圆，不定为双曲型，det=0 时退化。' });
    var a = 2, b = .5, c = 1;
    var sa = slider(lab, 'a', -3, 3, .1, 2, function (v) { a = v; draw(); });
    var sb = slider(lab, 'b', -3, 3, .1, .5, function (v) { b = v; draw(); });
    var sc = slider(lab, 'c', -3, 3, .1, 1, function (v) { c = v; draw(); });
    presets(lab, [
      { name: '正定（椭圆）', a: 2, b: .5, c: 1 },
      { name: '不定（双曲型）', a: 1, b: 0, c: -1 },
      { name: '负定', a: -2, b: .5, c: -1 },
      { name: '退化 det=0', a: 1, b: 1, c: 1 },
      { name: '半正定', a: 1, b: 0, c: 0 }
    ], function (p) { a = p.a; b = p.b; c = p.c; sa.set(a); sb.set(b); sc.set(c); draw(); });
    function draw() {
      var ctx = lab.ctx; base(ctx, true);
      var A = [a, b, b, c], E = eig2(A), d = det2(A);
      if (E.real) {
        [E.v1, E.v2].forEach(function (v) {
          ctx.strokeStyle = '#c8d6df'; ctx.setLineDash([6, 5]); ctx.lineWidth = 1.4;
          ctx.beginPath(); ctx.moveTo(sx(-9 * v[0]), sy(-9 * v[1])); ctx.lineTo(sx(9 * v[0]), sy(9 * v[1])); ctx.stroke(); ctx.setLineDash([]);
        });
      }
      function curve(sign, color, dashed) {
        ctx.strokeStyle = color; ctx.lineWidth = 2; ctx.setLineDash(dashed ? [5, 4] : []);
        var started = false; ctx.beginPath();
        for (var i = 0; i <= 720; i++) {
          var t = i / 720 * Math.PI * 2, u = Math.cos(t), v = Math.sin(t);
          var q = a * u * u + 2 * b * u * v + c * v * v;
          if (q * sign <= 1e-6 || Math.abs(q) < 1e-6) { started = false; continue; }
          var r = 1 / Math.sqrt(Math.abs(q));
          if (r > 9) { started = false; continue; }
          var X = r * u, Y = r * v;
          if (!started) { ctx.moveTo(sx(X), sy(Y)); started = true; } else ctx.lineTo(sx(X), sy(Y));
        }
        ctx.stroke(); ctx.setLineDash([]);
      }
      curve(1, '#0b7d78', false);
      curve(-1, '#c0563f', true);
      ctx.fillStyle = '#103452'; ctx.font = '12px system-ui';
      ctx.fillText('实线 f=1　虚线 f=−1', 14, 22);
      var pos = E.real ? (E.l1 > 1e-8 ? 1 : 0) + (E.l2 > 1e-8 ? 1 : 0) : 0;
      var neg = E.real ? (E.l1 < -1e-8 ? 1 : 0) + (E.l2 < -1e-8 ? 1 : 0) : 0;
      var verdict = pos === 2 ? '正定' : neg === 2 ? '负定' : (pos > 0 && neg > 0 ? '不定' : (Math.abs(d) < 1e-8 ? '退化 / 半定' : '半定'));
      lab.setReadout('A = [' + fmt(a) + '  ' + fmt(b) + ']\n    [' + fmt(b) + '  ' + fmt(c) + ']' +
        '\n顺序主子式：Δ₁ = ' + fmt(a) + '，Δ₂ = det A = ' + fmt(d) +
        (E.real ? '\nλ₁ = ' + fmt(E.l1) + '   λ₂ = ' + fmt(E.l2) : '') +
        '\n正惯性指数 p = ' + pos + '，负惯性指数 q = ' + neg + '\n判定：' + verdict);
      lab.setFlag(verdict === '正定' ? '正定：全部特征值 > 0，顺序主子式全正；单位圆上最小值为 λ_min = ' + fmt(E.l2) + '。'
        : '非正定：' + (verdict === '不定' ? '正负惯性指数各不为零，等高线出现双曲型分支。' : '存在零特征值，图形退化或半定。'), verdict !== '正定');
    }
    draw();
  }

  /* 11 正交投影与正交化 */
  function labProjection(el) {
    var lab = scaffold(el, { note: '拖动 u、v 观察投影与残差；点击"执行正交化"看 QᵀQ 如何变成单位矩阵。' });
    var u = [2, 1], v = [.6, 2], ortho = false;
    presets(lab, [
      { name: '一般夹角', u: [2, 1], v: [.6, 2] },
      { name: '接近平行', u: [2, 1], v: [2.2, 1.1] },
      { name: '正交', u: [2, 0], v: [0, 2] },
      { name: '钝角', u: [2, 1], v: [-1.5, 1.8] }
    ], function (p) { u = p.u.slice(); v = p.v.slice(); draw(); });
    button(lab, '执行正交化 / 还原', function () { ortho = !ortho; draw(); }, true);
    function draw() {
      var ctx = lab.ctx; base(ctx, true);
      var uu = u[0] * u[0] + u[1] * u[1];
      var proj = uu < 1e-9 ? [0, 0] : [u[0] * (u[0] * v[0] + u[1] * v[1]) / uu, u[1] * (u[0] * v[0] + u[1] * v[1]) / uu];
      var res = [v[0] - proj[0], v[1] - proj[1]];
      arrow(ctx, [0, 0], u, '#0b7d78', 2.8, 'u');
      arrow(ctx, [0, 0], v, '#103452', 2.8, 'v');
      arrow(ctx, [0, 0], proj, '#c0563f', 2.8, 'projᵤv');
      ctx.strokeStyle = '#8a6cb0'; ctx.setLineDash([5, 4]); ctx.lineWidth = 1.8;
      ctx.beginPath(); ctx.moveTo(sx(proj[0]), sy(proj[1])); ctx.lineTo(sx(v[0]), sy(v[1])); ctx.stroke(); ctx.setLineDash([]);
      var e1 = [u[0] / Math.sqrt(uu || 1), u[1] / Math.sqrt(uu || 1)];
      var ln = Math.hypot(res[0], res[1]) || 1;
      var e2 = [res[0] / ln, res[1] / ln];
      var s = .22, P = proj;
      ctx.strokeStyle = '#8a6cb0'; ctx.lineWidth = 1.2; ctx.beginPath();
      ctx.moveTo(sx(P[0] + s * e1[0]), sy(P[1] + s * e1[1]));
      ctx.lineTo(sx(P[0] + s * e1[0] + s * e2[0]), sy(P[1] + s * e1[1] + s * e2[1]));
      ctx.lineTo(sx(P[0] + s * e2[0]), sy(P[1] + s * e2[1])); ctx.stroke();
      dot(ctx, u, '#0b7d78'); dot(ctx, v, '#103452');
      var dotp = u[0] * v[0] + u[1] * v[1], nu = Math.sqrt(uu), nv = Math.hypot(v[0], v[1]);
      var cos = nu * nv < 1e-9 ? 0 : dotp / (nu * nv);
      var q1 = [u[0] / nu, u[1] / nu];
      var coef = q1[0] * v[0] + q1[1] * v[1];
      var w2 = [v[0] - coef * q1[0], v[1] - coef * q1[1]];
      var nw = Math.hypot(w2[0], w2[1]) || 1, q2 = [w2[0] / nw, w2[1] / nw];
      if (ortho) {
        arrow(ctx, [0, 0], q1, '#0b7d78', 3, 'q₁');
        arrow(ctx, [0, 0], q2, '#c0563f', 3, 'q₂');
      }
      lab.setReadout('u = ' + vecText(u) + '   v = ' + vecText(v) +
        '\nu·v = ' + fmt(dotp) + '   ‖u‖ = ' + fmt(nu) + '   cosθ = ' + fmt(cos) +
        '\nprojᵤv = ' + vecText(proj) + '\n残差 v − proj = ' + vecText(res) +
        '\n残差·u = ' + fmt(res[0] * u[0] + res[1] * u[1], 6) + '（应为 0）' +
        (ortho ? '\n\nq₁ = ' + vecText(q1) + '\nq₂ = ' + vecText(q2) +
          '\nQᵀQ = [' + fmt(q1[0] * q1[0] + q1[1] * q1[1]) + '  ' + fmt(q1[0] * q2[0] + q1[1] * q2[1]) + ']' +
          '\n       [' + fmt(q2[0] * q1[0] + q2[1] * q1[1]) + '  ' + fmt(q2[0] * q2[0] + q2[1] * q2[1]) + '] ≈ I' : ''));
      lab.setFlag(ortho ? '正交化后 QᵀQ = I ⇒ Q⁻¹ = Qᵀ，正交变换保持长度与夹角（二次型标准形的前提）。'
        : '残差与 u 垂直，是"投影后再投影不变"（P² = P）的几何来源。', false);
    }
    dragHandles(lab.canvas, function () { return [{ id: 1, p: u }, { id: 2, p: v }]; }, function (id, x, y) {
      if (id === 1) u = [x, y]; else v = [x, y]; draw();
    });
    draw();
  }

  var LABS = {
    span: labSpan, gauss: labGauss, rank: labRank, grid: labGrid,
    composition: labComposition, rowreduce: labRowReduce, det: labDet,
    eigen: labEigen, power: labPower, quad: labQuad, projection: labProjection
  };
  function initAll() {
    Array.prototype.forEach.call(document.querySelectorAll('.lab[data-lab]'), function (node) {
      var name = node.getAttribute('data-lab');
      if (!LABS[name]) { node.textContent = '实验未注册：' + name; return; }
      try { LABS[name](node); }
      catch (err) { node.appendChild(h('p', 'lab-flag warn', '实验初始化失败：' + err.message)); }
    });
  }
  window.LinAlgLabs = { names: Object.keys(LABS), init: initAll, register: function (name, fn) { LABS[name] = fn; } };
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', initAll);
  else initAll();
})();
