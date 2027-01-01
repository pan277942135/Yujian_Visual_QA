"""R039 analytical diagnostic only, Python >=3.9. No APK, no private media."""
from math import pi, cos, sin
def sm(a,b,t):
    u=max(0.,min(1.,(t-a)/(b-a)))
    return u*u*(3-2*u)

def model(t,right):
    # RealmMotion.leap yaw track on [0.36,1.41], both endpoint derivatives zero.
    assert .36<=t<=1.41
    target=.25*sm(.55,1.41,t)
    start=pi if right else 0.
    yaw=start+(target-start)*sm(.36,1.68,t)
    # HomeRealmBody, axis proxy a=yaw ignoring flex, bend and live beat.
    axis=cos(yaw)
    side=sm(-.32,.32,axis)*2-1
    return yaw,abs(axis),abs(side*sin(yaw))

def seam(t):
    # Only source layer weights, excluding underlying hero and layer blending.
    assert .04<t<=.36
    fade=sm(.04,.36,t)
    return fade,1-fade

if __name__=='__main__':
    print('R039 geometry proxies only, no pixel or acceptance verdict')
    print('direction  time_s  yaw_rad  abs_cos  side_sin_abs')
    for right in [False,True]:
        for t in [.36,.94,1.,1.033,1.04,1.08,1.41]:
            print('%s %.3f %.5f %.5f %.5f'%('right' if right else 'left ',t,*model(t,right)))
    t=min((i/10000 for i in range(3600,14101)),key=lambda x:model(x,True)[1])
    print('right near crossing %.4f s, axis %.6f, depth term %.6f'%(t,*model(t,True)[1:]))
    assert model(t,True)[1]<.001 and model(t,True)[2]<.01
    assert abs(model(1.033,True)[0]-1.6)<.01 and model(1.033,False)[1]>.98
    print('seam time_s  heading_above  form_at_lower_edge')
    for t in [.05,.12,.20,.28,.35,.36]:
        print('%.2f %.5f %.5f'%(t,*seam(t)))
    assert seam(.36)==(1.,0.)
