/* 概率论满分手册 · 交互实验室：8 个概率实验
 * 原生 JS + Canvas，零外部依赖。页面中 <div class="lab" data-lab="..."> 自动初始化。
 * 约定：先操作观察，再回到定义与公式；读数均可在纸上复算。
 */
(function () {
'use strict';

/* ---------- 基础工具 ---------- */
function h(tag, cls, html) { var n = document.createElement(tag); if (cls) n.className = cls; if (html !== undefined) n.innerHTML = html; return n; }
function fmt(x, d) { if (typeof x !== 'number' || !isFinite(x)) return String(x); if (d === undefined) d = 3; var v = Number(x.toFixed(d)); return Object.is(v, -0) ? '0' : String(v); }
function fd(v) { v = Number(v); if (!isFinite(v)) return String(v); return String(parseFloat(v.toFixed(4))); }
function clamp(v, a, b) { return Math.max(a, Math.min(b, v)); }
function comb(n, k) { if (k < 0 || k > n || n < 0) return 0; var r = 1; for (var i = 1; i <= k; i++) r = r * (n - k + i) / i; return r; }
function fact(n) { var r = 1; for (var i = 2; i <= n; i++) r *= i; return r; }
function rnd() { return Math.random(); }
function randn() { var u = 0, v = 0; while (u === 0) u = rnd(); while (v === 0) v = rnd(); return Math.sqrt(-2 * Math.log(u)) * Math.cos(2 * Math.PI * v); }

var C = {
  amber: '#d97706', amberD: '#b45309', teal: '#0b7d78', tealL: '#9fd8d0',
  ink: '#103452', mut: '#8a97a3', red: '#c0563f', redL: '#f2b8a8',
  blue: '#4a6fa5', blueL: '#bcd0ea', purple: '#8a6cb0', purpleL: '#d9c8ee',
  bg: '#fbfdfe', panel: '#f7fafb', grid: '#e7eef2', line: '#c9d6df'
};

/* ---------- 布局脚手架 ---------- */
function canvasIn(wrap, W, H) {
  var c = h('canvas'); var dpr = window.devicePixelRatio || 1;
  c.width = W * dpr; c.height = H * dpr; c.style.width = '100%'; c.style.height = 'auto';
  var ctx = c.getContext('2d'); ctx.scale(dpr, dpr); wrap.appendChild(c);
  return { canvas: c, ctx: ctx, W: W, H: H };
}
function scaffold(el, opts) {
  opts = opts || {};
  var stage = h('div', 'lab-stage' + (opts.dual ? ' dual' : ''));
  var wrapL = h('div', 'lab-canvas-wrap'), wrapR = opts.dual ? h('div', 'lab-canvas-wrap') : null;
  stage.appendChild(wrapL); if (wrapR) stage.appendChild(wrapR);
  var side = h('div', 'lab-side');
  side.appendChild(h('h4', '', opts.sideTitle || '数值读数（可复算）'));
  var readout = h('div', 'lab-readout'); side.appendChild(readout);
  var flag = h('div', 'lab-flag'); side.appendChild(flag);
  var step = opts.step ? h('div', 'lab-step') : null; if (step) side.appendChild(step);
  stage.appendChild(side); el.appendChild(stage);
  var cL = canvasIn(wrapL, opts.W || 460, opts.H || 320);
  var cR = wrapR ? canvasIn(wrapR, opts.W2 || 300, opts.H2 || 320) : null;
  var controls = h('div', 'lab-controls'); el.appendChild(controls);
  var note = h('p', 'lab-note', opts.note || ''); el.appendChild(note);
  return {
    ctx: cL.ctx, ctxR: cR ? cR.ctx : null, W: cL.W, H: cL.H, W2: cR ? cR.W : 0, H2: cR ? cR.H : 0,
    canvas: cL.canvas, canvasR: cR ? cR.canvas : null,
    controls: controls,
    setReadout: function (t) { readout.textContent = t; },
    setFlag: function (t, w) { flag.textContent = t; flag.className = 'lab-flag' + (w ? ' warn' : ''); flag.style.display = t ? 'block' : 'none'; },
    setStep: function (t) { if (step) step.textContent = t; }
  };
}
function clearAll(ctx, W, H) { ctx.clearRect(0, 0, W, H); ctx.fillStyle = C.bg; ctx.fillRect(0, 0, W, H); }
function frame(ctx, W, H, m) { ctx.strokeStyle = C.grid; ctx.lineWidth = 1; ctx.strokeRect(m, m, W - 2 * m, H - 2 * m); }

/* ---------- 控件 ---------- */
function slider(lab, label, min, max, step, val, cb) {
  var l = h('label'); l.appendChild(document.createTextNode(label));
  var i = h('input'); i.type = 'range'; i.min = min; i.max = max; i.step = step; i.value = val;
  var out = h('span', '', fd(val));
  i.addEventListener('input', function () { out.textContent = fd(i.value); cb(Number(i.value)); });
  l.appendChild(i); l.appendChild(out); lab.controls.appendChild(l);
  return { set: function (v) { i.value = v; out.textContent = fd(v); }, get: function () { return Number(i.value); }, el: l };
}
function button(lab, text, cb, primary) { var b = h('button', primary ? 'primary' : '', text); b.type = 'button'; b.addEventListener('click', cb); lab.controls.appendChild(b); return b; }
function selectEl(lab, label, opts, cb) {
  var l = h('label'); l.appendChild(document.createTextNode(label));
  var s = h('select');
  opts.forEach(function (o) { var op = h('option', '', o.name); op.value = o.value; s.appendChild(op); });
  s.addEventListener('change', function () { cb(s.value); });
  l.appendChild(s); lab.controls.appendChild(l); return s;
}
function check(lab, label, checked, cb) {
  var l = h('label'); var i = h('input'); i.type = 'checkbox'; i.checked = !!checked;
  i.addEventListener('change', function () { cb(i.checked); });
  l.appendChild(i); l.appendChild(document.createTextNode(label)); lab.controls.appendChild(l); return i;
}
function numIn(lab, label, val, cb) {
  var l = h('label'); l.appendChild(document.createTextNode(label));
  var i = h('input'); i.type = 'number'; i.step = '1'; i.min = '0'; i.value = val;
  i.addEventListener('input', function () { cb(Number(i.value) || 0); });
  l.appendChild(i); lab.controls.appendChild(l);
  return { set: function (v) { i.value = v; }, get: function () { return Number(i.value) || 0; } };
}
/* 面板进入视口才跑动画，避免后台空转 */
function whenVisible(el, fn) {
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (es) { es.forEach(function (e) { fn(e.isIntersecting); }); }, { threshold: 0.05 });
    io.observe(el); return function () { io.disconnect(); };
  }
  fn(true); return function () {};
}

/* ═══════════ 01 条件概率：缩圈 ═══════════ */
function labCond(el) {
  var lab = scaffold(el, {
    W: 400, H: 400, sideTitle: '条件概率拆解 P(A|B)=P(A∩B)/P(B)',
    note: '对应正文：events §5「条件概率：缩圈更新」。单位正方形被 N×N 个小方格均分（古典概型近似几何概型）。B 是中心正方形（边长 s），A 是固定圆盘（半径 r）。拖小 s，"已知 B 发生"的世界不断缩向圆心——P(A|B) 逼近 A 在圆心处的局部密度。'
  });
  var s = 0.62, r = 0.3, N = 18;
  function draw() {
    var ctx = lab.ctx, W = lab.W, H = lab.H, m = 24, pw = W - 2 * m, cs = pw / N;
    clearAll(ctx, W, H);
    var tA = 0, tB = 0, tAB = 0;
    for (var j = 0; j < N; j++) for (var i = 0; i < N; i++) {
      var x = (i + 0.5) / N, y = (j + 0.5) / N;
      var inB = Math.abs(x - 0.5) <= s / 2 && Math.abs(y - 0.5) <= s / 2;
      var inA = Math.hypot(x - 0.5, y - 0.5) <= r;
      var px = m + i * cs, py = m + j * cs;
      if (inA && inB) { ctx.fillStyle = 'rgba(217,119,6,.88)'; tAB++; }
      else if (inB) { ctx.fillStyle = 'rgba(11,125,120,.30)'; tB++; }
      else if (inA) { ctx.fillStyle = 'rgba(74,111,165,.20)'; tA++; }
      else { ctx.fillStyle = 'rgba(226,232,237,.55)'; }
      ctx.fillRect(px, py, cs - 0.7, cs - 0.7);
    }
    var tot = N * N, pA = (tA + tAB) / tot, pB = (tB + tAB) / tot, pAB = tAB / tot;
    var pc = pB > 1e-9 ? pAB / pB : NaN;
    /* 区域轮廓 */
    var bx = m + (0.5 - s / 2) * pw, by = m + (0.5 - s / 2) * pw;
    ctx.strokeStyle = C.teal; ctx.lineWidth = 2; ctx.strokeRect(bx, by, s * pw, s * pw);
    ctx.beginPath(); ctx.arc(m + pw / 2, m + pw / 2, r * pw, 0, 7); ctx.strokeStyle = C.blue; ctx.lineWidth = 2; ctx.stroke();
    /* 图例 */
    ctx.font = '11px system-ui'; ctx.fillStyle = C.ink;
    var lx = m, ly = m - 8;
    function lg(color, txt) { ctx.fillStyle = color; ctx.fillRect(lx, ly - 8, 10, 10); ctx.fillStyle = C.ink; ctx.fillText(txt, lx + 14, ly); lx += ctx.measureText(txt).width + 34; }
    lg('rgba(217,119,6,.88)', 'A∩B'); lg('rgba(11,125,120,.5)', '仅 B'); lg('rgba(74,111,165,.4)', '仅 A');
    /* 读数 */
    lab.setReadout(
      'N×N = ' + tot + ' 个等可能小方格\n' +
      'P(A)   = ' + (tA + tAB) + '/' + tot + ' ≈ ' + fmt(pA) + '   （圆盘面积 πr²=' + fmt(Math.PI * r * r) + '）\n' +
      'P(B)   = ' + (tB + tAB) + '/' + tot + ' ≈ ' + fmt(pB) + '   （理论 s²=' + fmt(s * s) + '）\n' +
      'P(A∩B) = ' + tAB + '/' + tot + ' ≈ ' + fmt(pAB) + '\n' +
      'P(A|B) = P(A∩B)/P(B) = ' + fmt(pAB) + '/' + fmt(pB) + ' ≈ ' + fmt(pc) + '\n' +
      's=' + fd(s) + '，r=' + fd(r) + '；B 内仅 ' + (tB + tAB) + ' 格，其中 ' + tAB + ' 格也在 A 中');
    lab.setFlag(pB < 0.02 ? 'P(B) 已非常小：定义要求 P(B)>0，样本量不足时条件概率会剧烈波动。' : '', pB < 0.02);
  }
  slider(lab, 'B 边长 s', 0.15, 1, 0.01, s, function (v) { s = v; draw(); });
  slider(lab, 'A 半径 r', 0.08, 0.5, 0.01, r, function (v) { r = v; draw(); });
  draw();
}

/* ═══════════ 02 古典概型计数 ═══════════ */
function labCount(el) {
  var lab = scaffold(el, {
    W: 460, H: 320, step: true, sideTitle: '总数 / 有利 / 概率',
    note: '对应正文：events §3「古典概型：数格子就是数概率」与 §9 易错点（分子分母必须同层级）。四种题型共用一个思想：P = 有利结果数 ÷ 总结果数，关键是先约定"什么算一个结果"。'
  });
  var mode = 'urn1', R = 3, Y = 2, B = 2, urnEv = 'atLeast', diceEv = 'sum7', pn = 5, pk = 2;
  var MODES = [
    { name: '摸球·摸 1 个', value: 'urn1' },
    { name: '摸球·不放回摸 2 个', value: 'urn2' },
    { name: '掷两枚骰子', value: 'dice' },
    { name: '排列 A(n,k) 与组合 C(n,k)', value: 'perm' }
  ];
  selectEl(lab, '题型', MODES, function (v) { mode = v; sync(); draw(); });
  var dyn = h('div'); dyn.style.cssText = 'display:contents'; lab.controls.appendChild(dyn);
  function clearDyn() { while (dyn.firstChild) dyn.removeChild(dyn.firstChild); }
  function dslider(label, min, max, step, val, cb) {
    var l = h('label'); l.appendChild(document.createTextNode(label));
    var i = h('input'); i.type = 'range'; i.min = min; i.max = max; i.step = step; i.value = val;
    var out = h('span', '', fd(val));
    i.addEventListener('input', function () { out.textContent = fd(i.value); cb(Number(i.value)); });
    l.appendChild(i); l.appendChild(out); dyn.appendChild(l);
    return { set: function (v) { i.value = v; out.textContent = fd(v); }, get: function () { return Number(i.value); } };
  }
  function dselect(label, opts, cb) {
    var l = h('label'); l.appendChild(document.createTextNode(label));
    var s = h('select');
    opts.forEach(function (o) { var op = h('option', '', o.name); op.value = o.value; s.appendChild(op); });
    s.addEventListener('change', function () { cb(s.value); });
    l.appendChild(s); dyn.appendChild(l); return s;
  }
  function dnum(label, val, cb) {
    var l = h('label'); l.appendChild(document.createTextNode(label));
    var i = h('input'); i.type = 'number'; i.step = '1'; i.min = '0'; i.value = val;
    i.addEventListener('input', function () { cb(Number(i.value) || 0); });
    l.appendChild(i); dyn.appendChild(l);
    return { set: function (v) { i.value = v; }, get: function () { return Number(i.value) || 0; } };
  }
  function sync() {
    clearDyn();
    if (mode === 'urn1' || mode === 'urn2') {
      dslider('红球', 1, 8, 1, R, function (v) { R = v; draw(); });
      dslider('黄球', 1, 8, 1, Y, function (v) { Y = v; draw(); });
      dslider('蓝球', 1, 8, 1, B, function (v) { B = v; draw(); });
      if (mode === 'urn2') dselect('事件', [
        { name: '至少一个红球', value: 'atLeast' },
        { name: '两球同色', value: 'same' },
        { name: '一红一黄', value: 'redYellow' }
      ], function (v) { urnEv = v; draw(); });
    } else if (mode === 'dice') {
      dselect('事件', [
        { name: '点数和为 7', value: 'sum7' },
        { name: '点数和为 8', value: 'sum8' },
        { name: '两数相同', value: 'same' },
        { name: '点数积为 12', value: 'prod12' },
        { name: '点数和大于 9', value: 'sumGt9' }
      ], function (v) { diceEv = v; draw(); });
    } else {
      dnum('n（不同元素个数）', pn, function (v) { pn = clamp(Math.round(v), 2, 12); draw(); });
      dnum('k（取出个数）', pk, function (v) { pk = clamp(Math.round(v), 1, 12); draw(); });
    }
  }
  var BALL = { R: '#c0563f', Y: '#e0a92e', B: '#4a6fa5' };
  function drawBalls(ctx, W, H, counts) {
    var total = counts[0] + counts[1] + counts[2], per = [];
    for (var c = 0; c < 3; c++) for (var i = 0; i < counts[c]; i++) per.push(c);
    var rad = total <= 12 ? 24 : total <= 20 ? 19 : 15;
    var cols = Math.ceil(Math.sqrt(total * W / H)), rows = Math.ceil(total / cols);
    var gx = (W - 60) / cols, gy = (H - 80) / rows, y0 = 46;
    per.forEach(function (c, idx) {
      var cx = 30 + (idx % cols) * gx + gx / 2, cy = y0 + Math.floor(idx / cols) * gy + gy / 2;
      ctx.beginPath(); ctx.arc(cx, cy, rad * 0.82, 0, 7);
      ctx.fillStyle = BALL[['R', 'Y', 'B'][c]]; ctx.fill();
      ctx.strokeStyle = 'rgba(16,52,82,.35)'; ctx.lineWidth = 1; ctx.stroke();
    });
  }
  function draw() {
    var ctx = lab.ctx, W = lab.W, H = lab.H;
    clearAll(ctx, W, H);
    if (mode === 'urn1' || mode === 'urn2') {
      drawBalls(ctx, W, H, [R, Y, B]);
      var n = R + Y + B, tot, fav, txt;
      if (mode === 'urn1') {
        tot = n; fav = R;
        lab.setReadout('袋中共 ' + n + ' 球：红 ' + R + '、黄 ' + Y + '、蓝 ' + B + '\n' +
          '摸 1 球，样本点 = 单个球，共 ' + tot + ' 个，等可能\n' +
          '有利（红）= ' + fav + ' 个\nP(红) = ' + fav + '/' + tot + ' = ' + fmt(fav / tot));
        lab.setStep('分子分母同层级：都是"单个球"。若问"摸出红球的概率"而分母错用 C(n,2)，就是层级错误。');
      } else {
        tot = comb(n, 2);
        if (urnEv === 'atLeast') { fav = tot - comb(n - R, 2); txt = '对立事件：无红 = C(' + (n - R) + ',2)=' + comb(n - R, 2) + '；有利=' + tot + '−' + comb(n - R, 2) + '=' + fav; }
        else if (urnEv === 'same') { fav = comb(R, 2) + comb(Y, 2) + comb(B, 2); txt = '同色 = C(红,2)+C(黄,2)+C(蓝,2) = ' + comb(R, 2) + '+' + comb(Y, 2) + '+' + comb(B, 2) + '=' + fav; }
        else { fav = R * Y; txt = '一红一黄（无序）= 红×黄 = ' + R + '×' + Y + '=' + fav; }
        lab.setReadout('不放回摸 2 球：样本点 = 无序球对，共 C(' + n + ',2)=' + tot + ' 个\n' +
          txt + '\nP = ' + fav + '/' + tot + ' = ' + fmt(fav / tot));
        lab.setStep('关键：两球不放回 ⇒ 结果是"组合"不是"排列"；若按有序 (R,Y),(Y,R) 分别计数，分子分母要同时乘 2，概率不变。');
      }
      return;
    }
    if (mode === 'dice') {
      var S = 44, x0 = (W - 6 * S) / 2, y0 = 36, favList = [];
      var evName = { sum7: '和为7', sum8: '和为8', same: '两数相同', prod12: '积为12', sumGt9: '和>9' }[diceEv];
      for (var i = 1; i <= 6; i++) for (var j = 1; j <= 6; j++) {
        var ok = diceEv === 'sum7' ? i + j === 7 : diceEv === 'sum8' ? i + j === 8 : diceEv === 'same' ? i === j : diceEv === 'prod12' ? i * j === 12 : i + j > 9;
        var px = x0 + (j - 1) * S, py = y0 + (i - 1) * S;
        ctx.fillStyle = ok ? 'rgba(217,119,6,.85)' : 'rgba(226,232,237,.6)';
        ctx.fillRect(px + 2, py + 2, S - 4, S - 4);
        ctx.strokeStyle = C.line; ctx.strokeRect(px + 2, py + 2, S - 4, S - 4);
        ctx.fillStyle = ok ? '#fff' : C.ink; ctx.font = 'bold 15px system-ui'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
        ctx.fillText(i + ',' + j, px + S / 2, py + S / 2); ctx.textAlign = 'left'; ctx.textBaseline = 'alphabetic';
        if (ok) favList.push('(' + i + ',' + j + ')');
      }
      var fav = favList.length;
      lab.setReadout('掷两枚均匀骰子：有序对 (i,j) 共 6×6=' + 36 + ' 个等可能样本点\n' +
        '事件「' + evName + '」有利 ' + fav + ' 个：' + favList.join(' ') + '\nP = ' + fav + '/36 = ' + fmt(fav / 36));
      lab.setStep('注意 (1,6) 与 (6,1) 是两个不同样本点——有序对共 36 个；若误用无序 21 个，"和为7"会数错。');
      return;
    }
    /* perm */
    pn = clamp(Math.round(pn), 2, 12); pk = clamp(Math.round(pk), 1, pn);
    var A = fact(pn) / fact(pn - pk), Cc = comb(pn, pk);
    var rad = pn <= 8 ? 20 : 14, y0 = H / 2 + 10, span = Math.min(W - 100, pn * (rad * 2 + 16));
    var x0 = (W - span) / 2 + rad;
    for (var q = 0; q < pn; q++) {
      var cx = x0 + q * (span / Math.max(1, pn - 1));
      ctx.beginPath(); ctx.arc(cx, y0, rad, 0, 7);
      ctx.fillStyle = q < pk ? 'rgba(217,119,6,.85)' : 'rgba(226,232,237,.8)'; ctx.fill();
      ctx.strokeStyle = C.line; ctx.stroke();
      ctx.fillStyle = q < pk ? '#fff' : C.ink; ctx.font = 'bold 12px system-ui'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
      ctx.fillText(String(q + 1), cx, y0); ctx.textAlign = 'left'; ctx.textBaseline = 'alphabetic';
    }
    ctx.fillStyle = C.ink; ctx.font = '12px system-ui';
    ctx.fillText('从 n=' + pn + ' 个不同元素中取 k=' + pk + ' 个（图中高亮为"被取出"）', 24, 34);
    lab.setReadout('排列（有序）：A(' + pn + ',' + pk + ') = ' + pn + '!/(' + (pn - pk) + '! = ' + fmt(A) + '\n' +
      '组合（无序）：C(' + pn + ',' + pk + ') = A/' + pk + '! = ' + fmt(Cc) + '\n' +
      '关系：A(n,k) = C(n,k) × k! ；若某指定顺序出现的概率 = 1/A(n,k)');
    lab.setFlag(pk > pn ? 'k 不能大于 n。' : '', pk > pn);
    lab.setStep('口诀：分组问题先组合再排内部；"至少/恰好"先想对立或分类。');
  }
  sync(); draw();
}

/* ═══════════ 03 容斥原理 ═══════════ */
function labInclusion(el) {
  var lab = scaffold(el, {
    W: 460, H: 320, sideTitle: 'P(A∪B) 的面积拆分',
    note: '对应正文：events §2 概率公理的推论（容斥）与 §9 易错点。把概率想成面积：A、B 两块区域相加时重叠部分被算了两次，必须减去一次 P(A∩B)。切到"三个事件"可见一般容斥：单加、两两减、三者加回。图中圆面积仅为示意，数值以滑块为准。'
  });
  var pA = 0.5, pB = 0.4, pAB = 0.15, pC = 0.35, pAC = 0.1, pBC = 0.12, pABC = 0.04, three = false;
  var sA = slider(lab, 'P(A)', 0.05, 0.95, 0.01, pA, function (v) { pA = v; draw(); });
  var sB = slider(lab, 'P(B)', 0.05, 0.95, 0.01, pB, function (v) { pB = v; draw(); });
  var sAB = slider(lab, 'P(A∩B)', 0, 0.9, 0.01, pAB, function (v) { pAB = v; draw(); });
  var extra = [];
  [['P(C)', function (v) { pC = v; }, 0.35], ['P(A∩C)', function (v) { pAC = v; }, 0.1], ['P(B∩C)', function (v) { pBC = v; }, 0.12], ['P(A∩B∩C)', function (v) { pABC = v; }, 0.04]].forEach(function (d) {
    extra.push(slider(lab, d[0], 0, 0.9, 0.01, d[2], function (v) { d[1](v); draw(); }));
  });
  check(lab, '扩展到三个事件', false, function (v) { three = v; extra.forEach(function (s) { s.el.style.display = v ? '' : 'none'; }); draw(); });
  extra.forEach(function (s) { s.el.style.display = 'none'; });
  function circle(ctx, cx, cy, p, color, label) {
    var r = 115 * Math.sqrt(clamp(p, 0.001, 1));
    ctx.beginPath(); ctx.arc(cx, cy, r, 0, 7);
    ctx.fillStyle = color; ctx.fill();
    ctx.strokeStyle = 'rgba(16,52,82,.4)'; ctx.lineWidth = 1.6; ctx.stroke();
    ctx.fillStyle = C.ink; ctx.font = 'bold 13px system-ui'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
    ctx.fillText(label + '  ' + fd(p), cx, cy - r - 12 > 8 ? cy - r - 12 : cy + r + 14);
    ctx.textAlign = 'left'; ctx.textBaseline = 'alphabetic';
  }
  function draw() {
    var ctx = lab.ctx, W = lab.W, H = lab.H;
    clearAll(ctx, W, H);
    if (!three) {
      circle(ctx, 165, 165, pA, 'rgba(74,111,165,.20)', 'A');
      circle(ctx, 295, 165, pB, 'rgba(217,119,6,.20)', 'B');
      ctx.fillStyle = C.teal; ctx.font = 'bold 14px system-ui'; ctx.textAlign = 'center';
      ctx.fillText('A∩B = ' + fd(pAB), 230, 165); ctx.textAlign = 'left';
      var uni = pA + pB - pAB, onlyA = pA - pAB, onlyB = pB - pAB, neither = 1 - uni;
      lab.setReadout(
        'P(A∪B) = P(A) + P(B) − P(A∩B)\n' +
        '       = ' + fd(pA) + ' + ' + fd(pB) + ' − ' + fd(pAB) + ' = ' + fmt(uni) + '\n' +
        '拆分：仅 A=' + fmt(onlyA) + '，仅 B=' + fmt(onlyB) + '，A∩B=' + fmt(pAB) + '，都不=' + fmt(neither) + '\n' +
        '对照：若误以为 P(A∪B)=P(A)+P(B)，会得到 ' + fmt(pA + pB) + '，多算了重叠 ' + fmt(pAB));
      var bad = [];
      if (pAB > Math.min(pA, pB) + 1e-9) bad.push('P(A∩B) ≤ min(P(A),P(B))=' + fd(Math.min(pA, pB)));
      if (pA + pB - pAB > 1 + 1e-9) bad.push('P(A∪B) ≤ 1');
      if (onlyA < -1e-9 || onlyB < -1e-9) bad.push('P(仅A)、P(仅B) 不能为负');
      lab.setFlag(bad.length ? '参数不相容：' + bad.join('；') + '。这正是容斥公式的约束条件。' : (pAB === 0 ? 'P(A∩B)=0：A、B 互斥，P(A∪B)=P(A)+P(B)。' : ''), bad.length > 0);
      return;
    }
    /* 三事件：示意图 + 精确公式 */
    circle(ctx, 175, 185, pA, 'rgba(74,111,165,.16)', 'A');
    circle(ctx, 285, 185, pB, 'rgba(217,119,6,.16)', 'B');
    circle(ctx, 230, 120, pC, 'rgba(138,108,176,.18)', 'C');
    ctx.fillStyle = C.ink; ctx.font = '12px system-ui'; ctx.textAlign = 'center';
    ctx.fillText('示意图：重叠深浅不代表精确测度，数值以公式为准', W / 2, H - 14); ctx.textAlign = 'left';
    var singles = pA + pB + pC, pairs = pAB + pAC + pBC;
    var uni = singles - pairs + pABC;
    lab.setReadout(
      '一般容斥：P(A∪B∪C) = ΣP(单) − ΣP(两两交) + P(三交)\n' +
      'ΣP(单)  = ' + fd(pA) + '+' + fd(pB) + '+' + fd(pC) + ' = ' + fmt(singles) + '\n' +
      'ΣP(两两)= ' + fd(pAB) + '+' + fd(pAC) + '+' + fd(pBC) + ' = ' + fmt(pairs) + '\n' +
      'P(A∩B∩C) = ' + fd(pABC) + '\n' +
      'P(A∪B∪C) = ' + fmt(singles) + ' − ' + fmt(pairs) + ' + ' + fd(pABC) + ' = ' + fmt(uni) + '\n' +
      '记忆：奇数次重叠加回，偶数次减去——三交区域被减了 3 次需补回 2 次，净效果 +1。');
    var bad = [];
    if (pAB > Math.min(pA, pB) + 1e-9 || pAC > Math.min(pA, pC) + 1e-9 || pBC > Math.min(pB, pC) + 1e-9) bad.push('两两交 ≤ 相应单事件');
    if (pABC > Math.min(pAB, pAC, pBC) + 1e-9) bad.push('P(A∩B∩C) ≤ 任一两两交');
    if (uni > 1 + 1e-9) bad.push('P(A∪B∪C) ≤ 1');
    lab.setFlag(bad.length ? '参数不相容：' + bad.join('；') : '奇数次相交区域被重复计数奇数次→补回；偶数次→减去。', bad.length > 0);
  }
  draw();
}

/* ═══════════ 04 几何概型：会面问题蒙特卡洛 ═══════════ */
function labGeom(el) {
  var lab = scaffold(el, {
    W: 400, H: 400, sideTitle: '频率收敛到理论概率',
    note: '对应正文：events §4「几何概型：连续样本空间」。经典会面问题：甲乙到达时刻 x,y 在 [0,T] 内独立均匀，先到者等 t 时间，会面 ⇔ |x−y|≤t。单位化后正是正方形内 |x−y|≤t 的对角带，理论概率 = 1−(1−t)²。'
  });
  var t = 0.25, pts = [], running = false, vis = true, DONE = 12000, BATCH = 300;
  whenVisible(el, function (v) { vis = v; });
  function theory(tt) { return 1 - (1 - clamp(tt, 0, 1)) * (1 - clamp(tt, 0, 1)); }
  function bandPoly(ctx, m, S, tt) {
    function X(v) { return m + v * S; } function Y(v) { return m + v * S; }
    ctx.beginPath();
    ctx.moveTo(X(0), Y(0)); ctx.lineTo(X(0), Y(tt)); ctx.lineTo(X(1 - tt), Y(1)); ctx.lineTo(X(1), Y(1));
    ctx.lineTo(X(1), Y(1 - tt)); ctx.lineTo(X(tt), Y(0)); ctx.closePath();
  }
  function draw() {
    var ctx = lab.ctx, W = lab.W, H = lab.H, m = 26, S = W - 2 * m;
    clearAll(ctx, W, H);
    bandPoly(ctx, m, S, t);
    ctx.fillStyle = 'rgba(217,119,6,.13)'; ctx.fill();
    ctx.strokeStyle = C.amberD; ctx.lineWidth = 1.6; ctx.setLineDash([6, 4]); ctx.stroke(); ctx.setLineDash([]);
    var hits = 0;
    for (var i = 0; i < pts.length; i++) {
      var x = pts[i][0], y = pts[i][1], inside = Math.abs(x - y) <= t;
      if (inside) hits++;
      ctx.fillStyle = inside ? 'rgba(217,119,6,.75)' : 'rgba(160,178,192,.55)';
      ctx.fillRect(m + x * S - 1, m + y * S - 1, 2.4, 2.4);
    }
    ctx.strokeStyle = C.ink; ctx.lineWidth = 1.5; ctx.strokeRect(m, m, S, S);
    ctx.fillStyle = C.ink; ctx.font = '12px system-ui';
    ctx.fillText('x（甲到达时刻）', m, H - 8); ctx.fillText('y（乙到达时刻）', 6, m + 4);
    var n = pts.length, f = n ? hits / n : NaN, th = theory(t);
    lab.setReadout(
      '已随机投点 ' + n + ' 个（上限 ' + DONE + '）\n' +
      '落入 |x−y|≤' + fd(t) + ' 对角带：' + hits + ' 个\n' +
      '频率 = ' + fmt(f) + '，理论概率 = 1−(1−t)² = ' + fmt(th) + '\n' +
      '|频率−理论| = ' + (n ? fmt(Math.abs(f - th)) : '—') + (n > 2000 ? '（随 n 增大趋于 0）' : ''));
    lab.setFlag(n === 0 ? '点击「开始撒点」，观察频率如何逼近理论值。' : '', false);
  }
  function step() {
    if (!running || !vis) return;
    for (var i = 0; i < BATCH && pts.length < DONE; i++) pts.push([rnd(), rnd()]);
    draw();
    if (pts.length >= DONE) { running = false; btn.textContent = '已撒满 · 重播'; }
  }
  var btn = button(lab, '开始撒点', function () {
    if (pts.length >= DONE) pts = [];
    running = !running; btn.textContent = running ? '暂停' : (pts.length >= DONE ? '已撒满 · 重播' : '继续撒点');
    if (running) requestAnimationFrame(function loop() { step(); if (running && pts.length < DONE && vis) requestAnimationFrame(loop); });
  }, true);
  button(lab, '清空重来', function () { pts = []; running = false; btn.textContent = '开始撒点'; draw(); });
  slider(lab, '会面窗口 t/T', 0, 1, 0.01, t, function (v) { t = v; draw(); });
  draw();
}

/* ═══════════ 05 分布密度对比 ═══════════ */
function labDist(el) {
  var lab = scaffold(el, {
    W: 460, H: 320, sideTitle: '分布矩与形状',
    note: '对应正文：rv §常见一维分布 + limit §泊松定理/中心极限定理的分布版。二项 B(n,p)、泊松 P(λ)、正态 N(μ,σ²) 是考研三大主角。泊松定理：n→∞、p→0 且 np=λ 时 B(n,p)→P(λ)；λ 大时 P(λ) 又近似 N(λ,λ)。正态曲线按二项的矩匹配 N(np, np(1−p)) 绘制。'
  });
  var n = 30, p = 0.3, lam = 4, showB = true, showP = true, showN = true;
  function binomPmf(k) { var q = 1 - p; var pmf = Math.pow(q, n); for (var i = 1; i <= k; i++) pmf *= (n - i + 1) / i * p / q; return pmf; }
  function poisPmf(k) { var pmf = Math.exp(-lam); for (var i = 1; i <= k; i++) pmf *= lam / i; return pmf; }
  function normPdf(x, mu, sg) { return Math.exp(-0.5 * (x - mu) * (x - mu) / (sg * sg)) / (sg * Math.sqrt(2 * Math.PI)); }
  function draw() {
    var ctx = lab.ctx, W = lab.W, H = lab.H, m = { l: 40, r: 14, t: 18, b: 30 };
    clearAll(ctx, W, H);
    var muB = n * p, vaB = n * p * (1 - p), sgB = Math.sqrt(Math.max(vaB, 1e-9));
    var K = 10;
    if (showB) K = Math.max(K, Math.min(n, Math.ceil(muB + 7 * sgB) + 1));
    if (showP) K = Math.max(K, Math.ceil(lam + 7 * Math.sqrt(lam)) + 1);
    if (showN) K = Math.max(K, Math.ceil(muB + 5 * sgB) + 1);
    K = Math.min(K, 170);
    var pw = W - m.l - m.r, ph = H - m.t - m.b;
    function X(k) { return m.l + (k + 0.5) / (K + 1) * pw; }
    var maxY = 0.05;
    var arrB = [], arrP = [];
    for (var k = 0; k <= K; k++) {
      var vb = showB && k <= n ? binomPmf(k) : 0, vp = showP ? poisPmf(k) : 0;
      arrB.push(vb); arrP.push(vp); maxY = Math.max(maxY, vb, vp);
    }
    if (showN) for (var x = Math.max(0, muB - 5 * sgB); x <= Math.min(K, muB + 5 * sgB); x += sgB / 8) maxY = Math.max(maxY, normPdf(x, muB, sgB));
    function Y(v) { return m.t + ph - v / maxY * ph; }
    var bw = pw / (K + 1);
    /* 二项柱 */
    if (showB) for (var k2 = 0; k2 <= K; k2++) if (arrB[k2] > 1e-6) {
      var top = Y(arrB[k2]);
      ctx.fillStyle = 'rgba(217,119,6,.72)';
      ctx.fillRect(m.l + k2 / (K + 1) * pw + bw * 0.08, top, bw * 0.84, m.t + ph - top);
    }
    /* 泊松：折线+点 */
    if (showP) {
      ctx.strokeStyle = C.teal; ctx.lineWidth = 2; ctx.beginPath();
      var started = false;
      for (var k3 = 0; k3 <= K; k3++) { var v = arrP[k3]; if (v < 1e-5) continue; var px = m.l + (k3 + 0.5) / (K + 1) * pw, py = Y(v); if (!started) { ctx.moveTo(px, py); started = true; } else ctx.lineTo(px, py); }
      ctx.stroke();
      ctx.fillStyle = C.teal;
      for (var k4 = 0; k4 <= K; k4++) if (arrP[k4] > 1e-4) { ctx.beginPath(); ctx.arc(m.l + (k4 + 0.5) / (K + 1) * pw, Y(arrP[k4]), 2.6, 0, 7); ctx.fill(); }
    }
    /* 正态曲线（矩匹配二项） */
    if (showN) {
      ctx.strokeStyle = C.purple; ctx.lineWidth = 2.2; ctx.beginPath();
      var x0 = Math.max(0, muB - 5 * sgB), x1 = Math.min(K, muB + 5 * sgB), st = (x1 - x0) / 160;
      for (var q = 0; q <= 160; q++) {
        var xv = x0 + q * st, px = m.l + (xv + 0.5) / (K + 1) * pw, py = Y(normPdf(xv, muB, sgB));
        q ? ctx.lineTo(px, py) : ctx.moveTo(px, py);
      }
      ctx.stroke();
    }
    /* 坐标轴与刻度 */
    ctx.strokeStyle = C.ink; ctx.lineWidth = 1;
    ctx.beginPath(); ctx.moveTo(m.l, m.t + ph); ctx.lineTo(m.l + pw, m.t + ph); ctx.stroke();
    ctx.fillStyle = C.mut; ctx.font = '11px system-ui';
    var stepK = Math.max(1, Math.round(K / 8));
    for (var k5 = 0; k5 <= K; k5 += stepK) ctx.fillText(String(k5), m.l + (k5 + 0.5) / (K + 1) * pw - 8, m.t + ph + 16);
    ctx.fillText('k', m.l + pw - 8, m.t + ph + 16);
    /* 图例 */
    var lx = m.l + 6, ly = m.t + 8;
    function lg(color, dash, txt) { ctx.strokeStyle = color; ctx.fillStyle = color; ctx.lineWidth = 3; if (dash) ctx.setLineDash([5, 4]); ctx.beginPath(); ctx.moveTo(lx, ly - 4); ctx.lineTo(lx + 16, ly - 4); ctx.stroke(); ctx.setLineDash([]); if (!dash) { ctx.fillRect(lx, ly - 9, 12, 9); } ctx.fillStyle = C.ink; ctx.font = '11px system-ui'; ctx.fillText(txt, lx + 20, ly); lx += 20 + ctx.measureText(txt).width + 16; }
    if (showB) lg('rgba(217,119,6,.72)', false, 'B(n,p)');
    if (showP) lg(C.teal, false, 'P(λ)');
    if (showN) lg(C.purple, true, 'N(np,npq)');
    /* 读数 */
    var lines = [];
    lines.push('n=' + n + '，p=' + fd(p) + '，λ=' + fd(lam));
    if (showB) lines.push('二项 B(n,p)：μ=np=' + fmt(muB) + '，σ²=np(1−p)=' + fmt(vaB));
    if (showP) lines.push('泊松 P(λ)：μ=σ²=λ=' + fmt(lam));
    if (showN) lines.push('正态 N(np,npq)：μ=' + fmt(muB) + '，σ²=' + fmt(vaB) + '，σ=' + fmt(sgB));
    if (showB && showP) {
      var md = 0, mk = 0;
      for (var k6 = 0; k6 <= K; k6++) { var d = Math.abs(arrB[k6] - arrP[k6]); if (d > md) { md = d; mk = k6; } }
      lines.push('max_k |B(k)−P(k)| = ' + fmt(md) + '（k=' + mk + '）');
    }
    lines.push(showB && showN ? 'CLT 视角：n 大时 B(n,p) 形状趋近正态（需 np,npq 都大）' : '');
    lines.push(showP && lam >= 10 ? 'λ≥10 时 P(λ) 已接近正态 N(λ,λ)' : '');
    lab.setReadout(lines.filter(Boolean).join('\n'));
    var warn = '';
    if (showB && showP && !(n >= 30 && p <= 0.15 && Math.abs(n * p - lam) < 0.6)) warn = '提示：泊松定理要求 n→∞、p→0 且 np=λ。试试「泊松逼近」按钮。';
    if (showB && showN && vaB < 4) warn = (warn ? warn + ' ' : '') + '提示：np(1−p) 太小，正态近似差（需 np 与 n(1−p) 都大）。';
    lab.setFlag(warn, false);
  }
  var sN = slider(lab, 'n（二项试验次数）', 1, 80, 1, n, function (v) { n = v; draw(); });
  var sP = slider(lab, 'p（成功概率）', 0.02, 0.98, 0.01, p, function (v) { p = v; draw(); });
  var sL = slider(lab, 'λ（泊松参数）', 0.2, 20, 0.1, lam, function (v) { lam = v; draw(); });
  check(lab, '二项 B(n,p)', true, function (v) { showB = v; draw(); });
  check(lab, '泊松 P(λ)', true, function (v) { showP = v; draw(); });
  check(lab, '正态（矩匹配）', true, function (v) { showN = v; draw(); });
  button(lab, '泊松逼近：令 np=λ', function () {
    /* 泊松定理：n→∞、p→0 且 np=λ。在滑块范围内取满足条件的 n，再令 p=λ/n */
    n = Math.max(n, Math.ceil(lam / 0.98));
    p = clamp(lam / n, 0.02, 0.98);
    sN.set(n); sP.set(p); draw();
  }, true);
  button(lab, 'λ=20 正态化', function () { lam = 20; sL.set(20); draw(); });
  draw();
}

/* ═══════════ 06 二维分布：独立 vs 不独立 ═══════════ */
function labJoint(el) {
  var lab = scaffold(el, {
    dual: true, W: 340, H: 340, W2: 300, H2: 340, step: true, sideTitle: '样本矩与相关性',
    note: '对应正文：joint §二维随机变量、边缘分布与独立性判定。散点图是联合分布的"照片"，右侧两幅直方图是边缘分布的"投影"。重点辨析：独立⇒不相关，但不相关⇏独立（圆盘均匀就是反例）；Y=X 时 r=1 但边缘仍均匀。'
  });
  var mode = 'indep', rho = 0, pts = [];
  var MODES = [
    { name: '独立：X,Y~U(0,1)', value: 'indep' },
    { name: '圆盘内均匀（不相关但不独立）', value: 'disk' },
    { name: 'Y=X（完全相关，边缘退化）', value: 'line' },
    { name: '二元正态 N(0;1,1;ρ)', value: 'bvn' }
  ];
  var NPTS = 700;
  function gen() {
    pts = [];
    for (var i = 0; i < NPTS; i++) {
      if (mode === 'indep') pts.push([rnd(), rnd()]);
      else if (mode === 'disk') { var a = rnd() * 2 * Math.PI, rr = Math.sqrt(rnd()); pts.push([0.5 + rr * Math.cos(a) * 0.45, 0.5 + rr * Math.sin(a) * 0.45]); }
      else if (mode === 'line') { var u = rnd(); pts.push([u, u]); }
      else { var z1 = randn(), z2 = randn(); pts.push([z1, rho * z1 + Math.sqrt(Math.max(0, 1 - rho * rho)) * z2]); }
    }
  }
  function range() { return mode === 'bvn' ? [-3.4, 3.4] : [0, 1]; }
  function drawScatter() {
    var ctx = lab.ctx, W = lab.W, H = lab.H, m = 26;
    clearAll(ctx, W, H);
    var rg = range(), lo = rg[0], hi = rg[1];
    function X(v) { return m + (v - lo) / (hi - lo) * (W - 2 * m); }
    function Y(v) { return H - m - (v - lo) / (hi - lo) * (H - 2 * m); }
    /* 网格与理论区域 */
    ctx.strokeStyle = C.grid; ctx.lineWidth = 1;
    for (var g = 1; g < 4; g++) {
      ctx.beginPath(); ctx.moveTo(m + (W - 2 * m) * g / 4, m); ctx.lineTo(m + (W - 2 * m) * g / 4, H - m); ctx.stroke();
      ctx.beginPath(); ctx.moveTo(m, m + (H - 2 * m) * g / 4); ctx.lineTo(W - m, m + (H - 2 * m) * g / 4); ctx.stroke();
    }
    if (mode === 'disk') { ctx.beginPath(); ctx.arc(X(0.5), Y(0.5), 0.45 * (W - 2 * m), 0, 7); ctx.strokeStyle = C.teal; ctx.lineWidth = 1.6; ctx.setLineDash([5, 4]); ctx.stroke(); ctx.setLineDash([]); }
    if (mode === 'line') { ctx.strokeStyle = C.purple; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(X(0), Y(0)); ctx.lineTo(X(1), Y(1)); ctx.stroke(); }
    var col = mode === 'bvn' ? 'rgba(74,111,165,.5)' : mode === 'disk' ? 'rgba(11,125,120,.55)' : mode === 'line' ? 'rgba(138,108,176,.6)' : 'rgba(217,119,6,.55)';
    ctx.fillStyle = col;
    for (var i = 0; i < pts.length; i++) {
      var px = X(pts[i][0]), py = Y(pts[i][1]);
      if (px >= m - 2 && px <= W - m + 2 && py >= m - 2 && py <= H - m + 2) ctx.fillRect(px - 1.2, py - 1.2, 2.4, 2.4);
    }
    ctx.strokeStyle = C.ink; ctx.strokeRect(m, m, W - 2 * m, H - 2 * m);
    ctx.fillStyle = C.mut; ctx.font = '11px system-ui';
    ctx.fillText('X', W - m + 4, H - m + 14); ctx.fillText('Y', 6, m - 8);
  }
  function drawHists() {
    var ctx = lab.ctxR, W = lab.W2, H = lab.H2;
    clearAll(ctx, W, H);
    var xs = pts.map(function (p) { return p[0]; }), ys = pts.map(function (p) { return p[1]; });
    function hist(data, y0, hh, color, label) {
      var bins = 22, lo = Math.min.apply(null, data), hi = Math.max.apply(null, data);
      if (hi - lo < 1e-9) { hi = lo + 1; }
      var pad = (hi - lo) * 0.04; lo -= pad; hi += pad;
      var cnt = new Array(bins).fill(0);
      data.forEach(function (v) { var b = Math.min(bins - 1, Math.floor((v - lo) / (hi - lo) * bins)); cnt[b]++; });
      var mx = Math.max.apply(null, cnt), ml = 44, mr = 8, mt = y0 + 16, mb = y0 + hh - 6;
      ctx.fillStyle = C.ink; ctx.font = '11px system-ui'; ctx.fillText(label, ml, y0 + 2);
      var bw = (W - ml - mr) / bins;
      for (var i = 0; i < bins; i++) {
        var bh = cnt[i] / mx * (mb - mt);
        ctx.fillStyle = color; ctx.fillRect(ml + i * bw + 1, mb - bh, bw - 2, bh);
      }
      ctx.strokeStyle = C.line; ctx.strokeRect(ml, mt, W - ml - mr, mb - mt);
      ctx.fillStyle = C.mut; ctx.font = '10px system-ui';
      ctx.fillText(fd(lo), ml, mb + 12); ctx.fillText(fd(hi), W - mr - 26, mb + 12);
    }
    hist(xs, 8, 148, 'rgba(217,119,6,.8)', 'X 的边缘分布');
    hist(ys, 168, 148, 'rgba(11,125,120,.8)', 'Y 的边缘分布');
  }
  function stats() {
    var n = pts.length, mx = 0, my = 0;
    pts.forEach(function (p) { mx += p[0]; my += p[1]; }); mx /= n; my /= n;
    var vx = 0, vy = 0, cxy = 0;
    pts.forEach(function (p) { vx += (p[0] - mx) * (p[0] - mx); vy += (p[1] - my) * (p[1] - my); cxy += (p[0] - mx) * (p[1] - my); });
    vx /= n; vy /= n; cxy /= n;
    var r = vx > 1e-12 && vy > 1e-12 ? cxy / Math.sqrt(vx * vy) : 0;
    return { mx: mx, my: my, vx: vx, vy: vy, r: r };
  }
  var VERDICT = {
    indep: '独立均匀：f(x,y)=1 在单位正方形上，边缘均为 U(0,1)；r≈0 且 X⊥Y 真独立。',
    disk: '圆盘均匀：边缘密度 ∝√(1−x²)（中间高两边低）；X,Y 不独立（知道 X 就限缩了 Y 的范围），但对称性使 r=0——"不相关但不独立"的标准反例。',
    line: 'Y=X：所有质量压在对角线上，r=1；边缘分布仍是 U(0,1)——边缘相同 ⇏ 联合相同。',
    bvn: '二元正态：ρ=0 时恰好独立（正态的特例）；ρ≠0 时散点呈椭圆倾斜，r≈ρ。'
  };
  function draw() {
    drawScatter(); drawHists();
    var st = stats();
    lab.setReadout('n=' + pts.length + ' 个样本\n' +
      'x̄=' + fmt(st.mx) + '，ȳ=' + fmt(st.my) + '\n' +
      's²x=' + fmt(st.vx) + '，s²y=' + fmt(st.vy) + '\n' +
      '样本相关系数 r = ' + fmt(st.r) + '（理论 ρ=' + (mode === 'bvn' ? fd(rho) : mode === 'line' ? '1' : '0') + '）');
    lab.setStep(VERDICT[mode]);
  }
  selectEl(lab, '模型', MODES, function (v) { mode = v; gen(); draw(); });
  slider(lab, '相关系数 ρ（二元正态）', -1, 1, 0.05, rho, function (v) { rho = v; if (mode === 'bvn') { gen(); draw(); } });
  button(lab, '换一批样本', function () { gen(); draw(); }, true);
  gen(); draw();
}

/* ═══════════ 07 中心极限定理 ═══════════ */
function labClt(el) {
  var lab = scaffold(el, {
    W: 460, H: 320, sideTitle: '样本均值 → 正态',
    note: '对应正文：limit §中心极限定理（Lindeberg–Lévy 版）。无论原分布是什么，X̄ₙ 标准化后趋于 N(0,1)，即 X̄ₙ 近似 N(μ, σ²/n)。选一个偏态分布（指数/Bernoulli），把 n 从 1 推到 100，直方图逐渐"熨"成钟形。'
  });
  var DIST = {
    unif: { name: '均匀 U(0,1)', mu: 0.5, v: 1 / 12, lo: 0, hi: 1, gen: function () { return rnd(); } },
    exp: { name: '指数 E(1)（右偏）', mu: 1, v: 1, lo: 0, hi: Infinity, gen: function () { return -Math.log(1 - rnd()); } },
    bern: { name: 'Bernoulli(0.2)（离散偏态）', mu: 0.2, v: 0.16, lo: 0, hi: 1, gen: function () { return rnd() < 0.2 ? 1 : 0; } }
  };
  var dname = 'bern', n = 5, means = [];
  var M = 4000, BINS = 36;
  function sample() {
    var d = DIST[dname], sg = Math.sqrt(d.v / n);
    means = [];
    for (var i = 0; i < M; i++) {
      var s = 0;
      for (var j = 0; j < n; j++) s += d.gen();
      means.push(s / n);
    }
    return sg;
  }
  function normPdf(x, mu, sg) { return Math.exp(-0.5 * (x - mu) * (x - mu) / (sg * sg)) / (sg * Math.sqrt(2 * Math.PI)); }
  var seq = [1, 2, 4, 8, 16, 32, 64, 100], seqI = 0;
  function draw() {
    var ctx = lab.ctx, W = lab.W, H = lab.H, m = { l: 44, r: 14, t: 16, b: 30 };
    clearAll(ctx, W, H);
    var d = DIST[dname], sg = Math.sqrt(d.v / n);
    if (!means.length) sample();
    var lo = Math.max(d.lo, d.mu - 5 * sg), hi = Math.min(d.hi, d.mu + 6 * sg);
    if (hi - lo < 1e-6) { lo = d.mu - 0.5; hi = d.mu + 0.5; }
    var bw = (hi - lo) / BINS, cnt = new Array(BINS).fill(0);
    var sum = 0, sum2 = 0;
    means.forEach(function (v) {
      var b = Math.min(BINS - 1, Math.max(0, Math.floor((v - lo) / (hi - lo) * BINS)));
      cnt[b]++; sum += v; sum2 += v * v;
    });
    var mObs = sum / M, vObs = sum2 / M - mObs * mObs;
    var maxC = Math.max.apply(null, cnt);
    var pw = W - m.l - m.r, ph = H - m.t - m.b;
    function X(v) { return m.l + (v - lo) / (hi - lo) * pw; }
    /* 直接以密度画：柱高 ∝ 频率/组距 */
    for (var i = 0; i < BINS; i++) {
      var dens = cnt[i] / M / bw;
      var yTop = m.t + ph - dens / yMax() * ph;
      ctx.fillStyle = 'rgba(217,119,6,.7)';
      ctx.fillRect(X(lo + i * bw), yTop, pw / BINS - 1, m.t + ph - yTop);
    }
    var pdfMax = normPdf(d.mu, d.mu, sg);
    function yMax() { return Math.max(pdfMax * 1.15, maxC / M / bw * 1.05); }
    /* 正态曲线 */
    ctx.strokeStyle = C.purple; ctx.lineWidth = 2.2; ctx.beginPath();
    for (var q = 0; q <= 200; q++) {
      var xv = lo + (hi - lo) * q / 200;
      var dens = normPdf(xv, d.mu, sg);
      var px = X(xv), py = m.t + ph - dens / yMax() * ph;
      q ? ctx.lineTo(px, py) : ctx.moveTo(px, py);
    }
    ctx.stroke();
    /* 轴 */
    ctx.strokeStyle = C.ink; ctx.beginPath(); ctx.moveTo(m.l, m.t + ph); ctx.lineTo(m.l + pw, m.t + ph); ctx.stroke();
    ctx.fillStyle = C.mut; ctx.font = '11px system-ui';
    for (var t2 = 0; t2 <= 5; t2++) {
      var xv2 = lo + (hi - lo) * t2 / 5;
      ctx.fillText(fd(xv2), X(xv2) - 12, m.t + ph + 15);
    }
    /* 均值竖线 */
    ctx.strokeStyle = C.teal; ctx.setLineDash([5, 4]); ctx.beginPath(); ctx.moveTo(X(d.mu), m.t); ctx.lineTo(X(d.mu), m.t + ph); ctx.stroke(); ctx.setLineDash([]);
    ctx.fillStyle = C.teal; ctx.fillText('μ=' + fd(d.mu), X(d.mu) + 4, m.t + 12);
    /* 图例 */
    ctx.fillStyle = 'rgba(217,119,6,.9)'; ctx.fillRect(m.l + 6, m.t + 4, 12, 10);
    ctx.fillStyle = C.ink; ctx.fillText('样本均值直方图（' + M + ' 个）', m.l + 24, m.t + 13);
    ctx.strokeStyle = C.purple; ctx.lineWidth = 2.5; ctx.beginPath(); ctx.moveTo(m.l + pw - 150, m.t + 9); ctx.lineTo(m.l + pw - 134, m.t + 9); ctx.stroke();
    ctx.fillStyle = C.ink; ctx.fillText('N(μ,σ²/n)', m.l + pw - 128, m.t + 13);
    lab.setReadout(
      '总体：' + d.name + '（μ=' + fd(d.mu) + '，σ²=' + fd(d.v) + '）\n' +
      '样本量 n=' + n + ' → X̄ 的理论分布 ≈ N(' + fd(d.mu) + ', ' + fmt(d.v / n) + ')，σ_X̄=' + fmt(sg) + '\n' +
      '模拟 ' + M + ' 个样本均值：x̄=' + fmt(mObs) + '，s²=' + fmt(vObs) + '\n' +
      '对照：σ²/n=' + fmt(d.v / n) + '；n 越大直方图越窄越正态');
    lab.setFlag(n <= 2 ? 'n 很小时 X̄ 还保留原分布的偏态/离散形状——CLT 是 n→∞ 的极限结论。' : '', n <= 2);
  }
  selectEl(lab, '总体分布', [
    { name: 'Bernoulli(0.2)（最偏态）', value: 'bern' },
    { name: '指数 E(1)（连续右偏）', value: 'exp' },
    { name: '均匀 U(0,1)', value: 'unif' }
  ], function (v) { dname = v; means = []; draw(); });
  var sN = slider(lab, '样本量 n', 1, 100, 1, n, function (v) { n = v; means = []; draw(); });
  button(lab, '重新抽样', function () { means = []; draw(); });
  button(lab, 'n 递增演示', function () {
    seqI = (seqI + 1) % seq.length; n = seq[seqI]; means = [];
    sN.set(n); draw();
  });
  means = sample(); draw();
}

/* ═══════════ 08 贝叶斯收敛 ═══════════ */
function labBayes(el) {
  var lab = scaffold(el, {
    dual: true, W: 300, H: 320, W2: 340, H2: 320, sideTitle: '后验概率与模拟收敛',
    note: '对应正文：events §6「全概率公式与贝叶斯公式」。后验 P(D|+) = P(D)P(+|D) / [P(D)P(+|D) + P(Dᶜ)P(+|Dᶜ)]——分子是真阳性贡献，分母是全部阳性贡献。右图用大量模拟验证：阳性人群中的患病频率收敛到理论后验。'
  });
  var prior = 0.01, sens = 0.95, spec = 0.9;
  var sim = { tested: 0, pos: 0, posDis: 0, pts: [], done: false };
  var vis = true; whenVisible(el, function (v) { vis = v; if (v) pump(); });
  function theory() {
    var tp = prior * sens, fp = (1 - prior) * (1 - spec);
    var pos = tp + fp;
    return { tp: tp, fp: fp, fn: prior * (1 - sens), tn: (1 - prior) * spec, pos: pos, post: pos > 0 ? tp / pos : NaN };
  }
  function resetSim() { sim = { tested: 0, pos: 0, posDis: 0, pts: [], done: false }; }
  function drawLeft() {
    var ctx = lab.ctx, W = lab.W, H = lab.H;
    clearAll(ctx, W, H);
    var th = theory();
    /* 四类贡献条形：宽度 = 占全体概率的比例（总宽归一到 1） */
    var items = [
      { name: '真阳性 TP', f: 'P(D)P(+|D)', v: th.tp, c: C.amber },
      { name: '假阳性 FP', f: 'P(Dᶜ)P(+|Dᶜ)', v: th.fp, c: C.red },
      { name: '假阴性 FN', f: 'P(D)P(−|D)', v: th.fn, c: '#e8c98f' },
      { name: '真阴性 TN', f: 'P(Dᶜ)P(−|Dᶜ)', v: th.tn, c: C.tealL }
    ];
    var ml = 8, mw = W - 16, y = 26, rh = 52;
    items.forEach(function (it, i) {
      var yy = y + i * rh;
      ctx.fillStyle = C.ink; ctx.font = 'bold 11px system-ui';
      ctx.fillText(it.name, ml, yy + 2);
      ctx.fillStyle = C.mut; ctx.font = '9.5px system-ui';
      ctx.fillText(it.f, ml, yy + 14);
      var bw = Math.max(2, it.v * mw);
      ctx.fillStyle = it.c; ctx.fillRect(ml, yy + 20, bw, 15);
      ctx.strokeStyle = 'rgba(16,52,82,.25)'; ctx.strokeRect(ml, yy + 20, bw, 15);
      ctx.fillStyle = C.ink; ctx.font = '10px system-ui';
      ctx.fillText(fmt(it.v * 100, it.v < 0.02 ? 2 : 1) + '%', ml + bw + 5, yy + 32);
    });
    /* 阳性池构成条：TP vs FP 谁占大头 */
    var py = y + 4 * rh + 6;
    ctx.fillStyle = C.ink; ctx.font = 'bold 12px system-ui';
    ctx.fillText('阳性人群构成（P(+)= ' + fmt(th.pos) + '）', ml, py);
    var bx = ml, bw2 = mw;
    var tpW = th.tp / th.pos * bw2, fpW = th.fp / th.pos * bw2;
    ctx.fillStyle = C.amber; ctx.fillRect(bx, py + 8, tpW, 24);
    ctx.fillStyle = C.red; ctx.fillRect(bx + tpW, py + 8, fpW, 24);
    ctx.strokeStyle = C.ink; ctx.lineWidth = 1.2; ctx.strokeRect(bx, py + 8, bw2, 24);
    ctx.fillStyle = '#fff'; ctx.font = 'bold 11px system-ui'; ctx.textAlign = 'center';
    if (tpW > 40) ctx.fillText('TP ' + fmt(th.tp / th.pos * 100) + '%', bx + tpW / 2, py + 24);
    if (fpW > 40) ctx.fillText('FP ' + fmt(th.fp / th.pos * 100) + '%', bx + tpW + fpW / 2, py + 24);
    ctx.textAlign = 'left';
    ctx.fillStyle = C.ink; ctx.font = 'bold 14px system-ui';
    ctx.fillText('后验 P(D|+) = ' + fmt(th.post), ml, py + 56);
    ctx.fillStyle = C.mut; ctx.font = '10.5px system-ui';
    ctx.fillText('= ' + fmt(th.tp) + ' / (' + fmt(th.tp) + '+' + fmt(th.fp) + ')', ml, py + 72);
  }
  function drawRight() {
    var ctx = lab.ctxR, W = lab.W2, H = lab.H2, m = { l: 40, r: 12, t: 14, b: 26 };
    clearAll(ctx, W, H);
    var th = theory();
    var xmax = Math.log10(60000), ymax = Math.max(0.3, th.post * 3);
    function X(v) { return m.l + Math.log10(Math.max(1, v)) / xmax * (W - m.l - m.r); }
    function Y(v) { return m.t + (H - m.t - m.b) - v / ymax * (H - m.t - m.b); }
    /* 网格 */
    ctx.strokeStyle = C.grid; ctx.lineWidth = 1;
    for (var g = 1; g < 4; g++) {
      var yy = m.t + (H - m.t - m.b) * g / 4;
      ctx.beginPath(); ctx.moveTo(m.l, yy); ctx.lineTo(W - m.r, yy); ctx.stroke();
    }
    /* 理论后验虚线 */
    ctx.strokeStyle = C.amberD; ctx.lineWidth = 1.8; ctx.setLineDash([6, 4]);
    ctx.beginPath(); ctx.moveTo(m.l, Y(th.post)); ctx.lineTo(W - m.r, Y(th.post)); ctx.stroke(); ctx.setLineDash([]);
    ctx.fillStyle = C.amberD; ctx.font = '11px system-ui'; ctx.fillText('理论后验 ' + fmt(th.post), m.l + 4, Y(th.post) - 5);
    /* 模拟轨迹 */
    var pts = sim.pts;
    if (pts.length > 1) {
      ctx.strokeStyle = C.teal; ctx.lineWidth = 2; ctx.beginPath();
      pts.forEach(function (p, i) { var px = X(p[0]), py = Y(p[1]); i ? ctx.lineTo(px, py) : ctx.moveTo(px, py); });
      ctx.stroke();
      var last = pts[pts.length - 1];
      ctx.fillStyle = C.teal; ctx.beginPath(); ctx.arc(X(last[0]), Y(last[1]), 3.5, 0, 7); ctx.fill();
    }
    ctx.strokeStyle = C.ink; ctx.strokeRect(m.l, m.t, W - m.l - m.r, H - m.t - m.b);
    ctx.fillStyle = C.mut; ctx.font = '10.5px system-ui';
    ctx.fillText('阳性人数（对数轴）', W / 2 - 40, H - 6);
    ctx.save(); ctx.translate(10, H / 2); ctx.rotate(-Math.PI / 2); ctx.fillText('P(D|+)', 0, 0); ctx.restore();
    [1, 2, 3, 4, 5].forEach(function (e) { ctx.fillText('10^' + e, X(Math.pow(10, e)) - 12, H - m.b + 13); });
  }
  function batch() {
    for (var i = 0; i < 30000; i++) {
      sim.tested++;
      var diseased = rnd() < prior;
      var positive = diseased ? rnd() < sens : rnd() < (1 - spec);
      if (positive) { sim.pos++; if (diseased) sim.posDis++; }
    }
    if (sim.pos > 0) {
      var f = sim.posDis / sim.pos;
      sim.pts.push([sim.pos, f]);
      if (sim.pts.length > 900) sim.pts.splice(0, sim.pts.length - 900);
    }
    if (sim.pos >= 50000 || sim.tested >= 5000000) sim.done = true;
  }
  var pumping = false;
  function pump() {
    if (pumping || sim.done) return;
    pumping = true;
    (function loop() {
      if (sim.done || !vis) { pumping = false; return; }
      batch(); drawAll();
      requestAnimationFrame(loop);
    })();
  }
  function drawAll() {
    drawLeft(); drawRight();
    var th = theory();
    var freq = sim.pos ? sim.posDis / sim.pos : NaN;
    lab.setReadout(
      'P(D)=' + fmt(prior) + '，P(+|D)=' + fmt(sens) + '，P(+|Dᶜ)=' + fmt(1 - spec) + '\n' +
      'P(+) = TP+FP = ' + fmt(th.tp) + '+' + fmt(th.fp) + ' = ' + fmt(th.pos) + '\n' +
      '后验 P(D|+) = ' + fmt(th.tp) + '/' + fmt(th.pos) + ' = ' + fmt(th.post) + '\n' +
      '——患病率仅 ' + fmt(prior * 100) + '%，阳性者中真患病却有 ' + fmt(th.post * 100) + '%\n' +
      '模拟：已检 ' + sim.tested + ' 人，阳性 ' + sim.pos + ' 人\n' +
      '阳性中患病频率 = ' + fmt(freq) + (sim.done ? '（已收敛）' : ''));
    lab.setFlag(sim.pos < 200 ? '阳性样本还少，频率剧烈波动——这正是"小样本别迷信单次结果"的直观版。' : '', sim.pos < 200);
  }
  slider(lab, '先验患病率 P(D)', 0.001, 0.2, 0.001, prior, function (v) { prior = v; resetSim(); drawAll(); pump(); });
  slider(lab, '灵敏度 P(+|D)', 0.8, 0.999, 0.001, sens, function (v) { sens = v; resetSim(); drawAll(); pump(); });
  slider(lab, '特异度 P(−|Dᶜ)', 0.8, 0.999, 0.001, spec, function (v) { spec = v; resetSim(); drawAll(); pump(); });
  button(lab, '重置模拟', function () { resetSim(); drawAll(); pump(); });
  drawAll(); pump();
}

/* ---------- 启动 ---------- */
function boot() {
  document.querySelectorAll('.lab[data-lab]').forEach(function (el) {
    var name = el.getAttribute('data-lab');
    if (name === 'cond') labCond(el);
    else if (name === 'count') labCount(el);
    else if (name === 'inclusion') labInclusion(el);
    else if (name === 'geom') labGeom(el);
    else if (name === 'dist') labDist(el);
    else if (name === 'joint') labJoint(el);
    else if (name === 'clt') labClt(el);
    else if (name === 'bayes') labBayes(el);
  });
}
if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', boot); else boot();
})();
