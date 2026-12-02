MODULE = dict(
 num=1, title="Lines, functions and your first matrix",
 blurb="Points on a line, slopes, equations as matrices, and matrices as functions.",
 primer=r"""
A **matrix** is a table of numbers. In this module you meet it in two ways.

**1. As a short way to write equations.** The pair \(2x+3y=7\), \(3x+4y=10\) becomes \(A\vec{x}=\vec{b}\) with \(A=\begin{pmatrix}2&3\\3&4\end{pmatrix}\).

**2. As a function (a machine).** Put in a point \((x,y)\). The matrix sends out a new point. \(\begin{pmatrix}2&3\\3&4\end{pmatrix}\) sends \((x,y)\) to \((2x+3y,\;3x+4y)\).

You also revise lines. The line \(y=ax+b\) has **slope** \(a\) (how steep) and **intercept** \(b\) (where it cuts the y-axis). If \(b=0\) the line passes through the origin.

Finally you meet **inverses**. A function is invertible when every output comes from exactly one input. Then you can run the machine backwards.
""",
 cheats=[
  r"Line: \(y=ax+b\). Slope \(a\), y-intercept \(b\). Through origin \(\iff b=0\).",
  r"Three points are on one line if the slopes between them are equal.",
  r"System \(\begin{cases}ax+by=e\\cx+dy=f\end{cases}\iff\begin{pmatrix}a&b\\c&d\end{pmatrix}\begin{pmatrix}x\\y\end{pmatrix}=\begin{pmatrix}e\\f\end{pmatrix}\)",
  r"\(\det\begin{pmatrix}a&b\\c&d\end{pmatrix}=ad-bc\). Inverse exists \(\iff\det\neq0\).",
  r"\(\begin{pmatrix}a&b\\c&d\end{pmatrix}^{-1}=\frac{1}{ad-bc}\begin{pmatrix}d&-b\\-c&a\end{pmatrix}\)",
  r"\(f(x)=x^2-10\) is not one-to-one: \(f(8)=f(-8)\). So no unique inverse.",
  r"\(\mathbb{R}\) = number line, \(\mathbb{R}^2\) = plane, \(\mathbb{R}^3\) = 3D space.",
  r"Points a matrix sends to \(\vec 0\) form its **null space**. For \(\begin{pmatrix}1&2\\2&4\end{pmatrix}\) it is the line \(x+2y=0\).",
 ],
)

COMMON_LINE_THEORY = r"""
**Coordinates.** A point \((x,y)\) means: go \(x\) steps right, then \(y\) steps up.

**Slope.** Slope between two points \((x_1,y_1)\) and \((x_2,y_2)\) is \(\dfrac{y_2-y_1}{x_2-x_1}\). It is "rise over run".

**Line equation.** Every non-vertical line is \(y=ax+b\). Here \(a\) is the slope and \(b\) is the y-intercept (the value of \(y\) when \(x=0\)).
"""

QUESTIONS = [
dict(title="Ram and Lakshman's savings on a graph",
 mcq=dict(stem=r"Plot week-by-week savings as points \((R_k,L_k)\). How do the points look?",
  options=[r"On a straight line through the origin, \(L=\tfrac12 R\)",r"On a curve that bends upward",r"Scattered with no pattern",r"On a straight line that does not pass through the origin"],answer=0),
 concept="Proportional quantities. If one amount is always a fixed multiple of another, the points lie on a straight line through the origin.",
 theory=COMMON_LINE_THEORY+r"""
**Proportional.** \(y\) is proportional to \(x\) when \(y=kx\) for a fixed number \(k\). Its graph is a line through \((0,0)\) with slope \(k\).

**Why savings stay proportional.** Ram gets twice Lakshman's money every week. They save all of it. So after any number of weeks, Ram's total is twice Lakshman's total.

**Analogy.** Two taps fill buckets. One tap flows twice as fast. At every moment, bucket 1 has twice the water of bucket 2.
""",
 try_=r"Say Lakshman gets Rs. \(p\) per week. Write \(L_1, L_2, L_3\) and \(R_1, R_2, R_3\).",
 hint=r"After \(k\) weeks Lakshman has saved \(kp\). What does Ram have?",
 steps=[
  (r"Lakshman saves \(p\) each week. After week \(k\): \(L_k=kp\).",r"Savings add up week by week."),
  (r"Ram gets twice as much: \(R_k=2kp\).",r"The question says Ram's money is twice Lakshman's."),
  (r"So \(R_k=2L_k\), or \(L_k=\tfrac12R_k\), for every \(k\).",r"The ratio never changes."),
  (r"Points \((R_k,L_k)\) all satisfy \(L=\tfrac12R\). That is a line through \((0,0)\) with slope \(\tfrac12\).",r"An equation \(y=kx\) is always a straight line through the origin."),
  (r"If \(p\) is the same each week, the points are also equally spaced: \((2p,p),(4p,2p),(6p,3p),\dots\)",r"Each week adds the same step \((2p,p)\)."),
 ],
 why=r"Ram's total is always exactly twice Lakshman's total, so every point obeys \(L=\tfrac12R\). That is a line through the origin.",
 wrong=[None,r"A curve needs a non-constant ratio, like compound interest. Here the ratio is fixed at 2.",r"There is a strict rule linking \(R\) and \(L\), so the points can't be random.",r"Week 0 has \((0,0)\). Also \(L=\tfrac12R\) has no "+r"\(+b\)"+" term, so the line must pass through the origin."],
 trap="Mixing up 'weekly money' and 'total savings'. Both follow the same 2:1 ratio, so the answer does not change.",
 note=r"The question does not say the weekly amount is fixed. Even if it changes week to week, Ram still gets twice Lakshman's amount, so the points stay on \(L=\tfrac12R\). Only the equal spacing needs a fixed amount.",
 variations=[
  (r"Ram gets Rs. 50 more than Lakshman each week (not twice).",r"Now \(R_k=L_k+50k\). The ratio still works out to a line, but check carefully: \(R_k-L_k=50k\) and \(L_k=kp\), so \(R_k=(1+50/p)L_k\). Still a line through the origin."),
  (r"Ram started with Rs. 100 already in his piggy bank.",r"Now \(R_k=2L_k+100\). Still a line, but it no longer passes through the origin. The intercept is 100."),
  (r"Reverse: the points lie on \(L=\tfrac13R\). What is the ratio of pocket money?",r"Read the slope: Ram gets 3 times Lakshman's money."),
 ],
 practice=dict(q=r"Asha saves Rs. 30 a week and Bina saves Rs. 90 a week. Points are (Asha's total, Bina's total). Which line holds them?",
  options=[r"\(y=3x\)",r"\(y=x+60\)",r"\(y=\tfrac13x\)",r"\(y=90x\)"],answer=0,
  explain=r"After \(k\) weeks: Asha \(30k\), Bina \(90k\). So Bina's total is 3 times Asha's: \(y=3x\). Option [[B]] uses a difference, but differences grow each week (60, 120, 180...)."),
 recap=[r"Fixed ratio between two totals gives \(y=kx\).",r"\(y=kx\) is a straight line through the origin.",r"Fixed weekly amounts make the points equally spaced."],
 trick="Same ratio → straight line through zero. 'Proportional means passes through the Origin.'",
),
dict(title="Atul's walk: are the houses on a line?",
 mcq=dict(stem="Where are the houses of Bala, Chetan and Divya, and are they collinear?",
  options=[r"\((2,1),(3,2),(4,3)\); yes, on \(y=x-1\)",r"\((2,1),(3,2),(4,3)\); no",r"\((2,1),(2,2),(2,3)\); yes, on \(x=2\)",r"\((1,2),(2,3),(3,4)\); yes, on \(y=x+1\)"],answer=0),
 concept="Tracking positions with coordinates, and testing if three points are collinear using slopes.",
 theory=COMMON_LINE_THEORY+r"""
**Turning.** Facing east (+x), a **left** turn makes you face north (+y). A **right** turn from north makes you face east again.

**Collinear.** Points are collinear if they lie on one straight line. Test: the slope from point 1 to point 2 equals the slope from point 2 to point 3.

**Analogy.** Climbing stairs: one step right, one step up, again and again. The corners of the steps all sit on one slanted line.
""",
 try_="Start at (0,0) facing east. Write Atul's position after each walk.",
 hint="After 2 units east you are at (2,0). A left turn now points you north.",
 steps=[
  (r"Walk 2 east: \((2,0)\). Turn left (north), walk 1: \((2,1)\). This is **Bala**.","East is +x, north is +y."),
  (r"Turn right (east), walk 1: \((3,1)\). Turn left (north), walk 1: \((3,2)\). This is **Chetan**.","Right from north is east; left from east is north."),
  (r"Repeat: right 1 to \((4,2)\), left 1 to \((4,3)\). This is **Divya**.","Same pattern again."),
  (r"Slope B→C \(=\frac{2-1}{3-2}=1\). Slope C→D \(=\frac{3-2}{4-3}=1\).","Equal slopes mean the same direction, so one line."),
  (r"Line through \((2,1)\) with slope 1: \(y-1=1(x-2)\Rightarrow y=x-1\).","Point-slope form."),
  (r"Check: \(3-1=2\) ✓, \(4-1=3\) ✓.","Always test every point."),
 ],
 why=r"The houses are \((2,1),(3,2),(4,3)\). Each step adds \((1,1)\), so the slope is always 1. The line is \(y=x-1\).",
 wrong=[None,"The slopes are equal (both 1), so they are collinear.",r"This ignores the right turns. Each right turn moves Atul 1 unit east, so \(x\) changes.",r"This swaps \(x\) and \(y\). The first walk is along the x-axis, so Bala is at \((2,1)\), not \((1,2)\)."],
 trap="Forgetting that 'left' and 'right' depend on the way you face now, not on the page.",
 note="We assume Atul starts facing the +x direction (east), as the question says he walks along the x-axis.",
 variations=[
  ("He walks 2 units at each step instead of 1.",r"Houses become \((2,2),(4,4),(6,6)\). Slope is still 1, but the line is now \(y=x\)."),
  ("Right turns are 2 units, left turns 1 unit.",r"Each step adds \((2,1)\). Slope becomes \(\tfrac12\)."),
  (r"Reverse: houses are on \(y=x-1\). Find the 10th house.",r"Bala is house 1 at \((2,1)\). House \(n\) is \((n+1,n)\). So the 10th is \((11,10)\)."),
 ],
 practice=dict(q="Start at (0,0) facing east. Walk 1 east, turn left walk 2, turn right walk 1, turn left walk 2. Which line holds the points after each left-walk?",
  options=[r"\(y=2x\)",r"\(y=x\)",r"\(y=2x-1\)",r"\(y=\tfrac12x\)"],answer=0,
  explain=r"Points after left-walks: \((1,2)\) then \((2,4)\). Slope \(=\frac{4-2}{2-1}=2\). Line through \((1,2)\) with slope 2 is \(y=2x\)."),
 recap=["Track position step by step with (x, y).","Equal slopes between consecutive points means collinear.",r"Bala, Chetan, Divya lie on \(y=x-1\)."],
 trick="Same step vector every time → same slope → straight line.",
),
dict(title="Plot y = x, y = 2x, y = 10x",
 mcq=dict(stem=r"What do the lines \(y=x\), \(y=2x\), \(y=10x\) have in common, and how do they differ?",
  options=[r"All pass through \((0,0)\); they differ in steepness","All are parallel",r"All cut the y-axis at different points",r"\(y=10x\) is the least steep"],answer=0),
 concept="Lines of the form y = ax, where the number a (slope) controls how steep the line is.",
 theory=COMMON_LINE_THEORY+r"""
**Plotting a line.** Pick two x-values, compute y, mark the points, join them. For \(y=2x\): \(x=0\Rightarrow y=0\), \(x=1\Rightarrow y=2\).

**Bigger slope = steeper.** \(y=10x\) rises 10 units for every 1 unit right.

**Analogy.** Three roads start from the same town square. One goes up a gentle hill, one up a steep hill, one almost straight up a cliff.
""",
 try_=r"Make a table for \(x=0,1,2\) for each line.",
 hint=r"Every table starts with \(y=0\) at \(x=0\).",
 steps=[
  (r"\(y=x\): points \((0,0),(1,1),(2,2)\).",r"Put each \(x\) into the rule."),
  (r"\(y=2x\): points \((0,0),(1,2),(2,4)\).","Same idea."),
  (r"\(y=10x\): points \((0,0),(1,10),(2,20)\).","Same idea."),
  (r"All three share \((0,0)\). Steepness grows with the slope 1 < 2 < 10.",r"Slope is the multiplier of \(x\)."),
 ],
 why=r"Each has the form \(y=ax\), so \(x=0\) gives \(y=0\). The slopes 1, 2, 10 make them steeper and steeper.",
 wrong=[None,"Parallel lines have the same slope. These have slopes 1, 2, 10.",r"All have y-intercept 0. They meet the y-axis at the same point, the origin.",r"It is the steepest, since slope 10 is largest."],
 trap="Thinking a bigger number makes the line 'higher' everywhere. For negative x, y = 10x is actually lower.",
 variations=[
  (r"Plot \(y=-x, y=-2x\).","Negative slope: lines go down to the right. Still through the origin."),
  (r"Plot \(y=0.1x\).",r"Slope less than 1: flatter than \(y=x\)."),
  (r"Which line makes a 45° angle with the x-axis?",r"Slope \(=\tan 45°=1\), so \(y=x\)."),
 ],
 practice=dict(q=r"Which line is the steepest?",options=[r"\(y=3x\)",r"\(y=-5x\)",r"\(y=4x+7\)",r"\(y=0.5x\)"],answer=1,
  explain=r"Steepness depends on the size of the slope, \(|a|\). \(|-5|=5\) is the biggest. The '+7' only shifts the line up, it does not change steepness."),
 recap=[r"\(y=ax\) is a line through the origin.",r"\(|a|\) controls steepness.","Two points are enough to draw a line."],
 trick="The number stuck to x is the 'steepness dial'.",
),
dict(title="Why do these lines pass through the origin?",
 mcq=dict(stem=r"Why do \(y=x\), \(y=2x\), \(y=10x\) all pass through \((0,0)\)?",
  options=[r"Because putting \(x=0\) gives \(y=0\) (no constant term)","Because their slopes are positive","Because they are all straight lines","Because they are parallel"],answer=0),
 concept="A point lies on a graph exactly when its coordinates satisfy the equation. Lines y = ax have no constant term.",
 theory=r"""
**On the graph means 'fits the rule'.** A point \((p,q)\) is on \(y=ax+b\) when \(q=ap+b\).

**Test the origin.** Put \(x=0\): \(y=a\cdot0+b=b\). So the line passes through \((0,0)\) exactly when \(b=0\).

**Linear maps.** Rules like \(y=ax\) are called **linear**. A key property: they send 0 to 0. Matrices behave the same way: \(A\vec0=\vec0\) always.

**Analogy.** A price per kg. If you buy 0 kg, you pay 0. No fixed fee means no extra cost at zero.
""",
 try_=r"Put \(x=0\) into each equation. What do you get?",
 hint="Anything times 0 is 0.",
 steps=[
  (r"\(y=1\cdot0=0\), \(y=2\cdot0=0\), \(y=10\cdot0=0\).","Substitute x = 0."),
  (r"So \((0,0)\) satisfies each equation.","Fits the rule ⇒ lies on the graph."),
  (r"Reason: none has a constant term (\(b=0\)).",r"In \(y=ax+b\), \(b\) is the y-value at \(x=0\)."),
 ],
 why=r"With no constant term, \(x=0\) forces \(y=0\).",
 wrong=[None,r"\(y=-x\) has a negative slope and still passes through the origin. Slope sign is not the reason.",r"\(y=2x+1\) is a straight line but misses the origin.",r"They are not parallel (different slopes), and parallel lines never share a point anyway."],
 trap="Believing every straight line passes through the origin.",
 variations=[
  (r"Does \(y=5x-0\) pass through the origin?","Yes: the constant is 0."),
  (r"Does \(3y=7x\) pass through the origin?",r"Rewrite as \(y=\tfrac73x\). Yes."),
  (r"Does \(\begin{pmatrix}2&3\\3&4\end{pmatrix}\) send \((0,0)\) to \((0,0)\)?",r"Yes. Every matrix sends the zero vector to zero."),
 ],
 practice=dict(q="Which line passes through the origin?",options=[r"\(y=4x+0.01\)",r"\(2y-6x=0\)",r"\(y=x-1\)",r"\(x+y=1\)"],answer=1,
  explain=r"\(2y-6x=0\Rightarrow y=3x\). Put \(x=0\): \(y=0\). Option [[A]] is a trap: 0.01 is small, but it is not 0."),
 recap=[r"On the graph ⇔ fits the equation.",r"\(x=0\) in \(y=ax+b\) gives \(y=b\).",r"Through origin ⇔ \(b=0\)."],
 trick="No constant, no lift: the line stays pinned at zero.",
),
dict(title="Why doesn't y = 2x + 1 pass through the origin?",
 mcq=dict(stem=r"Why doesn't \(y=2x+1\) pass through \((0,0)\)?",
  options=[r"At \(x=0\) it gives \(y=1\neq0\)","Its slope is 2","It is not a straight line","It is parallel to the x-axis"],answer=0),
 concept="The y-intercept b shifts a line up or down; y = 2x + 1 is y = 2x moved up by 1.",
 theory=COMMON_LINE_THEORY+r"""
**Shifting.** Adding \(+1\) to every y-value lifts the whole graph up by 1. The steepness stays the same.

**Parallel lines.** \(y=2x\) and \(y=2x+1\) have the same slope, so they are parallel. They never meet.

**Analogy.** A taxi fare: Rs. 2 per km plus Rs. 1 flag-down fee. Even at 0 km you pay Rs. 1.
""",
 try_=r"Put \(x=0\) in \(y=2x+1\).",
 hint="2 × 0 + 1 = ?",
 steps=[
  (r"\(x=0\Rightarrow y=1\). The line crosses the y-axis at \((0,1)\).","The y-intercept is the constant term."),
  (r"So \((0,0)\) is not on the line, since \(0\neq 2\cdot0+1\).","A point is on the line only if it fits the equation."),
  (r"\(y=2x+1\) is \(y=2x\) lifted up 1 unit. They are parallel.","Same slope, different intercept."),
 ],
 why=r"The '+1' makes \(y=1\) at \(x=0\), so the line misses the origin by 1 unit.",
 wrong=[None,r"\(y=2x\) also has slope 2 and does pass through the origin.",r"It is a straight line: degree 1 in \(x\).",r"It rises with slope 2, so it is not horizontal."],
 trap="Looking at the slope instead of the constant term.",
 variations=[
  (r"Where does \(y=2x+1\) cross the x-axis?",r"Set \(y=0\): \(x=-\tfrac12\)."),
  (r"Is the map \(x\mapsto2x+1\) linear in the matrix sense?",r"No. It does not send 0 to 0. It is called 'affine'."),
  (r"Shift \(y=2x+1\) so it passes through the origin.",r"Subtract 1: \(y=2x\)."),
 ],
 practice=dict(q=r"The line \(y=-3x+b\) passes through \((0,0)\). What is \(b\)?",options=["0","3","−3","Any value"],answer=0,
  explain=r"At \(x=0\), \(y=b\). For the origin we need \(y=0\), so \(b=0\)."),
 recap=[r"\(b\) in \(y=ax+b\) is the y-intercept.",r"\(b\neq0\) ⇒ line misses the origin.",r"\(y=2x+1\) is parallel to \(y=2x\)."],
 trick="The '+b' is a lift. Any lift moves you off zero.",
),
dict(title="Play with y = ax + b",
 mcq=dict(stem=r"In \(y=ax+b\), what happens as you change \(a\) and \(b\)?",
  options=[r"\(a\) changes the tilt; \(b\) slides the line up/down",r"\(a\) slides the line; \(b\) changes the tilt",r"Both only change the tilt",r"Both only slide the line"],answer=0),
 concept="The two parameters of a line: slope a and intercept b.",
 theory=COMMON_LINE_THEORY+r"""
**Parameters.** In GeoGebra, make sliders \(a\) and \(b\), then type \(y=a x+b\).

- Change \(a\): line spins around the point \((0,b)\).
- Change \(b\): line slides up/down and keeps its tilt.
- \(a=0\): horizontal line \(y=b\).
- \(a>0\): goes up to the right. \(a<0\): goes down.

**Analogy.** A see-saw on a lift. The lift height is \(b\). The see-saw tilt is \(a\).
""",
 try_=r"Fix \(b=1\) and try \(a=0,1,-1\). Then fix \(a=1\) and try \(b=0,2,-2\).",
 hint="Watch which point stays fixed when only a moves.",
 steps=[
  (r"Changing \(a\) with \(b=1\): every line passes through \((0,1)\), but tilts differently.",r"At \(x=0\), \(y=b\) whatever \(a\) is."),
  (r"Changing \(b\) with \(a=1\): parallel lines, moved up or down.","Same slope means parallel."),
  (r"\(a=0\) gives a flat line. Negative \(a\) gives a falling line.","Slope sign gives direction."),
  (r"Every non-vertical line in the plane is \(y=ax+b\) for some \(a,b\).","Two numbers describe any such line."),
 ],
 why=r"\(a\) multiplies \(x\), so it controls the rate of rise (tilt). \(b\) is added to everything, so it lifts or lowers.",
 wrong=[None,"This swaps the roles.",r"\(b\) does not affect the tilt; lines with the same \(a\) are parallel.",r"\(a\) changes the tilt, it is not just a slide."],
 trap="Thinking vertical lines fit y = ax + b. They don't (x = c has undefined slope).",
 variations=[
  (r"Which \(a,b\) make the line pass through \((1,3)\) and \((2,5)\)?",r"Slope \(a=2\), then \(3=2+b\Rightarrow b=1\)."),
  (r"For which \(b\) does \(y=2x+b\) pass through \((3,4)\)?",r"\(4=6+b\Rightarrow b=-2\)."),
  ("Describe all lines through (0, 0).",r"\(b=0\), any \(a\) (plus the vertical line \(x=0\))."),
 ],
 practice=dict(q=r"Line \(y=ax+b\) passes through \((0,-2)\) and \((1,1)\). Find \(a\) and \(b\).",options=[r"\(a=3,b=-2\)",r"\(a=-2,b=3\)",r"\(a=1,b=-2\)",r"\(a=3,b=1\)"],answer=0,
  explain=r"At \(x=0\), \(y=b=-2\). Slope \(=\frac{1-(-2)}{1-0}=3\)."),
 recap=[r"\(a\) = tilt (slope).",r"\(b\) = height at \(x=0\).","Change one at a time to see its effect."],
 trick="a for Angle, b for Base height.",
),
dict(title="Seeing a matrix in simultaneous equations",
 mcq=dict(stem=r"Solve \(2x+3y=7\), \(3x+4y=10\). Which matrix form and solution are right?",
  options=[r"\(\begin{pmatrix}2&3\\3&4\end{pmatrix}\begin{pmatrix}x\\y\end{pmatrix}=\begin{pmatrix}7\\10\end{pmatrix}\), \((x,y)=(2,1)\)",r"\(\begin{pmatrix}2&3\\3&4\end{pmatrix}\begin{pmatrix}x\\y\end{pmatrix}=\begin{pmatrix}7\\10\end{pmatrix}\), \((x,y)=(1,2)\)",r"\(\begin{pmatrix}2&3\\4&3\end{pmatrix}\begin{pmatrix}x\\y\end{pmatrix}=\begin{pmatrix}7\\10\end{pmatrix}\), \((2,1)\)",r"\(\begin{pmatrix}7&10\end{pmatrix}\), no solution"],answer=0),
 concept=r"Writing a linear system as \(A\vec x=\vec b\), and why that is useful.",
 theory=r"""
**Matrix.** A rectangular grid of numbers. A 2×2 matrix has 2 rows and 2 columns.

**Matrix × vector.** \(\begin{pmatrix}a&b\\c&d\end{pmatrix}\begin{pmatrix}x\\y\end{pmatrix}=\begin{pmatrix}ax+by\\cx+dy\end{pmatrix}\). Each row "dots" with the vector.

**Why bother?**
- One compact object holds all the coefficients.
- The same method works for 2, 3 or 1000 unknowns.
- Computers solve \(A\vec x=\vec b\) very fast.
- \(A\) can be studied on its own: is it invertible? what does it do to space?

**Analogy.** A recipe card. Rows are dishes, columns are ingredients. The card stays the same; only the amounts change.
""",
 try_="Read the coefficients row by row into a 2×2 grid.",
 hint="Row 1 is the first equation: 2 and 3.",
 steps=[
  (r"Rows from equations: \(A=\begin{pmatrix}2&3\\3&4\end{pmatrix}\), \(\vec b=\begin{pmatrix}7\\10\end{pmatrix}\).","Each equation becomes one row."),
  (r"Elimination: multiply eq1 by 3, eq2 by 2: \(6x+9y=21\), \(6x+8y=20\).","Make the x-coefficients equal."),
  (r"Subtract: \(y=1\). Then \(2x+3=7\Rightarrow x=2\).","Removing x leaves one unknown."),
  (r"Check: \(3(2)+4(1)=10\) ✓.","Always check in the other equation."),
 ],
 why=r"Coefficients go row by row, and \((2,1)\) satisfies both equations.",
 wrong=[None,r"\((1,2)\) gives \(2+6=8\neq7\). The values are swapped.",r"Row 2 should be \((3,4)\), from \(3x+4y\). Order matters.",r"\(\det A=-1\neq0\), so there is exactly one solution."],
 trap="Swapping x and y, or reading coefficients column by column.",
 variations=[
  (r"Change right side to \((1,1)\).",r"Same \(A\); use \(A^{-1}\): \(x=-4+3=-1\), \(y=3-2=1\)."),
  (r"Make it 3 equations, 3 unknowns.","Same idea with a 3×3 matrix; elimination takes longer."),
  (r"Coefficients \(\begin{pmatrix}1&2\\2&4\end{pmatrix}\).",r"\(\det=0\): either no solution or infinitely many."),
 ],
 practice=dict(q=r"Solve \(x+2y=5\), \(3x+5y=13\).",options=[r"\((1,2)\)",r"\((2,1)\)",r"\((3,1)\)",r"\((-1,3)\)"],answer=0,
  explain=r"Times 3: \(3x+6y=15\). Subtract the 2nd: \(y=2\). Then \(x=5-4=1\). Check \(3+10=13\) ✓."),
 recap=[r"System ⇔ \(A\vec x=\vec b\).",r"Rows of \(A\) = equations.",r"Here \((x,y)=(2,1)\)."],
 trick="Row = equation, column = unknown.",
),
dict(title="Inverting f(x) = 3x + 2",
 mcq=dict(stem=r"\(f(x)=3x+2\). Find \(\alpha\) with \(f(\alpha)=17\). Is it unique?",
  options=[r"\(\alpha=5\), unique",r"\(\alpha=5\), not unique",r"\(\alpha=53\), unique",r"\(\alpha=\tfrac{19}{3}\), unique"],answer=0),
 concept="Inverse of a linear function, and when an inverse exists (one-to-one and onto).",
 theory=r"""
**Function.** A rule giving exactly one output for each input.

**Inverse.** \(f^{-1}\) undoes \(f\): if \(f(\alpha)=y\) then \(f^{-1}(y)=\alpha\).

**One-to-one.** Different inputs give different outputs. Needed for a unique answer.

**Onto.** Every target value is reached. Needed for an answer to exist.

For \(f(x)=ax+b\) with \(a\neq0\): \(f^{-1}(y)=\dfrac{y-b}{a}\). Undo the steps in reverse order: subtract \(b\), then divide by \(a\).

**When is it impossible?** If \(a=0\), \(f(x)=b\) is constant. All inputs give the same output. No inverse.

**Analogy.** Putting on socks then shoes. To undo: take off shoes first, then socks.
""",
 try_=r"Write \(3\alpha+2=17\). What do you do first?",
 hint="Undo the +2 first.",
 steps=[
  (r"\(3\alpha+2=17\Rightarrow3\alpha=15\).","Subtract 2 from both sides."),
  (r"\(\alpha=5\).","Divide by 3."),
  (r"Unique: if \(3p+2=3q+2\) then \(p=q\).","A line with non-zero slope never repeats a y-value."),
  (r"Always possible for any target \(y\): \(\alpha=(y-2)/3\).","Dividing by 3 is always allowed."),
  (r"Not always possible for other functions, e.g. \(x^2\) (next question) or constant functions.","They fail one-to-one or onto."),
 ],
 why=r"\(3(5)+2=17\). And a non-flat line hits each height only once.",
 wrong=[None,"A line with slope 3 never takes the same value twice, so it is unique.",r"\(53=3\cdot17+2\): this computes \(f(17)\), not \(f^{-1}(17)\).",r"\(19/3\) comes from adding 2 instead of subtracting."],
 trap=r"Computing \(f(17)\) instead of solving \(f(\alpha)=17\).",
 variations=[
  (r"\(f(\alpha)=-4\).",r"\(\alpha=(-4-2)/3=-2\). Same method."),
  (r"\(f(x)=0x+2\).",r"Constant: \(f(\alpha)=17\) has no solution, and \(f(\alpha)=2\) has infinitely many."),
  (r"Find \(f^{-1}(y)\) as a formula.",r"\(f^{-1}(y)=(y-2)/3\)."),
 ],
 practice=dict(q=r"\(h(x)=5x-4\). Solve \(h(\alpha)=21\).",options=["5","3.4","101","−5"],answer=0,
  explain=r"\(5\alpha-4=21\Rightarrow5\alpha=25\Rightarrow\alpha=5\). Option [[C]] computes \(h(21)\)."),
 recap=[r"Undo in reverse order.",r"\(\alpha=5\) and it is unique.",r"Lines with non-zero slope are invertible."],
 trick="Last thing done is first thing undone.",
),
dict(title="Evaluate f(5) for f(x) = x² − 10",
 mcq=dict(stem=r"\(f(x)=x^2-10\). What is \(f(5)\)?",options=["15","0","−5","35"],answer=0),
 concept="Evaluating a function: replace x by the given number.",
 theory=r"""
**Evaluate.** \(f(5)\) means "put 5 wherever you see \(x\)".

**Order of operations.** Powers first, then subtraction. \(x^2\) means \(x\times x\).

**Analogy.** A vending machine: insert 5, get the output.
""",
 try_=r"Compute \(5^2\) first.",hint="5 × 5 = 25.",
 steps=[(r"\(5^2=25\).","Powers first."),(r"\(25-10=15\).","Then subtract.")],
 why=r"\(f(5)=25-10=15\).",
 wrong=[None,r"0 would need \(x^2=10\), i.e. \(x=\pm\sqrt{10}\).",r"−5 comes from \(5-10\): forgetting to square.",r"35 comes from \(25+10\): wrong sign."],
 trap=r"Doing \(5\times2\) instead of \(5^2\) (gives 0) or forgetting the square.",
 variations=[(r"\(f(-5)\)?",r"Also 15: \((-5)^2=25\)."),(r"\(f(0)\)?","−10."),(r"For which x is \(f(x)=15\)?",r"\(x=\pm5\).")],
 practice=dict(q=r"\(g(x)=2x^2-3\). Find \(g(-2)\).",options=["5","−11","13","−5"],answer=0,
  explain=r"\((-2)^2=4\), \(2\cdot4=8\), \(8-3=5\). Option [[B]] forgets that a negative squared is positive."),
 recap=["Substitute, then simplify.","Powers before subtraction.",r"\(f(5)=15\)."],
 trick="Square first, then the rest.",
),
dict(title="Solve f(α) = 54 for f(x) = x² − 10",
 mcq=dict(stem=r"\(f(x)=x^2-10\), \(f(\alpha)=54\). Find \(\alpha\).",options=[r"\(\alpha=8\) or \(\alpha=-8\)",r"\(\alpha=8\) only",r"\(\alpha=\sqrt{44}\)",r"\(\alpha=32\)"],answer=0),
 concept="Solving a quadratic equation; non-uniqueness shows x² is not one-to-one (not invertible).",
 theory=r"""
**Square roots.** If \(t^2=c\) with \(c>0\), then \(t=\sqrt c\) or \(t=-\sqrt c\). Both square to \(c\).

**Not one-to-one.** \(x^2\) gives the same output for \(x\) and \(-x\). So the inverse is not unique.

**No solution case.** \(t^2=c\) with \(c<0\) has no real solution.

**Analogy.** Two people stand the same distance from a lamp-post, one on each side. Knowing the distance doesn't tell you which side.
""",
 try_=r"Move the −10 first: what is \(\alpha^2\)?",hint="54 + 10.",
 steps=[(r"\(\alpha^2-10=54\Rightarrow\alpha^2=64\).","Add 10 both sides."),(r"\(\alpha=\pm8\).","Both 8² and (−8)² equal 64."),(r"Check: \(64-10=54\) ✓ for both.","Verify."),(r"So \(f\) is not invertible on all of \(\mathbb{R}\).","Two inputs, one output.")],
 why=r"\(8^2=(-8)^2=64\), and \(64-10=54\).",
 wrong=[None,r"Forgets \(-8\). Squaring hides the sign.",r"\(\sqrt{44}\) comes from subtracting 10 instead of adding.",r"32 comes from dividing 64 by 2 instead of taking a root."],
 trap="Forgetting the negative root.",
 variations=[(r"\(f(\alpha)=-10\).",r"\(\alpha^2=0\): only \(\alpha=0\) (one answer)."),(r"\(f(\alpha)=-20\).",r"\(\alpha^2=-10\): no real solution."),(r"Restrict to \(x\ge0\).",r"Then \(\alpha=8\) only, and \(f\) becomes invertible.")],
 practice=dict(q=r"\(f(x)=x^2+5\). Solve \(f(\alpha)=30\).",options=[r"\(\pm5\)",r"5",r"\(\pm\sqrt{35}\)",r"No real solution"],answer=0,
  explain=r"\(\alpha^2=25\Rightarrow\alpha=\pm5\)."),
 recap=[r"Isolate \(\alpha^2\), then take \(\pm\) root.",r"Two answers ⇒ not one-to-one.",r"\(\alpha=\pm8\)."],
 trick="Square root? Write ± before you forget.",
),
dict(title="Solve the cubic g(x) = −22",
 mcq=dict(stem=r"\(g(x)=x^3-x^2-10x+2\). Solve \(g(x)=-22\) over the real numbers.",options=[r"One real root, \(x\approx-3.611\)",r"\(x=2\)",r"\(x=-3\)",r"Three integer roots"],answer=0),
 concept="Solving a cubic. It may have no 'nice' roots; then we use numerical methods. Inverting non-linear functions is hard.",
 theory=r"""
**Rewrite as = 0.** \(g(x)=-22\iff x^3-x^2-10x+24=0\).

**Rational root test.** Any rational root \(p/q\) must have \(p\) dividing 24 and \(q\) dividing 1. Try \(\pm1,\pm2,\pm3,\pm4,\pm6,\pm8,\pm12,\pm24\).

**Real roots of a cubic.** A cubic always has at least one real root (it goes from \(-\infty\) to \(+\infty\)). It can have 1 or 3 real roots.

**Bisection.** If \(h(a)\lt 0\lt h(b)\) the root lies between \(a\) and \(b\). Halve the interval again and again.

**Analogy.** Finding the exact second a falling stone passes a window: check before and after, then narrow down.
""",
 try_=r"Let \(h(x)=x^3-x^2-10x+24\). Try \(h(2)\) and \(h(-3)\).",hint="h(2) = 8 − 4 − 20 + 24.",
 steps=[
  (r"\(h(x)=x^3-x^2-10x+24\).",r"Add 22 to both sides."),
  (r"Test candidates: \(h(2)=8, h(3)=12, h(-3)=18, h(-4)=-16, h(4)=32\), … None is 0.","No integer (rational) root."),
  (r"\(h(-4)=-16\lt 0\) and \(h(-3)=18>0\). A root lies in \((-4,-3)\).","Sign change."),
  (r"Bisection / Newton gives \(x\approx-3.6106\).",r"Verified with sympy: \(-3.61060619\dots\)"),
  (r"The other two roots are complex: \(2.305\pm1.154i\). So only one real answer.",r"\(h'(x)=3x^2-2x-10\) gives a local min at \(x\approx2.19\) with \(h\approx7.9>0\)."),
 ],
 why=r"Only one real root exists and it is about \(-3.6106\) (checked: \(g(-3.6106)\approx-22.000\)).",
 wrong=[None,r"\(g(2)=8-4-20+2=-14\), not −22.",r"\(g(-3)=-27-9+30+2=-4\), not −22.",r"The rational root test rules out all integer roots."],
 trap="Assuming the answer must be a whole number.",
 note=r"With the numbers as printed, the answer is not a whole number. The exact root needs Cardano's formula. It is possible the course meant different numbers. The lesson still holds: inverting a cubic is much harder than inverting a line.",
 variations=[
  (r"\(g(x)=-14\).",r"\(x^3-x^2-10x+16=0\); \(x=2\) works. Factor out \((x-2)\) for the rest: \(x^2+x-8=0\), \(x=\frac{-1\pm\sqrt{33}}2\)."),
  (r"\(g(x)=2\).",r"\(x(x^2-x-10)=0\): \(x=0\) or \(x=\frac{1\pm\sqrt{41}}{2}\). Three real roots."),
  ("How many real solutions can g(x) = c have?","1, 2 (touching) or 3, depending on c relative to the local max and min."),
 ],
 practice=dict(q=r"Solve \(x^3-6x^2+11x-6=0\).",options=[r"\(1,2,3\)",r"\(-1,-2,-3\)",r"\(1\) only",r"\(6\)"],answer=0,
  explain=r"\(x=1\): \(1-6+11-6=0\). Factor: \((x-1)(x^2-5x+6)=(x-1)(x-2)(x-3)\)."),
 recap=["Move everything to one side.","Try rational roots; if none, use sign changes and bisection.",r"Here the only real answer is \(x\approx-3.611\)."],
 trick="Sign flip between two x's? A root is hiding in between.",
),
dict(title=r"What are ℝ, ℝ² and ℝ³?",
 mcq=dict(stem=r"What is \(\mathbb{R}^2\)?",options=[r"All ordered pairs \((x,y)\) of real numbers: the plane",r"All real numbers squared",r"Only the integer points on a grid",r"A circle of radius 2"],answer=0),
 concept="The real number line and its 2D and 3D versions, the spaces where vectors live.",
 theory=r"""
**\(\mathbb{R}\)**: all real numbers: integers, fractions, \(\sqrt2\), \(\pi\). Picture: the number line.

**\(\mathbb{R}^2\)**: all ordered pairs \((x,y)\). Picture: a flat sheet (the plane). Order matters: \((1,2)\neq(2,1)\).

**\(\mathbb{R}^3\)**: all triples \((x,y,z)\). Picture: the room you sit in.

**\(\mathbb{R}^n\)**: lists of \(n\) real numbers. Hard to picture, easy to compute.

A 2×2 matrix is a function \(\mathbb{R}^2\to\mathbb{R}^2\): a pair goes in, a pair comes out.

**Analogy.** A train line needs 1 number (km mark). A city map needs 2 (street, avenue). A building needs 3 (street, avenue, floor).
""",
 try_=r"How many numbers do you need to locate a point on a sheet of paper?",hint="Across and up.",
 steps=[(r"\(\mathbb{R}\) is 1 number → line.","One direction."),(r"\(\mathbb{R}^2=\mathbb{R}\times\mathbb{R}\) → pairs → plane.","The '2' counts coordinates."),(r"\(\mathbb{R}^3\) → triples → space.","Three directions.")],
 why=r"The exponent counts how many real coordinates each point has.",
 wrong=[None,"It is not about squaring numbers; it is pairs of numbers.",r"Integer grid points are \(\mathbb{Z}^2\), a small part of \(\mathbb{R}^2\).","A circle is a curve inside the plane, not the whole plane."],
 trap=r"Reading \(\mathbb{R}^2\) as 'numbers squared'.",
 variations=[(r"Is \((1,2,3)\) in \(\mathbb{R}^2\)?",r"No. It has 3 coordinates; it is in \(\mathbb{R}^3\)."),(r"A 3×2 matrix maps which space to which?",r"\(\mathbb{R}^2\to\mathbb{R}^3\) (columns = input size, rows = output size)."),(r"Is \((\pi,-\sqrt2)\in\mathbb{R}^2\)?","Yes, both are real numbers.")],
 practice=dict(q=r"A matrix of size 2×3 is a function from…",options=[r"\(\mathbb{R}^3\to\mathbb{R}^2\)",r"\(\mathbb{R}^2\to\mathbb{R}^3\)",r"\(\mathbb{R}^6\to\mathbb{R}\)",r"\(\mathbb{R}^2\to\mathbb{R}^2\)"],answer=0,
  explain=r"It multiplies a vector with 3 entries (one per column) and returns 2 entries (one per row)."),
 recap=[r"\(\mathbb{R}\): line.",r"\(\mathbb{R}^2\): plane of pairs.",r"\(\mathbb{R}^3\): space of triples."],
 trick="The little number = how many coordinates.",
),
dict(title="The function φ(x, y) = (2x + 3y, 3x + 4y)",
 mcq=dict(stem=r"How is \(\phi(x,y)=(2x+3y,3x+4y)\) related to the system \(2x+3y=7,\ 3x+4y=10\)?",
  options=[r"Solving the system = finding \((x,y)\) with \(\phi(x,y)=(7,10)\)",r"They are unrelated",r"\(\phi(7,10)\) gives the solution",r"\(\phi\) is the inverse of the system"],answer=0),
 concept="A linear system is the question 'which input does this linear function send to the given output?'.",
 theory=r"""
**Linear function on \(\mathbb{R}^2\).** Each output coordinate is a mix of inputs with fixed weights. No constants, no squares.

**Matrix of \(\phi\).** Its weights form \(\begin{pmatrix}2&3\\3&4\end{pmatrix}\). So \(\phi(\vec v)=A\vec v\).

**Equation as a question.** "Solve \(A\vec x=\vec b\)" = "find the input that \(\phi\) maps to \(\vec b\)". It is like \(f(\alpha)=17\) earlier, but in 2D.

**Analogy.** A juice blender: input = (apples, oranges). Output = (sweetness, sourness). Solving asks: what fruit gave this taste?
""",
 try_=r"Compute \(\phi(2,1)\).",hint="2·2 + 3·1 and 3·2 + 4·1.",
 steps=[(r"\(\phi(2,1)=(4+3,6+4)=(7,10)\).","Plug in."),(r"So \((2,1)\) is the input that gives \((7,10)\).","Same as the solution of the system."),(r"Solving the system means inverting \(\phi\) at \((7,10)\).",r"Like solving \(f(\alpha)=17\).")],
 why=r"The components of \(\phi\) are exactly the left sides of the equations.",
 wrong=[None,"They use the same coefficients, so they are closely related.",r"\(\phi(7,10)=(44,61)\). That runs the machine forwards, not backwards.",r"\(\phi\) is the forward map; its inverse would solve the system."],
 trap="Applying the function to the right-hand side instead of inverting it.",
 variations=[(r"\(\phi(x,y)=(1,0)\).",r"Use \(\phi^{-1}\): \((x,y)=(-4,3)\)."),(r"\(\psi(x,y)=(x+2y,2x+4y)=(3,6)\).","Infinitely many solutions: the line x + 2y = 3."),(r"\(\psi(x,y)=(3,7)\).","No solution: second output must be twice the first.")],
 practice=dict(q=r"\(\phi(x,y)=(x+y,\,x-y)\). Which input gives \((6,2)\)?",options=[r"\((4,2)\)",r"\((8,4)\)",r"\((2,4)\)",r"\((3,1)\)"],answer=0,
  explain=r"\(x+y=6,\ x-y=2\). Add: \(2x=8\), \(x=4\), \(y=2\). Option [[B]] is \(\phi(6,2)\)."),
 recap=[r"Linear map ⇔ matrix.",r"Solving \(A\vec x=\vec b\) = inverting the map at \(\vec b\).",r"\(\phi(2,1)=(7,10)\)."],
 trick="Equation = 'which input?'. Function = 'which output?'.",
),
dict(title="Is φ invertible?",
 mcq=dict(stem=r"Is \(\phi\) (matrix \(\begin{pmatrix}2&3\\3&4\end{pmatrix}\)) invertible? What is \(A^{-1}\)?",
  options=[r"Yes, \(A^{-1}=\begin{pmatrix}-4&3\\3&-2\end{pmatrix}\)",r"No, \(\det A=0\)",r"Yes, \(A^{-1}=\begin{pmatrix}4&-3\\-3&2\end{pmatrix}\)",r"Yes, \(A^{-1}=\begin{pmatrix}1/2&1/3\\1/3&1/4\end{pmatrix}\)"],answer=0),
 concept="The determinant test for invertibility, and the 2×2 inverse formula.",
 theory=r"""
**Identity matrix.** \(I=\begin{pmatrix}1&0\\0&1\end{pmatrix}\). \(I\vec v=\vec v\).

**Inverse.** \(A^{-1}\) satisfies \(AA^{-1}=A^{-1}A=I\). Then \(A\vec x=\vec b\Rightarrow\vec x=A^{-1}\vec b\).

**Determinant (2×2).** \(\det\begin{pmatrix}a&b\\c&d\end{pmatrix}=ad-bc\). It measures how the matrix scales area.

**Rule.** \(A\) is invertible \(\iff\det A\neq0\).

**Formula.** \(A^{-1}=\dfrac1{ad-bc}\begin{pmatrix}d&-b\\-c&a\end{pmatrix}\): swap the diagonal, negate the off-diagonal, divide by det.

**Analogy.** A zip that can be unzipped. If the determinant is 0, the zip has been crushed flat and can't be reopened.
""",
 try_=r"Compute \(ad-bc\) for \(a=2,b=3,c=3,d=4\).",hint="8 − 9.",
 steps=[(r"\(\det A=2\cdot4-3\cdot3=-1\).","Determinant formula."),(r"\(-1\neq0\) ⇒ invertible.","The rule."),(r"\(A^{-1}=\frac1{-1}\begin{pmatrix}4&-3\\-3&2\end{pmatrix}=\begin{pmatrix}-4&3\\3&-2\end{pmatrix}\).","Swap, negate, divide."),(r"Check: \(\begin{pmatrix}2&3\\3&4\end{pmatrix}\begin{pmatrix}-4&3\\3&-2\end{pmatrix}=\begin{pmatrix}1&0\\0&1\end{pmatrix}\) ✓.","Multiply to verify."),(r"\(A^{-1}\begin{pmatrix}7\\10\end{pmatrix}=\begin{pmatrix}-28+30\\21-20\end{pmatrix}=\begin{pmatrix}2\\1\end{pmatrix}\).","Solves the system."),(r"So \(\phi^{-1}(u,v)=(-4u+3v,\ 3u-2v)\).","Inverse function.")],
 why=r"\(\det=-1\neq0\), and the product with \(A\) gives \(I\).",
 wrong=[None,r"\(\det=8-9=-1\), not 0.",r"Forgets to divide by the determinant \(-1\), so all signs are flipped.",r"Inverting each entry is wrong. Matrix inverse is not entry-by-entry."],
 trap="Forgetting to divide by a negative determinant (sign error).",
 variations=[(r"Invert \(\begin{pmatrix}1&2\\3&4\end{pmatrix}\).",r"\(\det=-2\); \(A^{-1}=\begin{pmatrix}-2&1\\1.5&-0.5\end{pmatrix}\)."),(r"For which \(k\) is \(\begin{pmatrix}1&k\\2&4\end{pmatrix}\) not invertible?",r"\(4-2k=0\Rightarrow k=2\)."),(r"Use \(A^{-1}\) to solve \(A\vec x=(0,1)\).",r"\(\vec x=(3,-2)\).")],
 practice=dict(q=r"Inverse of \(\begin{pmatrix}3&1\\5&2\end{pmatrix}\)?",options=[r"\(\begin{pmatrix}2&-1\\-5&3\end{pmatrix}\)",r"\(\begin{pmatrix}-2&1\\5&-3\end{pmatrix}\)",r"\(\begin{pmatrix}2&5\\1&3\end{pmatrix}\)",r"Not invertible"],answer=0,
  explain=r"\(\det=6-5=1\). Swap diagonal, negate off-diagonal: \(\begin{pmatrix}2&-1\\-5&3\end{pmatrix}\). Divide by 1 changes nothing."),
 recap=[r"Invertible ⇔ \(\det\neq0\).","Swap, negate, divide by det.",r"Here \(A^{-1}=\begin{pmatrix}-4&3\\3&-2\end{pmatrix}\)."],
 trick="SND: Swap the diagonal, Negate the others, Divide by det.",
),
dict(title="Matrices as functions",
 mcq=dict(stem=r"Seen as a function \(\mathbb{R}^2\to\mathbb{R}^2\), where does \(\begin{pmatrix}2&3\\3&4\end{pmatrix}\) send \((1,0)\) and \((0,1)\)?",
  options=[r"\((2,3)\) and \((3,4)\): the columns",r"\((2,3)\) and \((3,4)\): the rows (by chance)",r"\((1,0)\) and \((0,1)\)",r"\((5,7)\) both"],answer=0),
 concept="A matrix is a function on vectors. Its columns show where the basic arrows (1,0) and (0,1) land.",
 theory=r"""
**Matrix as a machine.** \(A\) takes a vector \(\vec v\) and returns \(A\vec v\).

**Linearity.** \(A(\vec u+\vec v)=A\vec u+A\vec v\) and \(A(c\vec v)=cA\vec v\). Lines go to lines, the origin stays put.

**Columns tell everything.** \(A\begin{pmatrix}1\\0\end{pmatrix}\) = column 1. \(A\begin{pmatrix}0\\1\end{pmatrix}\) = column 2. Any \((x,y)=x(1,0)+y(0,1)\) goes to \(x\cdot\)col1 \(+\ y\cdot\)col2.

**Analogy.** A stretchy grid printed on rubber. The matrix tells you where the two edge arrows of one square go; the whole grid follows.
""",
 try_=r"Multiply \(A\) by \((1,0)\).",hint="Take 1 of column 1 and 0 of column 2.",
 steps=[(r"\(A(1,0)=(2,3)\) = column 1.","Only the first column survives."),(r"\(A(0,1)=(3,4)\) = column 2.","Only the second column survives."),(r"Then \(A(x,y)=x(2,3)+y(3,4)\).","Linearity.")],
 why="The columns of a matrix are the images of the basic unit vectors.",
 wrong=[None,r"This matrix is symmetric, so rows equal columns here. In general it is the columns, e.g. \(\begin{pmatrix}1&2\\0&1\end{pmatrix}(1,0)=(1,0)\), not row 1 \((1,2)\).","That is the identity matrix, not this one.",r"\((5,7)\) is \(A(1,1)\), the sum of the columns."],
 trap="Confusing rows and columns. Symmetric matrices hide this mistake.",
 variations=[(r"Where does \(A\) send \((1,1)\)?",r"Sum of columns: \((5,7)\)."),(r"Build the matrix that sends \((1,0)\mapsto(0,1)\), \((0,1)\mapsto(-1,0)\).",r"Columns are those images: \(\begin{pmatrix}0&-1\\1&0\end{pmatrix}\) (rotation by 90°)."),(r"Which matrix doubles every vector?",r"\(\begin{pmatrix}2&0\\0&2\end{pmatrix}\).")],
 practice=dict(q=r"\(M=\begin{pmatrix}1&4\\0&2\end{pmatrix}\). What is \(M(0,1)\)?",options=[r"\((4,2)\)",r"\((0,2)\)",r"\((1,4)\)",r"\((0,1)\)"],answer=0,
  explain=r"\(M(0,1)\) = column 2 = \((4,2)\). Option [[C]] is row 1."),
 recap=["A matrix is a linear function.",r"Columns = images of \((1,0)\) and \((0,1)\).","Everything else follows by linearity."],
 trick="Columns are where the axes land.",
),
dict(title=r"Which points does (1 2; 2 4) send to the origin?",
 mcq=dict(stem=r"Which vectors does \(\begin{pmatrix}1&2\\2&4\end{pmatrix}\) send to \((0,0)\)?",
  options=[r"All points on the line \(x+2y=0\), i.e. \(t(-2,1)\)",r"Only \((0,0)\)",r"All points on \(y=2x\)",r"No points"],answer=0),
 concept="The null space (kernel) of a matrix: all inputs mapped to zero. A non-zero null space means the matrix is not invertible.",
 theory=r"""
**Null space.** \(N(A)=\{\vec v: A\vec v=\vec 0\}\). It always contains \(\vec0\).

**Why it matters.** If some non-zero \(\vec v\) goes to \(\vec0\), then \(\vec0\) has two pre-images (\(\vec0\) and \(\vec v\)). So \(A\) is not one-to-one and not invertible.

**Spotting it.** Here row 2 = 2 × row 1. So both equations say the same thing: \(x+2y=0\). And \(\det=1\cdot4-2\cdot2=0\).

**Analogy.** A shadow on the floor from a lamp straight above. Every point on a vertical pole lands on the same shadow spot. The pole is 'crushed' to a point.
""",
 try_=r"Write \(A(x,y)=(0,0)\) as two equations.",hint="Row 1 gives x + 2y = 0.",
 steps=[(r"\(x+2y=0\) and \(2x+4y=0\).",r"Rows dotted with \((x,y)\)."),(r"Equation 2 = 2 × equation 1. Only one real condition: \(x+2y=0\).","Dependent rows."),(r"Solutions: \(y=t,\ x=-2t\) → \(t(-2,1)\).","Free parameter t."),(r"Check: \(A(-2,1)=(-2+2,-4+4)=(0,0)\) ✓.","Verify."),(r"In GeoGebra: plot the line \(x+2y=0\) through the origin with slope \(-\tfrac12\).","The null space is a line.")],
 why=r"Every \((x,y)\) with \(x+2y=0\) is crushed to zero: a whole line.",
 wrong=[None,r"Only true for invertible matrices. Here \(\det=0\).",r"\(y=2x\) is the column space (range) direction, not the null space. \(A(1,2)=(5,10)\neq0\).","The origin is always in the null space."],
 trap="Mixing up the null space (inputs → 0) with the range (possible outputs).",
 variations=[(r"Null space of \(\begin{pmatrix}1&3\\2&6\end{pmatrix}\).",r"\(x+3y=0\): \(t(-3,1)\)."),(r"Null space of \(\begin{pmatrix}2&3\\3&4\end{pmatrix}\).",r"Only \((0,0)\), since \(\det\neq0\)."),(r"Null space of the zero matrix.",r"All of \(\mathbb{R}^2\).")],
 practice=dict(q=r"Which vector is in the null space of \(\begin{pmatrix}2&-1\\4&-2\end{pmatrix}\)?",options=[r"\((1,2)\)",r"\((2,1)\)",r"\((1,-2)\)",r"\((2,4)\) only if scaled"],answer=0,
  explain=r"\(2(1)-1(2)=0\) and \(4(1)-2(2)=0\) ✓. \((2,1)\) gives \(2\cdot2-1=3\neq0\)."),
 recap=[r"Null space = inputs sent to \(\vec0\).",r"\(\det=0\) ⇒ a whole line is crushed.",r"Here: the line \(x+2y=0\)."],
 trick="Null space = what the matrix 'nulls out'.",
),
]
