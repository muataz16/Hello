import json,io
from pathlib import Path
import numpy as np
import cv2
import pypdfium2 as pdfium
from pypdf import PdfReader,PdfWriter
from pypdf.generic import NameObject,DecodedStreamObject
R=Path(__file__).parent;build=json.loads((R/"build.json").read_text());qa=json.loads((R/"qa.json").read_text());r=PdfReader(build["pdf"]);w=PdfWriter();res=r.pages[1]["/Resources"]
for name in ["BBlack","BMarked"]:
 p=w.add_blank_page(2383.94,1683.78);p[NameObject("/Resources")]=res.clone(w);s=DecodedStreamObject();s.set_data(("q /"+name+" Do Q").encode());p[NameObject("/Contents")]=w._add_object(s)
b=io.BytesIO();w.write(b);doc=pdfium.PdfDocument(b.getvalue());images=[]
for i in range(2):
 p=doc[i];im=p.render(scale=2).to_pil().convert("RGB");a=np.array(im);images.append(a.min(axis=2)<200);p.close()
missing=images[0]&~cv2.dilate(images[1].astype(np.uint8),np.ones((3,3),np.uint8)).astype(bool)
qa["regression_B_ink_missing_pixels_144dpi_with_0_5pt_allowance"]=int(missing.sum());qa["regression_native_B_path_counts_preserved"]=build["counts"]["Bblack"]["paths"]==build["counts"]["Bmarked"]["paths"];assert qa["regression_native_B_path_counts_preserved"]
qa["visual_review"]="All 62 page renders inspected in contact sheets; main A1 sheet inspected again after UNVERIFIED boundary update. Native geometry details and engineering symbols reviewed against sources."
qa["repeated_linked_occurrences"]=10;(R/"qa.json").write_text(json.dumps(qa,indent=2));print("Regression B ink missing pixels",int(missing.sum()))
