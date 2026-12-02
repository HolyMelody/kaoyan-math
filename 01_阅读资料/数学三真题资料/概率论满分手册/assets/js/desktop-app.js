/* 电脑互动版通用脚本：公式渲染、目录、搜索、筛选、公式复制、进度、打印。
 * 不依赖 fetch 与 CDN；搜索索引由构建脚本内联为 window.SEARCH_INDEX。 */
(function () {
  'use strict';
  var page = document.body.dataset.page || 'guide';
  var book = document.querySelector('.desktop-book');
  var heads = book ? Array.prototype.slice.call(book.querySelectorAll('h2,h3')) : [];

  /* 1. 公式渲染：先保存源文本用于复制，再交给 KaTeX */
  var mathBlocks = Array.prototype.slice.call(document.querySelectorAll('.display-math'));
  mathBlocks.forEach(function (node) {
    node.dataset.tex = node.textContent.trim();
    var btn = document.createElement('button');
    btn.className = 'copy-math';
    btn.type = 'button';
    btn.textContent = '复制公式';
    btn.addEventListener('click', function (e) {
      e.stopPropagation();
      var text = node.dataset.tex || '';
      if (navigator.clipboard) navigator.clipboard.writeText(text).catch(function () {});
      else { var t = document.createElement('textarea'); t.value = text; document.body.appendChild(t); t.select(); document.execCommand('copy'); t.remove(); }
      btn.textContent = '已复制'; setTimeout(function () { btn.textContent = '复制公式'; }, 1200);
    });
    node.appendChild(btn);
  });

  function renderMath() {
    if (!window.renderMathInElement) return;
    window.renderMathInElement(document.body, {
      delimiters: [
        { left: '\\(', right: '\\)', display: false },
        { left: '\\[', right: '\\]', display: true }
      ],
      throwOnError: false,
      strict: false,
      ignoredTags: ['script', 'noscript', 'style', 'textarea', 'pre', 'code', 'option', 'button']
    });
    checkMath();
  }

  function checkMath() {
    var status = document.getElementById('formulaStatus');
    if (!status) return;
    var errors = document.querySelectorAll('.katex-error').length;
    var rendered = document.querySelectorAll('.katex').length;
    // 剩余裸露定界符：仅统计应当被渲染的正文区域
    var raw = 0;
    Array.prototype.forEach.call(document.querySelectorAll('.display-math, .desktop-book p, .desktop-book li, .desktop-book td'), function (n) {
      if (n.querySelector('.katex')) return;
      if (/\\[()\[\]]|\\begin\{/.test(n.innerText || '')) raw++;
    });
    var bad = /\ufffd|锟斤拷/.test(document.body.innerText || '');
    var ok = errors === 0 && raw === 0 && !bad;
    status.textContent = ok
      ? '✓ ' + rendered + ' 个公式已通过 KaTeX 实渲染'
      : '公式待检查：' + errors + ' 个渲染错误，' + raw + ' 处原始定界符' + (bad ? '，存在乱码字符' : '');
    status.classList.toggle('error', !ok);
  }

  /* 2. 本页目录与滚动高亮 */
  var linksPane = document.getElementById('sectionLinks');
  if (linksPane) {
    heads.forEach(function (h, i) {
      h.id = 'sec-' + page + '-' + i;
      var a = document.createElement('a');
      a.href = '#' + h.id;
      a.textContent = h.textContent;
      a.className = h.tagName.toLowerCase();
      linksPane.appendChild(a);
    });
    if ('IntersectionObserver' in window) {
      var obs = new IntersectionObserver(function (entries) {
        entries.forEach(function (e) {
          if (!e.isIntersecting) return;
          Array.prototype.forEach.call(linksPane.querySelectorAll('a'), function (a) {
            a.classList.toggle('active', a.hash === '#' + e.target.id);
          });
        });
      }, { rootMargin: '-8% 0px -78% 0px' });
      heads.forEach(function (h) { obs.observe(h); });
    }
  }

  /* 3. 全局搜索（内联索引，离线可用） */
  var dialog = document.getElementById('searchDialog');
  var input = document.getElementById('globalSearch');
  var results = document.getElementById('searchResults');
  var index = Array.isArray(window.SEARCH_INDEX) ? window.SEARCH_INDEX : [];
  function hrefOf(item) {
    var base = item.theme === 'guide' ? 'index.html' : item.theme + '.html';
    return base + '#' + item.id;
  }
  function doSearch() {
    if (!input || !results) return;
    var q = input.value.trim().toLowerCase();
    var hits = q
      ? index.filter(function (x) { return ((x.title || '') + ' ' + (x.text || '')).toLowerCase().indexOf(q) >= 0; }).slice(0, 24)
      : index.filter(function (x, i, arr) { return arr.findIndex(function (y) { return y.theme === x.theme; }) === i; });
    results.innerHTML = hits.map(function (x) {
      return '<a href="' + hrefOf(x) + '"><b>' + escapeText(x.title) + '</b><small>' + escapeText((x.text || '').slice(0, 96)) + '…</small></a>';
    }).join('') || '<p>没有匹配结果。可尝试：秩、伴随、初等矩阵、正定、特征值、2022。</p>';
  }
  function escapeText(s) { return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;'); }
  if (dialog && input) {
    var openBtn = document.getElementById('openSearch');
    if (openBtn) openBtn.addEventListener('click', function () { dialog.showModal(); doSearch(); input.focus(); });
    input.addEventListener('input', doSearch);
    dialog.addEventListener('click', function (e) { if (e.target === dialog) dialog.close(); });
    window.addEventListener('keydown', function (e) {
      if ((e.ctrlKey || e.metaKey) && String(e.key).toLowerCase() === 'k') {
        e.preventDefault(); dialog.showModal(); doSearch(); input.focus();
      }
    });
  }

  /* 4. 内容分层与真题年份筛选 */
  var panel = document.getElementById('filterPanel');
  var toggle = document.getElementById('toggleFilters');
  if (toggle && panel) toggle.addEventListener('click', function () { panel.hidden = !panel.hidden; });
  var showExt = document.getElementById('showExtension');
  var onlyCore = document.getElementById('onlyCore');
  var yearSel = document.getElementById('yearFilter');
  function applyFilters() {
    var hideExt = showExt && !showExt.checked;
    Array.prototype.forEach.call(document.querySelectorAll('.extension'), function (n) { n.classList.toggle('lab-hidden', hideExt); });
    Array.prototype.forEach.call(document.querySelectorAll('.kb[data-level="C"]'), function (n) { n.classList.toggle('lab-hidden', hideExt); });
    var core = onlyCore && onlyCore.checked;
    Array.prototype.forEach.call(document.querySelectorAll('.kb'), function (n) {
      n.classList.toggle('lab-hidden', core && Number(n.dataset.star || 0) < 4);
    });
    var y = yearSel ? yearSel.value : 'all';
    Array.prototype.forEach.call(document.querySelectorAll('.exam-card[data-year],.exam-row[data-year]'), function (n) {
      n.classList.toggle('lab-hidden', y !== 'all' && n.dataset.year !== y);
    });
  }
  [showExt, onlyCore, yearSel].forEach(function (n) { if (n) n.addEventListener('change', applyFilters); });
  if (yearSel) {
    var years = {};
    Array.prototype.forEach.call(document.querySelectorAll('.exam-card[data-year],.exam-row[data-year]'), function (n) { years[n.dataset.year] = 1; });
    Object.keys(years).sort().reverse().forEach(function (y) {
      var o = document.createElement('option'); o.value = y; o.textContent = y + ' 年'; yearSel.appendChild(o);
    });
  }
  applyFilters();

  /* 5. 图示缩放 */
  Array.prototype.forEach.call(document.querySelectorAll('.figure'), function (fig) {
    var svg = fig.querySelector('svg');
    if (!svg) return;
    var btn = document.createElement('button');
    btn.className = 'copy-math'; btn.style.position = 'static'; btn.style.opacity = '1';
    btn.textContent = '放大 / 还原'; btn.type = 'button';
    btn.addEventListener('click', function () {
      var zoomed = svg.style.maxWidth === 'none';
      svg.style.maxWidth = zoomed ? '' : 'none';
      svg.style.width = zoomed ? '' : '1100px';
    });
    fig.insertBefore(btn, svg);
  });

  /* 6. 学习进度（本机保存） */
  try {
    var key = 'linalg-progress';
    var store = JSON.parse(localStorage.getItem(key) || '{}');
    store[page] = new Date().toISOString().slice(0, 10);
    localStorage.setItem(key, JSON.stringify(store));
    var done = Object.keys(store).length;
    var label = document.getElementById('localProgress');
    if (label) label.textContent = '已读 ' + done + ' / 7 页（本机保存）';
  } catch (e) { /* 隐私模式下忽略 */ }

  /* 7. 打印、回到顶部 */
  var printBtn = document.getElementById('printPage');
  if (printBtn) printBtn.addEventListener('click', function () { window.print(); });
  var back = document.createElement('button');
  back.className = 'back-top'; back.type = 'button'; back.textContent = '↑'; back.title = '回到顶部';
  back.addEventListener('click', function () { window.scrollTo({ top: 0, behavior: 'smooth' }); });
  document.body.appendChild(back);

  if (document.readyState === 'complete') renderMath();
  else window.addEventListener('load', renderMath);
})();
