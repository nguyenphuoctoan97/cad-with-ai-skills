"""Tim ma hang Dahua (dahuatech.com, dahuasecurity.com, transmission.dahuatech.com) va tai tai lieu + anh san pham.
   python tim-dahua.py <MA>          : liet ke trang san pham + tai lieu
   python tim-dahua.py <MA> --tai    : tai ve thu muc <MA>/"""
import sys,re,html,os,urllib.request as U,urllib.parse as P
from concurrent.futures import ThreadPoolExecutor
sys.stdout.reconfigure(encoding='utf-8'); G=("https://www.dahuatech.com/global/","https://www.dahuasecurity.com/")
def lay(u):
    u=P.quote(html.unescape(u),safe=":/?&=%"); return U.urlopen(U.Request(u,headers={"User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/131"}),timeout=40).read()
def trang(u):  # noi dung trang san pham; switch va phu kien quang nam o web transmission, phai goi du lieu rieng
    if 'product_id=' in u:  # man hinh nam o web display
        return lay("https://display.dahuatech.com/frontInterface/product/detail/lan/en?product_id="+re.search(r'product_id=(\d+)',u)[1]).decode('utf8','replace').replace('\\/','/')
    if '/product-list/' in u:
        n=u.split('?')[0].split('/product-list/')[1]; g=u.split('/product-list/')[0].rsplit('/',1)[0]
        return lay(g+"/frontInterface/product/detail/lan/en?product_keywords="+n).decode('utf8','replace').replace('\\/','/')
    return lay(u).decode('utf8','replace')
gon=lambda t:re.sub(r'[^a-z0-9]','',t.lower())
def tim(ma):
    m=re.sub(r'^(DH|DHI)-','',ma.strip(),flags=re.I); thu=[m]
    if '-' in m: thu.append('='.join(m.rsplit('-',1)))                     # web hay ghi =S2 thay cho -S2
    q=m
    while q.count('-')>1: q=q.rsplit('-',1)[0]; thu.append(q)              # bot dan duoi
    for k,g in [(k,g) for k in thu for g in G]:
        try: s=lay(g+"search?type=products&keyword="+P.quote(k)).decode('utf8','replace')
        except Exception as e: print("  loi",g,e); continue
        L=list(dict.fromkeys((lambda x:x.split('?utm')[0] if 'product_id=' in x else x.split('?')[0])(html.unescape(x)) for x in re.findall(r'href="([^"]+/(?:products|product-list)/[^"]+site_search[^"]*)"',s)))
        if L: return k,sorted(L,key=lambda u:(gon(u.rsplit('/',1)[1])!=gon(m),len(u)))
    return None,[]
def tai_lieu(u): return list(dict.fromkeys(P.unquote(html.unescape(x)) for x in re.findall(r'https?://material(?:file)?\.[^"\'<>]+?\.(?:pdf|docx?|dwg|dxf|zip|rar|stp|step|rfa)(?=["\'<?])',trang(u),flags=re.I)))
def anh(u):  # anh san pham co goc, bo anh nho va anh trang tri cua web
    s=trang(u)
    if '/product-list/' not in u and 'product_id=' not in u: k=s.find('id="gallery"'); s=s[k:k+15000] if k>0 else ''
    return list(dict.fromkeys(x.replace('_thumb.','.') for x in re.findall(r'https?://material(?:file)?\.[^"\'<>\\ ]+?\.(?:png|jpg)',s) if '/icon/' not in x))[:8]
if __name__=="__main__":
    ma=sys.argv[1]; k,L=tim(ma)
    if not L: sys.exit("KHONG TIM THAY "+ma)
    print("tim bang:",k); [print(" ",'=>' if i==0 else '  ',u) for i,u in enumerate(L[:10])]
    if gon(L[0].rsplit('/',1)[1])!=gon(re.sub(r'^(DH|DHI)-','',ma,flags=re.I)): 
        t=gon(re.sub(r'<[^>]+>',' ',html.unescape(trang(L[0])))); n=gon(re.sub(r'^(DH|DHI)-','',ma,flags=re.I))
        print("  ma nay nam trong trang nhom (dung)" if n in t else "  CHU Y: trang khong ghi dung ma nay, phai doi chieu trong tai lieu tai ve")
    T=tai_lieu(L[0]); print("tai lieu:",len(T)); [print("  ",t.split('/uploads/')[-1]) for t in T]
    H=anh(L[0]); print("anh:",len(H)); T+=H
    if '--tai' in sys.argv:
        d=re.sub(r'[^\w.-]','_',ma); os.makedirs(d,exist_ok=True)
        def g(t):
            try: b=lay(t); open(os.path.join(d,t.rsplit('/',1)[1]),'wb').write(b); return len(b),t.rsplit('/',1)[1]
            except Exception as e: return "LOI "+str(e),t
        with ThreadPoolExecutor(4) as x: [print("  ",*r) for r in x.map(g,[t for t in T if '/firmware/' not in t and '/SWR/' not in t and not ('/user_manual/' in t and t.endswith('.zip'))])]   # bo firmware va goi zip huong dan (da co pdf)
        try: import pymupdf as F                                          # ma nam trong tai lieu nao, trang may
        except ImportError: sys.exit()
        n=gon(re.sub(r'^(DH|DHI)-','',ma,flags=re.I)); co=0
        for f in sorted(os.listdir(d)):
            if f.lower().endswith('.pdf'):
                tr=[i+1 for i,p in enumerate(F.open(os.path.join(d,f))) if n in gon(p.get_text())]
                if tr: co=1; print("  ma co trong",f,"trang",tr[:8])
        if not co: print("  CHU Y: khong tai lieu nao ghi dung ma nay")
