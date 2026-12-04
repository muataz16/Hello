import json,time,hashlib
from pathlib import Path
import numpy as np
import cv2
from PIL import Image
from pypdf import PdfReader
import pypdfium2 as pdfium
ROOT=Path(__file__).parent
job=json.loads((ROOT/"job.json").read_text()); t=time.perf_counter(); meta={}
for side in ["A","B"]:
 p=Path(job[side]); r=PdfReader(p); doc=pdfium.PdfDocument(p); page=r.pages[0]
 meta[side]={"filename":p.name,"sha256":hashlib.sha256(p.read_bytes()).hexdigest(),"pages":len(r.pages),"mediabox":list(map(float,page.mediabox)),"rotation":page.get("/Rotate",0),"encrypted":r.is_encrypted,"fonts":{str(k):str(v.get_object().get("/BaseFont")) for k,v in page["/Resources"].get("/Font",{}).items()},"metadata":dict(r.metadata or {})}
 img=doc[0].render(scale=2).to_pil().convert("RGB");img.save(ROOT/f"{side}.png");thumb=img.copy();thumb.thumbnail((1600,1200));thumb.save(ROOT/f"{side}_overview.png")
 words=json.loads((Path(job["artifact_"+side])/"layout_words.jsonl").read_text().splitlines()[0])["words"]
 (ROOT/f"{side}_words.json").write_text(json.dumps(words));meta[side]["word_count"]=len(words)
a=np.array(Image.open(ROOT/"A.png").convert("L"));b=np.array(Image.open(ROOT/"B.png").convert("L"));assert a.shape==b.shape
shift,response=cv2.phaseCorrelate(np.float32(a),np.float32(b));meta["phase_correlation"]={"shift_pixels":shift,"response":response,"scale":2}
ia=a<160;ib=b<160;kernel=np.ones((3,3),np.uint8)
onlya=ia&~cv2.dilate(ib.astype(np.uint8),kernel).astype(bool);onlyb=ib&~cv2.dilate(ia.astype(np.uint8),kernel).astype(bool)
mask=(onlya|onlyb).astype(np.uint8);joined=cv2.dilate(mask,np.ones((13,13),np.uint8))
n,labels,stats,centroids=cv2.connectedComponentsWithStats(joined,8);regions=[]
for x,y,w,h,area in stats[1:]:
 ink=int(mask[y:y+h,x:x+w].sum())
 if ink>=8:regions.append({"bbox":[round(x/2,2),round(y/2,2),round((x+w)/2,2),round((y+h)/2,2)],"pixels":ink})
regions.sort(key=lambda z:(z["bbox"][1],z["bbox"][0]))
for i,r in enumerate(regions):r["id"]=f"R{i+1:03}"
meta["candidate_regions"]=len(regions);meta["only_a_pixels"]=int(onlya.sum());meta["only_b_pixels"]=int(onlyb.sum())
(ROOT/"regions.json").write_text(json.dumps(regions,indent=2))
diff=np.full((*a.shape,3),255,np.uint8);diff[ia&ib]=[45,45,45];diff[onlya]=[190,105,105];diff[onlyb]=[0,87,217];Image.fromarray(diff).save(ROOT/"diff.png")
for side in ["A","B","diff"]:
 im=Image.open(ROOT/f"{side}.png");W,H=im.size
 for row in range(3):
  for col in range(4):
   crop=im.crop((col*W//4,row*H//3,(col+1)*W//4,(row+1)*H//3));crop.thumbnail((1200,1200));crop.save(ROOT/f"{side}_tile_{row}_{col}.png")
wa=json.loads((ROOT/"A_words.json").read_text());wb=json.loads((ROOT/"B_words.json").read_text());matched=set();changes=[]
def center(w):return ((w["x0"]+w["x1"])/2,(w["top"]+w["bottom"])/2)
for i,w in enumerate(wa):
 cx,cy=center(w);opts=[]
 for j,v in enumerate(wb):
  if j in matched:continue
  dx,dy=center(v);dist=((dx-cx)**2+(dy-cy)**2)**.5
  if dist<4 and w["text"]==v["text"]:opts.append((dist,j))
 if opts:matched.add(min(opts)[1])
 else:changes.append({"A":w})
for j,v in enumerate(wb):
 if j not in matched:changes.append({"B":v})
(ROOT/"textdiff.json").write_text(json.dumps(changes,indent=2))
with (ROOT/"textdiff.txt").open("w") as f:
 for c in changes:
  side=next(iter(c));w=c[side];f.write("%s (%.1f,%.1f,%.1f,%.1f) %s\n"%(side,w["x0"],w["top"],w["x1"],w["bottom"],w["text"]))
meta["prep_seconds"]=time.perf_counter()-t;meta["prep_finished"]=time.time();(ROOT/"meta.json").write_text(json.dumps(meta,indent=2));print(json.dumps(meta,indent=2))
