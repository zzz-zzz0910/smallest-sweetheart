import os,json,re
F=re.findall
P=r'[^\W_]+'
N=lambda t:[w for w in F(P,t)if w[0].isupper()and w!='I']
I=os.environ.get('MAKEFUN_INPUT_DIR','/input')
O=os.environ.get('MAKEFUN_OUTPUT_DIR','/output')
os.makedirs(O,exist_ok=True)
M='happy sad tired anxious angry excited lonely bored'.split()
W='yay wonderful sorry hug rest nap breathe steady vent unfair thrilling buzzing company together game puzzle'.split()
for n in sorted(os.listdir(I)):
 if n.endswith('.in'):
  d=json.load(open(I+'/'+n));g=d['message']
  m={w.lower()for w in F(P,g)if len(w)>2}
  R=[]
  for h in d['history']:
   if h[:6]=='user: ':
    t=h[6:]
    if m&{x.lower()for x in F(P,t)if len(x)>2}:R+=[x for x in N(t)if x not in R]
  a,b=W[2*M.index(d['mood']):][:2]
  r=d['name']+', '+a+'! '+(('I remember '+' and '.join(R)+'. ')if R else '')+b+' to have you here, tell me more about it.'
  c=[h[11:]for h in d['history']if h[:11]=='companion: ']
  if c and[x.lower()for x in F(P,r)]==[x.lower()for x in F(P,c[-1])]:r+=' again.'
  s=list(dict.fromkeys(N(g)))
  open(O+'/'+n[:-3]+'.out','w').write(json.dumps({'reply':r,'remember':['met '+' and '.join(s[i:i+3])for i in range(0,len(s),3)]})+'\n')
