import requests, io, json, os, time
from PIL import Image, ImageDraw
S=requests.Session(); S.headers['User-Agent']='Brainbait/0.1 (https://github.com/r-scherz/Brainbait)'
Q={'emu':'emu portrait','emufeld':'emus field Australia running','lewis':'Lewis Gun during Emu War','weizen':'wheat field Western Australia',
'pumpe':'centrifugal pump industrial blue','brunnen':'fountain water jet','turbo':'turbocharger','motor':'car engine bay','porsche':'Porsche 911 Turbo 930',
'kolben':'four stroke engine cutaway','auto':'car driving country road','venus':'Venus Magellan global view','venusnah':'Venus Akatsuki OR Mariner','erde':'Blue Marble Apollo 17',
'rakete':'rocket launch Falcon 9 liftoff','raketenacht':'long exposure rocket launch streak','fenster':'airplane window seat view clouds','flugzeug':'Airbus A320 in flight sky',
'go':'Go board game stones','alphago':'Lee Sedol','muenzen':'euro coins','zinsen':'savings banknotes euro','menge':'Shibuya Crossing','party':'people talking party crowd','spiegel':'man t-shirt street portrait',
'vasa':'Vasa Museum ship','vasaheck':'Vasa ship stern','stockholm':'Stockholm harbour old town','espresso':'naked portafilter espresso','siebtraeger':'espresso machine cafe',
'eiffel':'Eiffel Tower summer','pyramide':'Great Pyramid Giza Khufu','edison':'Thomas Edison portrait','westing':'George Westinghouse portrait','gluehbirne':'incandescent light bulb filament glowing',
'benz':'Benz Patent-Motorwagen','bora':'Bora Bora aerial','voc':'VOC ship Amsterdam replica','eliza':'IBM 7094 computer','merkur':'solar system planets montage','strom':'high voltage power lines sunset'}
os.makedirs('auswahl',exist_ok=True); L={}
def get(u,**k):
    for i in range(5):
        r=S.get(u,timeout=60,**k)
        if r.status_code==200: return r
        time.sleep(4*(i+1))
    return r
for k,q in Q.items():
    j=get('https://commons.wikimedia.org/w/api.php',params=dict(action='query',generator='search',gsrnamespace=6,gsrlimit=12,gsrsearch=q+' filetype:bitmap filew:>1000',prop='imageinfo',iiprop='url|extmetadata',iiurlwidth=330,iiextmetadatafilter='LicenseShortName',format='json',formatversion=2)).json()
    P=sorted(j.get('query',{}).get('pages',[]),key=lambda p:p['index'])
    B=Image.new('RGB',(4*250,3*200),'white');D=ImageDraw.Draw(B);L[k]=[]
    for i,p in enumerate(P):
        try:
            I=p['imageinfo'][0]; im=Image.open(io.BytesIO(get(I['thumburl']).content)).convert('RGB'); im.thumbnail((246,196))
            x,y=i%4*250,i//4*200; B.paste(im,(x,y)); D.rectangle((x,y,x+22,y+14),fill='yellow'); D.text((x+4,y+1),str(i),fill='black')
            L[k].append([i,p['title'],I['extmetadata'].get('LicenseShortName',{}).get('value')])
        except Exception as e: print(k,p['title'],e)
        time.sleep(.3)
    D.text((5,585),k,fill='red'); B.save(f'auswahl/{k}.jpg',quality=75)
json.dump(L,open('auswahl/liste.json','w'),ensure_ascii=False,indent=0)
