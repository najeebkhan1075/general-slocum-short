import subprocess, concurrent.futures, time, os, sys
MODAL=os.path.expanduser("~/workspace/mississippi-short/modal/.venv/bin/modal")
CWD=os.path.expanduser("~/workspace/general-slocum-short")
TOTAL=2009
start=int(sys.argv[1]) if len(sys.argv)>1 else 0
end=int(sys.argv[2]) if len(sys.argv)>2 else TOTAL-1
chunks=[(a,min(a+49,end)) for a in range(start,end+1,50)]
log=open(os.path.join(CWD,"modal/render-driver.log"),"a",buffering=1)
def run(c):
    a,b=c
    for attempt in range(1,7):
        log.write(f"{time.strftime('%H:%M:%S')} START {a}-{b} attempt {attempt}\n")
        p=subprocess.run([MODAL,"run","modal/modal_app.py::render_range","--a",str(a),"--b",str(b)],cwd=CWD,capture_output=True,text=True)
        out=p.stdout+p.stderr
        ok=p.returncode==0 and (f"range={a}-{b}" in out or "all frames already saved" in out or "'range':" in out)
        tail=[l for l in out.splitlines() if "FRAMES done" in l or "frames_on_disk" in l]
        log.write(f"{time.strftime('%H:%M:%S')} {'DONE' if ok else 'FAIL'} {a}-{b} rc={p.returncode} {tail}\n")
        if ok: return (a,b,True)
        log.write(out[-2500:]+"\n")
        time.sleep(15)
    return (a,b,False)
with concurrent.futures.ThreadPoolExecutor(max_workers=3) as ex:
    results=list(ex.map(run,chunks))
log.write(f"ALL {results}\n")
print(results)
