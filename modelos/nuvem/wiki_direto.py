import json, sys, time, io, re, requests
sys.path.insert(0,'.')
from PIL import Image, ImageFilter
from automacao import config
H={"User-Agent": config.USER_AGENT}
def baixar(titulo, destino):
    for t in range(8):
        r=requests.get("https://commons.wikimedia.org/w/api.php",params=dict(action="query",titles="File:"+titulo,prop="imageinfo",iiprop="url|extmetadata",iiurlwidth=1920,format="json"),headers=H,timeout=60)
        if r.status_code==429 or not r.text.startswith("{"):
            w=int(r.headers.get("Retry-After","60")); print("api 429, esperando",w,flush=True); time.sleep(w+2); continue
        break
    j=r.json()
    pg=next(iter(j["query"]["pages"].values()))
    if "imageinfo" not in pg: print("nao achou",titulo); return None
    ii=pg["imageinfo"][0]; m=ii["extmetadata"]
    for t in range(6):
        rr=requests.get(ii.get("thumburl") or ii["url"],headers=H,timeout=120)
        if rr.status_code==429: w=int(rr.headers.get("Retry-After","60")); print("429, esperando",w); time.sleep(w); continue
        rr.raise_for_status(); break
    im=Image.open(io.BytesIO(rr.content)).convert("RGB")
    fundo=im.resize((1920,1080)).filter(ImageFilter.GaussianBlur(40)).point(lambda v:int(v*0.5))
    im.thumbnail((1920,1080)); fundo.paste(im,((1920-im.width)//2,(1080-im.height)//2)); fundo.save(destino,quality=92)
    limpa=lambda s: re.sub("<[^>]+>","",s or "").strip()
    return {"arquivo":titulo,"autor":limpa(m.get("Artist",{}).get("value"))[:80],"licenca":limpa(m.get("LicenseShortName",{}).get("value")),"url":"https://commons.wikimedia.org/wiki/File:"+titulo.replace(" ","_")}
if __name__=="__main__":
    print(baixar(sys.argv[1], sys.argv[2]))
