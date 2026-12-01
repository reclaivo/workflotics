import sys,os,cv2,numpy as np,subprocess
from multiprocessing import Pool
A=os.environ.get('UGC_SRC','/home/claude/workflotics/ugc-engine/source/')
SRC={n:f'clip{n}.mp4' for n in (1,2,3,4,5)}
W='/home/claude/ugc/work/';R='/home/claude/ugc/'
def extract(n):
    os.makedirs(f'{W}r{n}',exist_ok=True)
    if len(os.listdir(f'{W}r{n}'))<100:
        subprocess.run(['ffmpeg','-v','error','-y','-i',A+SRC[n],'-vf','fps=25,scale=-2:1920:flags=lanczos,crop=1080:1920','-q:v','2','-start_number','1',f'{W}r{n}/%04d.jpg'],check=True)
    subprocess.run(['ffmpeg','-v','error','-y','-i',A+SRC[n],'-ac','1','-ar','44100',f'{R}v{n}_44.wav'],check=True)
    os.system(f'ln -sfn {W}r{n} {R}c{n}')
def work(args):
    n,a,b=args
    from rembg import new_session,remove
    s=new_session('u2net');os.makedirs(f'{W}qf{n}',exist_ok=True);os.makedirs(f'{R}m{n}',exist_ok=True)
    from PIL import Image
    for i in range(a,b):
        o=f'{W}qf{n}/{i:04d}.webp'
        if os.path.exists(o):continue
        im=cv2.imread(f'{W}r{n}/{i:04d}.jpg')
        sm=cv2.resize(im,(540,960),interpolation=cv2.INTER_AREA)
        m=remove(cv2.cvtColor(sm,cv2.COLOR_BGR2RGB),session=s,only_mask=True)
        if m.ndim==3:m=m[...,0]
        cv2.imwrite(f'{R}m{n}/{i:04d}.png',cv2.resize(m,(405,720),interpolation=cv2.INTER_AREA))
        full=cv2.resize(m,(1080,1920),interpolation=cv2.INTER_CUBIC)
        q=cv2.resize(m,(270,480),interpolation=cv2.INTER_AREA);B=(q>128).astype(np.uint8)
        B=cv2.morphologyEx(B,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9)))
        k,lab,st,_=cv2.connectedComponentsWithStats(B)
        keep=np.zeros_like(B)
        for j in range(1,k):
            if st[j,4]>400:keep[lab==j]=1
        ff=keep.copy();h,w=ff.shape;pad=np.pad(ff,1);fl=pad.copy();mk=np.zeros((h+4,w+4),np.uint8)
        cv2.floodFill(fl,mk,(0,0),2);filled=((fl[1:-1,1:-1]!=2)|(keep>0)).astype(np.uint8)*255
        big=cv2.resize(filled,(1080,1920),interpolation=cv2.INTER_LINEAR)
        inner=cv2.erode(big,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(15,15)))
        al=np.maximum(full,inner);al=cv2.GaussianBlur(al,(0,0),1.2)
        al=np.where(big>0,al,np.minimum(al,full)).astype(np.uint8)
        rgba=np.dstack([cv2.cvtColor(im,cv2.COLOR_BGR2RGB),al])
        Image.fromarray(rgba).save(o,'WEBP',quality=90,method=2)
if __name__=='__main__':
    ns=[2,3,4,5]
    for n in [1]+ns:extract(n)
    cnt={n:len(os.listdir(f'{W}r{n}')) for n in ns};print(cnt,flush=True)
    jobs=[]
    for n in ns:
        c=cnt[n];h=c//2
        jobs+= [(n,1,h+1),(n,h+1,c+1)]
    with Pool(2) as p:p.map(work,jobs,chunksize=1)
    print('MASKS DONE',flush=True)
