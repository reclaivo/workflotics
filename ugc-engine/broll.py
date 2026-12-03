#!/usr/bin/env python3
"""Cut a muted sample-ad cutaway into a UGC reel. Voiceover audio untouched.
usage: broll.py IN.mp4 OUT.mp4 N   (N = reel number; only every 3rd reel gets one)
"""
import sys, subprocess, os, json
inp, out, n = sys.argv[1], sys.argv[2], int(sys.argv[3])
here = os.path.dirname(os.path.abspath(__file__))
clips = [("candle-vertical", 1), ("candle-making", 1), ("olive-soap", 0), ("candle-forest", 0)]
if n % 3 != 0 and os.environ.get("FORCE") != "1":
    subprocess.run(["cp", inp, out]); print("no broll", n); sys.exit(0)
name, vert = clips[(n // 3) % len(clips)]
dur = float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",inp]).decode())
cl = float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f"{here}/broll/{name}.mp4"]).decode())
L = 2.8
t0 = max(3.0, dur * (0.38 + 0.06 * ((n // 3) % 3)))
t0 = min(t0, dur - L - 2.0)
off = ((n * 7) % 100) / 100 * max(0, cl - L - 0.5)
if vert:
    chain = "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920"
    fg = f"[1:v]trim=start={off:.2f}:duration={L},setpts=PTS-STARTPTS+{t0:.2f}/TB,{chain},fps=25,format=yuv420p,fade=t=in:st={t0:.2f}:d=0.2:alpha=1,fade=t=out:st={t0+L-0.2:.2f}:d=0.2:alpha=1[b];"
else:
    fg = (f"[1:v]trim=start={off:.2f}:duration={L},setpts=PTS-STARTPTS[c];[c]split[c1][c2];"
          f"[c1]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,gblur=sigma=30,eq=brightness=-0.25[bg];"
          f"[c2]scale=1080:-2[fg];[bg][fg]overlay=0:(H-h)/2,setpts=PTS+{t0:.2f}/TB,fps=25,format=yuv420p,"
          f"fade=t=in:st={t0:.2f}:d=0.2:alpha=1,fade=t=out:st={t0+L-0.2:.2f}:d=0.2:alpha=1[b];")
fc = fg + f"[0:v][b]overlay=0:0:enable='between(t,{t0:.2f},{t0+L:.2f})':eof_action=pass,format=yuv420p[v]"
subprocess.run(["ffmpeg","-v","error","-y","-i",inp,"-i",f"{here}/broll/{name}.mp4","-filter_complex",fc,
  "-map","[v]","-map","0:a","-c:v","libx264","-preset","veryfast","-crf","22","-c:a","copy","-movflags","+faststart",out],check=True)
print("broll", n, name, round(t0,1), L)
