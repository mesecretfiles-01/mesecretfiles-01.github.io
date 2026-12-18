# [CW-03] Stage 3: unlock client-side (local) Pro features. Server-enforced limits keep the real plan.
import sys,os
p=os.path.join(sys.argv[1],"packages/common/src/utils/is-feature-available.ts")
s=open(p,encoding="utf-8").read()
old="""  const key = PLAN_TO_AVAILABILITY[plan];
  return feature.availability[key] as unknown as Limit<Caption<TId>>;"""
new="""  const SERVER_SIDE = ["storage", "fileSize", "monographLinksAndEmbeds", "monographAnalytics", "notesnookCircle"];
  const key = SERVER_SIDE.includes(feature.id) ? PLAN_TO_AVAILABILITY[plan] : "believer";
  return feature.availability[key] as unknown as Limit<Caption<TId>>;"""
if s.count(old)!=1: sys.exit("unlock: anchor not found")
open(p,"w",encoding="utf-8").write(s.replace(old,new)); print("unlock ok")
