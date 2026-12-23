"""Los sonidos del Panteón, atados a las palabras."""
def pon(M,en,dura,baja,G):
    P=M.pon; z=en('p1'); mo=lambda a,g=.24: P(1489,a-.05,g)
    dura(2393,0,en('pn')-.1,.06,.05,.5); dura(2399,en('pn')-.3,en('pk')-en('pn')+.3,.035,.4,.3,1); dura(2399,en('pk')-.1,z-en('pk')+.1,.065,.3,.5,4); P(1105,.02,.20)                  # llueve dentro
    a=en('ph','Y'); P(1489,a-.12,.20); P(1105,a-.06,.16); P(baja(756,.7),en('ph','aposta')+.62,.18)
    a=en('pn'); P(1489,a-.05,.10); [P(baja(2498,1.3),a+.12+i*.26,.09) for i in range(4)]; b=en('pn','audioguía')-.12; P(1489,b-.05,.20); P(1105,b+.16,.22); P(1113,en('pk')-.16,.22); P(2380,en('pk','llueve')-.08,.20); [P(2358,en('pk','desaparece')+i*.05,.09) for i in range(5)]; dura(1198,en('pk','desaparece')+.1,1.0,.10,.1,.4)
    mo(z-.14,.28); P(baja(756,.62),z+.10,.24); a=en('p1','miente')-.1; dura(3194,a,.42,.12,.03,.1); P(2358,a+.32,.16)
    a=en('p2'); mo(a-.14,.28); dura(3194,en('p2','agujero')-.15,.4,.10,.03,.1); b=en('p2','9')-.12; [P(2364,b+i*.055,.07) for i in range(9)]; P(2358,b+.3,.16); c=en('p2','Sin')-.12; P(1489,c-.05,.16); P(1530,c+.22,.22); d=en('p2','cristal')+.12; [P(M.trozo(3194,.13,.2),d+i*.12,.16) for i in range(2)]; P(1489,d+.3,.18)
    dura(2399,d+.3,en('p4')-d-.4,.15,.25,.4,2); a=en('p3','inunda')-.25; [P(2380,a+i*.055,.10+.03*(i%3)) for i in range(11)]
    a=en('p3','El'); mo(a-.12,.24); dura(1198,a+.2,1.5,.05,.2,.3); [P(2358,en('p3','plano')-.15+i*.03,.05) for i in range(9)]; b=en('p3','resbala')-.15; dura(1195,b,en('p4')-b,.10,.3,.3,4); [P(baja(2358,1+.07*(i%4)),b+.5+i*.11,.06) for i in range(9)]
    a=en('p4'); mo(a-.14,.28); P(1105,en('p4','pone')-.05,.22); dura(3194,en('p4','Agripa')-.1,.35,.12,.03,.1); P(baja(756,.6),en('p4','no')-.1,.42); P(baja(2299,.85),en('p4','no')-.08,.24)
    a=en('p5','quemó')-.24; b=en('p5','Éste')-.1; P(1345,a-.05,.34); dura(1330,a,b-a+.35,.16,.1,.35,3); P(1489,b-.05,.18); P(1105,en('p5','Adriano')-.02,.26); P(1489,en('p5','dejó')-.1,.16); dura(3194,en('p5','dejó')+.3,.35,.12,.03,.1)
    a=en('p6'); mo(a-.1,.22); [P(2358,en('p6','1.900')-.08+i*.045,.07) for i in range(9)]; P(1105,en('p6','nadie')+.12,.22); dura(3194,en('p6','cúpula')-.15,.6,.12,.03,.1)
    a=en('p8')-.16; mo(a,.28); dura(2393,a,G['fin']-a-1.6,.07,.15,.6,4); P(1105,en('p8','¿entras')-.05,.28); P(1105,en('p8','esperas')-.05,.28)
