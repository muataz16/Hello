import json
from pathlib import Path
from PIL import Image,ImageDraw
import pypdfium2 as pdfium
R=Path(__file__).parent;j=json.loads((R/"job.json").read_text());docs={s:pdfium.PdfDocument(j[s]) for s in ["A","B"]}
regions=[("Detail C profile",[477,1455,607,1595]),("Detail D lip",[1657,1378,1690,1415]),("Detail B",[118,880,245,986]),("Detail N",[120,1400,300,1580]),("Section H",[129,580,190,712]),("Section P",[150,1147,226,1278]),("Section I formerly F",[1650,565,1825,755]),("Right end leader attachments",[1345,510,1595,711]),("Isometric clip",[2148,225,2340,383]),("Third main view right",[1344,904,1418,955]),("Revision table",[1910,28,2341,98]),("SPC symbol",[1910,1438,1970,1458])]
for k in range(3):
 canvas=Image.new("RGB",(1200,1200),"white");draw=ImageDraw.Draw(canvas)
 for row,(name,box) in enumerate(regions[k*4:k*4+4]):
  draw.text((5,row*300+2),name,fill="black")
  for col,s in enumerate(["A","B"]):
   p=docs[s][0];x0,y0,x1,y1=box;im=p.render(scale=500/72,crop=(x0,p.get_height()-y1,p.get_width()-x1,y0)).to_pil().convert("RGB");im.thumbnail((570,270));canvas.paste(im,(col*600+15,row*300+25));draw.text((col*600+5,row*300+15),s,fill="blue")
 canvas.save(R/f"review_{k}.png")
