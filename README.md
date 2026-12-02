# Matrix Mystics — worked solutions

Beginner-friendly, step-by-step answers to **every question in all 6 modules** of the
[Matrix Mystics](https://sudarshansudarshan.github.io/codershigh/matrixmystics/) linear-algebra course (codershigh).

**Live site:** https://jatinprajapati7869.github.io/matrix-mystics-solutions/

## What's inside

- 6 modules, 53 questions. Each module has a theory primer and a cheat sheet.
- Every question follows the same 8 steps: the question with a quick MCQ check, the concept, theory from the basics with an analogy, "try it first" then hint and full solution, why each option is right or wrong plus the common trap, 3 exam variations, a practice MCQ (answer hidden), and a recap with a memory trick.
- Sidebar navigation, previous/next buttons (← / → keys), search (press `/`), dark mode, and progress tracking saved in your browser (localStorage).
- Math rendered with KaTeX (CDN).
- Every numeric answer was checked with Python (sympy/numpy): see `tools/verify/`.

## Publishing

Plain static HTML with relative paths and a `.nojekyll` file. No build step is needed.
GitHub Pages: **Settings → Pages → Deploy from branch → `main` / `(root)`**.

## Editing

Content lives in `tools/content/m1.py … m6.py`. After editing, regenerate the HTML and commit it:

```bash
python3 tools/build.py
```

`tools/source/` keeps the raw course content (markdown, extracted questions, figures) used to build the site.

## Notes on unclear questions

- **M1 Q11** (cubic): with the numbers as printed, \(g(x)=-22\) has one real root ≈ −3.6106 (not an integer).
- **M2 Q7**: the Park→Restaurant label is hand-written "o2"; read as 0.2 (the only value making Park's probabilities sum to 1).
- **M4 Q1**: the page's "∀x,y" in the null-space definition is read as "x, y ∈ ℝ".
- **Module 6** lists topics only (Recommender systems, PageRank, Dimensionality reduction); each gets a worked example.

Unofficial study companion. Questions © their original authors.
