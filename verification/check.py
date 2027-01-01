"""Direct spatial evolution, aliasing and adversarial Fourier modes."""
import numpy as np
rng=np.random.default_rng(531)
for a,b in ((.5,1.),(.4,1.2)):
    for K in (2,5,10,16):
        grid=2*np.pi*np.arange(2*K+1)/(2*K+1)
        k=np.arange(1,6*K+1)
        coeff=rng.uniform(-1,1,len(k))
        weights=(1+2*np.exp((b-a)*k[:K])@np.cos(np.outer(k[:K],grid)))/len(grid)
        measured=(coeff*np.exp(-b*k))@np.cos(np.outer(k,grid))
        true=coeff@np.exp(-a*k)
        tail=sum(np.exp(-a*k[K:]))
        assert abs(true-weights@measured)<2*tail
        assert np.linalg.norm(weights,1)<1+2*sum(np.exp((b-a)*k[:K]))+1e-6
        # A tone aliased to the constant at every grid point.
        tone=2*K+1
        assert np.allclose(np.cos(tone*grid),1)
        assert np.exp(-a*tone)>np.exp(-b*tone)
        U=np.eye(2,dtype=complex)
        for w,y in zip(weights,measured):
            U=np.diag([1,np.exp(1j*w*y)])@U
        assert abs(U[1,1]-np.exp(1j*(weights@measured)))<1e-7
print('Signed dwell times, alias obstruction and tail controls passed.')
