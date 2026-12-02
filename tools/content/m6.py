MODULE = dict(
 num=6, title="Applications: recommenders, PageRank, dimensionality reduction",
 blurb="Where everything comes together: matrix factorisation, Markov chains on the web, and PCA.",
 primer=r"""
The source page lists three topics with no questions attached. Here each topic gets a short, worked example that uses ideas from Modules 1–5. All numbers were checked in Python.

- **Recommender systems.** Ratings form a matrix. If tastes depend on a few hidden factors, the matrix is close to **low rank**: \(R\approx UV^T\). Missing ratings are filled by the factorisation.
- **PageRank.** A random surfer clicking links is a **Markov chain** (Module 2). The page importance is the **steady state** \(\pi=\pi G\).
- **Dimensionality reduction (PCA).** Data that lies near a line or plane can be described with fewer numbers. Directions come from **eigenvectors** of the covariance matrix. This is 'collapsing a dimension' (Module 3) on purpose, losing as little as possible.
""",
 cheats=[
  r"Low rank: \(R_{m\times n}\approx U_{m\times k}V_{n\times k}^T\), with \(k\) small.",
  r"Predicted rating = user vector · movie vector.",
  r"PageRank: \(G=dP+\frac{1-d}{n}\mathbf{1}\mathbf{1}^T\), \(d=0.85\); solve \(\pi G=\pi\).",
  r"Dangling page with no inbound links gets only \((1-d)/n\).",
  r"PCA: covariance \(C=\frac1nX^TX\) (centred data); top eigenvector = best 1D direction.",
  r"Variance kept = (sum of kept eigenvalues) / (sum of all).",
 ],
)

QUESTIONS = [
dict(title="Recommender system",
 mcq=dict(stem="Users × movies ratings (known part below). Meena's rating of Romance-2 is missing. Using a 2-factor model, what do we predict?",
  options=["2.5","3","4","1"],answer=0),
 concept="Matrix factorisation: a ratings matrix of low rank, R ≈ U Vᵀ, used to predict missing entries.",
 theory=r"""
**Ratings matrix.** Rows = users, columns = movies. Entry = rating. Many entries are missing.

**Hidden factors.** Suppose each movie has scores (action, romance), and each user has weights (likes action, likes romance). Rating = dot product.

**Our example.** Movies: A1 = (5,1), A2 = (4,1), R1 = (1,5), R2 = (1,4).
Asha (1,0) → 5, 4, 1, 1. Ravi (0,1) → 1, 1, 5, 4. Meena: known 3, 2.5, 3, **?**

**Low rank.** \(R=UV^T\) with \(U\) 3×2, \(V\) 4×2, so rank ≤ 2. Two numbers per user describe everything.

**Finding Meena's taste.** Solve \(5a+b=3,\ 4a+b=2.5,\ a+5b=3\) (least squares, Module 2).

**Analogy.** A friend who likes the same films as you is a good guide for films you haven't seen.
""",
 try_=r"Solve \(5a+b=3\) and \(4a+b=2.5\).",hint="Subtract: a = 0.5.",
 steps=[(r"\(a=0.5\), \(b=3-2.5=0.5\).","Subtract the two equations."),(r"Check third: \(0.5+2.5=3\) ✓ (exact fit).","Least squares gives (0.5, 0.5) too."),(r"Predict R2: \((0.5,0.5)\cdot(1,4)=2.5\).","Dot product."),("Real systems learn U and V from millions of ratings (e.g. via SVD or gradient descent).","Same idea at scale.")],
 why="Meena's taste is half action, half romance; R2's scores are (1,4); 0.5 + 2 = 2.5.",
 wrong=[None,"3 is her average-ish rating, ignoring the movie's profile.","4 is R2's romance score, not Meena's rating.","1 is Asha's rating of R2."],
 trap="Copying another user's rating instead of using the factor model.",
 variations=[("New user rates A1 = 5 and R1 = 1 only.","Solve 5a + b = 5, a + 5b = 1: a = 1, b = 0 → like Asha."),("Use cosine similarity between users instead.","Find the most similar user and borrow ratings."),("Rank-1 model.","One factor only: rating = user scale × movie quality.")],
 practice=dict(q=r"User weights \((0.2,0.8)\), movie scores \((5,1)\). Predicted rating?",options=["1.8","4.2","5","0.8"],answer=0,explain=r"\(0.2\cdot5+0.8\cdot1=1.8\)."),
 recap=["Ratings ≈ users × movies (low rank).","Learn taste from known ratings.","Predict with a dot product."],
 trick="Rating = taste · features.",
),
dict(title="Page ranking (PageRank)",
 mcq=dict(stem="Links: 1→2, 1→3, 2→3, 3→1, 4→3. Which page ranks highest (no damping)?",options=["Page 3 (tied with page 1 at 0.4)","Page 4","Page 2","All equal"],answer=0),
 concept="PageRank = steady state of a random-surfer Markov chain on the link graph.",
 theory=r"""
**Random surfer.** On each page, click one of its links at random.

**Transition matrix.** Row \(i\): probability \(1/(\text{out-links of }i)\) for each linked page.

\(P=\begin{pmatrix}0&\tfrac12&\tfrac12&0\\0&0&1&0\\1&0&0&0\\0&0&1&0\end{pmatrix}\)

**Rank.** The steady state \(\pi P=\pi\) (Module 2). Pages that many important pages link to get high rank.

**Damping.** Real PageRank: with prob. \(d=0.85\) click a link, else jump to a random page: \(G=dP+\frac{1-d}{n}J\). This guarantees a unique steady state.

**Analogy.** Popularity at a party: you're popular if popular people talk to you.
""",
 try_=r"Write the equations: \(\pi_1=\pi_3\), \(\pi_2=\tfrac12\pi_1\), \(\pi_3=\tfrac12\pi_1+\pi_2+\pi_4\), \(\pi_4=0\).",hint="Nobody links to page 4.",
 steps=[(r"\(\pi_4=0\) (no in-links).","Nobody sends surfers there."),(r"\(\pi_1=\pi_3\), \(\pi_2=\tfrac12\pi_1\).","From columns of P."),(r"Normalise: \(\pi_1+\tfrac12\pi_1+\pi_1=1\Rightarrow\pi=(0.4,0.2,0.4,0)\).","Sum to 1."),(r"With \(d=0.85\): \(\pi\approx(0.373,\ 0.196,\ 0.394,\ 0.0375)\). Page 3 is top.","Verified in Python/sympy."),("Page 3 wins: it receives links from 1, 2 and 4.","Most incoming weight.")],
 why="Page 3 collects links from three pages and ties page 1 without damping; with damping it's strictly first.",
 wrong=[None,"Page 4 has no in-links: lowest rank.","Page 2 receives only half of page 1's weight.","Link structure is uneven."],
 trap="Counting out-links instead of in-links.",
 variations=[("Add link 3→4.","Page 3 splits its weight; recompute π."),("Page with no out-links (dangling).","Treat it as linking to every page."),("d = 1 vs d = 0.","d = 1: pure link chain; d = 0: all pages equal (1/n).")],
 practice=dict(q="Pages A↔B link to each other only. PageRank?",options=["0.5 each","A = 1, B = 0","0.25 each","Undefined"],answer=0,explain="Symmetric chain: π = (0.5, 0.5)."),
 recap=["Web = Markov chain.","Rank = steady state.","Damping keeps it well-behaved."],
 trick="Important pages are linked to by important pages.",
),
dict(title="Dimensionality reduction (PCA)",
 mcq=dict(stem=r"Centred data: \((2,1),(1,2),(-1,-2),(-2,-1)\). Best 1D direction and variance kept?",options=[r"Direction \((1,1)/\sqrt2\), 90% of variance",r"Direction \((1,-1)/\sqrt2\), 90%",r"x-axis, 50%",r"Direction \((1,1)/\sqrt2\), 100%"],answer=0),
 concept="Principal Component Analysis: project data onto the top eigenvector of the covariance matrix.",
 theory=r"""
**Centre.** Subtract the mean so data sits around the origin (already done here).

**Covariance matrix.** \(C=\frac1nX^TX\). Diagonal = spread along each axis; off-diagonal = how x and y move together.

**Eigenvector.** \(C\vec v=\lambda\vec v\): a direction \(C\) only stretches. \(\lambda\) = variance along \(\vec v\).

**PCA.** Keep the eigenvectors with the largest \(\lambda\). Project each point: score = \(\vec x\cdot\vec v\).

**Link.** It's a deliberate 'collapse of a dimension' (Module 3), choosing the direction where little is lost.

**Analogy.** Photographing a long, thin stick: shoot from the side (long direction), not end-on.
""",
 try_=r"Compute \(X^TX\).",hint="Sum of x², sum of xy, sum of y².",
 steps=[(r"\(X^TX=\begin{pmatrix}10&8\\8&10\end{pmatrix}\), \(C=\begin{pmatrix}2.5&2\\2&2.5\end{pmatrix}\).","Covariance."),(r"Eigen: \(\lambda=4.5\) for \((1,1)/\sqrt2\); \(\lambda=0.5\) for \((1,-1)/\sqrt2\).","Verified with numpy."),(r"Kept: \(4.5/(4.5+0.5)=90\%\).","Variance ratio."),(r"Scores: \(\pm3/\sqrt2\approx\pm2.12\). Four 2D points become four numbers.","Projection.")],
 why="Largest eigenvalue 4.5 out of total 5.",
 wrong=[None,"(1,−1) has the small eigenvalue (0.5): only 10%.","x-axis keeps 2.5/5 = 50%; worse than PCA.","Points are not exactly on a line; 10% is lost."],
 trap="Picking the eigenvector with the smaller eigenvalue.",
 variations=[("Data exactly on a line.","Second eigenvalue 0: 100% kept."),("3D data near a plane.","Keep top 2 eigenvectors."),("Uncentred data.","Centre first, or the first component points at the mean.")],
 practice=dict(q=r"Covariance eigenvalues 9, 1. Variance kept by 1 component?",options=["90%","10%","9%","100%"],answer=0,explain="9 / (9 + 1) = 0.9."),
 recap=["Centre, then covariance.","Top eigenvectors = best directions.","Keep most variance with fewer numbers."],
 trick="Biggest eigenvalue = biggest spread = keep it.",
),
]
