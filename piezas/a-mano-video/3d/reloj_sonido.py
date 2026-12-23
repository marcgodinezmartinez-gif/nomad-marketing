"""Los sonidos del reloj, atados a las palabras."""
def pon(M,en,dura,baja,G):
    P=M.pon; fin=G['fin']; mo=lambda a,g=.24: P(1489,a-.05,g); n=en('rn'); z1=en('r1'); z2=en('r2'); z3=en('r3')
    dura(368,0,z3-.2,.03,.1,.4); dura(1059,0,n-.1,.16,.02,.2); P(1105,.02,.20); dura(1198,en('rh','baje')-.05,.75,.05,.1,.2); a=en('rh','no')-.05; dura(3194,a,.4,.13,.03,.1); P(2358,a+.3,.16)            # la plaza y el tictac
    mo(n-.05,.16); [P(baja(2498,1.3),n+.12+i*.26,.09) for i in range(4)]; b=en('rn','cada')-.12; P(1489,b-.05,.20); P(1105,b+.16,.22); [P(2358,en('rn','Nomad')-.1+i*.1,.08) for i in range(3)]
    mo(z1-.14,.26); a=en('r1','cae')-.08; dura(1198,a,1.3,.06,.1,.3); P(baja(1105,.7),a+1.32,.28); P(1105,en('r1','28')-.1,.20); [P(2364,en('r1','28')+.4+i/3,.09) for i in range(5)]; P(1105,en('r1','quieto')-.08,.30); P(baja(756,.7),en('r1','quieto')-.08,.18)
    a=en('r2','cuartos')-.1; [P(baja(619,1.75 if i%2==0 else 1.42)[:int(.55*M.SR)],a+.12+i*.20,.11) for i in range(8)]; P(1105,en('r2','Tampoco')-.16,.18); dura(3194,en('r2','Tampoco')+.35,.3,.13,.03,.1)
    mo(z3-.14,.28); [P(2358,z3-.08+i*.035,.05) for i in range(12)]; P(1105,en('r3','sí')-.1,.26); P(baja(619,.95)[:int(3.2*M.SR)],en('r3','Doce')-.1,.20)
    u=en('r3','una')-.1; q=(en('r4')-.15-u-.1)/12; [P(baja(2358,1+.045*i),u+.05+i*q,.17) for i in range(12)]; P(1105,u-.05,.16)
    a=en('r4'); m=en('r4','Un')-.15; mo(a-.14,.28); dura(1059,a-.1,m-a+.1,.20,.05,.1); P(1530,en('r4','quién')-.15,.20)
    mo(m,.26); dura(1195,m,en('r6')-m,.11,.2,.3,4); P(1489,en('r4','Londres')-.3,.12)
    a=en('r6'); y=en('r6','y')-.05; g=en('r6','regaló')-.16; mo(a-.14,.28); dura(1059,a-.1,en('r8')-a-.1,.17,.05,.3,2); [P(1105,a+.05+i*(y-a)/3.1,.22) for i in range(3)]; P(1489,g-.25,.22); P(1105,g+.1,.28); P(1105,en('r6','Madrid')-.12,.18)
    P(1489,en('r7')+.3,.24); P(baja(756,.62),en('r7','1866')-.12,.26); P(1105,en('r7','1866')-.12,.20)
    a=en('r8')-.3; mo(a+.1,.28); dura(368,a,fin-a-1.7,.10,.15,.5,3); P(2994,a+.55,.16); P(baja(2994,.9),a+1.75,.12); P(1105,en('r8','quien')+.2,.16)
