from bisect import*
from os import environ,listdir,mkdir
E=environ;i=E.get('MAKEFUN_INPUT_DIR','/input');o=E.get('MAKEFUN_OUTPUT_DIR','/output')
try:
 n=listdir(i)[0];a=[*map(int,open(i+'/'+n).read().split())];p=1;r=''
 for _ in[0]*a[0]:
  t=[]
  for x in a[p+1:p+1+a[p]]:j=bisect_left(t,x);t[j:j+1]=[x]
  p+=a[p]+1;r+=f'{len(t)}\n'
 try:mkdir(o)
 except:pass
 open(o+'/'+n[:-2]+'out','w').write(r)
except:pass
