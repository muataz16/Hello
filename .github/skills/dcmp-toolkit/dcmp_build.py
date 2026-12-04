import json,time,io,math,copy,csv,hashlib
from pathlib import Path
from collections import Counter
import numpy as np
import cv2
from PIL import Image
from pypdf import PdfReader,PdfWriter
from pypdf.generic import ContentStream,DecodedStreamObject,DictionaryObject,NameObject,ArrayObject,FloatObject,NumberObject
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from reportlab.pdfbase.pdfmetrics import stringWidth
R=Path(__file__).parent;j=json.loads((R/"job.json").read_text());rows=json.loads((R/"register.json").read_text());meta=json.loads((R/"meta.json").read_text());review=json.loads((R/"review_meta.json").read_text());out=Path(j["output"]);out.mkdir(exist_ok=True);start=time.perf_counter();W,H=2383.94,1683.78
BLUE=(0,87/255,217/255)
# Full changed text/annotation units, independently of diagnostic pixel thresholds.
textboxes=[[2004,1638,2110,1653],[1912,39,2342,97],[2245,232,2342,267],[2127,542,2280,568],[115,290,140,359],[168,300,241,350],[530,618,552,673],[212,580,250,711],[1419,1185,1440,1237],[1503,1118,1556,1141],[184,958,234,982],[275,1408,299,1478],[1791,181,1812,236],[1820,199,1840,250],[199,633,212,686],[519,863,1223,883],[1308,861,1498,884],[1246,881,1265,973],[285,240,316,280],[757,732,980,777],[785,1570,1075,1607],[355,52,463,179],[1357,514,1433,533],[1655,715,1775,755],[806,623,887,639],[1292,649,1373,666],[1351,627,1431,647],[1533,529,1584,582],[332,1307,365,1328],[1944,741,2177,952],[1920,962,2138,1067],[1727,335,1782,359],[735,1426,1075,1559],[450,1288,554,1312]]
# Geometry deliberately recolored as coherent changed features rather than entire views.
textboxes += [[128,903,186,958],[1384,914,1417,953]]
a=np.array(Image.open(R/"A.png").convert("L"));b=np.array(Image.open(R/"B.png").convert("L"));ia=a<160;ib=b<160;k=np.ones((3,3),np.uint8)
masks={"A":(ia&~cv2.dilate(ib.astype(np.uint8),k).astype(bool)).astype(np.uint8),"B":(ib&~cv2.dilate(ia.astype(np.uint8),k).astype(bool)).astype(np.uint8)}
integrals={s:cv2.integral(m) for s,m in masks.items()}
def inside(x,y,boxes):return any(x0<=x<=x1 and y0<=y<=y1 for x0,y0,x1,y1 in boxes)
def matmul(m,n):
 a,b,c,d,e,f=m;g,h,i,j,k,l=n
 return (a*g+c*h,b*g+d*h,a*i+c*j,b*i+d*j,a*k+c*l+e,b*k+d*l+f)
def trans(m,x,y):return (m[0]*x+m[2]*y+m[4],H-(m[1]*x+m[3]*y+m[5]))
def signal(side,paths):
 pts=[p for sub in paths for p in sub]
 if not pts:return False
 arr=np.array(pts)*2;x0=max(0,int(np.floor(arr[:,0].min()))-2);y0=max(0,int(np.floor(arr[:,1].min()))-2);x1=min(a.shape[1],int(np.ceil(arr[:,0].max()))+3);y1=min(a.shape[0],int(np.ceil(arr[:,1].max()))+3)
 if x1<=x0 or y1<=y0:return False
 it=integrals[side]
 if it[y1,x1]-it[y0,x1]-it[y1,x0]+it[y0,x0]==0:return False
 # Path-aware test prevents a diagonal leader bbox from coloring unrelated ink.
 mask=np.zeros((y1-y0,x1-x0),np.uint8)
 for sub in paths:
  ps=np.rint(np.array(sub)*2-[x0,y0]).astype(np.int32)
  if len(ps)>1:cv2.polylines(mask,[ps],False,1,2)
 return bool(np.any(mask&masks[side][y0:y1,x0:x1]))
def opscolor(color):
 z=ArrayObject([FloatObject(x) for x in color]);return [(z,b"RG"),(z,b"rg")]
writer=PdfWriter();readers={s:PdfReader(j[s]) for s in ["A","B"]};forms={};counts={}
ghostboxes=[box for row in rows if row["classification"]=="Deletion" or row["id"] in ["CHG-038","CHG-039","CHG-040","CHG-043"] for box in row["boxes"]]
def makeform(side,mode):
 r=readers[side];p=r.pages[0];cs=ContentStream(p.get_contents(),r);result=[];ctm=(1,0,0,1,0,0);stack=[];width=1;dash=(ArrayObject(),NumberObject(0));paths=[];current=[];selected_count=0;paint_count=0
 for args,op in cs.operations:
  if op==b"q":stack.append((ctm,width,dash))
  elif op==b"Q":ctm,width,dash=stack.pop()
  elif op==b"cm":ctm=matmul(ctm,tuple(map(float,args)))
  elif op==b"w":width=float(args[0])
  elif op==b"d":dash=args
  elif op==b"m":
   current=[trans(ctm,float(args[0]),float(args[1]))];paths.append(current)
  elif op==b"l":current.append(trans(ctm,float(args[0]),float(args[1])))
  elif op==b"c":
   if current:
    p0=np.array(current[-1]);p1=np.array(trans(ctm,float(args[0]),float(args[1])));p2=np.array(trans(ctm,float(args[2]),float(args[3])));p3=np.array(trans(ctm,float(args[4]),float(args[5])))
    for t in np.linspace(0,1,9)[1:]:current.append(tuple((1-t)**3*p0+3*(1-t)**2*t*p1+3*(1-t)*t*t*p2+t**3*p3))
  elif op==b"h":
   if current:current.append(current[0])
  elif op in [b"S",b"s",b"f",b"f*",b"B",b"B*",b"b",b"b*"]:
   pts=[p for sub in paths for p in sub];cx=sum(p[0] for p in pts)/len(pts) if pts else -1;cy=sum(p[1] for p in pts)/len(pts) if pts else -1
   paint_count+=1
   if mode=="marked":chosen=inside(cx,cy,textboxes) or signal(side,paths);color=BLUE if chosen else (0,0,0)
   elif mode=="ghost":chosen=inside(cx,cy,ghostboxes) and signal(side,paths);color=(.72,.72,.72)
   else:chosen=False;color=(0,0,0)
   if mode=="ghost" and not chosen:result.append(([],b"n"))
   else:
    result.extend(opscolor(color))
    if mode=="ghost":
     result += [([FloatObject(.38)],b"w"),([NumberObject(1)],b"J"),([ArrayObject([FloatObject(.01),FloatObject(.74)]),NumberObject(0)],b"d"),([],b"S")]
     result += [([FloatObject(width)],b"w"),(dash,b"d")]
    elif chosen:
     result += [([FloatObject(max(.30,width))],b"w"),(args,op),([FloatObject(width)],b"w")]
    else:result.append((args,op))
   selected_count+=int(chosen);paths=[];current=[];continue
  elif op==b"n":paths=[];current=[]
  # All visible source colors normalized. Invisible native text remains searchable.
  if op in [b"RG",b"rg",b"G",b"g",b"K",b"k"]:result.extend(opscolor((0,0,0)));continue
  if mode=="ghost" and op==b"Do":continue
  result.append((args,op))
 cs.operations=result
 form=DecodedStreamObject();form.set_data(cs.get_data());form.update({NameObject("/Type"):NameObject("/XObject"),NameObject("/Subtype"):NameObject("/Form"),NameObject("/FormType"):NumberObject(1),NameObject("/BBox"):ArrayObject([FloatObject(v) for v in [0,0,W,H]]),NameObject("/Resources"):p["/Resources"].clone(writer)})
 ref=writer._add_object(form.flate_encode());counts[side+mode]={"paths":paint_count,"selected":selected_count};return ref
forms["ABlack"]=makeform("A","black");forms["BBlack"]=makeform("B","black");forms["BMarked"]=makeform("B","marked");forms["AGhost"]=makeform("A","ghost")
# PDF page furniture, searchable register and vector panels.
buf=io.BytesIO();c=canvas.Canvas(buf,pagesize=(1190.55,841.89));commands=[];page_specs=[];detail_pages={};page_no=0;PW,PH=1190.55,841.89
DARK=HexColor("#152238");BC=HexColor("#0057D9")
def wrap(text,width,font="Helvetica",size=10):
 text=text.replace("Ø","diameter ").replace("±","+/-").replace("°"," deg");res=[]
 for para in text.split("\n"):
  line=""
  for word in para.split():
   test=(line+" "+word).strip()
   if stringWidth(test,font,size)>width and line:res.append(line);line=word
   else:line=test
  res.append(line)
 return res
def text(x,y,t,width=1100,size=10,leading=14,color=DARK):
 c.setFillColor(color);c.setFont("Helvetica",size)
 for ln in wrap(t,width,size=size):c.drawString(x,y,ln);y-=leading
 return y
def header(title,sub=""):
 c.setPageSize((PW,PH));c.setFillColor(BC);c.rect(0,PH-11,PW,11,fill=1,stroke=0);text(35,PH-43,title,size=23,leading=27)
 if sub:text(35,PH-67,sub,size=10)
 c.setStrokeColor(HexColor("#D5DFEB"));c.line(35,43,PW-35,43);text(35,27,"ENGINEERING COMPARISON - NOT A RELEASED MANUFACTURING DRAWING",size=8);text(PW-75,27,str(page_no+1),size=8)
def finish(cmds,title):
 global page_no
 c.showPage();commands.append(cmds);page_specs.append(title);page_no+=1
def panel(cmds,name,box,target,caption):
 x,y,w,h=target;x0,y0,x1,y1=box;scale=min(w/(x1-x0),h/(y1-y0));tx=x+(w-(x1-x0)*scale)/2-x0*scale;ty=y+(h-(y1-y0)*scale)/2-(H-y1)*scale
 c.setStrokeColor(HexColor("#CFD9E5"));c.setLineWidth(.5);c.rect(x,y,w,h,fill=0,stroke=1);text(x,y+h+8,caption,size=9)
 cmds.append(f"q {x:.4f} {y:.4f} {w:.4f} {h:.4f} re W n {scale:.8f} 0 0 {scale:.8f} {tx:.8f} {ty:.8f} cm /{name} Do Q\n")
 return scale
confirmed=[r for r in rows if r["status"]=="CONFIRMED"];kinds=Counter(r["classification"] for r in confirmed)
header("FPS-314-D0001567 | A-to-B comparison", "Baseline -103 versus proposed -107 | Native vector review | 22 October 2026")
y=PH-113
y=text(35,y,"1 A sheet + 1 B sheet | 1 matched sheet | 0 added sheets | 0 deleted sheets",size=18,leading=26)
y=text(35,y-14,f"{len(rows)} register entries: {len(confirmed)} confirmed grouped changes + {len(rows)-len(confirmed)} unresolved review items.",size=15,leading=22)
y=text(35,y-12,"Confirmed categories: "+"; ".join(f"{v} {k.lower()}" for k,v in kinds.items())+".",size=12,leading=18)
y=text(35,y-12,"Views: A 18; B 21; 16 matched; 2 A-only (W, U); 5 B-only (M, F and 3 standalone latch views). F-F/I-I matched by content with cutting-plane traceability unresolved.",size=12,leading=18)
y=text(35,y-12,"Counting: grouped entries can contain linked requirements. Repeated projected appearances and repeated pitch labels are linked in the register; they are not additional unique engineering changes. This run is independently reviewed; earlier register counts are not reused.",size=11)
y=text(35,y-20,"REVIEW LEGEND",size=13)
for label,col in [("BLACK - unchanged B content, drawn once",(0,0,0)),("BLUE #0057D9 - added/modified B paths and complete changed annotations",BLUE),("LIGHT GRAY DOTTED - selected deleted/previous A paths below B",(.72,.72,.72))]:
 c.setFillColorRGB(*col);c.rect(35,y-4,18,10,fill=1,stroke=0);y=text(65,y,label,size=11)-10
y=text(35,y-8,"Old text is not overprinted on new dimensions: WAS (A) source panels and linked IDs retain the exact previous definition. Each item includes a vector A/B comparison and B-centered overlay. Review items are explicitly labeled UNVERIFIED.",size=11)
y=text(35,y-20,"Major changes",size=13)
for t in ["EMI clip: 0.1 THICK Be CU with PLATED Ni 3~5um becomes 0.2 THICK SUS301 1/2H.","Three 186.00 +/-0.10 pitch intervals become 183.00 +/-0.10; 127.00 +/-0.10 and 8.30 +/-0.10 added.","One emboss and one diameter 3.20 hole removed across linked projections; multiple tolerance and reference-status changes.","Part stamp: text height 3.0mm, depth about 0.15(Ref.), P/N format 1567-10X and date code YYWW; all-surface Class C cosmetics added."]:
 y=text(45,y-7,"- "+t,size=11)
text(35,72,"This comparison does not certify design acceptability or that every difference is resolved. Mechanical-engineering approval is required.",size=11,color=BC)
finish([],"Summary and legend")
# Marked drawing retains exact original MediaBox and no scaling.
c.setPageSize((W,H));maincmd=["q /AGhost Do Q\n","q /BMarked Do Q\n"]
c.setFont("Helvetica",7);c.setFillColor(BC);c.drawString(635,H-8,"ENGINEERING COMPARISON - NOT A RELEASED MANUFACTURING DRAWING | A -103 vs B -107 | BLACK unchanged / BLUE revised / GRAY previous")
occupied=cv2.dilate(ib.astype(np.uint8),np.ones((5,5),np.uint8));placed=[]
def label_at(box,label):
 x0,y0,x1,y1=box;cx=(x0+x1)/2;cy=(y0+y1)/2;width=stringWidth(label,"Helvetica-Bold",8)+8;height=13
 choices=[]
 for rad in [8,24,45,75,110,160]:
  for dx,dy in [(0,-1),(1,0),(0,1),(-1,0),(1,-1),(-1,-1),(1,1),(-1,1)]:
   xx=min(W-width-48,max(48,cx+dx*((x1-x0)/2+rad)-width/2));yy=min(H-44,max(35,cy+dy*((y1-y0)/2+rad)-height/2));xa=int(xx*2);ya=int(yy*2);xb=int((xx+width)*2);yb=int((yy+height)*2)
   overlap=sum(not(xx+width<p[0] or xx>p[2] or yy+height<p[1] or yy>p[3]) for p in placed);score=int(occupied[ya:yb,xa:xb].sum())+100000*overlap+rad*.05;choices.append((score,xx,yy))
 _,xx,yy=min(choices);placed.append((xx,yy,xx+width,yy+height));c.setStrokeColor(BC);c.setLineWidth(.45);c.setDash(1,2);c.line(xx+width/2,H-yy-height/2,cx,H-cy);c.setDash();c.setFillColor(BC);c.setFont("Helvetica-Bold",8);c.drawString(xx+4,H-yy-10,label);return (xx,H-yy-height,xx+width,H-yy)
links=[]
for row in rows:
 if not row["boxes"]:continue
 box=row["boxes"][0];lab=row["id"]+(" UNVERIFIED" if row["status"]!="CONFIRMED" else " DEL" if row["classification"]=="Deletion" else "")
 links.append((row["id"],label_at(box,lab)))
 if row["status"]!="CONFIRMED":
  for bx in row["boxes"]:
   x0,y0,x1,y1=bx;c.setStrokeColor(BC);c.setDash(2,2);c.setLineWidth(.35);c.rect(x0,H-y1,x1-x0,y1-y0,fill=0,stroke=1);c.setDash()
finish(maincmd,"Marked drawing - B original A1 layout")
header("Source identity and sheet inventory")
y=PH-108
for s in ["A","B"]:
 m=meta[s];y=text(35,y,f"{s}: {m["filename"]}",size=12);y=text(35,y-4,f"SHA-256: {m["sha256"]}",size=9)
 y=text(35,y-4,f"1 supplied page, printed Sheet 1 of 1; MediaBox 2383.94 x 1683.78 pt; A1 landscape; rotation 0; not encrypted. Title part number FPS-314-D0001567-{103 if s=="A" else 107}. REV 01 in history.",size=11)
 y=text(35,y-4,"Native paths plus invisible searchable text. "+("No raster image objects found." if s=="A" else "Small raster approval signature inside a Form XObject; engineering drawing content is native vector."),size=11)
 y=text(35,y-4,"Embedded font: "+str(m["fonts"])+". Source opened/rendered successfully; preprocessing reported 0 warnings. No missing supplied sheets or visibly cropped drawing regions identified.",size=10)-20
y=text(35,y,"Common title-block requirements: DIM MM; dimensions in millimeters; SCALE 1:1; THIRD ANGLE PROJECTION; ISO2768-mK; Pink Dragon 4200W; Enclosure,SGCC,1.0mm, BTM,Pink Dragon 4200W.",size=11)
y=text(35,y-12,"Referenced requirements unchanged: ASTM A-653/A 653M; JIS G 3302; ASTM B117; UL1439; FPS-PQA-3-073-00; FPS-REG-1-001-00. No editions are supplied. Environmental table: ROHS Yes; ROHS2.0 Yes; REACH Yes; Halogen FREE Yes. PES field ends with a colon and no identifier in both sources.",size=11)
y=text(35,y-12,"A identity discrepancy: title -103 versus history P/N 102, REV 01, 20220614. B latest row: P/N 107, REV 01, 2024-03-13; filenames are not treated as authoritative approval dates. See CHG-046.",size=11,color=BC)
y=text(35,y-12,"Source integrity: original files are never modified. Source hashes are checked again after output verification. No inaccessible layer was detected in the rendered default appearance; access to original CAD and hidden CAD-only objects is outside the supplied PDF scope.",size=11)
finish([],"Source identity and validation")
header("Alignment, coverage and interpretation limits")
y=PH-108;y=text(35,y,review["registration"],size=11);y=text(35,y-12,review["thresholds"],size=11)
y=text(35,y-12,"Alignment verification: sheet borders, title-block grid and unchanged 820.00, 809.00 and 787.20 long-view anchors are stable. Local labels move but views are not warped or stretched. Approximate phase-correlation residual is a diagnostic, not a dimensional correction.",size=11)
y=text(35,y-12,"Scale concern (both sources): the title says 1:1, while the main 820.00 dimension-line span is approximately 1161 pt (approximately 410 mm on the PDF sheet). This is an approximate graphical check, not an authoritative part measurement. Verify intended print/view scale; no rescaling is applied to the marked A1 sheet.",size=11,color=BC)
y=text(35,y-15,"Complete review matrix",size=14)
items=[("Geometry / machined features","Reviewed all long views, end sections, fastener details and isometric; undimensioned differences flagged."),("Dimensions / dimensional tolerances","Native values and visual symbols reviewed; all confirmed nominal, sign, tolerance and reference-status changes registered."),("GD&T / datums","Flatness frame 0.6 retained with unchanged leader; no datum feature system identified. Section letters are not treated as datums."),("Surface / material / treatment","Base steel and finish notes unchanged; EMI clip and Class C cosmetic scope revised."),("Sheet metal / views","Bends, returns, removed emboss/hole, new F/M/latch views reviewed; undimensioned contours and I-I cutting trace unresolved."),("Welding / joining / BOM","No weld symbols, adhesive specification or BOM table identified. M3/M4 fasteners and assembly notes reviewed."),("Notes / document / presentation","Notes 1-10, revision table, environmental table, title block, leader attachments, lineweights and text placement reviewed.")]
for a,b in items:y=text(35,y-6,a+": "+b,size=10,leading=14)
y=text(35,y-14,"General notes unchanged: 1.0±0.08mm galvanized steel; 200~260 MPa; 50-65 ROCKWELL B (US SPEC); M3,0 x 0,5 at 1,1 Nm; 48HOURS salt spray; 15KGF MIN.; burr <10% of material thickness; R0,5mm (APPROX.); 5 PCS off-tool samples; THREE SAMPLE PARTS for FAI.",size=10)
finish([],"Alignment and complete inspection scope")
header("Engineering review concerns | not design approval")
y=PH-110
concerns=["Baseline identity and approval: -103 title versus history 102 requires document-control confirmation (CHG-046).","I-I end section has no confirmed corresponding I-I cutting arrows; former F-F cutting trace disappears (CHG-024).","New M and retargeted D leaders change the controlled feature set; confirm CAD-to-detail correspondence (CHG-023/026/027).","Four-hole positions and small C/D/slot/isometric contour differences lack explicit dimensional deltas (CHG-038 to CHG-042).","85.00 gains an oval enclosure; note 8 shows a circular symbol. Confirm the statistical-process-control scope rather than assuming symbol equivalence (CHG-008).","Part-stamp content is specified, but no modeled text is shown; confirm physical position, text height 3.0mm and depth about 0.15(Ref.) (CHG-019).","DETAILED F states both equal heights and point B not lower than point A. Retain both requirements and confirm measurement method (CHG-021).","All-surface Class C is added while FPS-PQA-3-073-00 remains referenced; confirm applicable controlled cosmetic criteria (CHG-004).","General note 10 refers to 3D, but no 3D file is supplied. Undimensioned feature changes and design acceptability cannot be fully verified.","Title SCALE 1:1 conflicts with the approximate plotted main-view span; original PDF geometry and sheet size are preserved, not silently corrected."]
for i,t in enumerate(concerns,1):y=text(35,y-10,f"{i}. "+t,size=11,leading=15)
y=text(35,y-17,"Extraction reconciliation: the preprocessing layout-word artifact contained only 250 sampled words per source. Full native text was separately inspected (A 4356 characters, B 4960 characters) and compared with the full preprocessing text. Note 8 extracts differently, but its visible circle symbol is unchanged; this is not reported as a design change.",size=10)
y=text(35,y-10,"Limitations: engineering content is vector, but approval imagery is raster. No CAD, material certificates or referenced controlled standards supplied. All 171 diagnostic regions are assigned to register entries; 35 residual small regions remain under CHG-044. Changes below graphical detection thresholds may remain; explicit text differences are not suppressed.",size=10)
finish([],"Unresolved issues and limitations")
# Individual change pages: full register plus native vector A, B and overlay.
for row in rows:
 detail_pages[row["id"]]=page_no
 header(row["id"]+" | "+row["title"],row["classification"].upper()+" | "+row["status"]+" | "+row["location"])
 y=PH-103;y=text(35,y,"WAS (A): "+row["A"],size=10,leading=13);y=text(35,y-5,"NOW (B): "+row["B"],size=10,leading=13,color=BC);y=text(35,y-5,"Review / potential implication: "+row["review"],size=10,leading=13);y=text(35,y-5,"Confidence: "+row["confidence"]+" | Disposition: OPEN | Linked repeats: "+str(row["repeated_occurrences"]),size=9)
 boxes=row["boxes"]
 if boxes:
  # Primary visual crop; repeated appearances remain marked on full sheet and listed as coordinates.
  if row["id"]=="CHG-043":box=[1715,330,1818,405]
  elif row["id"]=="CHG-027":box=[1465,520,1590,590]
  elif row["id"]=="CHG-015":box=[510,855,1505,964]
  elif row["id"]=="CHG-021":box=[730,1415,1085,1610]
  elif row["id"]=="CHG-044":box=boxes[0]
  else:box=boxes[0]
  pad=8;box=[max(0,box[0]-pad),max(0,box[1]-pad),min(W,box[2]+pad),min(H,box[3]+pad)]
  cmds=[];top=min(570,y-33);ph=max(110,min(225,(top-125)/2));bottom=70
  panel(cmds,"ABlack",box,(35,top-ph,545,ph),"WAS (A) - native source vectors")
  panel(cmds,"BBlack",box,(610,top-ph,545,ph),"NOW (B) - native source vectors")
  panel(cmds,"AGhost",box,(35,bottom,1120,max(120,top-ph-bottom-35)),"B-CENTERED OVERLAY - gray deleted A beneath black/blue B")
  # Exact same placement for B overlay without additional frame/heading.
  x,yb,w,h=35,bottom,1120,max(120,top-ph-bottom-35);x0,y0,x1,y1=box;s=min(w/(x1-x0),h/(y1-y0));tx=x+(w-(x1-x0)*s)/2-x0*s;ty=yb+(h-(y1-y0)*s)/2-(H-y1)*s;cmds.append(f"q {x} {yb} {w} {h} re W n {s} 0 0 {s} {tx} {ty} cm /BMarked Do Q\n")
  text(35,55,"Crop shown in source coordinates (pt, top-left): "+str([round(v,2) for v in box])+". Full occurrence coordinates and candidate links accompany the CSV/JSON register.",size=8)
 else:
  cmds=[];panel(cmds,"ABlack",[0,0,W,H],(35,90,545,460),"WAS (A)");panel(cmds,"BBlack",[0,0,W,H],(610,90,545,460),"NOW (B)")
 finish(cmds,row["id"]+" "+row["title"])
# Extra occurrence evidence, each local box not covered by primary crop.
extras=[]
for row in rows:
 if row["id"] in ["CHG-044"]:selected=row["boxes"]
 elif row["id"] in ["CHG-046"]:selected=[]
 else:selected=row["boxes"][1:]
 for n,box in enumerate(selected):extras.append((row["id"],n+2,box))
for chunk in range(0,len(extras),6):
 header("Linked occurrence evidence", "Each cell is a native-vector WAS (A) / NOW (B) pair; register IDs preserve traceability.");cmds=[]
 for idx,(cid,num,box) in enumerate(extras[chunk:chunk+6]):
  col=idx%2;rr=idx//2;x=35+col*580;yt=715-rr*218;x0,y0,x1,y1=box;box=[max(0,x0-6),max(0,y0-6),min(W,x1+6),min(H,y1+6)];text(x,yt+20,cid+" occurrence / review region "+str(num),size=10,color=BC)
  panel(cmds,"ABlack",box,(x,yt-175,270,166),"WAS (A)");panel(cmds,"BMarked",box,(x+280,yt-175,270,166),"NOW (B)")
 finish(cmds,"Additional occurrence evidence "+str(chunk//6+1))
c.save();furniture=PdfReader(io.BytesIO(buf.getvalue()))
for i,page in enumerate(furniture.pages):
 writer.add_page(page);p=writer.pages[-1];res=p["/Resources"];xo=res.get("/XObject",DictionaryObject());res[NameObject("/XObject")]=xo
 for name,ref in forms.items():xo[NameObject("/"+name)]=ref
 stream=DecodedStreamObject();stream.set_data("".join(commands[i]).encode());existing=p.get_contents();old=DecodedStreamObject();old.set_data(existing.get_data() if existing is not None else b"");p[NameObject("/Contents")]=ArrayObject([writer._add_object(stream),writer._add_object(old)])
for i,title in enumerate(page_specs):writer.add_outline_item(title,i)
# Clickable sheet IDs into their detail page.
from pypdf.annotations import Link
for cid,rect in links:writer.add_annotation(1,Link(rect=rect,target_page_index=detail_pages[cid]))
writer.add_metadata({"/Title":"FPS-314-D0001567 -103 vs -107 Engineering Comparison","/Subject":"NOT A RELEASED MANUFACTURING DRAWING","/Author":"Engineering comparison assistant"})
pdf=out/"FPS-314-D0001567_103_vs_107_Comparison.pdf"
with pdf.open("wb") as f:writer.write(f)
with (out/"FPS-314-D0001567_Change_Register.csv").open("w",newline="",encoding="utf-8-sig") as f:
 fields=["id","title","classification","status","location","A","B","review","confidence","repeated_occurrences","boxes","candidates"];cw=csv.DictWriter(f,fieldnames=fields);cw.writeheader();cw.writerows(rows)
(out/"FPS-314-D0001567_Change_Register.json").write_text(json.dumps({"source":meta,"review":review,"changes":rows},ensure_ascii=False,indent=2))
result={"pages":len(writer.pages),"build_seconds":time.perf_counter()-start,"build_finished":time.time(),"counts":counts,"confirmed":len(confirmed),"unresolved":len(rows)-len(confirmed),"categories":dict(kinds),"detail_pages":detail_pages,"pdf":str(pdf),"additional_occurrence_boxes":len(extras)};(R/"build.json").write_text(json.dumps(result,indent=2));print(json.dumps({k:v for k,v in result.items() if k!="detail_pages"},indent=2))
