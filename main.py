import bisect,os,sys
I,O=(sys.argv+['/input','/output'])[1:3]
f=os.listdir(I)[0]
d=map(int,open(I+'/'+f).read().split())
w=open(O+'/'+f[:-2]+'out','w')
for _ in[0]*next(d):
 s=[]
 for _ in[0]*next(d):
  j=bisect.bisect_left(s,x:=next(d));s[j:j+1]=x,
 print(len(s),file=w)