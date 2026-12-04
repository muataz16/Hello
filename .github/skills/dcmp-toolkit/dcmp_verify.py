import json,time,hashlib,math
from pathlib import Path
from collections import Counter
import pypdfium2 as pdfium
from pypdf import PdfReader
from PIL import Image,ImageDraw
import numpy as np
R=Path(__file__).parent;j=json.loads((R/"job.json").read_text());build=json.loads((R/"build.json").read_text());rows=json.loads((R/"register.json").read_text());meta=json.loads((R/"meta.json").read_text());regions=json.loads((R/"regions.json").read_text());t=time.perf_counter();doc=pdfium.PdfDocument(build["pdf"]);rd=PdfReader(build["pdf"]);qa={"pages":len(doc),"page_render_checks":[],"change_checks":[]};thumbs=[]
total=len(doc);doc.close()
for i in range(total):
 doc=pdfium.PdfDocument(build["pdf"])
 p=doc[i];scale=min(1100/p.get_width(),850/p.get_height());im=p.render(scale=scale).to_pil().convert("RGB");a=np.array(im);nonwhite=int((a.min(axis=2)<230).sum());qa["page_render_checks"].append({"page":i+1,"nonwhite_pixels":nonwhite,"size_pt":list(p.get_size())});assert nonwhite>100
 if i in [0,1,4,5,6,12,25,48,51]:im.save(R/f"verify_page_{i+1}.png")
 thumb=im.copy();thumb.thumbnail((380,270));thumbs.append(thumb)
 if (i+1)%9==0 or i==total-1:
  base=i-len(thumbs)+1;sheet=Image.new("RGB",(1200,900),"#e8edf2");draw=ImageDraw.Draw(sheet)
  for k,thumb in enumerate(thumbs):x=(k%3)*400+10;y=(k//3)*300+23;sheet.paste(thumb,(x,y));draw.text((x,y-16),f"Page {base+k+1}",fill="black")
  sheet.save(R/f"verify_contact_{base//9+1}.png");thumbs=[]
 p.close();doc.close()
# Memory-safe 500 dpi crop checks for every registered item with a bounded primary crop.
doc=pdfium.PdfDocument(build["pdf"]);p=doc[1]
for row in rows:
 if not row["boxes"]:qa["change_checks"].append({"id":row["id"],"exception":"Global presentation, documented without whole-sheet color"});continue
 x0,y0,x1,y1=row["boxes"][0];x0=max(0,x0-6);y0=max(0,y0-6);x1=min(p.get_width(),x1+6);y1=min(p.get_height(),y1+6)
 # A wide region is checked in stripes to cap memory, without downsampling.
 countblue=0;countgray=0;countblack=0
 for left in np.arange(x0,x1,180):
  right=min(x1,left+180);im=p.render(scale=500/72,crop=(float(left),p.get_height()-y1,p.get_width()-float(right),y0)).to_pil().convert("RGB");a=np.array(im);countblue+=int(((a[:,:,2]>a[:,:,0]+40)&(a[:,:,0]<100)&(a[:,:,2]>130)).sum());countgray+=int(((a[:,:,0]>150)&(a[:,:,0]<220)&(abs(a[:,:,0].astype(int)-a[:,:,1])<3)).sum());countblack+=int((a.max(axis=2)<70).sum())
 qa["change_checks"].append({"id":row["id"],"blue_pixels":countblue,"gray_pixels":countgray,"black_pixels":countblack,"dpi":500})
qa["source_integrity"]={s:hashlib.sha256(Path(j[s]).read_bytes()).hexdigest()==meta[s]["sha256"] for s in ["A","B"]};assert all(qa["source_integrity"].values())
qa["original_sheet_size_preserved"]=list(map(float,rd.pages[1].mediabox))==meta["B"]["mediabox"];assert qa["original_sheet_size_preserved"]
assigned={i for row in rows for i in row["candidates"]};qa["candidate_regions"]=len(regions);qa["candidate_regions_accounted"]=sum(r["id"] in assigned for r in regions);assert qa["candidate_regions_accounted"]==len(regions)
qa["sheet_clickable_links"]=len(rd.pages[1].get("/Annots",[]));qa["bookmarks"]=len(rd.outline);qa["sha256"]=hashlib.sha256(Path(build["pdf"]).read_bytes()).hexdigest();qa["verify_seconds"]=time.perf_counter()-t;qa["verify_finished"]=time.time();(R/"qa.json").write_text(json.dumps(qa,indent=2));print(json.dumps({k:v for k,v in qa.items() if k not in ["page_render_checks","change_checks"]},indent=2));print("CHECKS WITHOUT BLUE",[x["id"] for x in qa["change_checks"] if x.get("blue_pixels",1)==0])
