"""
Auto-discovering Bilingual HTML Compiler for docs/articles/
===========================================================
Converts Markdown articles and series index files into standalone,
browser-ready HTML pages with MathJax rendering, responsive card layout,
sticky navigation bar, Prev/Next episode links, and interactive quiz boxes.

Usage (from RawProcessor root or anywhere):
    python docs/articles/build_html.py
"""

import html
import json
import os
import re
import sys
import markdown

ARTICLES_DIR = os.path.dirname(os.path.abspath(__file__))


def protect_math(text: str) -> tuple[str, list[tuple[str, str]]]:
    """Replace $$...$$ and $...$ math spans with Markdown-safe placeholders."""
    placeholders: list[tuple[str, str]] = []

    def _sub_double(match: re.Match) -> str:
        token = f"MATHPH{len(placeholders)}END"
        placeholders.append((token, match.group(0)))
        return token

    def _sub_single(match: re.Match) -> str:
        token = f"MATHPH{len(placeholders)}END"
        placeholders.append((token, match.group(0)))
        return token

    out = re.sub(r"\$\$(.*?)\$\$", _sub_double, text, flags=re.DOTALL)
    out = re.sub(r"(?<!\\)\$([^\n$]+?)\$", _sub_single, out)
    return out, placeholders


def restore_math(text: str, placeholders: list[tuple[str, str]]) -> str:
    """Restore protected LaTeX math spans."""
    for token, original in placeholders:
        text = text.replace(token, original)
    return text


def render_markdown_safe(md_text: str) -> str:
    """Render Markdown to HTML while preserving LaTeX math and <details> inner Markdown."""
    details_blocks: list[tuple[str, str]] = []

    def _sub_details(match: re.Match) -> str:
        summary_text = html.escape(match.group(1).strip())
        inner_md = match.group(2).strip()
        protected_inner, inner_math = protect_math(inner_md)
        inner_html = markdown.markdown(
            protected_inner,
            extensions=["fenced_code", "tables", "extra"],
        )
        inner_html = restore_math(inner_html, inner_math)
        rendered_block = (
            f'<details class="quiz-box">\n'
            f'  <summary>{summary_text}</summary>\n'
            f'  <div class="quiz-answer">{inner_html}</div>\n'
            f'</details>'
        )
        token = f"DETAILSPH{len(details_blocks)}END"
        details_blocks.append((token, rendered_block))
        return f"\n{token}\n"

    md_with_details = re.sub(
        r"<details>\s*<summary>(.*?)</summary>(.*?)</details>",
        _sub_details,
        md_text,
        flags=re.DOTALL | re.IGNORECASE,
    )

    protected_md, math_placeholders = protect_math(md_with_details)
    html_body = markdown.markdown(
        protected_md,
        extensions=["fenced_code", "tables", "extra"],
    )
    html_body = restore_math(html_body, math_placeholders)

    for token, block in details_blocks:
        html_body = html_body.replace(f"<p>{token}</p>", block)
        html_body = html_body.replace(token, block)

    return rewrite_internal_md_links(html_body)


def rewrite_internal_md_links(html_text: str) -> str:
    """Rewrite internal .md links to compiled .html destinations."""
    html_text = re.sub(r'href="README\.md"', 'href="index.html"', html_text)
    html_text = re.sub(r'href="README\.en\.md"', 'href="index.en.html"', html_text)
    html_text = re.sub(r'href="(ep[^"]+)\.md"', r'href="\1.html"', html_text)
    return html_text


def extract_title(md_text: str, fallback: str) -> str:
    """Extract the first H1 heading from Markdown text."""
    for line in md_text.splitlines():
        stripped = line.strip()
        if stripped.startswith("# "):
            return stripped[2:].strip()
    return fallback


def _clean_plain_text(text: str) -> str:
    """Convert Markdown inline syntax and common LaTeX tokens into LinkedIn-friendly Unicode text."""
    # Convert LaTeX spans before stripping $ delimiters
    def _latex_to_unicode(s: str) -> str:
        # Strip LaTeX sizing & spacing macros
        s = re.sub(r"\\(?:Bigg|bigg|Big|big|left|right)(?![A-Za-z])", "", s)
        s = re.sub(r"\\[,;:!]", " ", s)
        s = s.replace(r"\#", "#")
        s = re.sub(r"\\(?:text|mathrm)\{([^}]*)\}", r"\1", s)
        s = re.sub(r"\\frac\{([^}]*)\}\{([^}]*)\}", r"\1/\2", s)
        s = re.sub(r"\\sqrt\{([^}]*)\}", r"√(\1)", s)
        # Preserve min_i / max_i spacing before generic subscript stripping
        s = re.sub(r"\\max_\{([^}]+)\}", r"max_\1 ", s)
        s = re.sub(r"\\min_\{([^}]+)\}", r"min_\1 ", s)
        s = re.sub(r"\\max_([A-Za-z0-9])", r"max_\1 ", s)
        s = re.sub(r"\\min_([A-Za-z0-9])", r"min_\1 ", s)
        s = re.sub(r"\\(max|min)(?![A-Za-z])", r"\1", s)
        # Arrows, relations & common optics/math symbols
        s = re.sub(r"\\(?:rightarrow|to)(?![A-Za-z])", " → ", s)
        s = re.sub(r"\\Rightarrow(?![A-Za-z])", " ⇒ ", s)
        s = re.sub(r"\\leftarrow(?![A-Za-z])", " ← ", s)
        s = re.sub(r"\\leftrightarrow(?![A-Za-z])", " ↔ ", s)
        s = re.sub(r"\\propto(?![A-Za-z])", " ∝ ", s)
        s = re.sub(r"\\pm(?![A-Za-z])", "±", s)
        s = re.sub(r"\\geq?(?![A-Za-z])", " ≥ ", s)
        s = re.sub(r"\\leq?(?![A-Za-z])", " ≤ ", s)
        s = re.sub(r"\\neq(?![A-Za-z])", " ≠ ", s)
        s = re.sub(r"\\approx(?![A-Za-z])", " ≈ ", s)
        s = re.sub(r"\\times(?![A-Za-z])", "×", s)
        s = re.sub(r"\\cdot(?![A-Za-z])", "·", s)
        s = re.sub(r"\\infty(?![A-Za-z])", "∞", s)
        s = re.sub(r"\\sum(?![A-Za-z])", "Σ", s)
        s = re.sub(r"\\Delta(?![A-Za-z])", "Δ", s)
        s = re.sub(r"\\alpha(?![A-Za-z])", "α", s)
        s = re.sub(r"\\beta(?![A-Za-z])", "β", s)
        s = re.sub(r"\\gamma(?![A-Za-z])", "γ", s)
        s = re.sub(r"\\pi(?![A-Za-z])", "π", s)
        s = re.sub(r"\\theta(?![A-Za-z])", "θ", s)
        s = re.sub(r"\\rho(?![A-Za-z])", "ρ", s)
        s = re.sub(r"\\lambda(?![A-Za-z])", "λ", s)
        s = re.sub(r"\\sigma(?![A-Za-z])", "σ", s)
        s = re.sub(r"\\mu(?![A-Za-z])", "µ", s)
        s = re.sub(r"\\phi(?![A-Za-z])", "φ", s)
        s = re.sub(r"\\omega(?![A-Za-z])", "ω", s)
        s = re.sub(r"\\c?dots(?![A-Za-z])", "...", s)
        s = s.replace(r"^\circ", "°").replace(r"\circ", "°")
        s = s.replace(r"\cos", "cos").replace(r"\sin", "sin")
        # Subscripts: preserve underscore for multi-part comma subscripts and min_i/max_i
        s = re.sub(r"_\{([^}]+)\}", lambda m: f"_{m.group(1)}" if "," in m.group(1) else m.group(1), s)
        s = re.sub(r"(?<!min)(?<!max)_([A-Za-z0-9])", r"\1", s)
        s = s.replace("^{-1}", "⁻¹")
        s = s.replace("^4", "⁴").replace("^{4}", "⁴")
        s = s.replace("^3", "³").replace("^{3}", "³")
        s = s.replace("^2", "²").replace("^{2}", "²")
        s = re.sub(r"\(\s+", "(", s)
        s = re.sub(r"\s+\)", ")", s)
        s = re.sub(r"\s{2,}", " ", s)
        return s.strip()

    text = re.sub(r"\$\$(.*?)\$\$", lambda m: _latex_to_unicode(m.group(1)), text, flags=re.DOTALL)
    text = re.sub(r"(?<!\\)\$([^\n$]+?)\$", lambda m: _latex_to_unicode(m.group(1)), text)

    # Strip Markdown links -> label
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    # Strip bold / italic / inline code markers
    text = re.sub(r"\*\*(.+?)\*\*", r"\1", text)
    text = re.sub(r"(?<!\*)\*([^*\n]+?)\*(?!\*)", r"\1", text)
    text = text.replace("`", "")
    return text


def markdown_to_linkedin(md_text: str, lang: str) -> tuple[str, str]:
    """Generate clean (post_text, comment_text) for LinkedIn from an episode's Markdown."""
    comment_text = ""
    details_match = re.search(
        r"<details>\s*<summary>.*?</summary>(.*?)</details>",
        md_text,
        flags=re.DOTALL | re.IGNORECASE,
    )
    if details_match:
        raw_answer = details_match.group(1).strip()
        cleaned_answer = _clean_plain_text(raw_answer)
        cleaned_answer = re.sub(r"\n{3,}", "\n\n", cleaned_answer).strip()
        prefix = "💡 Answer: " if lang == "en" else "💡 答案："
        comment_text = f"{prefix}{cleaned_answer}"
        md_text = re.sub(
            r"<details>\s*<summary>.*?</summary>.*?</details>",
            "",
            md_text,
            flags=re.DOTALL | re.IGNORECASE,
        )

    lines = []
    for line in md_text.splitlines():
        s = line.strip()
        # Drop cross-link navigation lines and embedded images
        if re.match(r"^!\[.*?\]\(.*?\)$", s):
            continue
        if re.match(r"^\[[^\]]+\]\([^)]+\.md\)(\s*[·|]\s*\[[^\]]+\]\([^)]+\.md\))*$", s):
            continue
        # Strip heading markers
        if s.startswith("#"):
            s = re.sub(r"^#+\s*", "", s)
        # Replace unordered bullet '- ' with '▪ '
        elif s.startswith("- "):
            s = "▪ " + s[2:]
        lines.append(s)

    post_text = _clean_plain_text("\n".join(lines))
    post_text = re.sub(r"\n{3,}", "\n\n", post_text).strip()

    if comment_text:
        hint = "(Answer in the first comment 👇)" if lang == "en" else "（答案放在第一則留言 👇）"
        post_text = f"{post_text}\n\n{hint}"

    hashtags = "#Optics #ImageQuality #ISP #CameraEngineering"
    post_text = f"{post_text}\n\n{hashtags}"
    return post_text, comment_text


def episode_number(filename: str) -> int:
    """Extract numeric episode index for sorting."""
    m = re.match(r"^ep(\d+)", filename, re.IGNORECASE)
    return int(m.group(1)) if m else 9999


def build_nav_html(
    lang: str,
    is_index: bool,
    paired_html: str | None,
    prev_page: tuple[str, str] | None,
    next_page: tuple[str, str] | None,
    has_linkedin_post: bool = False,
    has_linkedin_comment: bool = False,
) -> str:
    """Build sticky top navigation bar HTML."""
    index_href = "index.en.html" if lang == "en" else "index.html"
    index_label = "Series Index" if lang == "en" else "系列目錄"
    lang_label = "繁體中文" if lang == "en" else "English"
    copy_post_label = "Copy LinkedIn Post" if lang == "en" else "複製 LinkedIn 貼文"
    copy_comment_label = "Copy Quiz Answer" if lang == "en" else "複製留言答案"

    left_links = [f'<a class="nav-brand" href="{index_href}">{index_label}</a>']
    if not is_index:
        if prev_page:
            left_links.append(f'<a class="nav-btn" href="{prev_page[0]}">&larr; {html.escape(prev_page[1])}</a>')
        if next_page:
            left_links.append(f'<a class="nav-btn" href="{next_page[0]}">{html.escape(next_page[1])} &rarr;</a>')

    right_items = []
    if not is_index and has_linkedin_post:
        right_items.append(
            f'<button type="button" class="copy-btn" data-copy-target="post" '
            f'data-default-label="{copy_post_label}">{copy_post_label}</button>'
        )
        if has_linkedin_comment:
            right_items.append(
                f'<button type="button" class="copy-btn copy-btn-secondary" data-copy-target="comment" '
                f'data-default-label="{copy_comment_label}">{copy_comment_label}</button>'
            )
    if paired_html:
        right_items.append(f'<a class="lang-pill" href="{paired_html}">{lang_label}</a>')

    return (
        '<nav class="top-nav">\n'
        '  <div class="nav-inner">\n'
        f'    <div class="nav-left">{"".join(left_links)}</div>\n'
        f'    <div class="nav-right">{"".join(right_items)}</div>\n'
        '  </div>\n'
        '</nav>'
    )


def render_page_html(
    title: str,
    lang: str,
    nav_html: str,
    body_html: str,
    linkedin_payload: dict[str, str] | None = None,
    is_index: bool = False,
) -> str:
    """Wrap rendered body HTML into a responsive browser-ready document."""
    html_lang = "en" if lang == "en" else "zh-Hant"
    escaped_title = html.escape(title)
    copied_label = "Copied ✓" if lang == "en" else "已複製 ✓"
    body_class_attr = ' class="is-index"' if is_index else ""

    linkedin_block = ""
    if linkedin_payload:
        safe_json = json.dumps(linkedin_payload, ensure_ascii=False).replace("</", "<\\/")
        linkedin_block = f"""
<script type="application/json" id="linkedin-data">{safe_json}</script>
<script>
(function() {{
  var dataEl = document.getElementById("linkedin-data");
  if (!dataEl) return;
  var payload = JSON.parse(dataEl.textContent);

  function fallbackCopy(text) {{
    var ta = document.createElement("textarea");
    ta.value = text;
    ta.setAttribute("readonly", "");
    ta.style.position = "fixed";
    ta.style.top = "-9999px";
    ta.style.left = "-9999px";
    document.body.appendChild(ta);
    ta.select();
    var ok = false;
    try {{ ok = document.execCommand("copy"); }} catch (e) {{ ok = false; }}
    document.body.removeChild(ta);
    return ok;
  }}

  function copyText(text, btn) {{
    var done = function() {{
      var orig = btn.getAttribute("data-default-label");
      btn.textContent = "{copied_label}";
      btn.classList.add("copied");
      setTimeout(function() {{
        btn.textContent = orig;
        btn.classList.remove("copied");
      }}, 1800);
    }};
    if (navigator.clipboard && navigator.clipboard.writeText) {{
      navigator.clipboard.writeText(text).then(done).catch(function() {{
        if (fallbackCopy(text)) done();
      }});
    }} else if (fallbackCopy(text)) {{
      done();
    }}
  }}

  var isAuthor = location.protocol === "file:" || location.search.indexOf("author=1") !== -1;
  document.querySelectorAll(".copy-btn").forEach(function(btn) {{
    if (isAuthor) btn.style.display = "inline-block";
    btn.addEventListener("click", function() {{
      var key = btn.getAttribute("data-copy-target");
      if (payload[key]) copyText(payload[key], btn);
    }});
  }});
}})();
</script>"""

    index_filter_block = ""
    if is_index:
        all_label = "All" if lang == "en" else "全部"
        aria_label = "Filter by category" if lang == "en" else "依分類篩選"
        index_filter_block = """
<script>
(function() {
  var table = document.querySelector("main.container table");
  if (!table) return;

  var wrap = document.createElement("div");
  wrap.className = "table-wrap";
  table.parentNode.insertBefore(wrap, table);
  wrap.appendChild(table);

  var headers = table.querySelectorAll("thead th");
  var catColIdx = 1;
  for (var i = 0; i < headers.length; i++) {
    var hText = headers[i].textContent.trim();
    if (hText === "分類" || hText === "Category") {
      catColIdx = i;
      break;
    }
  }

  var rows = Array.prototype.slice.call(table.querySelectorAll("tbody tr"));
  var categories = [];
  var counts = {};
  var colorMap = {};

  rows.forEach(function(row) {
    var cells = row.querySelectorAll("td");
    if (cells.length <= catColIdx) return;
    var catCell = cells[catColIdx];
    var cat = catCell.textContent.trim();
    if (!cat) return;

    if (!Object.prototype.hasOwnProperty.call(counts, cat)) {
      counts[cat] = 0;
      colorMap[cat] = categories.length % 5;
      categories.push(cat);
    }
    counts[cat] += 1;
    row.dataset.category = cat;

    var badge = document.createElement("span");
    badge.className = "cat-badge cat-c" + colorMap[cat];
    badge.textContent = cat;
    catCell.textContent = "";
    catCell.appendChild(badge);
  });

  if (categories.length === 0) return;

  var bar = document.createElement("div");
  bar.className = "filter-bar";
  bar.setAttribute("role", "toolbar");
  bar.setAttribute("aria-label", __ARIA_LABEL__);

  function makePill(label, count, value) {
    var btn = document.createElement("button");
    btn.type = "button";
    btn.className = "filter-pill";
    btn.dataset.filter = value;
    btn.appendChild(document.createTextNode(label + " "));
    var cnt = document.createElement("span");
    cnt.className = "filter-count";
    cnt.textContent = "(" + count + ")";
    btn.appendChild(cnt);
    return btn;
  }

  var pills = [];
  var allPill = makePill(__ALL_LABEL__, rows.length, "__all__");
  bar.appendChild(allPill);
  pills.push(allPill);

  categories.forEach(function(cat) {
    var pill = makePill(cat, counts[cat], cat);
    bar.appendChild(pill);
    pills.push(pill);
  });

  wrap.parentNode.insertBefore(bar, wrap);

  function applyFilter(selected) {
    pills.forEach(function(pill) {
      var active = pill.dataset.filter === selected;
      pill.classList.toggle("active", active);
      pill.setAttribute("aria-pressed", active ? "true" : "false");
    });

    var visibleIdx = 0;
    rows.forEach(function(row) {
      var match = selected === "__all__" || row.dataset.category === selected;
      row.classList.toggle("row-hidden", !match);
      row.classList.remove("row-even");
      if (match) {
        if (visibleIdx % 2 === 1) row.classList.add("row-even");
        visibleIdx += 1;
      }
    });
  }

  pills.forEach(function(pill) {
    pill.addEventListener("click", function() {
      applyFilter(pill.dataset.filter);
    });
  });

  applyFilter("__all__");
})();
</script>"""
        index_filter_block = (
            index_filter_block
            .replace("__ALL_LABEL__", json.dumps(all_label, ensure_ascii=False))
            .replace("__ARIA_LABEL__", json.dumps(aria_label, ensure_ascii=False))
        )
    return f"""<!DOCTYPE html>
<html lang="{html_lang}">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{escaped_title}</title>
  <script>
    window.MathJax = {{
      tex: {{
        inlineMath: [['$', '$'], ['\\\\(', '\\\\)']],
        displayMath: [['$$', '$$'], ['\\\\[', '\\\\]']],
        processEscapes: true
      }}
    }};
  </script>
  <script id="MathJax-script" async src="https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-svg.js"></script>
  <style>
    :root {{
      --bg: #f6f8fa;
      --card: #ffffff;
      --text: #1f2328;
      --muted: #59636e;
      --accent: #0969da;
      --accent-soft: #eef5ff;
      --border: #d0d7de;
      --code-bg: #f3f4f6;
    }}
    * {{ box-sizing: border-box; }}
    body {{
      margin: 0;
      padding: 0;
      background: var(--bg);
      color: var(--text);
      font-family: "Segoe UI", "Microsoft JhengHei", -apple-system, BlinkMacSystemFont, system-ui, sans-serif;
      line-height: 1.72;
      font-size: 16px;
    }}
    .top-nav {{
      position: sticky;
      top: 0;
      z-index: 100;
      background: rgba(255, 255, 255, 0.94);
      backdrop-filter: blur(8px);
      border-bottom: 1px solid var(--border);
    }}
    .nav-inner {{
      max-width: 840px;
      margin: 0 auto;
      padding: 10px 20px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 12px;
    }}
    .nav-left {{
      display: flex;
      align-items: center;
      flex-wrap: wrap;
      gap: 10px;
    }}
    .nav-brand {{
      font-weight: 700;
      color: var(--text);
      text-decoration: none;
      padding: 4px 10px;
      border-radius: 6px;
      background: var(--code-bg);
    }}
    .nav-brand:hover {{ background: #e5e7eb; }}
    .nav-btn {{
      font-size: 0.9em;
      color: var(--accent);
      text-decoration: none;
      padding: 4px 8px;
      border-radius: 6px;
    }}
    .nav-btn:hover {{ background: var(--accent-soft); }}
    .nav-right {{
      display: flex;
      align-items: center;
      flex-wrap: wrap;
      gap: 8px;
    }}
    .copy-btn {{
      display: none;
      font-family: inherit;
      font-size: 0.82em;
      font-weight: 600;
      color: #ffffff;
      background: #0a66c2;
      border: 1px solid #0a66c2;
      padding: 4px 11px;
      border-radius: 999px;
      cursor: pointer;
      white-space: nowrap;
    }}
    .copy-btn:hover {{ background: #004182; border-color: #004182; }}
    .copy-btn-secondary {{
      color: #0a66c2;
      background: #ffffff;
    }}
    .copy-btn-secondary:hover {{ background: var(--accent-soft); color: #004182; }}
    .copy-btn.copied {{
      background: #1a7f37;
      border-color: #1a7f37;
      color: #ffffff;
    }}
    .lang-pill {{
      font-size: 0.85em;
      font-weight: 600;
      color: var(--accent);
      text-decoration: none;
      border: 1px solid var(--accent);
      padding: 4px 12px;
      border-radius: 999px;
      white-space: nowrap;
    }}
    .lang-pill:hover {{
      background: var(--accent);
      color: #ffffff;
    }}
    .container {{
      max-width: 840px;
      margin: 28px auto 48px;
      background: var(--card);
      border: 1px solid var(--border);
      border-radius: 12px;
      padding: 36px 44px;
      box-shadow: 0 2px 10px rgba(15, 23, 42, 0.04);
    }}
    h1 {{
      font-size: 1.75em;
      line-height: 1.3;
      margin-top: 0;
      margin-bottom: 0.5em;
      padding-bottom: 0.35em;
      border-bottom: 1px solid var(--border);
    }}
    h2 {{
      font-size: 1.25em;
      margin-top: 1.6em;
      margin-bottom: 0.55em;
      color: #0f172a;
    }}
    h3 {{
      font-size: 1.06em;
      margin-top: 1.35em;
      margin-bottom: 0.45em;
      padding-left: 10px;
      border-left: 3px solid var(--accent);
      color: #0f172a;
    }}
    a {{ color: var(--accent); text-decoration: none; }}
    a:hover {{ text-decoration: underline; }}
    p {{ margin: 0.75em 0; }}
    img {{
      display: block;
      max-width: 100%;
      height: auto;
      margin: 1.25em auto;
      border-radius: 8px;
      border: 1px solid var(--border);
      box-shadow: 0 4px 12px rgba(15, 23, 42, 0.06);
    }}
    code {{
      font-family: Consolas, "Cascadia Code", monospace;
      font-size: 0.9em;
      background: var(--code-bg);
      padding: 2px 6px;
      border-radius: 4px;
    }}
    blockquote {{
      margin: 1em 0;
      padding: 8px 16px;
      border-left: 4px solid var(--accent);
      background: var(--accent-soft);
      color: var(--text);
      border-radius: 0 6px 6px 0;
    }}
    blockquote p {{ margin: 0.25em 0; }}
    table {{
      width: 100%;
      border-collapse: collapse;
      margin: 1.2em 0;
      font-size: 0.94em;
    }}
    th, td {{
      border: 1px solid var(--border);
      padding: 9px 12px;
      text-align: left;
    }}
    th {{
      background: var(--bg);
      font-weight: 600;
    }}
    tr:nth-child(even) td {{ background: #fafbfc; }}
    details.quiz-box {{
      margin-top: 1em;
      border: 1px solid #bfdbfe;
      border-left: 4px solid var(--accent);
      border-radius: 8px;
      background: #f8fbff;
      padding: 10px 16px;
    }}
    details.quiz-box summary {{
      cursor: pointer;
      font-weight: 600;
      color: var(--accent);
      user-select: none;
    }}
    details.quiz-box[open] summary {{
      margin-bottom: 8px;
      padding-bottom: 6px;
      border-bottom: 1px dashed #bfdbfe;
    }}
    .quiz-answer p {{ margin: 0.4em 0; }}
    .is-index .nav-inner,
    .is-index .container {{
      max-width: 960px;
    }}
    .table-wrap {{
      width: 100%;
      overflow-x: auto;
    }}
    .filter-bar {{
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      gap: 8px;
      margin: 1em 0 0.85em;
    }}
    .filter-pill {{
      font-family: inherit;
      font-size: 0.86em;
      font-weight: 600;
      color: var(--text);
      background: #ffffff;
      border: 1px solid var(--border);
      padding: 5px 13px;
      border-radius: 999px;
      cursor: pointer;
      transition: background 0.15s ease, border-color 0.15s ease, color 0.15s ease;
    }}
    .filter-pill:hover {{
      background: var(--accent-soft);
      border-color: var(--accent);
      color: var(--accent);
    }}
    .filter-pill.active {{
      background: var(--accent);
      border-color: var(--accent);
      color: #ffffff;
    }}
    .filter-count {{
      font-weight: 500;
      opacity: 0.78;
      margin-left: 4px;
      font-size: 0.92em;
    }}
    .cat-badge {{
      display: inline-block;
      padding: 2px 9px;
      border-radius: 999px;
      font-size: 0.84em;
      font-weight: 600;
      white-space: nowrap;
    }}
    .cat-c0 {{ background: #e8f1ff; color: #1d4ed8; }}
    .cat-c1 {{ background: #e6f7f1; color: #0f766e; }}
    .cat-c2 {{ background: #f3ecff; color: #6d28d9; }}
    .cat-c3 {{ background: #fef3c7; color: #b45309; }}
    .cat-c4 {{ background: #ffe4e6; color: #be123c; }}
    .is-index table th:nth-child(1),
    .is-index table td:nth-child(1),
    .is-index table th:nth-child(2),
    .is-index table td:nth-child(2),
    .is-index table th:nth-child(5),
    .is-index table td:nth-child(5) {{
      white-space: nowrap;
      text-align: center;
    }}
    .is-index tbody tr:nth-child(even) td {{ background: transparent; }}
    .is-index tbody tr.row-even td {{ background: #fafbfc; }}
    .is-index tbody tr:hover td {{ background: #f3f7fc; }}
    .is-index tbody tr.row-hidden {{ display: none; }}
    @media (max-width: 680px) {{
      .container {{
        margin: 0;
        border-radius: 0;
        border-left: none;
        border-right: none;
        padding: 22px 18px;
      }}
    }}
    @media print {{
      .top-nav, .filter-bar {{ display: none; }}
      body {{ background: #ffffff; }}
      .container {{
        margin: 0;
        border: none;
        box-shadow: none;
        padding: 0;
      }}
    }}
  </style>
</head>
<body{body_class_attr}>
{nav_html}
<main class="container">
{body_html}
</main>{linkedin_block}{index_filter_block}
</body>
</html>
"""


def main() -> int:
    all_mds = sorted(f for f in os.listdir(ARTICLES_DIR) if f.endswith(".md"))

    pages = []
    episodes_by_lang: dict[str, list[dict]] = {"zh": [], "en": []}

    for fname in all_mds:
        fpath = os.path.join(ARTICLES_DIR, fname)
        with open(fpath, "r", encoding="utf-8") as f:
            md_text = f.read()

        if fname == "README.md":
            lang = "zh"
            out_name = "index.html"
            paired = "index.en.html" if "README.en.md" in all_mds else None
            is_index = True
        elif fname == "README.en.md":
            lang = "en"
            out_name = "index.en.html"
            paired = "index.html" if "README.md" in all_mds else None
            is_index = True
        elif fname.startswith("ep") and fname.endswith(".en.md"):
            lang = "en"
            out_name = fname[:-3] + ".html"
            zh_partner = fname[:-6] + ".md"
            paired = (zh_partner[:-3] + ".html") if zh_partner in all_mds else None
            is_index = False
        elif fname.startswith("ep"):
            lang = "zh"
            out_name = fname[:-3] + ".html"
            en_partner = fname[:-3] + ".en.md"
            paired = (en_partner[:-3] + ".html") if en_partner in all_mds else None
            is_index = False
        else:
            continue

        title = extract_title(md_text, out_name)
        entry = {
            "src": fname,
            "out": out_name,
            "lang": lang,
            "paired": paired,
            "is_index": is_index,
            "title": title,
            "md": md_text,
            "ep_num": episode_number(fname),
        }
        pages.append(entry)
        if not is_index:
            episodes_by_lang[lang].append(entry)

    for lang in ("zh", "en"):
        episodes_by_lang[lang].sort(key=lambda e: e["ep_num"])

    compiled = []
    for entry in pages:
        prev_page = None
        next_page = None
        if not entry["is_index"]:
            ep_list = episodes_by_lang[entry["lang"]]
            idx = ep_list.index(entry)
            if idx > 0:
                p = ep_list[idx - 1]
                prev_page = (p["out"], f"Ep.{p['ep_num']:02d}")
            if idx + 1 < len(ep_list):
                n = ep_list[idx + 1]
                next_page = (n["out"], f"Ep.{n['ep_num']:02d}")

        body_html = render_markdown_safe(entry["md"])
        linkedin_payload = None
        if not entry["is_index"]:
            post_text, comment_text = markdown_to_linkedin(entry["md"], entry["lang"])
            linkedin_payload = {"post": post_text, "comment": comment_text}

        nav_html = build_nav_html(
            lang=entry["lang"],
            is_index=entry["is_index"],
            paired_html=entry["paired"],
            prev_page=prev_page,
            next_page=next_page,
            has_linkedin_post=bool(linkedin_payload and linkedin_payload["post"]),
            has_linkedin_comment=bool(linkedin_payload and linkedin_payload["comment"]),
        )
        full_html = render_page_html(
            entry["title"],
            entry["lang"],
            nav_html,
            body_html,
            linkedin_payload=linkedin_payload,
            is_index=entry["is_index"],
        )

        out_path = os.path.join(ARTICLES_DIR, entry["out"])
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(full_html)
        compiled.append((entry["src"], entry["out"], len(full_html)))

    print(f"Compiled {len(compiled)} HTML files in {ARTICLES_DIR}:")
    for src, out, size in compiled:
        print(f"  {src:28s} -> {out:28s} ({size} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
