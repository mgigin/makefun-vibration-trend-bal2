import json,os
from statistics import median as m
def S(t,v):
 a=[i for i,x in enumerate(v)if x>.1*max(v)]
 if len(a)<15 or t[a[-1]]-t[a[0]]<14:return I,None
 n=len(a);q=n//3;E=m(v[i]for i in a[:q]);b=[v[i]/E for i in a]
 z=m(abs(x-1)for x in b[:q]);h=1+max(.14,3.8*z)
 o=next((i for i in range(n-1)if b[i]>h and m(b[i+1:i+9])>h),-1)
 if o<0:return N,None
 if n-o<6:return(I if 2<m(b[o:])<3 else N),None
 j=o
 while j and j>o-4 and b[j-1]>1.05:j-=1
 p=b[o:];g=len(p)//3;la=m(p[-g:])
 return(max(p)>2*la-1 and max(la,b[-1])<1.4 and"spike_recovery"or la/m(p[:q])>h and"sustained_rise"or la>1.12 and"step_stable"or N),(t[a[j-1]]+t[a[j]])/2 if j else t[a[0]]
I="insufficient_data";N="no_change"
if __name__=="__main__":
 E=os.getenv;i=E("MAKEFUN_INPUT_DIR")+"/";o=E("MAKEFUN_OUTPUT_DIR")+"/"
 for n in os.listdir(i):
  if".in"in n:
   d=json.load(open(i+n));a,b=S(*d.values());json.dump({"label":a,"onset_time":b},open(o+n[:-2]+"out","w"))
