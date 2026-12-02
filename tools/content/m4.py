MODULE = dict(
 num=4, title="The four fundamental subspaces",
 blurb="Row space, column space, null space and left null space, their perpendicular pairs, and rank.",
 primer=r"""
Every m×n matrix \(A\) has four special subspaces:

- **Row space \(R(A)\)**: span of the rows (inside \(\mathbb{R}^n\)).
- **Null space \(N(A)\)**: solutions of \(A\vec x=\vec0\) (inside \(\mathbb{R}^n\)).
- **Column space \(C(A)\)**: span of the columns = the range (inside \(\mathbb{R}^m\)).
- **Left null space \(N(A^T)\)**: solutions of \(A^T\vec y=\vec0\) (inside \(\mathbb{R}^m\)).

**Two perpendicular pairs:** \(R(A)\perp N(A)\) and \(C(A)\perp N(A^T)\).

**Dimensions:** if rank = r, then \(\dim R=\dim C=r\), \(\dim N=n-r\), \(\dim N(A^T)=m-r\).

A **subspace** is a set closed under adding and scaling: a line or plane through the origin, \(\{\vec0\}\), or the whole space. That's why the range of any matrix is a subspace.
""",
 cheats=[
  r"\(R(A)\perp N(A)\) in \(\mathbb{R}^n\); \(C(A)\perp N(A^T)\) in \(\mathbb{R}^m\).",
  r"rank r: dims \(r,\ n-r,\ r,\ m-r\).",
  r"\(M=\begin{bmatrix}1&3\\2&6\end{bmatrix}\): \(R\)=line \(y=3x\), \(N\)=span\((-3,1)\), \(C\)=line \(y=2x\), \(N(M^T)\)=span\((-2,1)\).",
  r"\(A=\begin{bmatrix}1&2&3\\4&5&6\\7&8&9\end{bmatrix}\): \(N(A)=N(A^T)=\)span\((1,-2,1)\); \(R(A)=C(A)\)= plane \(x-2y+z=0\).",
  r"4×4 range of dimension k: use \(\text{diag}(1,\dots,1,0,\dots,0)\) with k ones.",
  r"Range is a subspace: contains \(\alpha\vec u\) and \(\alpha\vec u+\beta\vec v\) whenever it contains \(\vec u,\vec v\).",
  r"span of 2 vectors has dim 2 only if they are independent.",
 ],
)

FOUR = r"""
**Row space \(R(M)\).** All combinations of the rows.

**Column space \(C(M)\).** All combinations of the columns. Same as the range: \(M\vec x=x_1\,\text{col}_1+x_2\,\text{col}_2\).

**Null space \(N(M)\).** All \(\vec x\) with \(M\vec x=\vec0\), i.e. \(x_1\,\text{col}_1+x_2\,\text{col}_2=\vec0\).

**Left null space \(N(M^T)\).** All \(\vec y\) with \(M^T\vec y=\vec0\), i.e. \(\vec y\) ⟂ every column.

**Transpose \(M^T\).** Rows become columns.
"""

QUESTIONS = [
dict(title="Plot R, C and N for M = [1 3; 2 6]",
 mcq=dict(stem=r"For \(M=\begin{bmatrix}1&3\\2&6\end{bmatrix}\), what are \(\mathscr R,\mathscr C,\mathscr N\)?",options=[r"\(\mathscr R\): line \(y=3x\); \(\mathscr C\): line \(y=2x\); \(\mathscr N\): line \(x+3y=0\)",r"All three are the line \(y=2x\)",r"\(\mathscr R\): line \(y=2x\); \(\mathscr C\): line \(y=3x\); \(\mathscr N\): \(\{0\}\)",r"All three are \(\mathbb{R}^2\)"],answer=0),
 concept="Computing and drawing the row space, column space and null space of a rank-1 2×2 matrix.",
 theory=FOUR+r"""
**Analogy.** A one-knob mixer. The rows tell what the knob listens to; the columns tell which single direction the output can go; the null space is the combination of inputs that cancels to silence.
""",
 try_="Are the rows multiples of each other? Are the columns?",hint="(2,6) = 2(1,3); (3,6) = 3(1,2).",
 steps=[(r"Rows \((1,3),(2,6)\): parallel. \(\mathscr R=\{s(1,3)\}\): line \(y=3x\).","Span of one direction."),(r"Columns \((1,2),(3,6)\): parallel. \(\mathscr C=\{s(1,2)\}\): line \(y=2x\).","Span of one direction."),(r"\(\mathscr N\): \(x(1,2)+y(3,6)=0\Rightarrow x+3y=0\). Line \(t(-3,1)\).","Both components give the same condition."),(r"Observe: \(\mathscr R\perp\mathscr N\) since \((1,3)\cdot(-3,1)=0\). \(\mathscr C\) is a different line.","GeoGebra shows a right angle between R and N.")],
 why="Rank 1: each subspace is a line; their directions come from the computations above.",
 wrong=[None,"Row space direction is (1,3), not (1,2).","Swapped R and C; and N is a line because det = 0.","Rank is 1, not 2."],
 trap="Mixing up rows (1,3) and columns (1,2).",
 note=r"The page writes \(\mathscr N=\{(x,y)\mid x(1,2)+y(3,6)=0,\ \forall x,y\in\mathbb R\}\). The '∀' should be read as '\(x,y\in\mathbb R\)': we want the pairs that satisfy the equation, not every pair. (An older draft of the page used \(x(1,3)+y(2,6)\), which would give \(N(M^T)\) instead.)",
 variations=[(r"\(M=\begin{bmatrix}2&1\\4&2\end{bmatrix}\).",r"R: span(2,1); C: span(1,2); N: span(1,−2)."),(r"\(M\) invertible, e.g. \(I\).",r"R = C = \(\mathbb R^2\), N = {0}."),(r"Symmetric \(M=\begin{bmatrix}1&2\\2&4\end{bmatrix}\).","R = C (line y = 2x), N = line x + 2y = 0.")],
 practice=dict(q=r"Null space of \(\begin{bmatrix}2&8\\1&4\end{bmatrix}\)?",options=[r"span\((-4,1)\)",r"span\((2,1)\)",r"span\((1,4)\)",r"\(\{0\}\)"],answer=0,explain=r"\(2x+8y=0\Rightarrow x=-4y\). Option [[C]] is the row direction."),
 recap=["Rows → R, columns → C.","Solve Mx = 0 → N.",r"R ⟂ N."],
 trick="R and N meet at a right angle.",
),
dict(title="R and N are orthogonal",
 mcq=dict(stem=r"Why is \(\mathscr R\perp\mathscr N\) for \(M=\begin{bmatrix}1&3\\2&6\end{bmatrix}\)?",options=[r"\(M\vec x=0\) means each row · \(\vec x=0\)",r"Because \(\det M=0\)",r"Because M is square","It's a coincidence"],answer=0),
 concept="Row space ⟂ null space, from the definition of matrix–vector multiplication.",
 theory=r"""
**Each entry of \(M\vec x\) is a row dotted with \(\vec x\).** So \(M\vec x=\vec0\) means \(\vec x\) is perpendicular to every row, hence to all their combinations.

**Analogy.** If you're 'invisible' to each camera (row), you're invisible to any blend of their views.
""",
 try_=r"Dot \((1,3)\) with \((-3,1)\).",hint="−3 + 3.",
 steps=[(r"\((1,3)\cdot(-3,1)=0\).","Row 1 ⟂ null vector."),(r"\((2,6)\cdot(-3,1)=0\).","Row 2 too."),("Any s(1,3) dotted with t(−3,1) gives st·0 = 0.","Holds for whole lines.")],
 why="It's built into the definition of Mx = 0.",
 wrong=[None,"det = 0 makes N non-trivial, but orthogonality holds for every matrix.","Rectangular matrices too.","It's a theorem."],
 trap="Thinking C ⟂ N. Here C = span(1,2) and (1,2)·(−3,1) = −1 ≠ 0.",
 variations=[("Check C ⟂ N(Mᵀ).","(1,2)·(−2,1) = 0 ✓."),("3×3 version.","Row-space plane ⟂ null line."),("Full rank.","N = {0}, which is ⟂ to everything.")],
 practice=dict(q=r"\(A\vec x=\vec0\) and \(\vec r\) is a row of \(A\). Then \(\vec r\cdot\vec x=\)?",options=["0","1","|r||x|","Unknown"],answer=0,explain="That entry of Ax is exactly r·x, and it is 0."),
 recap=["Mx = 0 ⇔ x ⟂ all rows.","So R ⟂ N always.","C is not generally ⟂ N."],
 trick="Null space hides from the rows.",
),
dict(title="Null space of M and of Mᵀ",
 mcq=dict(stem=r"\(N(M)\) and \(N(M^T)\) for \(M=\begin{bmatrix}1&3\\2&6\end{bmatrix}\)?",options=[r"\(N(M)=\)span\((-3,1)\), \(N(M^T)=\)span\((-2,1)\)",r"Both span\((-3,1)\)",r"\(N(M)=\)span\((-2,1)\), \(N(M^T)=\)span\((-3,1)\)",r"Both \(\{0\}\)"],answer=0),
 concept="Null space vs left null space.",
 theory=FOUR,
 try_=r"Write \(M^T=\begin{bmatrix}1&2\\3&6\end{bmatrix}\) and solve \(M^T\vec y=0\).",hint="y₁ + 2y₂ = 0.",
 steps=[(r"\(M\vec x=0\): \(x+3y=0\) → span\((-3,1)\).","Row 1 condition (row 2 is a multiple)."),(r"\(M^T\vec y=0\): \(y_1+2y_2=0\) → span\((-2,1)\).","Transpose first."),("Verified with sympy.","")],
 why="Each is a single condition from the (only independent) row.",
 wrong=[None,"Mᵀ has different rows, so a different null space.","Swapped.","det = 0, so both are lines."],
 trap="Forgetting to transpose before solving.",
 variations=[(r"Symmetric matrix.",r"\(N(M)=N(M^T)\)."),(r"\(M=\begin{bmatrix}1&0\\0&0\end{bmatrix}\).","Both = span(0,1)."),("3×2 matrix of rank 2.","N(M) = {0} in ℝ²; N(Mᵀ) is a line in ℝ³.")],
 practice=dict(q=r"\(N(M^T)\) for \(M=\begin{bmatrix}1&2\\3&6\end{bmatrix}\)?",options=[r"span\((-3,1)\)",r"span\((-2,1)\)",r"span\((1,3)\)",r"\(\{0\}\)"],answer=0,explain=r"\(M^T=\begin{bmatrix}1&3\\2&6\end{bmatrix}\): \(y_1+3y_2=0\)."),
 recap=["N(M): Mx = 0.","N(Mᵀ): Mᵀy = 0, i.e. y ⟂ columns.","Here: (−3,1) and (−2,1)."],
 trick="Left null space = null space of the transpose.",
),
dict(title="C(M) ⟂ N(Mᵀ) and R(M) ⟂ N(M)",
 mcq=dict(stem="Do these two orthogonality facts hold for M?",options=["Yes, both","Only R ⟂ N","Only C ⟂ N(Mᵀ)","Neither"],answer=0),
 concept="The two orthogonal pairs among the four subspaces.",
 theory=FOUR+r"""
**Why \(C(M)\perp N(M^T)\).** Apply 'row space ⟂ null space' to \(M^T\). Rows of \(M^T\) are the columns of \(M\).
""",
 try_=r"Dot (1,2) with (−2,1).",hint="−2 + 2.",
 steps=[(r"\(C(M)\)=span(1,2), \(N(M^T)\)=span(−2,1): \((1,2)\cdot(-2,1)=0\) ✓.","Perpendicular."),(r"\(R(M)\)=span(1,3), \(N(M)\)=span(−3,1): \((1,3)\cdot(-3,1)=0\) ✓.","Perpendicular."),("Both hold for every matrix.","Theorem.")],
 why="Both dot products are 0, as the theorem predicts.",
 wrong=[None,"C ⟂ N(Mᵀ) also holds.","R ⟂ N also holds.","Both hold."],
 trap="Pairing C with N(M) instead of N(Mᵀ).",
 variations=[("Dimension check in ℝ².","1 + 1 = 2 for each pair."),("If C(M) = ℝ², what is N(Mᵀ)?","{0}."),("3×3 example A.","C(A) plane ⟂ N(Aᵀ) line.")],
 practice=dict(q="C(A) is perpendicular to…",options=["N(Aᵀ)","N(A)","R(A)","C(Aᵀ)"],answer=0,explain="Columns of A are rows of Aᵀ, and rows ⟂ null space."),
 recap=["R ⟂ N.","C ⟂ N(Mᵀ).","Both pairs fill the whole space."],
 trick="R with N; C with N-transposed.",
),
dict(title="Four subspaces of the 3×3 matrix A",
 mcq=dict(stem=r"For \(A=\begin{bmatrix}1&2&3\\4&5&6\\7&8&9\end{bmatrix}\): \(N(A),C(A),R(A),N(A^T)\)?",options=[r"\(N(A)=N(A^T)=\)span\((1,-2,1)\); \(C(A)=R(A)=\) plane \(x-2y+z=0\)",r"All \(\{0\}\) or \(\mathbb{R}^3\)",r"\(N(A)\)=plane; \(C(A)\)=line",r"\(N(A^T)=\{0\}\)"],answer=0),
 concept="All four subspaces for a rank-2 3×3 matrix.",
 theory=FOUR,
 try_="You found N(A) in Module 3. Now do Aᵀ.",hint="Aᵀ has rows (1,4,7),(2,5,8),(3,6,9).",
 steps=[(r"\(N(A)\)=span\((1,-2,1)\).","Module 3."),(r"\(A^T\): rows (1,4,7),(2,5,8),(3,6,9). Reduce: \(N(A^T)\)=span\((1,-2,1)\).","Sympy confirms."),(r"\(R(A)\): plane ⟂ \(N(A)\): \(x-2y+z=0\).","R ⟂ N, dims 2 + 1."),(r"\(C(A)\): plane ⟂ \(N(A^T)\): \(x-2y+z=0\).","C ⟂ N(Aᵀ)."),("Rank 2: dims 2, 1, 2, 1 ✓.","")],
 why="Rank 2 with the null vectors (1,−2,1) for both A and Aᵀ.",
 wrong=[None,"det A = 0, so not full rank.","Rank 2 means N is a line and C a plane.","Aᵀ is also singular."],
 trap="Assuming N(A) and N(Aᵀ) are always the same. They coincide here only by this matrix's pattern.",
 variations=[(r"Replace 9 by 10.","Invertible: N's are {0}, C = R = ℝ³."),("All-ones 3×3.","Rank 1: N, N(Aᵀ) = plane x+y+z=0; C = R = span(1,1,1)."),("3×3 zero matrix.","N = ℝ³, C = {0}.")],
 practice=dict(q=r"\(A\) is 3×3, rank 1. \(\dim N(A^T)\)?",options=["2","1","0","3"],answer=0,explain="m − r = 3 − 1 = 2."),
 recap=["Find N(A), N(Aᵀ) by elimination.","R, C are their perpendicular planes.","Dims: 2,1,2,1."],
 trick="Rank r → r, n−r, r, m−r.",
),
dict(title="4×4 matrices with range of dimension 4, 3, 2, 1, 0",
 mcq=dict(stem="Which 4×4 matrix has a 2-dimensional range?",options=[r"\(\text{diag}(1,1,0,0)\)",r"\(\text{diag}(1,1,1,1)\)",r"The zero matrix",r"\(\text{diag}(2,3,4,5)\)"],answer=0),
 concept="Rank = dimension of the range; build examples with diagonal matrices.",
 theory=r"""
**Rank.** Dimension of the range (column space). For diagonal matrices: number of non-zero diagonal entries.

**Why diagonals work.** \(\text{diag}(d_1,\dots,d_4)\vec x=(d_1x_1,\dots,d_4x_4)\). Zero entries kill coordinates.

**Analogy.** A 4-channel mixer. Mute channels, and the output has fewer free channels.
""",
 try_="How many non-zero diagonal entries does each need?",hint="Equal to the dimension.",
 steps=[
  (r"(a) 4D: \(I_4\). Range = \(\mathbb{R}^4\).","All 4 kept."),
  (r"(b) 3D: \(\text{diag}(1,1,1,0)\). Range = \(\{(a,b,c,0)\}\).","One muted."),
  (r"(c) 2D: \(\text{diag}(1,1,0,0)\). Range = \(\{(a,b,0,0)\}\).","Two muted."),
  (r"(d) 1D: all-ones 4×4 matrix. Range = span\((1,1,1,1)\).","All columns equal."),
  (r"(e) 0D: zero matrix. Range = \(\{\vec0\}\).","Everything muted."),
  ("Ranks 4, 3, 2, 1, 0 verified with sympy.",""),
 ],
 why="diag(1,1,0,0) keeps exactly two independent output directions.",
 wrong=[None,"Rank 4.","Rank 0.","All diagonal entries non-zero: rank 4."],
 trap="Thinking the size of the numbers matters. Only zero vs non-zero matters for rank.",
 note="Many answers are possible; any matrix with the right rank works.",
 variations=[("Non-diagonal rank-2 example.",r"Rows (1,0,0,0),(0,1,0,0),(1,1,0,0),(2,3,0,0)."),("Null space dimensions for (a)–(e).","0, 1, 2, 3, 4 (rank–nullity)."),("Can a 4×4 have a 5D range?","No: range sits inside ℝ⁴.")],
 practice=dict(q=r"Rank of \(\begin{bmatrix}1&2&3&4\\2&4&6&8\\0&0&0&0\\1&2&3&4\end{bmatrix}\)?",options=["1","2","3","4"],answer=0,explain="All non-zero rows are multiples of (1,2,3,4)."),
 recap=["Rank = range dimension.","diag with k non-zeros → rank k.","Zero matrix → rank 0."],
 trick="Count the non-zero pivots.",
),
dict(title="The range is a subspace",
 mcq=dict(stem=r"If \((a,b,c)\) and \((d,e,f)\) are in the range of \(A\), which must also be?",options=[r"Every \(\alpha(a,b,c)+\beta(d,e,f)\)",r"Only \((a,b,c)+(d,e,f)\)",r"Only positive multiples",r"Nothing else"],answer=0),
 concept="Linearity makes the range closed under scaling and adding: it is a subspace. Span of two vectors can be 1D.",
 theory=r"""
**Linearity.** \(A(\alpha\vec u)=\alpha A\vec u\) and \(A(\vec u+\vec v)=A\vec u+A\vec v\).

**Subspace.** A set closed under scaling and adding.

**Dimension of a span.** span\(\{\vec u,\vec v\}\) has dim 2 only if \(\vec u,\vec v\) are independent (not parallel). If parallel, dim 1. If both zero, dim 0.

**Analogy.** If a printer can print two colours, it can print every mix of them.
""",
 try_=r"If \(A\vec u=(a,b,c)\), what is \(A(\alpha\vec u)\)?",hint=r"\(\alpha(a,b,c)\).",
 steps=[
  (r"(a) \((a,b,c)\) in range ⇒ some \(\vec u\) with \(A\vec u=(a,b,c)\). Then \(A(\alpha\vec u)=\alpha(a,b,c)\). So all of \(S\) is in the range.","Scaling."),
  (r"(b) Also \(A\vec v=(d,e,f)\). Then \(A(\alpha\vec u+\beta\vec v)=\alpha(a,b,c)+\beta(d,e,f)\). So all of \(T\) is in the range.","Adding."),
  (r"(c) If \((d,e,f)=k(a,b,c)\), then \(T=S\): a line (dim 1). So \(T\) need not be 2D.","Dependent vectors."),
  (r"Note: S is dim 1 only if \((a,b,c)\neq\vec0\); if it is \(\vec0\), S = {0}.","Edge case."),
 ],
 why="Linearity turns combinations of inputs into the same combinations of outputs.",
 wrong=[None,"Linearity gives all combinations, not just the sum.","Negative α works too: A(−u) = −Au.","Linearity forces many more points."],
 trap="Assuming two vectors always span a plane.",
 variations=[("Range contains (1,0,0),(0,1,0),(0,0,1).","Range = ℝ³."),("Range contains (1,2,3) and (2,4,6).","At least a line; plane not guaranteed."),("Is the set {(x,y,z): x = 1} a possible range?","No: doesn't contain 0.")],
 practice=dict(q=r"span\(\{(1,2,3),(-2,-4,-6)\}\) has dimension…",options=["1","2","3","0"],answer=0,explain="Second = −2 × first: one direction."),
 recap=["Range is closed under + and scaling.","So it's a subspace.","Two vectors may span only a line."],
 trick="Parallel vectors add no new direction.",
),
]
