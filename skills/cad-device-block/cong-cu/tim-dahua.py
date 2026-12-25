"""Tim ma hang tren dahuatech.com/global va tai tai lieu trong muc Download.
   python tim-dahua.py <MA>          : liet ke trang san pham + tai lieu
   python tim-dahua.py <MA> --tai    : tai ve thu muc <MA>/"""
import sys,re,html,os,urllib.request as U,urllib.parse as P
from concurrent.futures import ThreadPoolExecutor
sys.stdout.reconfigure(encoding='utf-8'); G="https://www.dahuatech.com/global/"
def lay(u):
    u=P.quote(html.unescape(u),safe=":/?&=%"); return U.urlopen(U.Request(u,headers={"User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/131"}),timeout=40).read()
gon=lambda t:re.sub(r'[^a-z0-9]','',t.lower())
def tim(ma):
    m=re.sub(r'^(DH|DHI)-','',ma.strip(),flags=re.I); thu=[m]
    if '-' in m: thu.append('='.join(m.rsplit('-',1)))                     # web hay ghi =S2 thay cho -S2
    q=m
    while q.count('-')>1: q=q.rsplit('-',1)[0]; thu.append(q)              # bot dan duoi
    for k in thu:
        s=lay(G+"search?keyword="+P.quote(k)).decode('utf8','replace')
        L=list(dict.fromkeys(html.unescape(x).split('?')[0] for x in re.findall(r'href="([^"]+/products/[^"]+site_search[^"]*)"',s)))
        if L: return k,sorted(L,key=lambda u:(gon(u.rsplit('/',1)[1])!=gon(m),len(u)))
    return None,[]
def tai_lieu(u): return list(dict.fromkeys(P.unquote(html.unescape(x)) for x in re.findall(r'https?://materialfile[^"\'<>]+?\.(?:pdf|docx?|dwg|dxf|zip|rar|stp|step|rfa)(?=["\'<?])',lay(u).decode('utf8','replace'),flags=re.I)))
if __name__=="__main__":
    ma=sys.argv[1]; k,L=tim(ma)
    if not L: sys.exit("KHONG TIM THAY "+ma)
    print("tim bang:",k); [print(" ",'=>' if i==0 else '  ',u) for i,u in enumerate(L[:10])]
    if gon(L[0].rsplit('/',1)[1])!=gon(re.sub(r'^(DH|DHI)-','',ma,flags=re.I)): 
        t=gon(re.sub(r'<[^>]+>',' ',html.unescape(lay(L[0]).decode('utf8','replace')))); n=gon(re.sub(r'^(DH|DHI)-','',ma,flags=re.I))
        print("  ma nay nam trong trang nhom (dung)" if n in t else "  CHU Y: trang khong ghi dung ma nay, phai doi chieu trong tai lieu tai ve")
    T=tai_lieu(L[0]); print("tai lieu:",len(T)); [print("  ",t.split('/uploads/')[-1]) for t in T]
    if '--tai' in sys.argv:
        d=re.sub(r'[^\w.-]','_',ma); os.makedirs(d,exist_ok=True)
        def g(t):
            try: b=lay(t); open(os.path.join(d,t.rsplit('/',1)[1]),'wb').write(b); return len(b),t.rsplit('/',1)[1]
            except Exception as e: return "LOI "+str(e),t
        with ThreadPoolExecutor(4) as x: [print("  ",*r) for r in x.map(g,[t for t in T if '/firmware/' not in t and '/SWR/' not in t])]   # bo firmware, nang va khong dung
        try: import pymupdf as F                                          # ma nam trong tai lieu nao, trang may
        except ImportError: sys.exit()
        n=gon(re.sub(r'^(DH|DHI)-','',ma,flags=re.I)); co=0
        for f in sorted(os.listdir(d)):
            if f.lower().endswith('.pdf'):
                tr=[i+1 for i,p in enumerate(F.open(os.path.join(d,f))) if n in gon(p.get_text())]
                if tr: co=1; print("  ma co trong",f,"trang",tr[:8])
        if not co: print("  CHU Y: khong tai lieu nao ghi dung ma nay")
