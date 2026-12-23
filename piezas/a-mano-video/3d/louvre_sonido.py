"""Los sonidos del Louvre, atados a las palabras."""
def pon(M,en,dura,baja,G):
    P=M.pon; fin=G['fin']
    [P(1113,.35+i*.62,.13) for i in range(6)]; P(1489,.05,.07)                                   # las fotos de la gente
    P(1530,en('l1b','darte')-.06,.22); P(1489,en('l1b','darte')+.02,.12); P(2380,en('l3')+.0,.20); P(1113,en('KORE')-.16,.30)
    a=en('KORE','180')-.12; P(baja(1489,.62),a-.15,.30); P(1489,a+.35,.20); P(baja(2299,.8),a+1.62,.26)   # el giro
    a=en('l4'); P(1489,a-.1,.12); P(1530,en('l4','casi')-.1,.20); [P(2364,en('l4','casi')+.04+i*.07,.08) for i in range(7)]
    a=en('l5'); P(1489,a-.05,.14); P(baja(3141,.7),a+.44,.24)                                     # el sello
    a=en('l6'); P(1105,a-.05,.26); P(1105,a+.08,.20); P(2380,a+.2,.14); [P(2358,a+.32+i*.075,.045+.02*(i%3)) for i in range(12)]; P(2380,en('l6','y')+.1,.16); P(1489,en('l6','A')-.4,.10)
    a=en('l7'); P(1489,a-.32,.26); dura(1208,a-.1,en('l8')-a,.05,.4,.6); dura(1195,a-.1,en('l8','Y')-a,.045,.5,.6,3); P(2380,en('l7','Venecia')-.2,.14); [P(baja(3141,.75),en('l7','llegaron')+i*.14,.12) for i in range(8)]; P(baja(2498,.8),en('l7','Napoleón')-.05,.26)
    a=en('l8','lo')-.05; [P(M.trozo(2996,.16,.1+i*.2),a+.25+i*.155,.20) for i in range(6)]; P(2364,a+.72,.12); P(2364,a+1.15,.12)
    P(2385 if False else 1105,en('l8','Lo')+.02,.26); dura(2385,en('l8','Lo'),.6,.12,.05,.2); a=en('l8','Y')-.08; P(1105,a,.22); P(baja(1105,.8),a+.25,.26); P(1530,a+.35,.20)
    a=en('l8','volvieron')-.18; dura(3194,a,.62,.10,.04,.1); [P(2358,a+.1+i*.05,.03) for i in range(11)]
    a=en('l9'); P(1489,a-.32,.26); P(1489,a+.3,.14); P(2380,en('l9','Aquí')-.02,.24); [P(M.trozo(3194,.12,.1+i*.13),en('l9','Arañando')+.02+i*.13,.17) for i in range(10)]
    a=en('l10'); P(baja(1489,.7),a-.1,.28); P(1105,a+.3,.18); b=en('l10','obra'); P(2358,b-.02,.13); P(2358,b+.28,.13); P(2358,en('l10','obra,')-.02,.15); [P(2358,en('l10','al')+i*.12,.06) for i in range(4)]
