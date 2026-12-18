# [CW-03] Lexora Notes: visible names in web/desktop UI (keeps data paths/db names untouched)
import sys,os,re,json
S=sys.argv[1]; B="Lexora Notes"
def edit(p,f,need=True):
    p=os.path.join(S,p)
    if not os.path.exists(p):
        if need: sys.exit("missing "+p)
        return
    s=open(p,encoding="utf-8").read(); n=f(s)
    if need and n==s: sys.exit("no change "+p)
    open(p,"w",encoding="utf-8").write(n)
edit("apps/web/src/index.html",lambda s:re.sub(r'(<title>|content=")Notesnook\b',lambda m:m.group(1)+B,s))
edit("apps/web/src/components/navigation-menu/index.tsx",lambda s:re.sub(r'(>\s*)Notesnook(\s*<)',lambda m:m.group(1)+B+m.group(2),s,count=1))
edit("apps/web/src/views/app-lock.tsx",lambda s:s.replace("document.title = `Notesnook","document.title = `"+B),False)
edit("apps/desktop/src/utils/tray.ts",lambda s:s.replace('tray.setToolTip("Notesnook")','tray.setToolTip("'+B+'")'),False)
def pkg(s):
    d=json.loads(s); d["productName"]=B; return json.dumps(d,indent=2)+"\n"
edit("apps/desktop/package.json",pkg,False)
for p in ["apps/web/public"]:
    d=os.path.join(S,p)
    for f in os.listdir(d) if os.path.isdir(d) else []:
        if f.endswith((".webmanifest",".json")) and "manifest" in f:
            edit(os.path.join(p,f),lambda s:re.sub(r"\bNotesnook\b",B,s),False)
print("web ui ok")
