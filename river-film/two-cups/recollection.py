from currents import *
def dream(t):
    correct=step(221.39,222.58,t)
    turnTo=step(222.6,223.87,t)
    catch=step(223.74,224.72,t)
    toward=step(224.31,225.39,t)
    young=actor('player',[.014-.027*toward,.523,.066],1.68+.31*turnTo,1.781+.931*turnTo,.165-.469*turnTo+.122*toward,
                .09+.06*turnTo,seated=True,tint=green,joy=.35+.401*turnTo)
    elder=actor('aunt',[-.401+.006*toward,.80-.12*toward,-.095],.718,.53,.475,.221+.081*toward,tint=orchid,joy=.43+.277*toward)
    face(young,.0026*turnTo,[222.43,223.25,225.69],t,.09)
    young.lookY=-.0011+.0037*turnTo
    face(elder,-.00071,[222.82,224.79],t,.141)
    young.pack()
    # A familiar hand adjusts the flower, then rests against her cheek.
    target=young.bones[1]@np.r_[.034,.201-.044*turnTo,-.059,1.]
    at=mix([-.245,1.075,.171],target[:3],correct)
    elder.hands[0]=at,[.411,.842,-.155]
    elder.pack()
    wrist=(elder.bones[5]@np.r_[.025,-.013,.006,1.])[:3]
    young.hands[0]=mix(young.p+[-.129,.057,.17],wrist+[.006,.008,.025],catch),[-.25,.85,-.34]
    return [finished(young),elder],[wrap(elder)]

syllables=[237.655,237.895,238.135,238.375,238.555,238.855,239.035,239.215,239.395,239.674,239.815,239.98,240.235,240.475,240.695,240.815,240.995,241.175,241.415,241.775,241.955,242.375,242.555,242.795,242.915,243.155,243.335,243.455]
def river(t):
    look=step(237.68,239.34,t)
    gather=span(t,232.15,233.51,233.71,235.29)
    p=actor('player',board(t)+[.016,.357,.092],1.369,1.42-.444*look,.27+.047*gather-.293*look,.163-.082*look,joy=.047,seated=True,tint=(.521,.087,.128))
    p.mesh='person_singer'
    p.angle[3]=.426-.13*gather
    face(p,-.0017*look,[232.51,235.59,238.86,242.54],t,.18-.1*look)
    p.lookY=-.003+.004*look
    p.feel=(.56,.12,.31,.18)
    p.playing(0,.137)
    hold=p.hands[0][0]
    p.hands[0]=hold+[-.052*gather,-.033-.097*step(233.32,235.42,t),.015],[.67,-.55,-.19]
    # He lowers himself to hear her across the gunwales at her own height.
    sit=step(235.013,237.163,t)
    nod=bell(238.61,.51,t)
    leaning=.223*bell(235.81,.50,t)
    answer=step(240.36,241.20,t)
    poet=actor('poet',[1.364-.108*sit,.422+.878-.459*sit+.012*sin(t*1.39),2.339],-2.48,-2.567+.427*sit+.07*answer,.279-.177*sit+.064*nod-.146*answer,.091+leaning+.057*answer,seated=sit,tint=slate,joy=.038+.094*answer)
    face(poet,.0017,[235.61,237.13,239.49,241.57],t,.109)
    poet.talk=.28*sum(bell(on+.033,.071,t) for on in syllables)
    meet=step(237.39,238.64,t)
    poet.hands[1]=mix(poet.p+[-.183,-.045,.017],poet.p+[-.306,.124,-.155],meet),[-.71,-.168,-.61]
    return [finished(p),finished(poet)], [prop('bench',[1.27,.346+.012*sin(t*1.39),2.34]),prop('bench',board(t)+[.009,-.118,.086])]
