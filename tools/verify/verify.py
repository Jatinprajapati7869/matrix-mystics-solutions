import sympy as sp, numpy as np
x,y,z=sp.symbols('x y z')
print("M1Q2 houses", [(2,1),(3,2),(4,3)], sp.Matrix([[2,1,1],[3,2,1],[4,3,1]]).det())
print("M1Q7", sp.solve([2*x+3*y-7,3*x+4*y-10],[x,y]))
print("M1Q8", sp.solve(3*x+2-17,x))
print("M1Q9", 5**2-10, "M1Q10", sp.solve(x**2-10-54,x))
print("M1Q11", sp.solve(x**3-x**2-10*x+2+22,x), [sp.N(r) for r in sp.solve(x**3-x**2-10*x+24,x)], sp.factor(x**3-x**2-10*x+24))
A=sp.Matrix([[2,3],[3,4]]); print("M1Q14 det",A.det(),"inv",A.inv())
B=sp.Matrix([[1,2],[2,4]]); print("M1Q16 null",B.nullspace(), B.det())
# Hill
c=[96,134,6,9,88,123,14,21,26,39]
Ai=A.inv(); out=[]
for i in range(0,10,2): out+=list(Ai*sp.Matrix(c[i:i+2]))
print("M2Q1",out,''.join(chr(65+int(v)) for v in out))
p=[18,20,3,0,17,18,7,0,13,0]; enc=[]
for i in range(0,10,2): enc+=list(A*sp.Matrix(p[i:i+2]))
print(" enc check",enc==c)
a,cc=sp.symbols('A C')
print("M2Q2",sp.solve([3*a+cc-1200,a+2*cc-1000]))
M=sp.Matrix([[3,1],[1,2],[1,1]]); b=sp.Matrix([1200,1000,900])
print("M2Q3 rank",M.rank(),M.row_join(b).rank())
ls=(M.T*M).inv()*M.T*b; print("M2Q5 LS",ls,[sp.N(v) for v in ls],"resid",M*ls-b, "SSE",sp.N(((M*ls-b).T*(M*ls-b))[0]))
print(" MTM",M.T*M,"MTb",M.T*b)
print(" err at (280,360)", M*sp.Matrix([280,360])-b)
P=sp.Matrix([[sp.Rational(3,10),sp.Rational(7,10)],[sp.Rational(1,2),sp.Rational(1,2)]]) # rows=from
v=sp.Matrix([[1000,0]]);
for k in range(1,4): print(" step",k,[sp.N(t) for t in v*P**k])
pi=(P.T-sp.eye(2)).nullspace()[0]; pi=pi/sum(pi); print("M2Q6",pi.T,[sp.N(1000*t) for t in pi])
print(" eig",P.T.eigenvals())
Q=sp.Matrix([[5,3,2],[5,1,4],[1,8,1]])/10 # Park,Apt,Rest
print(" rowsums",[sum(Q.row(i)) for i in range(3)])
pi=(Q.T-sp.eye(3)).nullspace()[0]; pi=pi/sum(pi); print("M2Q7",pi.T,[sp.N(1000*t,6) for t in pi])
v=sp.Matrix([[1000,0,0]])
for k in [1,2,3,5,10,20]: print(" step",k,[round(float(t),2) for t in v*Q**k])
print(" eig",[sp.N(e) for e in Q.T.eigenvals()])
# M3
print("M3Q4",sp.Matrix([[1,2,3]]).nullspace())
W=sp.Matrix([[1,2,1],[2,7,3]]); print("M3Q8 null(W)",W.nullspace(), "cross", sp.Matrix([1,2,1]).cross(sp.Matrix([2,7,3])))
A3=sp.Matrix([[1,2,3],[4,5,6],[7,8,9]])
print("M3Q9 null",A3.nullspace(),"rank",A3.rank(),"rref",A3.rref())
print("row space basis",A3.rowspace(),"col",A3.columnspace(),"N(AT)",A3.T.nullspace())
print(" normal of row space",sp.Matrix([1,2,3]).cross(sp.Matrix([4,5,6])))
print(" normal of col space",sp.Matrix([1,4,7]).cross(sp.Matrix([2,5,8])))
print(" check rows dot null",[A3.row(i).dot(A3.nullspace()[0]) for i in range(3)])
# M3Q12
for k in [4,10,62,1800]:
    t=sp.symbols('t'); pt=sp.Matrix([k-2*t,t]); print("M3Q12 k",k,sp.simplify(B*pt).T)
print("range B",B.columnspace())
M4=sp.Matrix([[1,3],[2,6]])
print("M4 N(M)",M4.nullspace(),"N(MT)",M4.T.nullspace(),"C",M4.columnspace(),"R",M4.rowspace())
print("M4 dot",sp.Matrix([1,3]).dot(M4.nullspace()[0]), sp.Matrix([1,2]).dot(M4.T.nullspace()[0]))
for r in range(5):
    D=sp.diag(*([1]*r+[0]*(4-r))); print("M4Q6 rank",D.rank())
