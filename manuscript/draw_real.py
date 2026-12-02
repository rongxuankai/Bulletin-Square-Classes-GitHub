"""Regenerate real-locus.tex from the elliptic equation, using only Python."""
from math import acos, cos, pi, sin, sqrt
from pathlib import Path

lo, hi = [(-109+s*sqrt(10985))/2 for s in (-1, 1)]
left, right = [-56+s*28*sqrt(3) for s in (-1, 1)]
cut = -14/3
mid, radius = (lo+hi)/2, (hi-lo)/2

def oval(t):
    x = mid-radius*cos(t)
    return x, radius*sin(t)*sqrt(-x)

def branch(t):
    return t*t, t*sqrt(t**4+109*t*t+224)

def angle(x):
    return acos((mid-x)/radius)

def panel(xmin,xmax,ymin,ymax,width,height,x_ticks,y_ticks,inset):
    lines = []
    def xy(x,y):
        return (x-xmin)*width/(xmax-xmin), (y-ymin)*height/(ymax-ymin)
    def pt(x,y):
        u,v=xy(x,y)
        return f"({u:.5f},{v:.5f})"
    def path(fun,t0,t1,n,style):
        pts = [pt(*fun(t0+(t1-t0)*i/n)) for i in range(n+1)]
        lines.append(r'\draw['+style+'] '+ ' --\n'.join(pts)+';')
    def label(x,y,t,anchor):
        lines.append(r'\node[anchor='+anchor+'] at '+pt(x,y)+' {'+t+'};')
    lines.append(r'\draw[black!28] (0,0) rectangle '+pt(xmax,ymax)+';')
    for x in x_ticks:
        lines.append(r'\draw[black!45] '+pt(x,ymin)+' -- +(0,-.05);')
        label(x,ymin,f'\u0024{x}\u0024','north')
    for y in y_ticks:
        lines.append(r'\draw[black!45] '+pt(xmin,y)+' -- +(-.05,0);')
        label(xmin,y,f'\u0024{y}\u0024','east')
    lines.append(r'\begin{scope}\clip (0,0) rectangle '+pt(xmax,ymax)+';')
    lines.append(r'\draw[black!17] '+pt(xmin,0)+' -- '+pt(xmax,0)+';')
    lines.append(r'\draw[black!17] '+pt(0,ymin)+' -- '+pt(0,ymax)+';')
    start=angle(xmin) if inset else 0
    for sign in (-1,1):
        path(lambda t: (oval(t)[0],sign*oval(t)[1]), start,pi,110,'inkblue,line width=.65pt')
        end=sqrt(xmax)
        path(lambda t:(branch(t)[0],sign*branch(t)[1]),0,end,60,'inkblue,line width=.65pt')
        for a,b in [(lo,left),(right,cut)]:
            if b<xmin:continue
            path(lambda t:(oval(t)[0],sign*oval(t)[1]),angle(max(a,lo)),angle(b),25,'rust,line width=1.65pt')
        for x in [left,right,cut]:
            if x<xmin:continue
            y=sign*sqrt(x*(x*x+109*x+224))
            lines.append(r'\draw[rust,fill=white,line width=.42pt] '+pt(x,y)+r' circle[radius=.85pt];')
    x,y=(-4,28) if inset else (56,728)
    lines.append(r'\fill[black] '+pt(x,y)+r' circle[radius=1.35pt];')
    label(x,y,r'$G$' if inset else r'$T$', 'west' if inset else 'east')
    lines.append(r'\end{scope}')
    lines.append(r'\node[anchor=south west] at (0,'+str(height)+') {'+('Detail near $G$' if inset else r'$E(\mathbb R)$ in affine coordinates')+'};')
    return '\n'.join(lines)

def main():
    panes=[panel(-114,65,-850,850,5.45,2.78,[-100,-50,0,50],[-800,0,800],False),
           panel(-10,2,-105,105,3.25,2.78,[-8,-4,0],[-80,0,80],True)]
    contents=(r'\begin{tikzpicture}[x=1cm,y=1cm,font=\scriptsize,line join=round]'+'\n'+panes[0]+
              '\n'+r'\begin{scope}[xshift=6.43cm]'+'\n'+panes[1]+'\n'+r'\end{scope}\end{tikzpicture}'+'\n')
    Path(__file__).with_name('real-locus.tex').write_text(contents)

if __name__ == '__main__':
    main()
