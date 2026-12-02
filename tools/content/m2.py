MODULE = dict(
 num=2, title="Codes, cafés and Markov chains",
 blurb="Hill cipher decoding, solving and over-solving systems, least squares, and long-run behaviour of Markov chains.",
 primer=r"""
This module shows matrices doing real jobs.

**Hill cipher.** Letters become numbers. Pairs of numbers get multiplied by a matrix to hide them. To decode, multiply by the **inverse** matrix.

**Systems of equations.** Two equations, two unknowns usually have one answer. Three equations, two unknowns usually have **no** exact answer. Then we find the "best fit" using **least squares**: make the total squared error as small as possible.

**Markov chains.** People move between states with fixed probabilities each step. Put the probabilities in a **transition matrix** \(P\). After many steps the numbers settle into a **steady state** \(\pi\) with \(\pi P=\pi\). The start does not matter in the long run (for nice chains like these).
""",
 cheats=[
  r"Hill cipher: encrypt \(\vec c=K\vec p\), decrypt \(\vec p=K^{-1}\vec c\).",
  r"\(K=\begin{pmatrix}2&3\\3&4\end{pmatrix}\Rightarrow K^{-1}=\begin{pmatrix}-4&3\\3&-2\end{pmatrix}\) (det = −1).",
  r"\(A\vec x=\vec b\) solvable \(\iff\operatorname{rank}A=\operatorname{rank}[A|\vec b]\).",
  r"Least squares: solve \(A^TA\hat x=A^T\vec b\).",
  r"Café best fit: \(A=280,\ C=1210/3\approx403.33\).",
  r"Markov steady state: \(\pi P=\pi\), entries of \(\pi\) add to 1.",
  r"2-state chain: \(\pi_1=\frac{q}{p+q}\) where \(p\) = P(1→2), \(q\) = P(2→1).",
  r"Happy/Stressed → 5/12 : 7/12 → ≈417 : 583 people.",
  r"Park/Apartment/Restaurant → 49 : 43 : 30 (out of 122) → ≈402 : 352 : 246.",
 ],
)

MARKOV_THEORY = r"""
**State.** Where a person is right now (e.g. Happy or Stressed).

**Transition probability.** The chance of moving from one state to another in one step. All arrows leaving a state add up to 1.

**Transition matrix \(P\).** Row \(i\), column \(j\) = probability of going from state \(i\) to state \(j\). Each row adds to 1.

**Update rule.** If \(\vec v\) is a row of head-counts now, next step is \(\vec vP\).

**Steady state.** A distribution \(\pi\) that does not change: \(\pi P=\pi\). For chains where every state can reach every other and there is no fixed cycle, \(\vec vP^k\to\) (total) \(\times\,\pi\) whatever the start.

**Analogy.** A busy mall with many shops. People keep moving, but after a while each shop always has about the same crowd. Individuals change; the totals don't.
"""

QUESTIONS = [
dict(title="Decrypting the Hill cipher: SUDARSHANA",
 mcq=dict(stem=r"Ciphertext \(96,134,6,9,88,123,14,21,26,39\) was made with \(K=\begin{pmatrix}2&3\\3&4\end{pmatrix}\) on pairs. How do you decrypt?",
  options=[r"Multiply each pair by \(K^{-1}=\begin{pmatrix}-4&3\\3&-2\end{pmatrix}\)",r"Multiply each pair by \(K\) again",r"Divide each number by 2, 3 or 4",r"Multiply each pair by \(K^T\)"],answer=0),
 concept="Decoding a linear cipher by applying the inverse matrix.",
 theory=r"""
**Encoding letters.** A=0, B=1, …, Z=25. SUDARSHANA → 18 20 3 0 17 18 7 0 13 0.

**Pairs as vectors.** Group into pairs: (18,20), (3,0), (17,18), (7,0), (13,0).

**Encryption.** Each pair \(\vec p\) becomes \(\vec c=K\vec p\). Example: \(K(18,20)=(2\cdot18+3\cdot20,\ 3\cdot18+4\cdot20)=(96,134)\).

**Decryption.** Undo with \(K^{-1}\): \(\vec p=K^{-1}\vec c\). It works because \(K^{-1}K=I\).

**Inverse.** \(\det K=8-9=-1\), so \(K^{-1}=\frac1{-1}\begin{pmatrix}4&-3\\-3&2\end{pmatrix}=\begin{pmatrix}-4&3\\3&-2\end{pmatrix}\).

**Note on mod 26.** The real Hill cipher works "mod 26" (wrap-around after 25). This question skips that, so normal arithmetic is enough. Since \(\det=-1\), \(K^{-1}\) has whole numbers and also works mod 26.

**Analogy.** A lock and its key. \(K\) locks, \(K^{-1}\) unlocks.
""",
 try_=r"Decrypt the first pair \((96,134)\) with \(K^{-1}\).",hint=r"\(-4\cdot96+3\cdot134\).",
 steps=[
  (r"Find \(K^{-1}=\begin{pmatrix}-4&3\\3&-2\end{pmatrix}\).","det = −1, swap–negate–divide."),
  (r"\((96,134)\to(-384+402,\ 288-268)=(18,20)\) = S U.","Multiply by the inverse."),
  (r"\((6,9)\to(-24+27,\ 18-18)=(3,0)\) = D A.","Same."),
  (r"\((88,123)\to(-352+369,\ 264-246)=(17,18)\) = R S.","Same."),
  (r"\((14,21)\to(-56+63,\ 42-42)=(7,0)\) = H A.","Same."),
  (r"\((26,39)\to(-104+117,\ 78-78)=(13,0)\) = N A.","Same."),
  (r"Read off: S U D A R S H A N A ✓.","Numbers back to letters (verified in Python)."),
 ],
 why=r"\(K^{-1}K=I\), so \(K^{-1}(K\vec p)=\vec p\).",
 wrong=[None,r"\(K\) twice gives \(K^2\vec p\): scrambles more.","Each output mixes two letters, so you can't divide one number to undo it.",r"\(K^T=K\) here (symmetric), so it is the same as encrypting again."],
 trap="Thinking a matrix can be undone entry by entry.",
 variations=[
  (r"Key \(\begin{pmatrix}1&2\\2&4\end{pmatrix}\).",r"\(\det=0\): no inverse. Two different messages can give the same ciphertext, so decoding is impossible."),
  ("Use mod 26.",r"Need \(\det K\) to have an inverse mod 26 (gcd(det, 26) = 1). Then \(K^{-1}\equiv\det^{-1}\cdot\text{adj}(K)\pmod{26}\)."),
  ("Encrypt instead: what is HI?",r"H=7, I=8: \(K(7,8)=(14+24,\ 21+32)=(38,53)\)."),
 ],
 practice=dict(q=r"Key \(K=\begin{pmatrix}1&1\\1&2\end{pmatrix}\). Ciphertext pair \((7,11)\). What is the plaintext pair?",options=[r"\((3,4)\) = D E",r"\((4,3)\) = E D",r"\((18,29)\)",r"\((7,4)\)"],answer=0,
  explain=r"\(\det=1\), \(K^{-1}=\begin{pmatrix}2&-1\\-1&1\end{pmatrix}\). \((14-11,\ -7+11)=(3,4)\). Check: \(K(3,4)=(7,11)\) ✓."),
 recap=["Letters → numbers → pairs.",r"Encrypt with \(K\), decrypt with \(K^{-1}\).","SUDARSHANA comes back exactly."],
 trick="The key that locks needs its inverse to unlock.",
),
dict(title="Baker's Café: adult and child costs",
 mcq=dict(stem=r"\(3A+C=1200\), \(A+2C=1000\). Find \(A\) and \(C\).",options=[r"\(A=280,\ C=360\)",r"\(A=360,\ C=280\)",r"\(A=300,\ C=300\)",r"\(A=400,\ C=0\)"],answer=0),
 concept="Solving two linear equations in two unknowns.",
 theory=r"""
**Unknowns.** \(A\) = cost per adult, \(C\) = cost per child.

**Elimination.** Multiply equations so one unknown has the same coefficient, then subtract.

**Substitution.** Solve one equation for one unknown and put it into the other.

**Matrix view.** \(\begin{pmatrix}3&1\\1&2\end{pmatrix}\begin{pmatrix}A\\C\end{pmatrix}=\begin{pmatrix}1200\\1000\end{pmatrix}\). \(\det=6-1=5\neq0\), so exactly one answer.

**Geometry.** Each equation is a line. The answer is where the lines cross.

**Analogy.** Two shopping bills with different mixes of the same two items. Comparing them reveals each item's price.
""",
 try_=r"From \(3A+C=1200\), write \(C\) in terms of \(A\).",hint=r"\(C=1200-3A\).",
 steps=[(r"\(C=1200-3A\).","Isolate C."),(r"\(A+2(1200-3A)=1000\Rightarrow A+2400-6A=1000\).","Substitute into eq 2."),(r"\(-5A=-1400\Rightarrow A=280\).","Solve."),(r"\(C=1200-840=360\).","Back-substitute."),(r"Check: \(280+720=1000\) ✓.","Verify.")],
 why=r"\((280,360)\) satisfies both: \(840+360=1200\), \(280+720=1000\).",
 wrong=[None,r"Swapped: \(3(360)+280=1360\neq1200\).",r"\(3(300)+300=1200\) ✓ but \(300+600=900\neq1000\).",r"\(400+0=400\neq1000\)."],
 trap="Checking only one equation.",
 variations=[(r"Bills change to 1500 and 1100.",r"\(A=380,\ C=360\). Same method."),(r"Second table: 6 adults, 2 children, Rs. 2400.",r"Same as eq 1 doubled: infinitely many answers (det = 0)."),(r"Second table: 6A + 2C = 2000.","Contradicts eq 1 doubled: no answer.")],
 practice=dict(q=r"\(2A+C=700\), \(A+3C=600\). Find \(A\).",options=["300","100","250","200"],answer=0,
  explain=r"\(C=700-2A\Rightarrow A+2100-6A=600\Rightarrow A=300\), \(C=100\). Option [[B]] is the child's cost, not the adult's."),
 recap=["Two lines, one crossing point.",r"det ≠ 0 ⇒ unique answer.","Adult Rs. 280, child Rs. 360."],
 trick="Always plug back into BOTH equations.",
),
dict(title="More equations than unknowns",
 mcq=dict(stem=r"Add \(A+C=900\) to the café system. How many exact solutions?",options=["None: the three lines don't meet at one point","Exactly one: (280, 360)","Infinitely many","Exactly three"],answer=0),
 concept="Overdetermined systems: more equations than unknowns are usually inconsistent.",
 theory=r"""
**Consistent vs inconsistent.** A system is consistent if at least one solution exists.

**Overdetermined.** More equations than unknowns. Each extra equation is an extra demand. Usually not all can be met.

**Test.** Solve two of them, then check the third.

**Rank test.** \(A\vec x=\vec b\) is solvable exactly when \(\operatorname{rank}(A)=\operatorname{rank}([A\,|\,\vec b])\).

**Analogy.** Three friends each give you a meeting spot. Any two roads cross somewhere, but three roads rarely cross at one spot.
""",
 try_=r"Use \(A=280, C=360\) from the first two. Does it fit \(A+C=900\)?",hint="280 + 360 = ?",
 steps=[(r"First two equations force \(A=280, C=360\).","They have a unique solution."),(r"\(280+360=640\neq900\).","Third equation fails."),(r"So no \((A,C)\) satisfies all three.","Any solution of all three must also solve the first two."),(r"Rank check: \(\operatorname{rank}A=2\), \(\operatorname{rank}[A|\vec b]=3\).","Verified with sympy.")],
 why="The only candidate from the first two equations breaks the third.",
 wrong=[None,"(280, 360) gives 640 on the third table, not 900.","Infinitely many needs dependent equations; these are independent.","Two lines meet once; a linear system never has exactly 3 solutions."],
 trap="Assuming more data means more solutions. It usually means fewer.",
 variations=[(r"Third equation \(A+C=640\).","Consistent: exactly one solution (280, 360)."),(r"Third equation \(6A+2C=2400\).","It's eq 1 doubled: still exactly one solution."),("4 equations, 2 unknowns.","Same check: solve two, test the rest. Usually none.")],
 practice=dict(q=r"Which third equation keeps \(x+y=3,\ x-y=1\) solvable?",options=[r"\(2x+y=5\)",r"\(x+2y=6\)",r"\(x=3\)",r"\(y=2\)"],answer=0,
  explain=r"First two give \((2,1)\). Only \(2(2)+1=5\) ✓."),
 recap=["Extra equations add extra demands.","Check the candidate in every equation.","Café: 640 ≠ 900, so no exact answer."],
 trick="Two roads meet; three roads rarely do.",
),
dict(title="The 3×2 matrix form of the café data",
 mcq=dict(stem=r"Which matrix equation matches the three café equations?",
  options=[r"\(\begin{pmatrix}3&1\\1&2\\1&1\end{pmatrix}\begin{pmatrix}A\\C\end{pmatrix}=\begin{pmatrix}1200\\1000\\900\end{pmatrix}\)",r"\(\begin{pmatrix}3&1&1\\1&2&1\end{pmatrix}\begin{pmatrix}A\\C\end{pmatrix}=\begin{pmatrix}1200\\1000\\900\end{pmatrix}\)",r"\(\begin{pmatrix}3&1\\1&2\end{pmatrix}\begin{pmatrix}A\\C\end{pmatrix}=\begin{pmatrix}1200\\1000\\900\end{pmatrix}\)",r"\(\begin{pmatrix}1200&1000&900\end{pmatrix}\)"],answer=0),
 concept="Shapes of matrices: an m×n matrix maps ℝⁿ to ℝᵐ; a tall matrix means more equations than unknowns.",
 theory=r"""
**Size.** m×n = m rows, n columns. Rows = equations. Columns = unknowns.

**Multiplication rule.** (m×n)(n×1) = (m×1). The inner sizes must match.

**Tall matrix (m > n).** More equations than unknowns. The map \(\mathbb{R}^2\to\mathbb{R}^3\) has outputs only on a plane inside \(\mathbb{R}^3\). Most targets \(\vec b\) are off that plane, so no exact solution.

**Analogy.** A 2-knob radio (2 unknowns) trying to match 3 dials on a display. Two knobs can't control three readings freely.
""",
 try_=r"How many rows and columns does the matrix need?",hint="3 equations, 2 unknowns.",
 steps=[(r"3 equations → 3 rows. 2 unknowns → 2 columns. A 3×2 matrix.","Rows = equations."),(r"(3×2)(2×1) = (3×1): matches the right side.","Sizes must fit."),(r"The outputs \(A\vec x\) fill only a plane in \(\mathbb{R}^3\) (the column space).","Two columns span at most a plane."),(r"\((1200,1000,900)\) is not on that plane, so no exact solution.","Matches the previous answer.")],
 why="Each equation is one row; each unknown is one column.",
 wrong=[None,"That is the transpose (2×3). A 2×3 times a 2×1 is not even defined.","A 2×2 times a 2×1 gives 2 outputs, not 3.","Just the right-hand side, not a system."],
 trap="Writing coefficients as columns instead of rows.",
 variations=[("4 tables, 2 unknowns.","4×2 matrix."),("3 tables, 3 unknowns (adults, children, seniors).","3×3 matrix; may have a unique answer."),(r"Write \(A^T\) and its size.","2×3.")],
 practice=dict(q="A system has 5 equations and 3 unknowns. Its coefficient matrix is…",options=["5×3","3×5","5×5","3×3"],answer=0,explain="Rows = equations (5), columns = unknowns (3)."),
 recap=["Rows = equations, columns = unknowns.","Tall matrix = overdetermined.","Outputs of a 3×2 matrix form at most a plane."],
 trick="R-E-C: Rows are Equations, Columns are unknowns.",
),
dict(title="Least squares: the best guess",
 mcq=dict(stem="With no exact answer, which (A, C) makes the total squared error smallest?",
  options=[r"\(A=280,\ C=1210/3\approx403.33\)",r"\(A=280,\ C=360\)",r"\(A=300,\ C=300\)",r"\(A=0,\ C=0\)"],answer=0),
 concept="Least squares: minimise the sum of squared errors using the normal equations AᵀA x̂ = Aᵀb.",
 theory=r"""
**Error (residual).** For a guess \(\vec x\), the error is \(\vec r=A\vec x-\vec b\). Each entry is how far one table's predicted bill is off.

**Squared error.** \(E=r_1^2+r_2^2+r_3^2\). Squaring makes all errors positive and punishes big ones more.

**Least squares.** Choose \(\vec x\) to make \(E\) smallest. The best \(\hat x\) solves the **normal equations** \(A^TA\hat x=A^T\vec b\).

**Why it works.** The best error vector is perpendicular to every column of \(A\): \(A^T\vec r=\vec0\).

**Why no exact solution.** \(\vec b\) is not in the plane of possible outputs, so the error can't be 0. You can only shrink it.

**Analogy.** Drawing the 'best' straight line through scattered dots. It can't touch them all, but it gets close to all.
""",
 try_=r"Compute \(A^TA\) and \(A^T\vec b\).",hint=r"\(A^TA=\begin{pmatrix}9+1+1&3+2+1\\3+2+1&1+4+1\end{pmatrix}\).",
 steps=[(r"\(A^TA=\begin{pmatrix}11&6\\6&6\end{pmatrix}\), \(A^T\vec b=\begin{pmatrix}5500\\4100\end{pmatrix}\).","Multiply out."),(r"Solve \(11A+6C=5500\), \(6A+6C=4100\). Subtract: \(5A=1400\Rightarrow A=280\).","Normal equations."),(r"\(6C=4100-1680=2420\Rightarrow C=1210/3\approx403.33\).","Back-substitute."),(r"Errors: \((+43.3,\ +86.7,\ -216.7)\). Total squared error \(\approx56{,}333\).","Verified in sympy."),(r"Compare: guess (280, 360) has errors (0, 0, −260), squared error 67,600. Bigger.","Least squares wins."),(r"Error never reaches 0 because \(\vec b\) is off the column-space plane.","No exact solution exists.")],
 why="It solves the normal equations, so no other (A, C) has a smaller sum of squared errors.",
 wrong=[None,"Fits two tables perfectly but misses the third by 260. Total squared error 67,600 > 56,333.",r"Errors (0, −100, −300): squared error 100,000.",r"Errors are the full bills; huge."],
 trap="Thinking 'fit two equations perfectly' is best overall.",
 note="The question says 'guess'. Guessing does reduce the error step by step, but least squares gives the exact best point directly.",
 variations=[(r"Third bill is 640.","Then the system is exact: least squares gives (280, 360) with zero error."),("Minimise absolute errors instead.","Different method (linear programming); answer can differ."),("Fit a line y = mx + c through 3 points.","Same normal equations idea with columns (x, 1).")],
 practice=dict(q=r"Least-squares solution of \(x=1,\ x=3\) (one unknown)?",options=["2","1","3","4"],answer=0,
  explain=r"\(A=\begin{pmatrix}1\\1\end{pmatrix}\), \(A^TA=2\), \(A^T\vec b=4\). \(\hat x=2\): the average."),
 recap=["No exact answer? Minimise the squared error.",r"Solve \(A^TA\hat x=A^T\vec b\).",r"Café best fit: A = 280, C ≈ 403.33."],
 trick="Least squares = 'average out the disagreement'.",
),
dict(title="Markov chain: Happy and Stressed",
 image="markov2.png",
 mcq=dict(stem="Happy→Happy 0.3, Happy→Stressed 0.7, Stressed→Stressed 0.5, Stressed→Happy 0.5. 1000 people start in one state. Long-run split?",
  options=[r"≈417 Happy, ≈583 Stressed (5/12 and 7/12)","500 and 500","300 Happy, 700 Stressed","Depends on which state they start in"],answer=0),
 concept="Steady state of a 2-state Markov chain: solve πP = π.",
 theory=MARKOV_THEORY+r"""
**Reading this figure.** From Happy: stay 0.3, go to Stressed 0.7. From Stressed: stay 0.5, go to Happy 0.5.

\(P=\begin{pmatrix}0.3&0.7\\0.5&0.5\end{pmatrix}\) (rows: from Happy, from Stressed).
""",
 try_=r"Start with 1000 Happy. How many are Happy after 1 step?",hint="30% stay happy.",
 steps=[(r"Step 1: (300, 700). Step 2: (440, 560). Step 3: (412, 588). It is settling.","Multiply by P each step."),(r"Steady state: flow into Happy = flow out. \(0.7\,\pi_H=0.5\,\pi_S\).","Balance of movement between the two states."),(r"With \(\pi_H+\pi_S=1\): \(\pi_H=\frac{0.5}{1.2}=\frac5{12}\), \(\pi_S=\frac7{12}\).","Solve."),(r"× 1000: ≈416.67 Happy, ≈583.33 Stressed.","Scale to 1000 people."),(r"Start in Stressed instead: (0,1000) → (500,500) → (400,600) → … same limit.",r"Other eigenvalue is \(-0.2\); \((-0.2)^k\to0\).")],
 why=r"\((5/12,\ 7/12)P=(5/12,\ 7/12)\), verified exactly.",
 wrong=[None,"50/50 ignores the probabilities.","300/700 is only after the first step from all-Happy.","For this chain every start leads to the same limit."],
 trap="Stopping after one step, or thinking the starting state decides the end.",
 note="Fractions of people are averages. Rounded: about 417 Happy and 583 Stressed.",
 variations=[("Change Happy→Happy to 0.5 (so Happy→Stressed 0.5).","Then 0.5π_H = 0.5π_S: 500/500."),("Ask: after exactly 2 steps from all Happy?","Compute vP² = (440, 560); no steady state needed."),("Reverse: steady state is 1/3 : 2/3. Find p = P(H→S) if P(S→H)=0.5.",r"\(\pi_H=\frac{0.5}{p+0.5}=\frac13\Rightarrow p=1\).")],
 practice=dict(q="Sunny→Sunny 0.8, Sunny→Rainy 0.2, Rainy→Sunny 0.4, Rainy→Rainy 0.6. Long-run fraction of sunny days?",options=["2/3","1/2","0.8","1/3"],answer=0,
  explain=r"\(0.2\,\pi_S=0.4\,\pi_R\Rightarrow\pi_S=2\pi_R\). So \(\pi_S=2/3\)."),
 recap=["Rows of P sum to 1.",r"Steady state: \(\pi P=\pi\).","Happy : Stressed = 5 : 7."],
 trick="Two states: flow out of A = flow into A. 'Balance the bridge.'",
),
dict(title="Markov chain: Park, Apartment, Restaurant",
 image="markov3.png",
 mcq=dict(stem="Three-state chain in the figure. 1000 people start in one place. Long-run split (Park, Apartment, Restaurant)?",
  options=["≈402, ≈352, ≈246","≈333 each","500, 300, 200","Depends on the starting place"],answer=0),
 concept="Steady state of a 3-state Markov chain by solving πP = π with Σπ = 1.",
 theory=MARKOV_THEORY+r"""
**Reading this figure (rows = from):**
- Park: stay 0.5, → Apartment 0.3, → Restaurant 0.2.
- Apartment: → Park 0.5, stay 0.1, → Restaurant 0.4.
- Restaurant: → Park 0.1, → Apartment 0.8, stay 0.1.

\(P=\begin{pmatrix}0.5&0.3&0.2\\0.5&0.1&0.4\\0.1&0.8&0.1\end{pmatrix}\). Each row adds to 1 ✓.

**Solving \(\pi P=\pi\).** Write it as equations, drop one (they are dependent), add \(\pi_1+\pi_2+\pi_3=1\).
""",
 try_=r"Write the 'Park' equation: \(\pi_P=0.5\pi_P+0.5\pi_A+0.1\pi_R\).",hint="Multiply by 10 to clear decimals.",
 steps=[
  (r"Park: \(5\pi_P=5\pi_A+\pi_R\). Apartment: \(9\pi_A=3\pi_P+8\pi_R\).",r"From \(\pi P=\pi\), times 10."),
  (r"From Park: \(\pi_R=5\pi_P-5\pi_A\). Put in Apartment: \(9\pi_A=3\pi_P+40\pi_P-40\pi_A\Rightarrow49\pi_A=43\pi_P\).","Substitute."),
  (r"Let \(\pi_P=49k\). Then \(\pi_A=43k\), \(\pi_R=5(49-43)k=30k\).","Integer ratios."),
  (r"Sum: \(122k=1\Rightarrow\pi=(49,43,30)/122\).","Normalise."),
  (r"× 1000: ≈401.64, ≈352.46, ≈245.90.","Scale."),
  (r"Simulation from 1000 in Park: (500,300,200) → (420,340,240) → (404,352,244) → … → (401.64, 352.46, 245.90).","Checked in Python. Other eigenvalues ≈ −0.47 and 0.17 die out."),
 ],
 why=r"\(\pi=(49,43,30)/122\) satisfies \(\pi P=\pi\) exactly (checked with sympy).",
 wrong=[None,"Equal split ignores the arrows.","500/300/200 is just one step from all-in-Park.","This chain forgets its start; every start gives the same limit."],
 trap="Reading arrow directions wrongly (e.g. Restaurant→Apartment 0.8 vs Apartment→Restaurant 0.4).",
 note="The label on the Park→Restaurant arrow is hand-written as 'o2'. We read it as 0.2, which is the only value that makes Park's arrows add to 1.",
 variations=[("Start: 1000 in Restaurant.","Same limit. Only the path differs: (100, 800, 100) after step 1."),("Ask: fraction of time in Park over a long period.","Same as the steady state: 49/122 ≈ 40%."),("Change Restaurant→Apartment to 0.7 and Restaurant→Restaurant to 0.2.","Re-solve πP = π; rows still add to 1.")],
 practice=dict(q=r"\(P=\begin{pmatrix}0&1&0\\0&0&1\\1&0&0\end{pmatrix}\) (always move to the next state). Is there a single limit from any start?",options=["No: it cycles; but (1/3,1/3,1/3) is still a steady state","Yes: (1,0,0)","Yes: (0,0,1)","No steady state exists at all"],answer=0,
  explain="Starting at state 1, the crowd cycles 1→2→3→1 forever and never settles. Yet π = (1/3,1/3,1/3) satisfies πP = π. Periodic chains have a steady state but don't converge to it."),
 recap=["Build P with rows = 'from'.",r"Solve \(\pi P=\pi\), \(\sum\pi=1\).","Park : Apartment : Restaurant = 49 : 43 : 30."],
 trick="Follow the arrow: tail = row, head = column.",
),
]
