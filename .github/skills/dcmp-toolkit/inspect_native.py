import json
from pathlib import Path
from pypdf import PdfReader
from pypdf.generic import ContentStream
import pypdfium2 as pdfium
from collections import Counter
R=Path(__file__).parent;j=json.loads((R/"job.json").read_text())
for side in ["A","B"]:
 r=PdfReader(j[side]);p=r.pages[0];cs=ContentStream(p.get_contents(),r);print(side,Counter(op.decode() for args,op in cs.operations));print("resources",p["/Resources"].keys());print("xobjects",[(k,v.get_object().get("/Subtype")) for k,v in p["/Resources"].get("/XObject",{}).items()])
 doc=pdfium.PdfDocument(j[side]);page=doc[0];tp=page.get_textpage();chars=[]
 for i in range(tp.count_chars()):
  s=tp.get_text_range(i,1);l,b,rr,t=tp.get_charbox(i);chars.append({"text":s,"bbox":[l,page.get_height()-t,rr,page.get_height()-b]})
 (R/f"{side}_chars.json").write_text(json.dumps(chars))
 lines=[];text="";box=None
 for ch in chars:
  s=ch["text"];v=ch["bbox"]
  if s in ["\n","\r"]:
   if text.strip():lines.append({"text":text,"bbox":box})
   text="";box=None
  else:
   text+=s
   if s.strip():box=v.copy() if box is None else [min(box[0],v[0]),min(box[1],v[1]),max(box[2],v[2]),max(box[3],v[3])]
 if text.strip():lines.append({"text":text,"bbox":box})
 (R/f"{side}_lines.json").write_text(json.dumps(lines,indent=2))
 with (R/f"{side}_lines.txt").open("w") as f:
  for l in lines:f.write(str([round(x,1) for x in l["bbox"]])+" "+l["text"]+"\n")
 print(side,"native chars",len(chars),"native lines",len(lines))
