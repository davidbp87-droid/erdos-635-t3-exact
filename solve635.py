import sys,time
# requires: pip install highspy
import highspy
def block(j,threads=1,timelimit=600):
 B=4**(j+1)-1; lo=4**j
 evens=list(range(2,B+1,2)); odds=list(range(1,B+1,2))
 ei={x:i for i,x in enumerate(evens)}; oi={y:i for i,y in enumerate(odds)}
 NE=len(evens); NO=len(odds); NW=NO  # w_m m=1..NO
 # vars e[0:NE], o[NE:NE+NO], w[NE+NO:]
 NV=NE+NO+NW
 h=highspy.Highs();h.silent();inf=highspy.kHighsInf
 h.addVars(NV,[0.]*NV,[1.]*NV);h.changeObjectiveSense(highspy.ObjSense.kMaximize)
 cost=[1.]*NE+[-1.]*NO+[0.]*NW
 h.changeColsCost(NV,list(range(NV)),cost)
 ee=oe=0
 for d in range(3,B+1):
  k=1
  while (k+1)*d<=B:
   a,b=k*d,(k+1)*d
   if a%2==0 and b%2==0:
    h.addRow(-inf,1.,2,[ei[a],ei[b]],[1.,1.]);ee+=1
   elif a%2==1 and b%2==0:
    # o_a >= e_b + w_{(a+1)/2}-1  -> e_b + w - o_a <=1
    h.addRow(-inf,1.,3,[ei[b],NE+NO+(a-1)//2,NE+oi[a]],[1.,1.,-1.]);oe+=1
   elif a%2==0 and b%2==1:
    h.addRow(-inf,1.,3,[ei[a],NE+NO+(b-1)//2,NE+oi[b]],[1.,1.,-1.]);oe+=1
   k+=1
 # triple cliques d even: {2md,(2m+1)d,(2m+2)d}
 tr=0
 for d in range(4,B+1,2):
  m=1
  while (2*m+2)*d<=B:
   vs=[2*m*d,(2*m+1)*d,(2*m+2)*d]
   h.addRow(-inf,1.,3,[ei[v] for v in vs],[1.,1.,1.]);tr+=1;m+=1
 # path constraints d even
 for d in range(4,B+1,2):
  vs=list(range(d,B+1,d))
  if len(vs)>=3: h.addRow(-inf,float((len(vs)+1)//2),len(vs),[ei[v] for v in vs],[1.]*len(vs))
 # e_x <= w_{x/2}
 for x in evens: h.addRow(-inf,0.,2,[ei[x],NE+NO+x//2-1],[1.,-1.])
 # o_y <= w
 for y in odds: h.addRow(-inf,0.,2,[NE+oi[y],NE+NO+(y-1)//2],[1.,-1.])
 # w decreasing
 for m in range(NW-1): h.addRow(-inf,0.,2,[NE+NO+m+1,NE+NO+m],[1.,-1.])
 # w_{lo/2}=1
 if lo>=2: h.changeColBounds(NE+NO+lo//2-1,1.,1.)
 h.changeColsIntegrality(NV,list(range(NV)),[highspy.HighsVarType.kInteger]*NV)
 h.setOptionValue('threads',threads);h.setOptionValue('time_limit',float(timelimit));h.setOptionValue('mip_abs_gap',0.5);h.setOptionValue('mip_rel_gap',0.0)
 s=time.time();h.run();el=time.time()-s
 sol=h.getSolution().col_value
 X=[evens[i] for i in range(NE) if sol[i]>0.5]
 M=sum(1 for i in range(NW) if sol[NE+NO+i]>0.5)
 print('j',j,'B',B,'ee',ee,'oe',oe,'triples',tr,'maxexcess',h.getObjectiveValue(),'M',M,'X',X,'sec',round(el,1),h.getModelStatus(),flush=True)
 return h.getObjectiveValue()

def checkpoint(N):
    """Exact M(3,N) by direct full-graph ILP (independent formulation)."""
    h = highspy.Highs(); h.silent(); inf = highspy.kHighsInf
    h.addVars(N, [0.]*N, [1.]*N)
    h.changeObjectiveSense(highspy.ObjSense.kMaximize)
    h.changeColsCost(N, list(range(N)), [1.]*N)
    ne = 0
    for d in range(3, N+1):
        k = 1
        while (k+1)*d <= N:
            h.addRow(-inf, 1., 2, [k*d-1, (k+1)*d-1], [1., 1.]); ne += 1; k += 1
    h.changeColsIntegrality(N, list(range(N)),
                            [highspy.HighsVarType.kInteger]*N)
    h.setOptionValue('threads', 1); h.setOptionValue('mip_abs_gap', 0.5)
    s = time.time(); h.run()
    print('checkpoint N', N, 'edges', ne, 'M(3,N)', h.getObjectiveValue(),
          'sec', round(time.time()-s, 1), h.getModelStatus(), flush=True)
if __name__=='__main__':
 args=sys.argv[1:]
 if args and args[0]=='checkpoint':
  for N in [int(a) for a in args[1:]]: checkpoint(N)
 else:
  for j in [int(a) for a in args]: block(j)
