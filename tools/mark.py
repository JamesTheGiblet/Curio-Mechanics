import math
def rp(pts):  # (x,y,r) polygon with true circular corners
    o=[];n=len(pts)
    for i,(x,y,r) in enumerate(pts):
        a,b=pts[i-1],pts[(i+1)%n];u=(a[0]-x,a[1]-y);v=(b[0]-x,b[1]-y);lu,lv=math.hypot(*u),math.hypot(*v)
        x-=12;y-=15
        if not r:o.append(("L",x,y));continue
        dot=(u[0]*v[0]+u[1]*v[1])/lu/lv;t=r/math.tan(math.acos(dot)/2)
        p=(x+u[0]/lu*t,y+u[1]/lu*t);q=(x+v[0]/lv*t,y+v[1]/lv*t);s=1 if u[0]*v[1]-u[1]*v[0]<0 else 0
        o+= [("L",*p),("A",r,s,*q)]
    f=lambda z:f"{z:.2f}".rstrip("0").rstrip(".")
    d=""
    for k,c in enumerate(o):
        d+=("M" if k==0 else "L")+f(c[1])+" "+f(c[2]) if c[0]=="L" else f"A{f(c[1])} {f(c[1])} 0 0 {c[2]} {f(c[3])} {f(c[4])}"
    return d+"Z"
def hole(cx,cy,r):cx-=12;cy-=15;return f"M{cx-r} {cy}a{r} {r} 0 1 0 {2*r} 0a{r} {r} 0 1 0 {-2*r} 0Z"
C=[(63,15,14),(178,15,4.5),(130,63,6),(72,63,8),(51,84,8),(51,132,8),(72,153,8),(130,153,6),(178,201,4.5),(63,201,14),(12,150,14),(12,66,14)]
M=[(147,70,0),(171,46,0),(214.5,89.5,0),(281,23,6),(281,178,3),(250,178,3),(250,105,0),(214.5,140.5,0),(179,105,0),(179,178,0),(147,146,0)]
D=rp(C)+hole(76,39,11)+hole(76,177,11)+rp(M)
