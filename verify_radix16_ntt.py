import random
Q=8380417
N=256
def rev(x,n): return int(f'{x:0{n}b}'[::-1],2)
Z=[pow(1753,rev(i,8),Q) for i in range(N)]
def reference(a):
    a=list(a); m=0; d=128; mid=None
    while d:
        for start in range(0,N,2*d):
            m+=1
            for j in range(start,start+d):
                t=Z[m]*a[j+d]%Q; u=a[j]
                a[j]=(u+t)%Q; a[j+d]=(u-t)%Q
        if d==16: mid=a.copy()
        d//=2
    return mid,a

def core(x,base):
    x=list(x)
    for s in range(4):
        d=8>>s
        for g in range(1<<s):
            z=Z[(base<<s)+g]
            for j in range(2*d*g,2*d*g+d):
                u=x[j]; t=z*x[j+d]%Q
                x[j]=(u+t)%Q; x[j+d]=(u-t)%Q
    return x

def loc(i): return ((i>>6)^((i>>2)&3),i&63)
def proposed(a):
    mem=[[0]*64 for _ in range(8)]
    for i,v in enumerate(a):
        b,r=loc(i); mem[b][r]=v
    mid=None
    for p in range(2):
        for g in range(16):
            x=[0]*16
            for c in range(4):
                used=set()
                for lane in range(4):
                    j=rev(4*c+lane,4); i=16*j+g if p==0 else 16*g+j
                    b,r=loc(i); assert b not in used; used.add(b)
                    x[j]=mem[4*p+b][r]
            y=core(x,1 if p==0 else 16+g)
            for c in range(4):
                used=set()
                for lane in range(4):
                    j=rev(4*c+lane,4); i=16*j+g if p==0 else 16*g+j
                    b,r=loc(i); assert b not in used; used.add(b)
                    mem[4*(1-p)+b][r]=y[j]
        out=[mem[4*(1-p)+loc(i)[0]][loc(i)[1]] for i in range(N)]
        if p==0: mid=out
    return mid,out

def direct(a):
    out=[]
    for k in range(N):
        root=pow(1753,2*rev(k,8)+1,Q); v=0
        for c in reversed(a): v=(v*root+c)%Q
        out.append(v)
    return out

if __name__=='__main__':
    assert len({loc(i) for i in range(N)})==N
    rng=random.Random(204)
    suites={'basis':[[int(i==j) for i in range(N)] for j in range(N)],'edge':[[0]*N,[1]*N,[Q-1]*N,list(range(N)),[0,Q-1]*128],'random':[[rng.randrange(Q) for _ in range(N)] for _ in range(1000)]}
    for name,tests in suites.items():
        for a in tests:
            r=reference(a); p=proposed(a); assert r==p
        print(name,len(tests),'PASS (intermediate and final)')
    for a in suites['random'][:10]: assert proposed(a)[1]==direct(a)
    print('direct polynomial evaluation: 10 PASS')
    print('bank mapping: 256 unique locations; 128 read and 128 write batches per NTT, all conflict-free')
    a=list(range(N)); print('ramp output first 8:',proposed(a)[1][:8])
