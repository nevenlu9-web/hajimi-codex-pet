import io, zipfile, json, hashlib
from pathlib import Path
from PIL import Image, ImageDraw, ImageChops, ImageSequence
p='hajimi-shushu/'
out=Path('out'); out.mkdir(exist_ok=True)
with zipfile.ZipFile('source/Hajimi-Codex.zip') as z:
 manifest=z.read(p+'pet.json')
 previous=Image.open(io.BytesIO(z.read(p+'spritesheet.webp'))).convert('RGBA')
manifest_data=json.loads(manifest)
assert manifest_data['id']=='hajimi-shushu'
manifest_data['displayName']='哈基米鼠鼠'
manifest=(json.dumps(manifest_data,ensure_ascii=False,indent=2)+'\n').encode()
with zipfile.ZipFile('source/Hajimi-Windows.zip') as z:
 source=Image.open(io.BytesIO(z.read('Hajimi.webp')))
sequences={0:([4,18,92,140,178,310],[280,110,110,140,140,320],'IDLE'),6:([8,22,131,153,183,306],[150,150,150,150,150,260],'WAITING')}
assert source.n_frames==328
atlas=previous.copy()
def box(row,col): return 192*col,208*row,192*(col+1),208*(row+1)
for row,(indices,_,_) in sequences.items():
 for col,idx in enumerate(indices):
  source.seek(idx)
  rgba=source.convert('RGBA').resize((165,198),Image.Resampling.LANCZOS)
  cell=Image.new('RGBA',(192,208));cell.paste(rgba,(13,9))
  a=cell.getchannel('A'); l,t,r,b=a.getbbox()
  assert 3<=l<r<=189 and 3<=t<b<=205 and a.getextrema()==(0,255),(row,col,a.getbbox())
  atlas.paste(cell,box(row,col))
buf=io.BytesIO();atlas.save(buf,format='WEBP',lossless=True,quality=100,method=6,exact=True)
with zipfile.ZipFile(out/'Hajimi-Codex-Loop.zip','w',zipfile.ZIP_DEFLATED) as z:
 z.writestr(p+'pet.json',manifest)
 z.writestr(p+'spritesheet.webp',buf.getvalue())
with zipfile.ZipFile(out/'Hajimi-Codex-Loop.zip') as z:
 assert z.testzip() is None and sorted(z.namelist())==[p+'pet.json',p+'spritesheet.webp']
 assert z.read(p+'pet.json')==manifest
 saved=Image.open(io.BytesIO(z.read(p+'spritesheet.webp'))).convert('RGBA')
assert saved.size==(1536,1872)
for row,n in enumerate([6,8,8,4,5,8,6,6,6]):
 frames=[saved.crop(box(row,c)) for c in range(8)]
 assert [bool(f.getchannel('A').getbbox()) for f in frames]==[c<n for c in range(8)]
 if row not in sequences:
  assert ImageChops.difference(saved.crop((0,208*row,1536,208*(row+1))),previous.crop((0,208*row,1536,208*(row+1)))).getbbox(alpha_only=False) is None
 else:
  assert len(set(f.tobytes() for f in frames[:n]))==n
def board(cell,label):
 im=Image.new('RGB',(192,234),'#ece8e3'); im.paste(cell,(0,0),cell);ImageDraw.Draw(im).text((8,216),label,'#312a24');return im
timelines={row:[(saved.crop(box(row,col)),dur) for col,dur in enumerate(durs)] for row,(_,durs,_) in sequences.items()}
panels=[]; times=[]
for row,tl in timelines.items():
 for f,duration in tl:
  panels.append(board(f,sequences[row][2]))
  times.append(duration)
panels[0].save(out/'Hajimi-Codex-Loop-Preview.gif',save_all=True,append_images=panels[1:],duration=times,loop=0,disposal=2,optimize=False)
with Image.open(out/'Hajimi-Codex-Loop-Preview.gif') as im:
 assert im.n_frames==12 and [f.info['duration'] for f in ImageSequence.Iterator(im)]==times
contact=Image.new('RGB',(192*6,234*2))
for i,f in enumerate(panels):contact.paste(f,(192*(i%6),234*(i//6)))
contact.save('new.png')
for f in out.iterdir():print(f.name,f.stat().st_size,hashlib.sha256(f.read_bytes()).hexdigest())
