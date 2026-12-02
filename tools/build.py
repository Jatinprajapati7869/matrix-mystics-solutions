#!/usr/bin/env python3
"""Generates the static site from tools/content/*.py. Output is committed; no build step is needed to host."""
import os, re, json, html, sys, importlib
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'tools', 'content'))
ORIG = json.load(open(os.path.join(ROOT, 'tools', 'original_questions.json')))
SOURCE_URL = "https://sudarshansudarshan.github.io/codershigh/matrixmystics/"
LETTERS = "ABCD"

def md(text):
    """Tiny markdown: paragraphs, '- ' bullets, **bold**, `code`. Math is left untouched for KaTeX."""
    out = []
    for block in re.split(r'\n\s*\n', text.strip()):
        lines = [l for l in block.strip().split('\n')]
        if all(l.strip().startswith('- ') for l in lines):
            out.append('<ul>' + ''.join(f'<li>{inline(l.strip()[2:])}</li>' for l in lines) + '</ul>')
        else:
            # allow a lead paragraph followed by bullets inside one block
            para, items = [], []
            for l in lines:
                (items if l.strip().startswith('- ') else para).append(l.strip())
            if para: out.append('<p>' + inline(' '.join(para)) + '</p>')
            if items: out.append('<ul>' + ''.join(f'<li>{inline(i[2:])}</li>' for i in items) + '</ul>')
    return '\n'.join(out)

def inline(s):
    s = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', s)
    s = re.sub(r'`([^`]+)`', lambda m: '<code>' + html.escape(m.group(1)) + '</code>', s)
    return s

def plain(s):
    s = re.sub(r'<[^>]+>', ' ', s)
    s = re.sub(r'\\\(|\\\)|\\\[|\\\]', ' ', s)
    s = re.sub(r'\\[a-zA-Z]+', ' ', s)
    s = re.sub(r'[{}^_*`]', ' ', s)
    return re.sub(r'\s+', ' ', html.unescape(s)).strip()

import hashlib
def perm_for(key):
    h = int(hashlib.sha256(key.encode()).hexdigest(), 16)
    p = [0, 1, 2, 3]
    for k in range(3, 0, -1):  # deterministic Fisher-Yates
        j = h % (k + 1); h //= (k + 1); p[k], p[j] = p[j], p[k]
    return p  # new position i shows old option p[i]
def shuffle_q(q):
    m = dict(q['mcq']); p = perm_for(q['id'] + 'c')
    m['options'] = [q['mcq']['options'][k] for k in p]; m['answer'] = p.index(q['mcq']['answer'])
    q['wrong'] = [q['wrong'][k] for k in p]; q['mcq'] = m
    pr = dict(q['practice']); p = perm_for(q['id'] + 'p')
    pr['options'] = [q['practice']['options'][k] for k in p]; pr['answer'] = p.index(q['practice']['answer'])
    pr['explain'] = re.sub(r'\[\[([A-D])\]\]', lambda mm: LETTERS[p.index(LETTERS.index(mm.group(1)))], pr['explain'])
    q['practice'] = pr
MODULES = []
for n in range(1, 7):
    m = importlib.import_module(f'm{n}')
    mod = dict(m.MODULE); mod['questions'] = []
    assert len(m.QUESTIONS) == len(ORIG[str(n)]), (n, len(m.QUESTIONS), len(ORIG[str(n)]))
    for i, q in enumerate(m.QUESTIONS):
        q = dict(q); q['n'] = i + 1; q['mod'] = n
        q['id'] = f'm{n}-q{i+1:02d}'
        q['original'] = ORIG[str(n)][i]
        shuffle_q(q)
        mod['questions'].append(q)
    MODULES.append(mod)
ALLQ = [q for m in MODULES for q in m['questions']]

def page(title, body, depth, active=None, toc=None, desc="Beginner-friendly worked answers for every Matrix Mystics module."):
    p = '../' * depth
    nav = []
    for m in MODULES:
        open_ = ' open' if active and active.startswith(f"m{m['num']}") else ''
        items = ''.join(
            f'<li><a href="{p}q/{q["id"]}.html" data-qid="{q["id"]}" class="navq{" current" if active == q["id"] else ""}">'
            f'<span class="tick" aria-hidden="true"></span><span class="qn">Q{q["n"]}</span> {plain(q["title"])}</a></li>'
            for q in m['questions'])
        cur = ' current' if active == f"m{m['num']}" else ''
        nav.append(f'<details class="navmod"{open_}><summary><span class="modnum">{m["num"]}</span><span>{html.escape(m["title"])}</span>'
                   f'<span class="modprog" data-mod="{m["num"]}"></span></summary>'
                   f'<a class="navoverview{cur}" href="{p}modules/m{m["num"]}.html">Primer &amp; cheat sheet</a><ul>{items}</ul></details>')
    tocs = ''
    if toc:
        tocs = '<aside class="toc" aria-label="On this page"><div class="toc-title">On this page</div><ol>' + ''.join(
            f'<li><a href="#{a}">{t}</a></li>' for a, t in toc) + '</ol></aside>'
    return f'''<!DOCTYPE html>
<html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)} · Matrix Mystics Solutions</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 32 32%22%3E%3Crect width=%2232%22 height=%2232%22 rx=%228%22 fill=%22%232f5bd3%22/%3E%3Ctext x=%2216%22 y=%2222%22 font-size=%2216%22 text-anchor=%22middle%22 fill=%22white%22 font-family=%22monospace%22%3E[ ]%3C/text%3E%3C/svg%3E">
<script>(function(){{try{{var t=localStorage.getItem('mm-theme');if(!t)t=matchMedia('(prefers-color-scheme: dark)').matches?'dark':'light';document.documentElement.dataset.theme=t;}}catch(e){{}}}})();</script>
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.css" crossorigin="anonymous">
<link rel="stylesheet" href="{p}assets/style.css">
<script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.js" crossorigin="anonymous"></script>
<script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/contrib/auto-render.min.js" crossorigin="anonymous"></script>
<script defer src="{p}assets/search-index.js"></script>
<script defer src="{p}assets/app.js"></script>
</head>
<body data-root="{p}" data-page="{active or 'home'}">
<a class="skip" href="#main">Skip to content</a>
<header class="topbar">
  <button class="iconbtn menu" aria-label="Open menu" aria-expanded="false" aria-controls="sidebar">☰</button>
  <a class="brand" href="{p}index.html"><span class="logo" aria-hidden="true">[ ]</span> Matrix Mystics <span class="brand-sub">Solutions</span></a>
  <div class="search"><input id="search" type="search" placeholder="Search questions…  ( / )" autocomplete="off" aria-label="Search questions"><div id="results" class="results" role="listbox" hidden></div></div>
  <button class="iconbtn theme" aria-label="Toggle dark mode" title="Toggle dark mode">◐</button>
</header>
<div class="layout">
<nav id="sidebar" class="sidebar" aria-label="Modules">
  <div class="progress-card"><div class="progress-label"><span>Your progress</span><span id="prog-text">0 / {len(ALLQ)}</span></div><div class="bar"><span id="prog-bar"></span></div></div>
  <a class="navhome{' current' if active is None else ''}" href="{p}index.html">Home</a>
  {''.join(nav)}
  <a class="navhome" href="{SOURCE_URL}" target="_blank" rel="noopener">Original course page ↗</a>
</nav>
<main id="main" class="main">
{body}
</main>
{tocs}
</div>
</body></html>
'''

def mcq_block(mcq, name, reveal_answer=True):
    opts = ''.join(f'<li><button class="opt" data-correct="{str(i == mcq["answer"]).lower()}"><span class="letter">{LETTERS[i]}</span><span>{o}</span></button></li>' for i, o in enumerate(mcq['options']))
    return f'<div class="mcq" data-name="{name}"><ol class="opts">{opts}</ol><p class="mcq-feedback" aria-live="polite"></p></div>'

def question_page(q, prev, nxt, mod):
    sec = []
    toc = [('s1','1 · Question'),('s2','2 · Concept'),('s3','3 · Theory'),('s4','4 · Solve it'),('s5','5 · Every option'),('s6','6 · Variations'),('s7','7 · Practice'),('s8','8 · Recap')]
    img = ''
    note = f'<div class="callout warn"><strong>Note on the question.</strong> {q["note"]}</div>' if q.get('note') else ''
    sec.append(f'''<section id="s1"><h2><span class="step">1</span> Read the question</h2>
<div class="card original"><div class="eyebrow">Original question · Module {q["mod"]}, Q{q["n"]}</div>{q["original"]}</div>
<p class="muted small">The course question is open-ended. To practise in exam style, here it is as a multiple-choice check. Pick an option to see if you're right.</p>
<div class="card"><p class="stem"><strong>Quick check:</strong> {q["mcq"]["stem"]}</p>{mcq_block(q["mcq"], q["id"]+"-check")}</div>{note}</section>''')
    sec.append(f'<section id="s2"><h2><span class="step">2</span> What concept is this?</h2><div class="callout concept">{q["concept"]}</div></section>')
    sec.append(f'<section id="s3"><h2><span class="step">3</span> Theory from the basics</h2><div class="prose">{md(q["theory"])}</div></section>')
    steps = ''.join(f'<li><div class="do">{s}</div><div class="why"><span>Why:</span> {w}</div></li>' if w else f'<li><div class="do">{s}</div></li>' for s, w in q['steps'])
    sec.append(f'''<section id="s4"><h2><span class="step">4</span> Solve it with me</h2>
<div class="callout try"><strong>Try it first.</strong> {q["try_"]}</div>
<details class="reveal"><summary>Stuck? Show a small hint</summary><div>{q["hint"]}</div></details>
<details class="reveal big"><summary>Show the full step-by-step solution</summary><ol class="steps">{steps}</ol></details></section>''')
    wrongs = ''
    for i, o in enumerate(q['mcq']['options']):
        if i == q['mcq']['answer']:
            wrongs += f'<li class="right"><span class="letter">{LETTERS[i]}</span><div><div class="optt">{o}</div><div><strong>Correct.</strong> {q["why"]}</div></div></li>'
        else:
            wrongs += f'<li class="wrong"><span class="letter">{LETTERS[i]}</span><div><div class="optt">{o}</div><div><strong>Wrong.</strong> {q["wrong"][i]}</div></div></li>'
    sec.append(f'''<section id="s5"><h2><span class="step">5</span> Why each option is right or wrong</h2>
<details class="reveal big"><summary>Show the answer and every option explained</summary><ul class="optexp">{wrongs}</ul>
<div class="callout trap"><strong>Common trap:</strong> {q["trap"]}</div></details></section>''')
    vars_ = ''.join(f'<li><div class="vq">{v}</div><div class="va"><span>How the approach changes:</span> {a}</div></li>' for v, a in q['variations'])
    sec.append(f'<section id="s6"><h2><span class="step">6</span> How an exam could twist this</h2><ol class="variations">{vars_}</ol></section>')
    pr = q['practice']
    sec.append(f'''<section id="s7"><h2><span class="step">7</span> Your turn: one practice problem</h2>
<div class="card"><p class="stem">{pr["q"]}</p>{mcq_block(pr, q["id"]+"-practice")}
<details class="reveal"><summary>Show answer</summary><div><strong>Answer: {LETTERS[pr["answer"]]}.</strong> {pr["explain"]}</div></details></div></section>''')
    rec = ''.join(f'<li>{r}</li>' for r in q['recap'])
    sec.append(f'''<section id="s8"><h2><span class="step">8</span> Quick recap</h2><div class="card recap"><ol>{rec}</ol>
<div class="trick"><span>Memory trick</span> {q["trick"]}</div></div></section>''')
    pn = '<nav class="pager">'
    pn += f'<a class="prev" href="{prev[0]}"><small>← Previous</small><span>{prev[1]}</span></a>' if prev else '<span></span>'
    pn += f'<a class="next" href="{nxt[0]}"><small>Next →</small><span>{nxt[1]}</span></a>' if nxt else '<span></span>'
    pn += '</nav>'
    body = f'''<div class="crumbs"><a href="../index.html">Home</a> / <a href="../modules/m{q["mod"]}.html">Module {q["mod"]}</a> / Q{q["n"]}</div>
<h1>{q["title"]}</h1>
<div class="qmeta"><span class="pill">Module {q["mod"]} · Question {q["n"]} of {len(mod["questions"])}</span>
<label class="done"><input type="checkbox" class="donebox" data-qid="{q["id"]}"> Mark as done</label></div>
{''.join(sec)}
<div class="donebar"><label class="done big"><input type="checkbox" class="donebox" data-qid="{q["id"]}"> I understand this one — mark as done</label></div>
{pn}'''
    return page(plain(q['title']), body, 1, active=q['id'], toc=toc, desc=plain(q['concept']))

def module_page(mod, prev, nxt):
    cheats = ''.join(f'<li>{c}</li>' for c in mod['cheats'])
    qs = ''.join(f'<li><a href="../q/{q["id"]}.html" data-qid="{q["id"]}" class="qcard"><span class="tick" aria-hidden="true"></span><span class="qn">Q{q["n"]}</span><span class="qt">{q["title"]}<small>{q["concept"]}</small></span></a></li>' for q in mod['questions'])
    body = f'''<div class="crumbs"><a href="../index.html">Home</a> / Module {mod["num"]}</div>
<div class="eyebrow">Module {mod["num"]}</div><h1>{html.escape(mod["title"])}</h1><p class="lead">{mod["blurb"]}</p>
<section><h2>Theory primer</h2><div class="prose card">{md(mod["primer"])}</div></section>
<section><h2>Cheat sheet</h2><ul class="cheats card">{cheats}</ul></section>
<section><h2>Questions ({len(mod["questions"])})</h2><ol class="qlist">{qs}</ol></section>
<nav class="pager">{f'<a class="prev" href="{prev[0]}"><small>← Previous</small><span>{prev[1]}</span></a>' if prev else '<span></span>'}{f'<a class="next" href="{nxt[0]}"><small>Next →</small><span>{nxt[1]}</span></a>' if nxt else '<span></span>'}</nav>'''
    return page(f'Module {mod["num"]}: {mod["title"]}', body, 1, active=f'm{mod["num"]}', desc=mod['blurb'])

def home():
    cards = ''.join(f'''<a class="modcard" href="modules/m{m["num"]}.html"><div class="modcard-top"><span class="modnum big">{m["num"]}</span><span class="count">{len(m["questions"])} questions</span></div>
<h3>{html.escape(m["title"])}</h3><p>{m["blurb"]}</p><div class="bar small"><span data-modbar="{m["num"]}"></span></div><div class="muted small" data-modtext="{m["num"]}">0 / {len(m["questions"])} done</div></a>''' for m in MODULES)
    first = ALLQ[0]['id']
    body = f'''<section class="hero">
<div class="eyebrow">Linear algebra · worked answers</div>
<h1>Every Matrix Mystics question,<br>solved step by step.</h1>
<p class="lead">All {len(MODULES)} modules and {len(ALLQ)} questions from the <a href="{SOURCE_URL}" target="_blank" rel="noopener">Matrix Mystics</a> course, explained in plain English for a first-time learner. Each answer was checked with Python (sympy/numpy).</p>
<div class="cta"><a class="btn primary" id="continue" href="q/{first}.html">Start with Module 1 →</a><a class="btn" href="modules/m1.html">Read the Module 1 primer</a></div>
</section>
<section><h2>How each answer works</h2>
<ol class="howto">
<li><strong>Read</strong> the original question and a quick multiple-choice check.</li>
<li><strong>Concept</strong>: what it tests, in one line.</li>
<li><strong>Theory</strong> from scratch, with an everyday analogy.</li>
<li><strong>Try it first</strong>, then open a hint or the full solution.</li>
<li><strong>Every option</strong> explained, plus the common trap.</li>
<li><strong>3 exam twists</strong> and how the approach changes.</li>
<li><strong>Practice MCQ</strong> with the answer hidden.</li>
<li><strong>Recap</strong> and a memory trick.</li>
</ol>
<p class="muted small">Tips: press <kbd>/</kbd> to search, <kbd>←</kbd>/<kbd>→</kbd> for previous/next question, tick "Mark as done" to track progress (saved in this browser).</p></section>
<section><h2>Modules</h2><div class="modgrid">{cards}</div></section>
<footer class="foot muted small">Unofficial study companion. Questions © their original authors at <a href="{SOURCE_URL}">codershigh / Matrix Mystics</a>. Solutions written for learning; if anything looks wrong, please open an issue on the repository.</footer>'''
    return page('Home', body, 0, active=None)

def write(rel, s):
    path = os.path.join(ROOT, rel); os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, 'w').write(s)

# sequence for prev/next: module overview, then its questions
seq = []
for m in MODULES:
    seq.append(('module', m, None))
    for q in m['questions']: seq.append(('q', m, q))
def href(item):
    kind, m, q = item
    return (f'../modules/m{m["num"]}.html', f'Module {m["num"]} primer') if kind == 'module' else (f'../q/{q["id"]}.html', f'M{m["num"]} Q{q["n"]}: {plain(q["title"])}')
for i, item in enumerate(seq):
    prev = href(seq[i-1]) if i > 0 else None
    nxt = href(seq[i+1]) if i + 1 < len(seq) else None
    kind, m, q = item
    if kind == 'module': write(f'modules/m{m["num"]}.html', module_page(m, prev, nxt))
    else: write(f'q/{q["id"]}.html', question_page(q, prev, nxt, m))
write('index.html', home())
idx = [dict(id=q['id'], m=q['mod'], n=q['n'], t=plain(q['title']), c=plain(q['concept']), x=plain(q['original'] + ' ' + q['mcq']['stem'] + ' ' + q['theory'])[:600]) for q in ALLQ]
idx += [dict(id=f'm{m["num"]}', m=m['num'], n=0, t=f'Module {m["num"]}: {m["title"]}', c=plain(m['blurb']), x=plain(m['primer'] + ' '.join(m['cheats']))[:600]) for m in MODULES]
write('assets/search-index.js', 'window.MM_INDEX=' + json.dumps(idx, ensure_ascii=False) + ';window.MM_TOTAL=' + str(len(ALLQ)) + ';window.MM_MODS=' + json.dumps({m['num']: [q['id'] for q in m['questions']] for m in MODULES}) + ';\n')
print('modules', len(MODULES), 'questions', len(ALLQ))
