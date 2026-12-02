const fs = require("fs");
const path = require("path");

const root = __dirname;
const baseName = process.argv[2] || "02_矩阵及其运算_逆矩阵_伴随矩阵_秩";
const allSources = [
  "00_全局导读",
  "01_主题一_方程组与空间",
  "02_矩阵及其运算_逆矩阵_伴随矩阵_秩",
  "03_主题三_不变量特征方向与结构分解",
  "04_主题四_二次型正交与正定"
];
const source = path.join(root, baseName + ".md");
const output = path.join(root, baseName === "all" ? "线性代数满分手册_四主题版.html" : baseName + ".html");

function escapeHtml(value) {
  return value.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
}

function inline(value) {
  const formulas = [];
  let text = value.replace(/\\\([\s\S]*?\\\)|\$[^$]+\$/g, function (match) {
    const id = formulas.length;
    formulas.push(match);
    return "FORMULA_PLACEHOLDER_" + id;
  });
  text = escapeHtml(text);
  text = text.replace(/\*\*([^*]+)\*\*/g, "<strong>$1</strong>");
  formulas.forEach(function (formula, index) {
    text = text.replace("FORMULA_PLACEHOLDER_" + index, formula);
  });
  return text;
}

function table(lines) {
  const rows = lines.filter(function (line) {
    return line.trim().startsWith("|");
  }).map(function (line) {
    return line.trim().slice(1, -1).split("|").map(function (cell) {
      return cell.trim();
    });
  });
  if (rows.length < 2) return "";
  const head = rows[0].map(function (cell) { return "<th>" + inline(cell) + "</th>"; }).join("");
  const body = rows.slice(2).map(function (row) {
    return "<tr>" + row.map(function (cell) { return "<td>" + inline(cell) + "</td>"; }).join("") + "</tr>";
  }).join("");
  return "<table><thead><tr>" + head + "</tr></thead><tbody>" + body + "</tbody></table>";
}

function render(markdown) {
  const lines = markdown.replace(/\r\n/g, "\n").split("\n");
  const html = [];
  let paragraph = [];
  let list = [];
  let code = [];
  let math = [];
  let inCode = false;
  let inMath = false;

  function flushParagraph() {
    if (paragraph.length) {
      html.push("<p>" + inline(paragraph.join(" ")) + "</p>");
      paragraph = [];
    }
  }
  function flushList() {
    if (list.length) {
      html.push("<ul>" + list.map(function (item) { return "<li>" + inline(item) + "</li>"; }).join("") + "</ul>");
      list = [];
    }
  }
  function flushCode() {
    if (code.length) {
      html.push("<pre><code>" + escapeHtml(code.join("\n")) + "</code></pre>");
      code = [];
    }
  }
  function flushMath() {
    if (math.length) {
      html.push('<div class="display-math">' + math.join("\n") + "</div>");
      math = [];
    }
  }

  for (let index = 0; index < lines.length; index += 1) {
    const line = lines[index];
    if (inCode) {
      if (line.trim() === "~~~") {
        inCode = false;
        flushCode();
      } else {
        code.push(line);
      }
      continue;
    }
    if (inMath) {
      math.push(line);
      if (line.trim() === "\\]") {
        inMath = false;
        flushMath();
      }
      continue;
    }
    if (line.trim() === "~~~") {
      flushParagraph();
      flushList();
      inCode = true;
      continue;
    }
    if (line.trim() === "\\[") {
      flushParagraph();
      flushList();
      inMath = true;
      math.push("\\[");
      continue;
    }
    if (/^\|/.test(line.trim())) {
      flushParagraph();
      flushList();
      const rows = [line];
      while (index + 1 < lines.length && /^\|/.test(lines[index + 1].trim())) {
        index += 1;
        rows.push(lines[index]);
      }
      html.push(table(rows));
      continue;
    }
    const heading = line.match(/^(#{1,3})\s+(.+)$/);
    if (heading) {
      flushParagraph();
      flushList();
      html.push("<h" + heading[1].length + ">" + inline(heading[2]) + "</h" + heading[1].length + ">");
      continue;
    }
    const item = line.match(/^\s*-\s+(.+)$/);
    if (item) {
      flushParagraph();
      list.push(item[1]);
      continue;
    }
    if (!line.trim()) {
      flushParagraph();
      flushList();
      continue;
    }
    paragraph.push(line.trim());
  }
  flushParagraph();
  flushList();
  flushCode();
  flushMath();
  return html.join("\n");
}

const markdown = baseName === "all"
  ? allSources.map(function (name) {
      return fs.readFileSync(path.join(root, name + ".md"), "utf8");
    }).join("\n\n")
  : fs.readFileSync(source, "utf8");
const body = render(markdown);
const style = ":root{--ink:#202a35;--navy:#183953;--teal:#0b7d78;--paper:#fff;--bg:#eef2f5;--line:#d9e2e9}*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:17px/1.95 Georgia,'Songti SC','Noto Serif CJK SC',serif}.book{max-width:860px;margin:0 auto;background:var(--paper);min-height:100vh;padding:58px 74px 100px;box-shadow:0 0 28px #18395312}.eyebrow{color:var(--teal);font:700 13px/1.4 system-ui,sans-serif;letter-spacing:.12em}h1{font-size:34px;line-height:1.3;color:var(--navy);margin:14px 0 18px}h2{font-size:26px;line-height:1.4;color:var(--navy);border-bottom:2px solid var(--teal);padding-bottom:8px;margin:52px 0 18px}h3{font-size:21px;color:var(--navy);margin:34px 0 12px}p{margin:13px 0}strong{color:var(--navy)}.display-math{background:#f7fafb;border:1px solid var(--line);border-left:4px solid var(--teal);padding:15px 18px;margin:20px 0;overflow:auto;text-align:center}table{border-collapse:collapse;width:100%;margin:22px 0;font-family:system-ui,'Microsoft YaHei',sans-serif;font-size:15px}th{background:var(--navy);color:#fff;text-align:left}th,td{border:1px solid var(--line);padding:9px 11px;vertical-align:top}tr:nth-child(even){background:#f7fafb}ul{padding-left:28px}li{margin:6px 0}pre{background:#192b39;color:#e8f0f4;border-radius:8px;padding:16px;overflow:auto;font:14px/1.65 Consolas,monospace}.katex{font-size:1.02em}@media(max-width:680px){body{font-size:16px}.book{padding:34px 20px 70px}h1{font-size:28px}h2{font-size:23px}h3{font-size:19px}}";
const title = baseName === "all" ? "考研数学三·线性代数满分手册｜四主题系统版" : "矩阵及其运算、逆矩阵、伴随矩阵与秩";
const html = "<!doctype html><html lang='zh-CN'><head><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'><title>" + title + "</title><link rel='stylesheet' href='https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.css'><script defer src='https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.js'></script><script defer src='https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/contrib/auto-render.min.js'></script><style>" + style + "</style></head><body><main class='book'><div class='eyebrow'>考研数学三 · 线性代数</div>" + body + "</main><script>window.addEventListener('load',function(){if(window.renderMathInElement){renderMathInElement(document.body,{delimiters:[{left:'\\\\(',right:'\\\\)',display:false},{left:'\\\\[',right:'\\\\]',display:true}],throwOnError:false});}});</script></body></html>";
fs.writeFileSync(output, html, "utf8");
console.log(output);

