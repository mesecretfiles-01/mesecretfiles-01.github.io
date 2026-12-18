# [CW-03] In-app Lexora Notes branding for Notesnook mobile. argv[1]=source dir
import re,sys,os
S=sys.argv[1]; NAME=os.environ.get("BRAND_NAME","Lexora Notes")
def edit(p,f):
    p=os.path.join(S,p); s=open(p,encoding="utf-8").read(); n=f(s)
    if n==s: sys.exit("no change: "+p)
    open(p,"w",encoding="utf-8").write(n)
# 1) UI strings (keep real folder names and license header)
KEEP=("File Manager","Phone Storage","backups","This file is part of")
edit("packages/intl/src/strings.ts",lambda s:"\n".join(l if any(k in l for k in KEEP) else re.sub(r"(?<![A-Za-z0-9_])Notesnook(?![A-Za-z0-9_])",NAME,l) for l in s.split("\n")))
# 2) side menu title + logo background
edit("apps/mobile/app/components/side-menu/side-menu-header.tsx",lambda s:s.replace(">Notesnook</Heading>",">"+NAME+"</Heading>").replace('backgroundColor: "black",\n            width: 28','backgroundColor: "#0C58D0",\n            width: 28'))
# 3) logo svg
LOGO='''<svg width="1024" height="1024" viewBox="0 0 1024 1024" fill="none" xmlns="http://www.w3.org/2000/svg">
<rect width="1024" height="1024" rx="200" fill="#0C58D0"/>
<g transform="translate(165.5 155) scale(0.7)">
<path fill="#FFFFFF" fill-rule="evenodd" d="M345,230 H695 A45,45 0 0 1 740,275 V745 A45,45 0 0 1 695,790 H345 A45,45 0 0 1 300,745 V275 A45,45 0 0 1 345,230 Z M318,342 A16,16 0 1 0 350,342 A16,16 0 1 0 318,342 Z M318,452 A16,16 0 1 0 350,452 A16,16 0 1 0 318,452 Z M318,562 A16,16 0 1 0 350,562 A16,16 0 1 0 318,562 Z M318,672 A16,16 0 1 0 350,672 A16,16 0 1 0 318,672 Z M417,480 H623 A17,17 0 0 1 623,514 H417 A17,17 0 0 1 417,480 Z M417,560 H623 A17,17 0 0 1 623,594 H417 A17,17 0 0 1 417,560 Z M417,640 H543 A17,17 0 0 1 543,674 H417 A17,17 0 0 1 417,640 Z M610,230 H680 V430 L645,392 L610,430 Z"/>
<path fill="#FFFFFF" d="M272,320 H310 V364 H272 A22,22 0 0 1 272,320 Z M272,430 H310 V474 H272 A22,22 0 0 1 272,430 Z M272,540 H310 V584 H272 A22,22 0 0 1 272,540 Z M272,650 H310 V694 H272 A22,22 0 0 1 272,650 Z"/>
</g>
</svg>'''
edit("apps/mobile/app/assets/images/assets.js",lambda s:re.sub(r"export const NOTESNOOK_LOGO_SVG = `.*?`;",lambda m:"export const NOTESNOOK_LOGO_SVG = `"+LOGO+"`;",s,count=1,flags=re.S))
print("in-app branding ok")
