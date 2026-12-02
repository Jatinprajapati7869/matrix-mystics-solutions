import tokenize,sys,io
p=sys.argv[1]; src=open(p).read()
toks=list(tokenize.generate_tokens(io.StringIO(src).readline))
out=[];bad=0
for t in toks:
    s=t.string
    if t.type==tokenize.STRING and '\\' in s and not s.lstrip('bBuU')[:1] in 'rR':
        s='r'+s; bad+=1
    out.append(t._replace(string=s))
open(p,'w').write(tokenize.untokenize(out)); print(p,'fixed',bad)
