import numpy as np, wave
sr=48000;n=sr*20;y=np.zeros(n);bt=60/92
for i in range(int(20/bt*2)):
    c=[[57,60,64,67],[53,57,60,64],[48,55,60,64],[55,59,62,67]][(i//8)%4];f=440*2**((c[[0,2,1,3,2,1,3,2][i%8]]+12-69)/12)
    s=int(i*bt/2*sr);t=np.arange(min(int(.9*sr),n-s))/sr
    if len(t): y[s:s+len(t)]+=(np.sin(2*np.pi*f*t)+.3*np.sin(4*np.pi*f*t))*np.exp(-t*5)*np.minimum(1,t*200)*.3
    if i%4==0:
        t=np.arange(min(int(.25*sr),n-s))/sr;y[s:s+len(t)]+=np.sin(2*np.pi*(48*t+30*(1-np.exp(-t*30))/30))*np.exp(-t*14)*.6
y/=abs(y).max()*1.1
w=wave.open('bed.wav','wb');w.setparams((1,2,sr,0,'NONE',''));w.writeframes((y*32767).astype('<i2').tobytes())
