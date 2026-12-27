"""Gate guardians of the tree of life: seated raksasa with a club, facing left.
guardian() returns regions in the same local space as kayon.guardian() (about x -110..64, y -224..6)."""
from cast.lib import *

def guardian():
    out=[]
    # mane: a fan of carved curls down the back of the head
    locks=[(10,-190,20,2.6),(38,-174,22,-2.6),(52,-142,23,-1.9),(52,-107,21,-1.2),(36,-80,17,-.6)]
    core=P_([(-18,-192),(22,-188),(44,-160),(46,-118),(26,-88),(0,-100),(6,-150)],8)
    out.append(R(core,"black",contour(core,7,"bubukan",.6),bands=2,bw=2,line="#0c0605"))
    for x,y,r,a in locks:
        g=curl(x,y,r,a,1.45,11,5.5,inner=.2,lead=[(14,-140 if y<-130 else -106)])
        out.append(R(g,"black",bands=2,bw=2,line="#0c0605"))
    # back and belly of the squatting body
    body=P_([(-22,-106),(22,-114),(52,-86),(58,-44),(40,-10),(-6,-6),(-34,-34),(-36,-78)],10)
    out.append(E(body,"green",m_scales(13),.6,("bubukan",)))
    # the raised knee, shin down to a clawed foot
    leg=S([(34,-28),(-18,-30),(-52,-62),(-60,-12)],[44,36,30,20],n=10); out.append(E(leg,"violet",m_dots(11,.22),.62,("bubukan",)))
    foot_=P_([(-52,-20),(-70,-16),(-92,-10),(-104,4,'c'),(-86,-1),(-82,6,'c'),(-68,0),(-60,6,'c'),(-46,2),(-44,-12)],8); out.append(flat(foot_,"red"))
    out.append(E(P_([(-16,-18,'c'),(58,-26,'c'),(62,4,'c'),(-22,4,'c')],6),"gold",None,.6,("iring",)))
    # club held upright, clear of the face
    club=S([(-74,-34),(-88,-96),(-98,-148),(-100,-188)],[11,14,30,36],n=10)
    out.append(R(club,"gold",[dot(x,y,4.2) for x,y in ((-98,-188),(-104,-172),(-91,-171),(-97,-156),(-92,-140))]+slits([[(-92,-116),(-86,-90),(-80,-62)]],3.6,club.buffer(-3),dash=10),bands=3,bw=3))
    for bx,by,tx,ty in ((-112,-196,-122,-210),(-100,-204,-100,-222),(-88,-196,-78,-210)): out.append(leaf_r((bx,by),(tx,ty),11,0,"white"))
    # head: brow ridge, bulging eye, bulb nose, jaws agape
    head=P_([(-28,-180),(-48,-168,'c'),(-52,-156),(-64,-154),(-82,-144),(-84,-128),(-72,-118),(-54,-122,'c'),(-30,-122,'c'),(-20,-112,'c'),(-40,-108),(-66,-100,'c'),(-52,-90),(-26,-86),(0,-92),(16,-112),(22,-146),(6,-174)],10)
    eye=dot(-34,-148,13.5); pupil=dot(-37,-148,6.4)
    hh=polys(eye.difference(pupil).difference(box(-31,-150,-18,-146)))+slits([[(-52,-166),(-34,-170),(-14,-162),(-4,-150)]],4.6,head.buffer(-2.5))+[dot(-72,-133,4.4),dot(0,-124,5)]
    hh+=slits([[(-62,-97),(-34,-97),(-12,-106),(-6,-118)]],3.6,head.buffer(-2))
    out.append(R(head,"red",hh,bands=3,bw=3,line="#4a0d08"))
    # fangs across the open mouth
    for pts in ([(-62,-121,'c'),(-48,-122,'c'),(-58,-100,'c')],[(-61,-101,'c'),(-48,-104,'c'),(-52,-122,'c')],[(-38,-122,'c'),(-28,-122,'c'),(-34,-110,'c')]):
        out.append(R(P_(pts,4),"white",bands=1))
    mous=S([(-72,-122),(-44,-128),(-18,-126),(-4,-138)],[5,8,8,2],n=10); out.append(R(mous,"black",bands=1,line="#0c0605"))
    # crown and ear stud
    cr=P_([(-42,-174,'c'),(-40,-194),(-28,-190,'c'),(-18,-224,'c'),(-8,-194,'c'),(4,-206,'c'),(8,-180,'c'),(16,-164,'c'),(-12,-178)],6)
    out.append(R(cr,"gold",[dot(-18,-196,4),dot(-31,-183,3),dot(-2,-183,3.4)],bands=3,bw=2.5))
    out.append(R(S([(-44,-175),(-14,-184),(16,-165)],[10,11,9]),"gold",[dot(x,y,2.4) for x,y in ((-34,-178),(-24,-181),(-13,-182),(-2,-177),(8,-170))],bands=2,bw=2))
    out.append(medal((12,-122),11,"gold",5))
    # collar, and the arm gripping the club
    out.append(band([(-34,-84),(-4,-76),(34,-100)],[13,17,13],"gold",.55,"bubukan"))
    arm=S([(22,-88),(4,-48),(-36,-46),(-74,-66)],[32,26,20,18],n=10); out.append(flat(arm,"green",[dot(20,-84,3.8)]))
    fist=dot(-79,-68,13); out.append(flat(fist,"red",slits([[(-88,-70),(-74,-74)],[(-87,-62),(-73,-66)]],3,fist.buffer(-2))))
    out+=[ring((-8,-64),(8,-44),11,"gold",.55),ring((-62,-70),(-54,-50),9,"gold",.5),ring((-70,-16),(-50,-18),9,"gold",.5)]
    return zoom(out,.91,(-10,6))
