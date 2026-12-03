import sys,os,json,re
f=re.findall
E=lambda s:[y for y in f(r'\w+',s)if y[0].isupper()and y!='I']
M={'hap':'yay','sad':'hug','tir':'nap','anx':'calm','ang':'vent','exc':'hype','lon':'alone','bor':'game'}
a=sys.argv[1:]
p=a[0]if a else '/input/'+[x for x in os.listdir('/input')if x.endswith('.in')][0]
o=a[1]if len(a)>1 else '/output/'+p.split('/')[-1][:-3]+'.out'
c=json.load(open(p,'rb'))
n,m,h,g=c.values()
s={w.lower()for w in f(r'\w+',g)if len(w)>2}
r=[]
for x in h:
 if x[0]=='u':
  u=f(r'\w+',x[6:])
  if any(len(w)>2 and w.lower()in s for w in u):
   for y in E(x[6:]):
    if y not in r:r.append(y)
r=[y for y in r if y not in f(r'\w+',n)]
q=n+', '+M[m[:3]]+', tell me '+'mna'[len(g)%3]
if r:q+=' '+', '.join(r)
e=[*dict.fromkeys(E(g))]
d=[]
for y in e:
 if d and len(d[-1])+1+len(y)<101:d[-1]+=' '+y
 else:d.append(y)
os.makedirs(os.path.dirname(o),exist_ok=True)
open(o,'w',encoding='utf-8').write(json.dumps({'reply':q,'remember':d})+'\n')
