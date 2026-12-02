MODULE = dict(
 num=3, title="Perpendicular vectors, spans and null spaces",
 blurb="Dot products, lines and planes through the origin, and how a singular matrix collapses a dimension.",
 primer=r"""
**Vector.** An arrow from the origin, written as a column like \(\begin{bmatrix}1\\1\end{bmatrix}\).

**Dot product.** \(\vec u\cdot\vec v=u_1v_1+u_2v_2(+u_3v_3)\). Row vector times column vector is exactly this. **Perpendicular** (orthogonal) means dot product 0.

**Span.** All combinations \(\alpha\vec u+\beta\vec v\). One non-zero vector spans a **line** through the origin. Two non-parallel vectors span a **plane** through the origin.

**Null space.** Solving \(A\vec x=\vec0\) means finding all \(\vec x\) perpendicular to **every row** of \(A\).

**Row space and column space.** The span of the rows, and the span of the columns. The column space is the **range**: all possible outputs.

**Big picture.** The null space is perpendicular to the row space. If a 2×2 matrix has \(\det=0\), it squashes the plane onto a line: it "collapses a dimension".
""",
 cheats=[
  r"\(\vec u\perp\vec v\iff\vec u\cdot\vec v=0\).",
  r"Vectors ⟂ \((a,b)\): the line \(t(-b,a)\), i.e. \(ax+by=0\).",
  r"\(\{\vec x: \vec n\cdot\vec x=0\}\) in \(\mathbb{R}^3\) is a plane with normal \(\vec n\).",
  r"Normal of the plane spanned by \(\vec u,\vec v\): \(\vec u\times\vec v\).",
  r"\(W=\text{span}\{(1,2,1),(2,7,3)\}\): plane \(x+y-3z=0\). \(W^\perp=\text{span}(1,1,-3)\).",
  r"\(A=\begin{bmatrix}1&2&3\\4&5&6\\7&8&9\end{bmatrix}\): rank 2, \(N(A)=\text{span}(1,-2,1)\), row space = column space = plane \(x-2y+z=0\).",
  r"Row space ⟂ null space, always.",
  r"\(B=\begin{bmatrix}1&2\\2&4\end{bmatrix}\) sends the whole line \(x+2y=k\) to the point \((k,2k)\). Range: line \(y=2x\).",
  r"Rank + nullity = number of columns (2 = 1 + 1 for \(B\)).",
 ],
)

DOT = r"""
**Dot product.** For \(\vec u=(u_1,u_2)\), \(\vec v=(v_1,v_2)\): \(\vec u\cdot\vec v=u_1v_1+u_2v_2\). In 3D add \(u_3v_3\).

**Row × column.** \(\begin{bmatrix}a&b\end{bmatrix}\begin{bmatrix}x\\y\end{bmatrix}=ax+by\). This is the dot product.

**Perpendicular.** Two non-zero vectors are perpendicular exactly when their dot product is 0 (because \(\vec u\cdot\vec v=|\vec u||\vec v|\cos\theta\) and \(\cos90°=0\)).
"""
SPAN = r"""
**Scalar multiple.** \(\alpha\vec v\) stretches or flips \(\vec v\). All multiples of a non-zero vector form a **line through the origin**.

**Span of two vectors.** \(\{\alpha\vec u+\beta\vec v\}\). If \(\vec u,\vec v\) are not parallel, this is a **plane through the origin**. If parallel, just a line.
"""

QUESTIONS = [
dict(title="All vectors perpendicular to (1, 1)",
 mcq=dict(stem=r"Which vectors are perpendicular to \(\begin{bmatrix}1\\1\end{bmatrix}\)?",options=[r"All multiples of \((1,-1)\): the line \(y=-x\)",r"Only \((1,-1)\)",r"All multiples of \((1,1)\)",r"The line \(y=x+1\)"],answer=0),
 concept="Finding all vectors orthogonal to a given 2D vector using the dot product.",
 theory=DOT+r"""
**Analogy.** A door hinge points straight up. Every direction along the floor is perpendicular to it. In 2D the 'floor' is just one line.
""",
 try_=r"Write \((1,1)\cdot(x,y)=0\).",hint="x + y = 0.",
 steps=[(r"\(1\cdot x+1\cdot y=0\Rightarrow y=-x\).","Dot product = 0."),(r"Solutions: \(t(1,-1)\) for any real \(t\).","Let x = t."),(r"In GeoGebra: draw vector (1,1) and the line y = −x. They meet at 90°.","Slopes 1 and −1 multiply to −1.")],
 why=r"\((1,1)\cdot(t,-t)=t-t=0\) for every \(t\).",
 wrong=[None,r"\((2,-2)\), \((-5,5)\), and \((0,0)\) also work. It is a whole line.","Those are parallel, not perpendicular: dot product = 2t² ≠ 0.",r"\(y=x+1\) doesn't pass through the origin, and its slope is 1 (parallel)."],
 trap="Giving one vector when the question asks for all of them.",
 variations=[(r"Perpendicular to \((2,5)\).",r"\(2x+5y=0\): \(t(-5,2)\)."),("Perpendicular to (1,1) and of length 1.",r"\(\pm\frac1{\sqrt2}(1,-1)\)."),("Perpendicular to (1,1) AND to (1,2).","Only (0,0): two independent conditions in 2D.")],
 practice=dict(q=r"Which vector is perpendicular to \((3,4)\)?",options=[r"\((-4,3)\)",r"\((3,4)\)",r"\((4,3)\)",r"\((-3,4)\)"],answer=0,explain=r"\(3(-4)+4(3)=0\). Rule: swap and negate one."),
 recap=["Perpendicular ⇔ dot product 0.",r"In 2D: a line through the origin.","For (1,1): the line y = −x."],
 trick="Swap the entries, flip one sign.",
),
dict(title="Perpendicular as a matrix equation",
 mcq=dict(stem=r"\(\begin{bmatrix}1&1\end{bmatrix}\begin{bmatrix}x\\y\end{bmatrix}=0\) describes…",options=[r"The null space of the 1×2 matrix \([1\ 1]\): vectors ⟂ (1,1)",r"The column space of \([1\ 1]\)",r"Only the point (1,1)","No vectors"],answer=0),
 concept="Solving Ax = 0 is the same as finding vectors perpendicular to the rows of A.",
 theory=DOT+r"""
**Null space.** \(N(A)=\{\vec x:A\vec x=\vec0\}\). Each row of \(A\) gives one equation 'row · \(\vec x\) = 0'.

**So:** null space = all vectors perpendicular to every row.

**Analogy.** A checklist: each row is a rule 'be perpendicular to me'. The null space is everyone who passes every rule.
""",
 try_="Multiply the row by the column.",hint="1·x + 1·y.",
 steps=[(r"\(\begin{bmatrix}1&1\end{bmatrix}\begin{bmatrix}x\\y\end{bmatrix}=x+y\).","Row times column."),(r"\(x+y=0\) ⇔ \((x,y)\perp(1,1)\).","Same equation as Q1."),(r"So the answer set is \(N([1\ 1])=\{t(1,-1)\}\).","Null space of a matrix.")],
 why="The row-times-column product is the dot product, so = 0 means perpendicular.",
 wrong=[None,r"The column space of \([1\ 1]\) is all of \(\mathbb{R}\) (outputs), not a set of 2D vectors.",r"\((1,1)\) gives \(1+1=2\neq0\).",r"\((1,-1)\) works, so it's not empty."],
 trap="Confusing the vector (1,1) with the solutions.",
 variations=[(r"\(\begin{bmatrix}1&1\\1&-1\end{bmatrix}\vec x=\vec0\).","Two rows: only (0,0)."),(r"\(\begin{bmatrix}1&1\\2&2\end{bmatrix}\vec x=\vec0\).","Rows parallel: still the line t(1,−1)."),(r"\(\begin{bmatrix}1&1\end{bmatrix}\vec x=5\).",r"Line \(x+y=5\): shifted, not through origin.")],
 practice=dict(q=r"Null space of \(\begin{bmatrix}2&-6\end{bmatrix}\)?",options=[r"\(t(3,1)\)",r"\(t(-6,2)\)",r"\(t(1,3)\)",r"\(\{(0,0)\}\)"],answer=0,explain=r"\(2x-6y=0\Rightarrow x=3y\). So \(t(3,1)\)."),
 recap=["Row × column = dot product.",r"\(A\vec x=0\) ⇔ \(\vec x\) ⟂ each row.","This is the null space."],
 trick="Null space = perpendicular to all rows.",
),
dict(title="Perpendicular to a general (a, b)",
 mcq=dict(stem=r"All \((x,y)\) perpendicular to \((a,b)\)?",options=[r"\(t(-b,a)\) if \((a,b)\neq(0,0)\); all of \(\mathbb{R}^2\) if \((a,b)=(0,0)\)",r"\(t(a,b)\)",r"\(t(b,a)\) always",r"Only \((0,0)\)"],answer=0),
 concept="General formula for the orthogonal line, including the zero-vector edge case.",
 theory=DOT+r"""
**Slopes.** Vector \((a,b)\) has slope \(b/a\). A perpendicular line has slope \(-a/b\) (negative reciprocal).

**Edge case.** If \((a,b)=(0,0)\), every vector has dot product 0 with it.

**Analogy.** A clock hand and the direction a quarter-turn away from it: turn the hand, and its perpendicular turns too.
""",
 try_=r"Solve \(ax+by=0\). Try \(x=-b\).",hint=r"Then \(a(-b)+by=0\Rightarrow y=a\).",
 steps=[(r"\(ax+by=0\).","Dot product."),(r"\((x,y)=(-b,a)\) works: \(-ab+ab=0\).","Swap and negate."),(r"If \((a,b)\neq0\) the solutions form the line \(t(-b,a)\).","One equation, two unknowns → one free parameter."),(r"If \(a=b=0\): every \((x,y)\).","0 = 0 always."),(r"GeoGebra: sliders a, b; the line rotates and stays at 90° to the arrow.","Observe.")],
 why=r"\((a,b)\cdot(-b,a)=0\) for all \(a,b\).",
 wrong=[None,r"\((a,b)\cdot(a,b)=a^2+b^2>0\) unless zero.",r"\((a,b)\cdot(b,a)=2ab\), not 0 in general.",r"One equation in 2 unknowns leaves a line of solutions."],
 trap="Forgetting the special case (a, b) = (0, 0).",
 variations=[("Perpendicular to (a, b) with length equal to |(a, b)|.",r"\(\pm(-b,a)\)."),(r"3D: perpendicular to \((a,b,c)\).","A whole plane, ax + by + cz = 0."),("Perpendicular to (a, b) and passing through (p, q).","Line a(x−p) + b(y−q) = 0.")],
 practice=dict(q=r"Perpendicular direction to \((5,-2)\)?",options=[r"\((2,5)\)",r"\((-5,2)\)",r"\((5,2)\)",r"\((2,-5)\)"],answer=0,explain=r"\((5)(2)+(-2)(5)=0\). Option [[B]] is parallel to the original (dot = −29); [[C]] gives 21; [[D]] gives 20."),
 recap=[r"⟂ to \((a,b)\): \(t(-b,a)\).","It's a line through the origin.","Zero vector: everything is perpendicular."],
 trick="Swap, flip one sign.",
),
dict(title=r"Solve [1 2 3]·(x, y, z) = 0",
 mcq=dict(stem=r"All \((x,y,z)\) with \(x+2y+3z=0\)?",options=[r"A plane through the origin, spanned by \((-2,1,0)\) and \((-3,0,1)\)",r"A line through the origin",r"Only \((0,0,0)\)",r"The point \((1,2,3)\)"],answer=0),
 concept="In 3D, vectors perpendicular to one non-zero vector form a plane (2 free parameters).",
 theory=DOT+r"""
**Plane through the origin.** \(n_1x+n_2y+n_3z=0\) is a plane. \(\vec n=(n_1,n_2,n_3)\) is its **normal** (sticks straight out).

**Free variables.** 1 equation, 3 unknowns → 2 free choices → a plane.

**Analogy.** A table top and a pencil standing straight up from it. The pencil is the normal. Every direction on the table top is perpendicular to the pencil.
""",
 try_=r"Pick \(y=s\), \(z=t\). What is \(x\)?",hint="x = −2s − 3t.",
 steps=[(r"\(x=-2y-3z\).","Solve for x."),(r"\((x,y,z)=s(-2,1,0)+t(-3,0,1)\).","y = s, z = t free."),(r"It is the plane with normal \((1,2,3)\).","Two independent directions."),(r"Check: \((1,2,3)\cdot(-2,1,0)=0\), \((1,2,3)\cdot(-3,0,1)=0\).","Verified with sympy.")],
 why="One equation in 3 unknowns leaves 2 free parameters: a plane.",
 wrong=[None,"A line needs two independent equations in 3D.",r"E.g. \((-2,1,0)\) is a non-zero solution.",r"\((1,2,3)\cdot(1,2,3)=14\neq0\)."],
 trap="Thinking 'perpendicular to a vector' is a line in 3D. It's a plane.",
 variations=[("Also require ⟂ (0,0,1).",r"Adds z = 0: line \(t(-2,1,0)\)."),(r"\(x+2y+3z=6\).","Parallel plane, shifted off the origin."),("Find the unit normal.",r"\((1,2,3)/\sqrt{14}\).")],
 practice=dict(q=r"Which vector lies in the plane \(2x-y+z=0\)?",options=[r"\((1,2,0)\)",r"\((2,-1,1)\)",r"\((1,1,1)\)",r"\((0,1,2)\)"],answer=0,explain=r"\(2-2+0=0\) ✓. Option [[B]] is the normal itself (dot = 6)."),
 recap=["One equation in 3D → plane.","(1,2,3) is the normal.","Basis: (−2,1,0), (−3,0,1)."],
 trick="Normal sticks out; plane lies flat.",
),
dict(title="Plot T = {α(1, 2, 1)}",
 mcq=dict(stem=r"What does \(T=\{\alpha(1,2,1)\mid\alpha\in\mathbb{R}\}\) look like?",options=["A line through the origin in direction (1,2,1)","A plane","A single point","A line not through the origin"],answer=0),
 concept="The span of one non-zero vector is a line through the origin.",
 theory=SPAN+r"""
**Parametric form.** \((x,y,z)=(\alpha,2\alpha,\alpha)\). As \(\alpha\) runs over all reals, the point slides along a line.

**GeoGebra 3D.** Type `Line((0,0,0),(1,2,1))` or `T(a)=a*(1,2,1)` with a slider.

**Analogy.** A laser beam fired from the origin in both directions.
""",
 try_="List the points for α = −1, 0, 1, 2.",hint="Multiply each entry by α.",
 steps=[(r"\(\alpha=-1,0,1,2\): \((-1,-2,-1),(0,0,0),(1,2,1),(2,4,2)\).","Scale the vector."),("All lie on one straight line through the origin.","Same direction, different lengths."),(r"Equations: \(y=2x,\ z=x\).","Two conditions in 3D give a line.")],
 why=r"All points are multiples of one fixed vector.",
 wrong=[None,"A plane needs two independent directions.",r"\(\alpha\) varies, so infinitely many points.",r"\(\alpha=0\) gives the origin."],
 trap="Plotting only the point (1,2,1).",
 variations=[(r"\(\{(1,0,0)+\alpha(1,2,1)\}\).","Same direction, shifted line (not through origin)."),(r"\(\{\alpha(0,0,0)\}\).","Just the origin."),(r"\(\alpha\ge0\) only.","A ray (half-line).")],
 practice=dict(q=r"Is \((3,6,3)\) in \(T\)?",options=["Yes, α = 3","No","Yes, α = 1/3","Only if α can be negative"],answer=0,explain=r"\(3(1,2,1)=(3,6,3)\)."),
 recap=["Span of one vector = line.","Line passes through origin.",r"\(T\): \(y=2x,\ z=x\)."],
 trick="One vector, one line.",
),
dict(title="Plot S = {β(2, 7, 3)}",
 mcq=dict(stem=r"\(S=\{\beta(2,7,3)\}\) is…",options=["A line through the origin in direction (2,7,3)","The same line as T","A plane","A point"],answer=0),
 concept="Another 1D span; comparing it with T shows two different lines through the origin.",
 theory=SPAN+r"""
**Same line?** Two lines through the origin are the same only if the direction vectors are multiples. \((2,7,3)\) is not a multiple of \((1,2,1)\) (2/1 ≠ 7/2).

**Analogy.** Two laser beams from the same lamp in different directions.
""",
 try_="Is (2,7,3) a multiple of (1,2,1)?",hint="Compare 2/1, 7/2, 3/1.",
 steps=[(r"Points: \((0,0,0),(2,7,3),(4,14,6),(-2,-7,-3)\).","Scale."),("Line through the origin, direction (2,7,3).","Span of one vector."),("Ratios 2, 3.5, 3 differ → not parallel to T.","So S ≠ T; they meet only at the origin.")],
 why="Multiples of one non-zero vector form a line through the origin.",
 wrong=[None,"(2,7,3) is not a multiple of (1,2,1).","One direction only.","β varies."],
 trap="Assuming all lines through the origin are the same.",
 variations=[("Angle between S and T.",r"\(\cos\theta=\frac{(1,2,1)\cdot(2,7,3)}{\sqrt6\sqrt{62}}=\frac{19}{\sqrt{372}}\approx0.985\), about 9.9°."),("Is (4,14,6) in S?","Yes, β = 2."),("Do S and T intersect?","Only at the origin.")],
 practice=dict(q=r"Is \((1,3.5,1.5)\in S\)?",options=["Yes, β = 0.5","No","Yes, β = 2","Only at the origin"],answer=0,explain=r"\(0.5(2,7,3)=(1,3.5,1.5)\)."),
 recap=["S is a line through the origin.","Different direction from T.","They share only the origin."],
 trick="Check ratios to test 'same line'.",
),
dict(title="Plot W = {α(1,2,1) + β(2,7,3)}",
 mcq=dict(stem=r"\(W=\{\alpha(1,2,1)+\beta(2,7,3)\}\) is…",options=[r"The plane \(x+y-3z=0\) through the origin",r"A line",r"All of \(\mathbb{R}^3\)",r"The plane \(x+2y+z=0\)"],answer=0),
 concept="Span of two non-parallel vectors in ℝ³ is a plane; its normal is their cross product.",
 theory=SPAN+r"""
**Cross product.** \(\vec u\times\vec v=(u_2v_3-u_3v_2,\ u_3v_1-u_1v_3,\ u_1v_2-u_2v_1)\). It is perpendicular to both \(\vec u\) and \(\vec v\).

**Plane equation.** If \(\vec n=\vec u\times\vec v\), the span is \(\vec n\cdot(x,y,z)=0\).

**Analogy.** Two sticks from the same point on a table define the table's surface.
""",
 try_=r"Compute \((1,2,1)\times(2,7,3)\).",hint="First entry: 2·3 − 1·7.",
 steps=[(r"\((1,2,1)\times(2,7,3)=(6-7,\ 2-3,\ 7-4)=(-1,-1,3)\).","Cross product."),(r"Plane: \(-x-y+3z=0\), i.e. \(x+y-3z=0\).","Normal form."),(r"Check: \(1+2-3=0\) ✓, \(2+7-9=0\) ✓.","Both spanning vectors are on it."),("Contains both lines T and S.","α or β = 0.")],
 why="Two independent directions span a plane; the cross product gives its normal.",
 wrong=[None,"Two non-parallel vectors give more than a line.","Two vectors can't fill 3D.",r"\((2,7,3)\): \(2+14+3\neq0\), so not on that plane."],
 trap="Using one of the spanning vectors as the normal.",
 variations=[(r"Add a third vector \((3,9,4)\).",r"\((3,9,4)=(1,2,1)+(2,7,3)\) is in W: still a plane."),(r"Add \((0,0,1)\).",r"Not in W (\(-3\neq0\)): now all of \(\mathbb{R}^3\)."),("Is (5,1,2) in W?","5 + 1 − 6 = 0 ✓, yes.")],
 practice=dict(q=r"Normal of span\(\{(1,0,0),(0,1,1)\}\)?",options=[r"\((0,-1,1)\)",r"\((1,1,1)\)",r"\((0,1,1)\)",r"\((1,0,0)\)"],answer=0,explain=r"\((1,0,0)\times(0,1,1)=(0\cdot1-0\cdot1,\ 0\cdot0-1\cdot1,\ 1\cdot1-0\cdot0)=(0,-1,1)\)."),
 recap=["Span of 2 independent vectors = plane.","Normal = cross product.",r"W: \(x+y-3z=0\)."],
 trick="Two sticks make a table; cross them for the pencil.",
),
dict(title="Vectors perpendicular to all of W",
 mcq=dict(stem=r"All \((x,y,z)\) with \(w\cdot(x,y,z)=0\) for every \(w\in W\)?",options=[r"The line \(t(1,1,-3)\) (normal to W)",r"The plane W itself",r"Only \((0,0,0)\)",r"The line \(t(1,2,1)\)"],answer=0),
 concept="Orthogonal complement: W⊥ of a plane in ℝ³ is the normal line.",
 theory=DOT+r"""
**Orthogonal complement.** \(W^\perp=\{\vec x:\vec w\cdot\vec x=0\ \forall\vec w\in W\}\).

**Shortcut.** It's enough to be perpendicular to the spanning vectors. Then you're perpendicular to every combination: \((\alpha\vec u+\beta\vec v)\cdot\vec x=\alpha(\vec u\cdot\vec x)+\beta(\vec v\cdot\vec x)=0\).

**Dimensions.** \(\dim W+\dim W^\perp=3\). Plane (2) + line (1).

**Analogy.** The floor (W) and the vertical direction (W⊥).
""",
 try_=r"Solve \((1,2,1)\cdot\vec x=0\) and \((2,7,3)\cdot\vec x=0\).",hint="Same as the null space of the 2×3 matrix with these rows.",
 steps=[(r"\(x+2y+z=0\), \(2x+7y+3z=0\).","Two spanning vectors."),(r"Eliminate: \(3y+z=0\Rightarrow z=-3y\), then \(x=y\).","Row reduce."),(r"\((x,y,z)=t(1,1,-3)\).","One free variable → line."),(r"Same direction as the cross product \((-1,-1,3)\).","As expected.")],
 why="Perpendicular to both spanning vectors ⇒ perpendicular to the whole plane.",
 wrong=[None,"W's own vectors aren't perpendicular to each other in general.",r"\((1,1,-3)\) is non-zero and works.",r"\((1,2,1)\cdot(1,2,1)=6\neq0\)."],
 trap="Forgetting that being ⟂ to the two spanning vectors is enough.",
 variations=[(r"W = the xy-plane.",r"\(W^\perp\) = z-axis."),(r"W = line \(t(1,2,1)\).",r"\(W^\perp\) = plane \(x+2y+z=0\)."),(r"W = \(\mathbb{R}^3\).",r"\(W^\perp=\{\vec0\}\).")],
 practice=dict(q=r"\(V=\text{span}\{(1,0,1),(0,1,0)\}\). \(V^\perp\)?",options=[r"\(t(1,0,-1)\)",r"\(t(1,0,1)\)",r"\(t(0,1,0)\)",r"\(\{\vec0\}\)"],answer=0,explain=r"\(x+z=0\), \(y=0\) → \(t(1,0,-1)\)."),
 recap=["W⊥ = all vectors ⟂ to W.","Check against spanning vectors only.","Here: line t(1,1,−3)."],
 trick="Plane's complement in 3D = its normal line.",
),
dict(title="Null space of A = [1 2 3; 4 5 6; 7 8 9]",
 mcq=dict(stem=r"All \((x,y,z)\) with \(A\vec x=\vec0\) for \(A=\begin{bmatrix}1&2&3\\4&5&6\\7&8&9\end{bmatrix}\)?",options=[r"The line \(t(1,-2,1)\)",r"Only \((0,0,0)\)",r"A plane",r"The line \(t(1,2,1)\)"],answer=0),
 concept="Null space by row reduction; it is the set of vectors perpendicular to every row (like Q4–Q8).",
 theory=r"""
**Row reduction (Gaussian elimination).** Subtract multiples of rows to make zeros below each pivot. This doesn't change the solutions.

**Rank.** Number of non-zero rows after reduction (number of pivots).

**Free variables.** Unknowns without a pivot. Count = (number of columns) − rank. Each gives one direction in the null space.

**Link to previous questions.** \(A\vec x=0\) says \(\vec x\perp\) each row. Here row 3 = 2·row 2 − row 1, so the rows only span a plane. The vectors ⟂ to a plane form a line (Q8).

**Analogy.** Three witnesses, but one just repeats the other two. You really have only two pieces of information.
""",
 try_=r"Do R2 − 4R1 and R3 − 7R1.",hint="R2 becomes (0, −3, −6).",
 steps=[(r"R2−4R1: \((0,-3,-6)\). R3−7R1: \((0,-6,-12)\).","Clear the first column."),(r"R3−2R2: \((0,0,0)\). Rank = 2.","Third row was dependent."),(r"\(-3y-6z=0\Rightarrow y=-2z\). \(x+2y+3z=0\Rightarrow x=z\).","Back-substitute, z free."),(r"\(\vec x=t(1,-2,1)\).","One free variable → a line."),(r"Check: \(1-4+3=0\), \(4-10+6=0\), \(7-16+9=0\) ✓.","Verified in sympy."),("Link: the rows span a plane; the null space is its normal line (like W and W⊥).","Same idea as Q7–Q8.")],
 why=r"Rank 2 in 3 columns leaves 1 free variable; direction \((1,-2,1)\).",
 wrong=[None,r"\(\det A=0\), so non-zero solutions exist.","A plane would need rank 1.",r"\(A(1,2,1)=(8,20,32)\neq0\)."],
 trap="Assuming a 3×3 matrix with no zero entries must be invertible.",
 variations=[(r"Change 9 to 10.",r"\(\det=-3\neq0\): only \(\vec0\)."),(r"\(A\vec x=(6,15,24)\).",r"Particular \((1,1,1)\) plus null space: \((1,1,1)+t(1,-2,1)\)."),(r"\(A\vec x=(1,0,0)\).","No solution: (1,0,0) not in the column space.")],
 practice=dict(q=r"Null space of \(\begin{bmatrix}1&1&1\\2&2&2\\3&3&3\end{bmatrix}\)?",options=[r"The plane \(x+y+z=0\)",r"The line \(t(1,1,1)\)",r"Only \(\vec0\)",r"The line \(t(1,-1,0)\) only"],answer=0,explain="Rank 1, so 2 free variables: a plane. Option [[D]] is in it but is not all of it."),
 recap=["Row reduce; count pivots.","Free variables = columns − rank.",r"\(N(A)=\text{span}(1,-2,1)\)."],
 trick="Dependent rows → the null space grows.",
),
dict(title="Row space, column space and null space of A",
 mcq=dict(stem=r"For \(A=\begin{bmatrix}1&2&3\\4&5&6\\7&8&9\end{bmatrix}\): what are \(\mathscr R\) (rows), \(C\) (columns), \(N\)?",options=[r"\(\mathscr R\): plane \(x-2y+z=0\); \(C\): same plane; \(N\): line \(t(1,-2,1)\)",r"All three are \(\mathbb{R}^3\)",r"\(\mathscr R\) and \(C\) are lines; \(N\) is a plane",r"\(\mathscr R\): plane; \(C\): \(\mathbb{R}^3\); \(N=\{0\}\)"],answer=0),
 concept="The fundamental subspaces of a rank-2 3×3 matrix.",
 theory=SPAN+r"""
**Row space \(\mathscr R(A)\).** Span of the rows. Lives in input space \(\mathbb{R}^3\).

**Column space \(C(A)\).** Span of the columns = all outputs \(A\vec x\) (the range).

**Null space \(N(A)\).** Inputs sent to \(\vec0\).

**Rank.** \(\dim\mathscr R=\dim C=\) rank. **Rank–nullity:** rank + \(\dim N\) = number of columns.

**Analogy.** A juicer: the row space is what the machine 'notices' in the fruit, the null space is what it ignores, the column space is every juice it can make.
""",
 try_="Find the normal of the plane spanned by rows 1 and 2.",hint="(1,2,3) × (4,5,6).",
 steps=[(r"Rows: row3 = 2·row2 − row1. Span = plane. Normal: \((1,2,3)\times(4,5,6)=(-3,6,-3)\propto(1,-2,1)\). So \(\mathscr R: x-2y+z=0\).","Cross product."),(r"Columns: col3 = 2·col2 − col1. Normal: \((1,4,7)\times(2,5,8)=(-3,6,-3)\). So \(C: x-2y+z=0\) too.","Same normal by coincidence of this matrix."),(r"\(N=\{t(1,-2,1)\}\) (previous question).","Null space."),("Rank 2 + nullity 1 = 3 ✓.","Rank–nullity."),(r"GeoGebra: plot plane \(x-2y+z=0\) and line \(t(1,-2,1)\): the line is the plane's normal.","Visual check.")],
 why=r"Each set's spanning vectors satisfy the stated equation, and the dimensions fit rank 2.",
 wrong=[None,"Only if rank were 3; here det = 0.","Rank is 2, so row/column spaces are planes.","Row and column space always have the same dimension."],
 trap="Assuming row space and column space are always the same set. Same dimension, yes; same set only for special matrices (here it happens, since A and Aᵀ have the same null space).",
 variations=[(r"\(N(A^T)\).",r"Also \(t(1,-2,1)\) here."),(r"Matrix \(\begin{bmatrix}1&2\\2&4\\3&6\end{bmatrix}\).",r"Rank 1: row space line \(t(1,2)\) in \(\mathbb{R}^2\); column space line \(t(1,2,3)\) in \(\mathbb{R}^3\). Different spaces."),("Is (1,1,1) in C(A)?","1 − 2 + 1 = 0 ✓ yes: A(−1,1,0) = (1,1,1).")],
 practice=dict(q=r"Is \((2,3,4)\) in the column space of A?",options=["Yes","No","Only if rank is 3","Cannot tell"],answer=0,explain=r"\(2-2\cdot3+4=0\) ✓, so it is on the plane \(x-2y+z=0\). Direct check: \(A(-1,1,\tfrac13)=(-1+2+1,\ -4+5+2,\ -7+8+3)=(2,3,4)\)."),
 recap=["Row space ⟂ null space.","dim(row) = dim(col) = rank.","Here both are the plane x − 2y + z = 0."],
 trick="R and C share the rank; N fills the rest.",
),
dict(title="Row space ⟂ null space",
 mcq=dict(stem=r"Is every vector of \(\mathscr R\) perpendicular to every vector of \(N\)?",options=["Yes, always (for any matrix)","Only for this matrix","No","Only for square matrices"],answer=0),
 concept="Fundamental theorem: the row space and null space are orthogonal complements.",
 theory=DOT+r"""
**Proof idea.** If \(A\vec x=\vec0\), each row \(\vec r_i\) has \(\vec r_i\cdot\vec x=0\). Any row-space vector is \(\sum c_i\vec r_i\), so its dot with \(\vec x\) is \(\sum c_i(\vec r_i\cdot\vec x)=0\).

**Analogy.** A microphone hears only certain directions (rows). Sounds from directions it is deaf to (null space) are perfectly 'sideways' to what it hears.
""",
 try_=r"Dot \((1,2,3)\) with \((1,-2,1)\).",hint="1 − 4 + 3.",
 steps=[(r"\((1,2,3)\cdot(1,-2,1)=0\), \((4,5,6)\cdot(1,-2,1)=0\), \((7,8,9)\cdot(1,-2,1)=0\).","Each row ⟂ null vector."),("Combinations of rows stay perpendicular (linearity of the dot product).","Proof idea above."),("So yes, always.","Holds for every matrix.")],
 why=r"\(A\vec x=0\) literally says each row dotted with \(\vec x\) is 0.",
 wrong=[None,"The proof works for every matrix.",r"Direct check shows dots are 0.","Rectangular matrices too."],
 trap="Thinking it's a coincidence of the numbers.",
 variations=[("Column space ⟂ which space?",r"\(N(A^T)\), the left null space."),("Dimensions in ℝⁿ.","dim R + dim N = n."),(r"If \(\mathscr R=\mathbb{R}^3\), what is N?",r"\(\{\vec0\}\).")],
 practice=dict(q=r"\(A\) is 2×3 with rank 2. \(\dim N(A)\)?",options=["1","2","0","3"],answer=0,explain="Columns − rank = 3 − 2 = 1."),
 recap=["Rows ⟂ null space, always.","Follows directly from Ax = 0.","Dimensions add to the number of columns."],
 trick="What A sees (rows) is perpendicular to what A ignores (null).",
),
dict(title="Where does B send the line x + 2y = 4?",
 mcq=dict(stem=r"\(B=\begin{bmatrix}1&2\\2&4\end{bmatrix}\). Image of \(x+2y=4\)? And of \(=10, 62, 1800\)?",options=[r"Single points: \((4,8),(10,20),(62,124),(1800,3600)\)",r"Lines parallel to \(x+2y=k\)",r"The whole line \(y=2x\) each time",r"The origin each time"],answer=0),
 concept="A rank-1 matrix squashes each line parallel to its null space to a single point.",
 theory=r"""
**Compute \(B(x,y)\).** \(B(x,y)=(x+2y,\ 2x+4y)=(x+2y)\,(1,2)\).

**Key observation.** The output depends only on the number \(x+2y\). Every point with the same \(x+2y=k\) lands on the same spot \(k(1,2)=(k,2k)\).

**Parallel lines.** \(x+2y=k\) for different \(k\) are parallel to the null-space line \(x+2y=0\).

**Analogy.** A ticket machine that reads only your total fare. Different coin mixes with the same total give the same ticket.
""",
 try_=r"Take two points on \(x+2y=4\): \((4,0)\) and \((0,2)\). Apply \(B\).",hint="(4,0) → (4, 8).",
 steps=[(r"\(B(4,0)=(4,8)\). \(B(0,2)=(4,8)\).","Same output!"),(r"General point \((4-2t,t)\): \(B=(4,8)\).","Verified with sympy for all t."),(r"So the line \(x+2y=4\) collapses to the point \((4,8)\).","Whole line → one point."),(r"Similarly: \(x+2y=10\to(10,20)\), \(62\to(62,124)\), \(1800\to(1800,3600)\).",r"\(k\to(k,2k)\).")],
 why=r"\(B(x,y)=(x+2y)(1,2)\), which is constant on each line \(x+2y=k\).",
 wrong=[None,"Invertible matrices map lines to lines; B is singular and crushes these lines.","The union of all images is y = 2x, but each single line goes to one point.","Only k = 0 goes to the origin."],
 trap="Expecting a line to always map to a line.",
 variations=[(r"Image of the line \(y=0\) (x-axis).",r"\(B(t,0)=t(1,2)\): the whole line \(y=2x\)."),(r"Image of \(x+2y=-3\).",r"\((-3,-6)\)."),(r"Which points map to \((5,10)\)?",r"The line \(x+2y=5\).")],
 practice=dict(q=r"\(B\) sends \((2,1)\) to?",options=[r"\((4,8)\)",r"\((4,5)\)",r"\((2,1)\)",r"\((0,0)\)"],answer=0,explain=r"\(2+2=4\), \(4+4=8\). And \((2,1)\) is on \(x+2y=4\), consistent."),
 recap=[r"\(B\vec v=(x+2y)(1,2)\).",r"Line \(x+2y=k\) → point \((k,2k)\).","Lines parallel to the null space collapse."],
 trick="Same 'x + 2y' total → same output.",
),
dict(title="Where does B send x + 2y = k in general?",
 mcq=dict(stem=r"\(B\) maps the line \(x+2y=k\) to…",options=[r"The point \((k,2k)\)",r"The line \(y=2x+k\)",r"The point \((2k,k)\)",r"The origin"],answer=0),
 concept="Generalising: the fibre (preimage) of each output point is a line parallel to the null space.",
 theory=r"""
**Pre-image.** The set of inputs that map to a given output. For \(B\), the pre-image of \((k,2k)\) is the line \(x+2y=k\).

**Structure.** Pre-image = one particular solution + the null space. Here \((k,0)+t(-2,1)\).

**Analogy.** Many routes, one destination.
""",
 try_=r"Apply \(B\) to \((k,0)\).",hint="(k, 2k).",
 steps=[(r"\(B(k-2t,t)=(k-2t+2t,\ 2k-4t+4t)=(k,2k)\).","Direct computation."),(r"So \(x+2y=k\mapsto(k,2k)\).","Whole line → one point."),(r"\(k=0\) gives the null space → origin.","Special case.")],
 why=r"Output = \((x+2y)(1,2)=k(1,2)\).",
 wrong=[None,"Images are points, not lines.",r"Swapped coordinates; output is \(k\cdot\)col1 \(=(k,2k)\).","Only when k = 0."],
 trap="Swapping the coordinates of the output.",
 variations=[(r"Same for \(\begin{bmatrix}1&3\\2&6\end{bmatrix}\).",r"Line \(x+3y=k\to(k,2k)\)."),(r"\(\begin{bmatrix}2&4\\1&2\end{bmatrix}\).",r"\(x+2y=k\to(2k,k)\)."),("Which outputs are impossible?",r"Any not on \(y=2x\).")],
 practice=dict(q=r"\(B\) maps \(x+2y=-1\) to?",options=[r"\((-1,-2)\)",r"\((-2,-1)\)",r"\((1,2)\)",r"\((0,0)\)"],answer=0,explain=r"\(k=-1\Rightarrow(k,2k)=(-1,-2)\)."),
 recap=[r"\(x+2y=k\to(k,2k)\).","Pre-image = particular + null space.","Every output point has a whole line of inputs."],
 trick="k in, (k, 2k) out.",
),
dict(title="Range of B",
 mcq=dict(stem=r"Range of \(B=\begin{bmatrix}1&2\\2&4\end{bmatrix}\)?",options=[r"The line \(y=2x\) (span of (1,2))",r"All of \(\mathbb{R}^2\)",r"The line \(x+2y=0\)",r"Only the origin"],answer=0),
 concept="Range (image) = column space; for a rank-1 2×2 matrix it is a line.",
 theory=r"""
**Range.** All outputs \(B\vec v\). Equal to the span of the columns.

**Here.** Columns \((1,2)\) and \((2,4)=2(1,2)\). Span = line through \((1,2)\).

**Analogy.** A projector that can only shine along one strip of wall.
""",
 try_="Are the columns parallel?",hint="(2,4) = 2·(1,2).",
 steps=[(r"Columns \((1,2),(2,4)\) are parallel.","Second = 2 × first."),(r"Range = \(\{s(1,2)\}\) = line \(y=2x\).","Span of one direction."),(r"Every \(s\) is hit: \(B(s,0)=(s,2s)\).","So the whole line is reached."),("Range (y = 2x) ≠ null space (x + 2y = 0); they are even perpendicular here because B is symmetric.","Don't mix them up.")],
 why=r"\(B\vec v=(x+2y)(1,2)\) is always a multiple of \((1,2)\), and every multiple occurs.",
 wrong=[None,r"\((1,0)\) is never an output.","That is the null space.","Range of the zero matrix only."],
 trap="Confusing range (outputs) and null space (inputs crushed).",
 variations=[(r"Range of \(\begin{bmatrix}2&3\\3&4\end{bmatrix}\).",r"All \(\mathbb{R}^2\) (det ≠ 0)."),(r"Range of \(\begin{bmatrix}1&3\\2&6\end{bmatrix}\).",r"Also \(y=2x\)."),("Is (3,5) in the range of B?","No: 5 ≠ 6.")],
 practice=dict(q=r"Range of \(\begin{bmatrix}3&-6\\1&-2\end{bmatrix}\)?",options=[r"Line through \((3,1)\)",r"Line through \((1,3)\)",r"\(\mathbb{R}^2\)",r"Line \(x-2y=0\) through (2,1)"],answer=0,explain=r"Columns \((3,1)\) and \((-6,-2)=-2(3,1)\). Span is the line through (3,1). Option [[D]] is the null space."),
 recap=["Range = span of columns.",r"B: the line \(y=2x\).","Dimension 1 = rank."],
 trick="Range lives in the columns.",
),
dict(title=r"“B collapses a dimension”",
 mcq=dict(stem=r"What does '\(B\) collapses a dimension' mean?",options=[r"B squashes the 2D plane onto a 1D line; a 1D family of inputs is lost",r"B deletes one coordinate",r"B maps everything to 0",r"B is invertible"],answer=0),
 concept="Rank–nullity: dim(input) = rank + nullity. Singular matrices lose dimensions.",
 theory=r"""
**Rank–nullity theorem.** For an m×n matrix: rank + dim(null space) = n.

**For B.** n = 2, rank = 1, nullity = 1. The plane (2D) goes onto a line (1D). The lost direction is the null-space direction \((-2,1)\).

**Determinant.** \(\det B=0\): areas are squashed to 0.

**Consequences.** Not invertible; many inputs share an output; some outputs are impossible.

**Analogy.** Taking a photo of a 3D scene. Depth is lost. Many 3D points land on the same pixel.
""",
 try_=r"What is \(\det B\)?",hint="1·4 − 2·2.",
 steps=[(r"\(\det B=0\).","Area scale factor is 0."),("Rank 1, nullity 1, 1 + 1 = 2 ✓.","Rank–nullity."),(r"Each line \(x+2y=k\) shrinks to one point; the family of these lines (1D) becomes the range (1D).","2D → 1D."),("So one dimension is 'collapsed'.","The null-space direction is lost.")],
 why="Rank 1 < 2 inputs: the map flattens the plane onto a line.",
 wrong=[None,r"It's not deleting a coordinate; outputs are \((s,2s)\), both coordinates vary.",r"Only the null space goes to 0.",r"det = 0 ⇒ not invertible."],
 trap="Thinking 'collapse' means output has fewer numbers. Output is still in ℝ², just confined to a line.",
 variations=[(r"3×3 matrix with rank 1.","Collapses 2 dimensions: space → line."),("Invertible matrix.","Collapses nothing."),("Zero 2×2 matrix.","Collapses both dimensions.")],
 practice=dict(q="A 3×3 matrix has a 2D null space. Its range is…",options=["A line","A plane","All of ℝ³","A point"],answer=0,explain="Rank = 3 − 2 = 1, so the range is a line."),
 recap=["Rank + nullity = number of columns.","B: plane → line.","det = 0 ⇔ a dimension collapses."],
 trick="Lost dimensions hide in the null space.",
),
]
