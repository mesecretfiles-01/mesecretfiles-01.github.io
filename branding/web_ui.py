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
# --- logos (web symbols, favicon.svg, recovery-key png)
H=os.path.dirname(os.path.abspath(__file__))
src=open(os.path.join(H,"brand_app.py"),encoding="utf-8").read()
i=src.index("LOGO='''")+8; LOGO=src[i:src.index("'''",i)]
inner=LOGO[LOGO.index(">")+1:LOGO.rindex("</svg>")]
mark=inner[inner.index("<g"):]
full='<symbol id="full-logo" viewBox="0 0 1024 1024">'+inner+'</symbol>'
themed='<symbol id="themed-logo" viewBox="165 155 700 700">'+mark.replace('fill="#FFFFFF"','style="fill: var(--heading)"')+'</symbol>'
def logos(s):
    s=re.sub(r'<symbol id="full-logo".*?</symbol>',lambda m:full,s,count=1,flags=re.S)
    return re.sub(r'<symbol id="themed-logo".*?</symbol>',lambda m:themed,s,count=1,flags=re.S)
edit("apps/web/src/index.html",logos)
fs=os.path.join(S,"apps/web/public/favicon.svg")
if os.path.exists(fs): open(fs,"w").write(LOGO)
pn=os.path.join(S,"apps/web/src/assets/notesnook-logo.png")
if os.path.exists(pn) and os.path.exists("/tmp/lexora_desk.png"):
    import subprocess; subprocess.run(["convert","/tmp/lexora_desk.png","-resize","192x192","PNG32:"+pn],check=True)
print("web logos ok")
# --- startup splash: Lexora icon + Lexora Notebook Lite wordmark
import base64
wm=base64.b64encode(open(os.path.join(H,"assets/lexora-wordmark.png"),"rb").read()).decode()
splash=('<div id="splash" class="hidden">'
 '<svg style="height: 96px; width: 96px" viewBox="0 0 1024 1024"><use href="#full-logo" /></svg>'
 '<div style="margin-top: 18px; background: #ffffff; border-radius: 14px; padding: 10px 18px">'
 '<img alt="Lexora Notebook Lite" style="width: 260px; max-width: 70vw; display: block" src="data:image/png;base64,'+wm+'" />'
 '</div></div>')
edit("apps/web/src/index.html",lambda s:re.sub(r'<div id="splash" class="hidden">.*?</div>\s*(?=<div id="dialogContainer")',lambda m:splash+"\n    ",s,count=1,flags=re.S))
print("splash ok")
# --- testimonial card: owner photo (circle) + "Lexora LLC / Ehsan Abarham"
import shutil
tdir=os.path.join(S,"apps/web/src/assets/testimonials")
if os.path.isdir(tdir):
    shutil.copy(os.path.join(H,"assets/lexora-founder.jpg"),os.path.join(tdir,"lexora-founder.jpg"))
    def testi(s):
        s=s.replace('testimonials/cameron.jpg','testimonials/lexora-founder.jpg')
        s=re.sub(r'const testimonial = \{.*?\n\};','const testimonial = {\n  username: "Ehsan Abarham",\n  image: Cameron,\n  name: "Lexora LLC",\n  link: "https://mesecretfiles-01.github.io",\n  text: "Lexora Notes. Organise All Your Thoughts."\n};',s,count=1,flags=re.S)
        return s.replace('@{testimonial.username}','{testimonial.username}')
    edit("apps/web/src/dialogs/buy-dialog/plan-list.tsx",testi)
print("testimonial ok")
# --- login screen testimonials -> owner card; every testimonial photo file -> owner photo
if os.path.isdir(tdir):
    for f in os.listdir(tdir):
        if f.endswith(".jpg"): shutil.copy(os.path.join(H,"assets/lexora-founder.jpg"),os.path.join(tdir,f))
OWNER='{\n    username: "Ehsan Abarham",\n    image: Jason,\n    name: "Lexora LLC",\n    link: "https://mesecretfiles-01.github.io",\n    text: "Lexora Notes. Organise All Your Thoughts."\n  }'
def auth(s):
    s=re.sub(r'const testimonials = \[.*?\n\];','const testimonials = [\n  '+OWNER+'\n];',s,count=1,flags=re.S)
    return s.replace('@{testimonial.username}','{testimonial.username}')
edit("apps/web/src/components/auth-container/index.jsx",auth,False)
print("auth ok")
# --- login screen copy (user-provided, 2026-12-18)
AUTH_TITLE="Documents, designed to work with you."
AUTH_BODY=("Lexora Platform is a unified document ecosystem built to transform the way people create, organize, manage, and interact with information. At its core, Lexora Universal Document Platform brings documents and powerful capabilities together in one flexible environment.\\n\\n"
 "Lexora Notes Lite is its lightweight edition, designed for speed, simplicity, and everyday use \u2014 giving you quick access to the essential tools you need, whenever you need them.")
def auth2(s):
    s=s.replace('text: "Lexora Notes. Organise All Your Thoughts."\n  }\n];','text: "'+AUTH_BODY+'"\n  }\n];',1)
    s=s.replace('const title = useMemo(() => randomTitle(), []);','const title = "'+AUTH_TITLE+'";',1)
    s=s.replace('''            sx={{ fontSize: 16, color: "paragraph-secondary" }}
          >
            {testimonial.text}
          </Text>''','''            sx={{ fontSize: 16, color: "paragraph-secondary", whiteSpace: "pre-line" }}
          >
            {testimonial.text}
          </Text>
          <Flex mt={4} mb={2} sx={{ flexDirection: "column" }}>
            <Text variant="heading" sx={{ fontSize: 26, letterSpacing: 6, fontWeight: "bold" }}>
              LEXORA
            </Text>
            <Text variant="body" sx={{ fontSize: 13, letterSpacing: 2, color: "paragraph-secondary" }}>
              Universal Platform
            </Text>
          </Flex>''',1)
    return s
edit("apps/web/src/components/auth-container/index.jsx",auth2,False)
print("auth copy ok")
