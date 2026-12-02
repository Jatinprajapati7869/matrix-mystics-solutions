MODULE = dict(
 num=5, title="Building a matrix from subspaces",
 blurb="Orthogonal complements, designing a matrix with a given null space and column space, and the row-space bijection.",
 primer=r"""
This module runs the ideas backwards. Instead of 'given a matrix, find its subspaces', you **pick** subspaces and **build** a matrix.

**Orthogonal complement.** \(S^\perp\) = all vectors perpendicular to everything in \(S\). In \(\mathbb{R}^3\), a plane's complement is its normal line.

**Recipe.** To get null space \(N\) and column space \(C\) (with \(\dim N^\perp=\dim C\)): pick a basis \(\vec r_1,\vec r_2\) of \(N^\perp\) and \(\vec c_1,\vec c_2\) of \(C\), then \(M=\vec c_1\vec r_1^T+\vec c_2\vec r_2^T\).

**Big theorem.** \(M\) maps its row space one-to-one and onto its column space. This is a **bijection**.

The answers here are **examples**. Many correct choices exist; we show one and check it.
""",
 cheats=[
  r"Example: \(S_1=\{z=0\}\), \(S_2=\{x+y-z=0\}\).",
  r"\(S_3=S_1^\perp=\)span\((0,0,1)\); \(S_4=S_2^\perp=\)span\((1,1,-1)\).",
  r"\(M=\begin{bmatrix}1&0&0\\0&1&0\\1&1&0\end{bmatrix}\): \(N(M)=S_3\), \(C(M)=S_2\).",
  r"\(S_1=R(M)\) (row space), \(S_4=N(M^T)\) (left null space).",
  r"\(M\) restricted to \(S_1\) is a bijection \(S_1\to S_2\): \((x,y,0)\mapsto(x,y,x+y)\).",
  r"\(\dim S+\dim S^\perp=n\).",
 ],
)

QUESTIONS = [
dict(title="Two 2D subspaces of ℝ³",
 mcq=dict(stem=r"Which is a 2-dimensional subspace of \(\mathbb{R}^3\)?",options=[r"The plane \(x+y-z=0\)",r"The plane \(z=1\)",r"The line \(t(1,1,1)\)",r"The sphere \(x^2+y^2+z^2=1\)"],answer=0),
 concept="A 2D subspace of ℝ³ is a plane through the origin.",
 theory=r"""
**Subspace.** Contains \(\vec0\), closed under adding and scaling.

**In \(\mathbb{R}^3\)** the subspaces are: \(\{\vec0\}\), lines through 0, planes through 0, and \(\mathbb{R}^3\).

**Our picks.** \(S_1\) = the floor \(z=0\) = span\(\{(1,0,0),(0,1,0)\}\). \(S_2\) = plane \(x+y-z=0\) = span\(\{(1,0,1),(0,1,1)\}\).

**Analogy.** Sheets of paper through a fixed pin (the origin).
""",
 try_=r"Does the plane \(z=1\) contain \((0,0,0)\)?",hint="Put z = 0.",
 steps=[(r"\(S_1=\{(x,y,0)\}\): contains 0, closed under +, scaling. Basis \((1,0,0),(0,1,0)\): dim 2.","Check rules."),(r"\(S_2=\{x+y-z=0\}\): solutions of a homogeneous equation form a subspace. Basis \((1,0,1),(0,1,1)\).","Two free variables."),("Both are planes through the origin.","Answer.")],
 why="It's a plane through the origin: 2 free directions and closed under the operations.",
 wrong=[None,"Misses the origin; not a subspace.","A line is 1-dimensional.","Not closed under scaling (2v leaves the sphere)."],
 trap="Forgetting the plane must pass through the origin.",
 note="Any two planes through the origin work. These are just convenient choices.",
 variations=[("Two 1D subspaces.","Two lines through the origin."),("Are S₁ and S₂ the same?","No: (1,0,1) ∉ S₁."),("What is S₁ ∩ S₂?","z = 0 and x + y = 0: the line t(1,−1,0).")],
 practice=dict(q="Which set is a subspace of ℝ³?",options=[r"\(\{(x,y,z): 2x=y\}\)",r"\(\{(x,y,z): x+y=3\}\)",r"\(\{(x,y,z): x\ge0\}\)",r"\(\{(1,1,1)\}\)"],answer=0,explain="Homogeneous linear condition → subspace (a plane). The others fail to contain 0 or fail scaling."),
 recap=["2D subspace = plane through 0.",r"\(S_1: z=0\).",r"\(S_2: x+y-z=0\)."],
 trick="Subspace must pass the 'zero test'.",
),
dict(title="Orthogonal complements S₃ and S₄",
 mcq=dict(stem=r"\(S_3=S_1^\perp\), \(S_4=S_2^\perp\) for \(S_1:z=0\), \(S_2:x+y-z=0\)?",options=[r"\(S_3\)=span\((0,0,1)\), \(S_4\)=span\((1,1,-1)\)",r"\(S_3\)=span\((1,1,-1)\), \(S_4\)=span\((0,0,1)\)",r"Both planes",r"Both \(\{0\}\)"],answer=0),
 concept="Orthogonal complement of a plane in ℝ³ is its normal line.",
 theory=r"""
**Definition.** \(S^\perp=\{\vec v:\vec v\cdot\vec s=0\ \forall\vec s\in S\}\).

**Plane \(n\cdot x=0\).** Its complement is span\((\vec n)\).

**Dimensions.** \(2+1=3\).

**Analogy.** Floor and vertical.
""",
 try_="Read the normal from each plane equation.",hint="z = 0 is 0x + 0y + 1z = 0.",
 steps=[(r"\(S_1: 0x+0y+1z=0\) → normal \((0,0,1)\). \(S_3=\)span\((0,0,1)\) (z-axis).","Normal line."),(r"\(S_2: 1x+1y-1z=0\) → normal \((1,1,-1)\). \(S_4=\)span\((1,1,-1)\).","Normal line."),(r"Check: \((1,1,-1)\cdot(1,0,1)=0\), \((1,1,-1)\cdot(0,1,1)=0\) ✓.","Against the basis.")],
 why="Normals of the planes.",
 wrong=[None,"Swapped.","Complement of a plane in ℝ³ is 1D.","Planes have non-zero normals."],
 trap="Swapping which complement goes with which plane.",
 variations=[(r"Complement of a line t(1,2,3).","Plane x + 2y + 3z = 0."),(r"\((S^\perp)^\perp\)?","S again."),(r"Complement of ℝ³.","{0}.")],
 practice=dict(q=r"Complement of the plane \(2x-y+3z=0\)?",options=[r"span\((2,-1,3)\)",r"span\((1,2,0)\)",r"The plane itself",r"\(\{0\}\)"],answer=0,explain="The normal vector's coefficients."),
 recap=["Plane ⊥ = normal line.",r"\(S_3\) = z-axis.",r"\(S_4\)=span(1,1,−1)."],
 trick="Read the coefficients: that's the normal.",
),
dict(title="Build M with null space S₃ and column space S₂",
 mcq=dict(stem=r"Which \(M\) has \(N(M)=S_3=\)span\((0,0,1)\) and \(C(M)=S_2=\{x+y-z=0\}\)?",options=[r"\(\begin{bmatrix}1&0&0\\0&1&0\\1&1&0\end{bmatrix}\)",r"\(\begin{bmatrix}1&0&1\\0&1&1\\0&0&0\end{bmatrix}\)",r"\(\begin{bmatrix}0&0&1\\0&0&1\\0&0&0\end{bmatrix}\)",r"\(I_3\)"],answer=0),
 concept="Designing a matrix: column space from the chosen columns, null space from a zero column / chosen rows.",
 theory=r"""
**Column space.** Put spanning vectors of \(S_2\) as columns.

**Null space.** \(M\vec e_3=\) column 3. Make column 3 zero, so \((0,0,1)\in N(M)\). With rank 2, \(N\) is exactly 1D, so \(N=S_3\).

**General recipe.** \(M=\vec c_1\vec r_1^T+\vec c_2\vec r_2^T\) with \(\{\vec r_i\}\) a basis of \(S_3^\perp=S_1\) and \(\{\vec c_i\}\) a basis of \(S_2\).

**Analogy.** Wiring a control panel: knobs x and y drive the outputs; knob z is disconnected.
""",
 try_="Columns: (1,0,1), (0,1,1), (0,0,0).",hint="Write them side by side.",
 steps=[(r"\(M=\begin{bmatrix}1&0&0\\0&1&0\\1&1&0\end{bmatrix}\).","Columns (1,0,1),(0,1,1),0."),(r"\(C(M)\)=span\(\{(1,0,1),(0,1,1)\}=S_2\).","Columns span S₂."),(r"\(M(0,0,1)=0\), rank 2 ⇒ \(N(M)\)=span\((0,0,1)=S_3\).","Rank–nullity: 3 − 2 = 1."),("Verified with sympy.","")],
 why="Its columns span S₂, its third column is zero, and rank 2 fixes the null space to the z-axis.",
 wrong=[None,"Columns (1,0,0),(0,1,0),(1,1,0): span z = 0, not S₂; null space span(1,1,−1).","Rank 1.","Null space {0}."],
 trap="Putting the spanning vectors as rows instead of columns.",
 note="Many matrices work, e.g. any M = [c₁ c₂ 0] with c₁, c₂ a basis of S₂.",
 variations=[("Null space S₄ instead.",r"Need rows spanning \(S_4^\perp=S_2\)."),("Column space S₁, null space S₃.",r"\(\text{diag}(1,1,0)\)."),("Null space S₁ (2D), column space a line.","Rank 1: M = c rᵀ with r = (0,0,1).")],
 practice=dict(q=r"Matrix with null space span\((1,0,0)\) and column space \(z=0\)?",options=[r"\(\begin{bmatrix}0&1&0\\0&0&1\\0&0&0\end{bmatrix}\)",r"\(\text{diag}(1,1,0)\)",r"\(\text{diag}(0,1,1)\)",r"\(I_3\)"],answer=0,explain="Column 1 = 0 (kills (1,0,0)); columns 2,3 are (1,0,0),(0,1,0), spanning z = 0. Rank 2. Option [[C]]'s columns span y,z instead."),
 recap=["Columns → column space.","Zero column / rank → null space.","Check rank–nullity."],
 trick="Columns build the range; zero columns build the null space.",
),
dict(title="What do S₁ and S₄ represent?",
 mcq=dict(stem=r"For our \(M\), \(S_1\) and \(S_4\) are…",options=[r"\(S_1=R(M)\) (row space), \(S_4=N(M^T)\) (left null space)",r"\(S_1=C(M)\), \(S_4=N(M)\)",r"Both null spaces",r"Unrelated to M"],answer=0),
 concept="Completing the four subspaces: S₁ = S₃⊥ = row space; S₄ = S₂⊥ = left null space.",
 theory=r"""
**Row space = (null space)\(^\perp\).** \(N(M)=S_3\Rightarrow R(M)=S_3^\perp=S_1\).

**Left null space = (column space)\(^\perp\).** \(C(M)=S_2\Rightarrow N(M^T)=S_2^\perp=S_4\).

**Analogy.** Four rooms of the same house: inputs that matter (row), inputs ignored (null), outputs reachable (column), outputs impossible (left null).
""",
 try_=r"Rows of M are (1,0,0),(0,1,0),(1,1,0). What do they span?",hint="z = 0.",
 steps=[(r"Rows span \(\{z=0\}=S_1\).","Row space."),(r"\(M^T(1,1,-1)=(1-1,\ 1-1,\ 0)=\vec0\).","So S₄ ⊆ N(Mᵀ); dims match (3 − 2 = 1)."),(r"So \(S_1=R(M)\), \(S_4=N(M^T)\).","Answer.")],
 why="They are the perpendicular partners of N(M) and C(M).",
 wrong=[None,"C(M) = S₂, N(M) = S₃.","S₁ is 2D, not a null space here.","They are determined by M."],
 trap="Matching complements to the wrong side (input vs output).",
 variations=[("Dimensions of all four.","2, 1, 2, 1."),("If M were invertible?","S₃ = S₄ = {0}."),("Is (1,1,1) in S₄?","No.")],
 practice=dict(q="The left null space is perpendicular to…",options=["The column space","The row space","The null space","Nothing"],answer=0,explain="N(Mᵀ) ⟂ C(M)."),
 recap=["S₁ = row space.","S₄ = left null space.","Complements pair across."],
 trick="Row ⟂ Null; Column ⟂ Left-null.",
),
dict(title="A bijection from S₁ to S₂",
 mcq=dict(stem=r"Is \(\vec x\mapsto M\vec x\) a bijection from \(S_1\) (row space) to \(S_2\) (column space)?",options=["Yes: one-to-one and onto",r"No: \(\dim S_1\neq\dim S_2\)","Only onto","Only one-to-one"],answer=0),
 concept="Any matrix restricted to its row space is an invertible map onto its column space.",
 theory=r"""
**Bijection.** One-to-one (no two inputs share an output) and onto (every target reached).

**One-to-one on \(S_1\).** If \(M\vec u=M\vec v\) with \(\vec u,\vec v\in S_1\), then \(\vec u-\vec v\in S_1\cap N(M)=S_1\cap S_1^\perp=\{\vec0\}\).

**Onto \(S_2\).** Any output is \(M\vec x\). Split \(\vec x=\vec x_r+\vec x_n\) (row part + null part). \(M\vec x=M\vec x_r\), and \(\vec x_r\in S_1\).

**Analogy.** A shadow puppet: the 'null' direction (towards the lamp) doesn't change the shadow; every other change shows up exactly once.
""",
 try_=r"Apply M to \((x,y,0)\).",hint="(x, y, x+y).",
 steps=[(r"\(M(x,y,0)=(x,y,x+y)\).","Direct."),(r"One-to-one: output tells you \(x,y\) back.","Read first two entries."),(r"Onto: any \((a,b,a+b)\in S_2\) comes from \((a,b,0)\).","Every point of S₂."),("Yes, it is a linear bijection (isomorphism).","Both 2D.")],
 why="The null-space part is removed by restricting to S₁, leaving an invertible map.",
 wrong=[None,"Both are 2D.","It's also one-to-one.","It's also onto."],
 trap="Thinking M can't be inverted at all because det = 0. It can on the right subspace.",
 variations=[("Inverse map S₂ → S₁.","(a, b, c) ↦ (a, b, 0)."),("Bijection ℝ³ → S₂?","No: (0,0,1) and 0 both map to 0."),("Rank r matrix in general.","R(M) ↔ C(M), both r-dimensional.")],
 practice=dict(q=r"For \(B=\begin{bmatrix}1&2\\2&4\end{bmatrix}\), which set does B map bijectively onto its range?",options=[r"span\((1,2)\)",r"span\((-2,1)\)",r"\(\mathbb{R}^2\)",r"\(\{0\}\)"],answer=0,explain="The row space span(1,2) maps one-to-one onto the column space span(1,2)."),
 recap=["Restrict to the row space.","Then M is one-to-one and onto C(M).","S₁ ↔ S₂ via (x,y,0) ↦ (x,y,x+y)."],
 trick="Throw away the null part; what's left is invertible.",
),
]
