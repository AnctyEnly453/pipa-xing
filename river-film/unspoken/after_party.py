"""The spring dressing table, departure, and the closed door."""
from table_scene import *
def dressing(t,years):
    w=step(180.12,181.62,t)
    alone=years
    lift=span(t,185.15,186.27,186.62,187.96)
    hear=step(187.92,188.26,t)
    yaw=(1.831+.13*w) if not alone else (1.71+.15*lift+.67*hear)
    nod=.121+.111*w if not alone else .212+.045*lift-.198*hear
    skin=green if not alone else (.368,.294,.446)
    lady=Person('player',.014,.522,.06,1.62,yaw,nod,.072,joy=.46-.13*w if not alone else .08,seated=True,tint=skin)
    face(lady,.0021*hear,[179.68,181.34,185.96,187.96],t)
    lady.lookY=-.0014-.0012*w+.003*hear
    if not alone:
        smooth=span(t,179.59,180.64,181.66,182.59)
        woman=Person('aunt',-.427+.083*smooth,.847,-.09,.683,.41,.422,.148+.18*smooth,tint=orchid,joy=.37)
        pos=mix([-.22,1.071,.112],[-.093,1.213,.051],smooth)
        pos[0]+=.035*bell(181.20,.55,t)
        woman.hands[0]=pos,[.823,.44,.13]
        face(woman,-.001,[180.41,181.86],t)
        return [lady,woman],[],[prop('wrap',woman.p,turn(woman.yaw)@tilt(woman.angle[2]))]
    pos=mix([-.173,.568,.238],[-.062,1.217,.066],lift)
    lady.hands[0]=pos,[.34,.77,-.46]
    return [lady],[],[]
def leaving(t):
    u=step(182.36,185.27,t)
    back=span(t,182.83,183.33,183.61,184.18)
    x=-.856-.62*u
    z=-.82-3.62*u
    ph=-z*7
    brother=Person('scholar',x,.875+.019*cos(2*ph),z,-1.73+.24*back,-1.76+1.86*back,.081,.14,joy=.07,tint=(.354,.344,.249),walk=.171*sin(ph))
    brother.mesh="person_traveller"
    brother.hands[0]=brother.p+turn(brother.yaw)@A([.098,.317,.138]),[.23,.9,.13]
    brother.hands[1]=brother.p+turn(brother.yaw)@A([.11*sin(ph),-.111,-.17]),[0.,-.93,-.22]
    bag=prop('roadBag',brother.p,turn(brother.yaw)@tilt(.118))
    lady=Person('player',.014,.522,.06,2.56,3.69+.32*u,.058,.047,joy=.109,seated=True,tint=green)
    return [lady,brother],[],[bag]

def threshold(t):
    approach=step(188.48,189.84,t)
    retreat=step(191.08,192.98,t)
    letgo=step(191.48,192.72,t)
    x=.333-.244*approach+.157*retreat
    z=.048-.19*approach+.13*retreat
    # Camera looks through the room to a latched lattice door. She turns
    # sideways to listen, then follows the passing footfalls with her eyes.
    head=-2.79+.75*step(189.18,190.1,t)+.85*step(190.36,191.12,t)-1.73*step(191.41,192.36,t)
    p=Person('player',x,.86,z,-2.32-.273*retreat,head,.095+.267*retreat,.092+.098*approach-.138*retreat,joy=.044,tint=(.378,.296,.46))
    rest=p.p+[-.124,-.202,.14]
    hold=step(188.543,189.65,t)*(1-letgo)
    p.hands[1]=mix(rest,[-.282,1.149,-.362],hold),mix([-.13,-.923,-.19],[-.818,-.228,-.31],hold)
    p.close=.126+.127*retreat
    p.bl=blink(t,[189.02,190.99,192.32])
    p.lookY=.00074-.0036*retreat
    p.look=-.0027*span(t,190.28,190.51,191.14,191.37)
    return [p],[],[]
