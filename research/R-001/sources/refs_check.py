# R-001 S2: 逐条重新查询 Crossref，核对 refs.bib 中 DOI 可解析、题名一致；专利条目检查 Google Patents 页面可访问且题名一致
import re,json,time,urllib.request,urllib.parse,difflib,datetime,html
BIB='/workspace/wafer-tiny-defect-research/research/R-001/refs.bib'
LOG='/workspace/wafer-tiny-defect-research/research/R-001/sources/refs_check.log'
txt=open(BIB,encoding='utf-8').read()
ents=re.findall(r'@(\w+)\{([^,]+),(.*?)\n\}\n',txt,re.S)
def field(body,name):
    m=re.search(r'\n\s*'+name+r'\s*=\s*\{(.*)\},?\s*$',body,re.M)
    return m.group(1) if m else None
def norm(s):
    s=html.unescape(html.unescape(s)); s=re.sub(r'<[^>]+>','',s); s=s.replace('\\_','_').replace('\\&','&')
    return re.sub(r'[^a-z0-9]+',' ',s.lower()).strip()
def get(u):
    for k in range(6):
        try:
            req=urllib.request.Request(u,headers={'User-Agent':'R001-refcheck/1.0 (mailto:fengnian.research@gmail.com)'})
            return urllib.request.urlopen(req,timeout=40).read()
        except urllib.error.HTTPError as e:
            if e.code==429: time.sleep(6*(k+1)); continue
            raise
    raise RuntimeError('HTTP 429 persisted')
lines=[f"# refs_check.log  生成时间 {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')} (UTC+8)",f"# 来源: {BIB}；共 {len(ents)} 条",""]
ok=fail=0
for typ,key,body in ents:
    title=field(body,'title').strip('{}')
    doi=field(body,'doi'); num=field(body,'number') if typ=='misc' else None
    try:
        if doi:
            r=json.loads(get('https://api.crossref.org/works/'+urllib.parse.quote(doi)+'?mailto=fengnian.research@gmail.com'))['message']
            crt=r['title'][0]
            sim=difflib.SequenceMatcher(None,norm(title),norm(crt)).ratio()
            st='PASS' if sim>=0.95 else 'FAIL'
            lines.append(f"{st}\t{key}\tdoi:{doi}\tCrossref DOI={r['DOI']}\t题名相似度={sim:.3f}\tCrossref题名(原始)=\"{crt}\"")
            time.sleep(1.2)
        elif num:
            h=get('https://patents.google.com/patent/'+num+'/en').decode('utf-8','ignore')
            m=re.search(r'<meta name="DC.title" content="([^"]*)"',h) or re.search(r'<title>([^<]*)</title>',h)
            pt=html.unescape(m.group(1)) if m else ''
            sim=difflib.SequenceMatcher(None,norm(title),norm(pt.split(' - ')[-1] if ' - ' in pt else pt)).ratio()
            st='PASS' if sim>=0.95 else 'FAIL'
            lines.append(f"{st}\t{key}\tpatent:{num}\tGoogle Patents 页面可访问\t题名相似度={sim:.3f}\t页面题名=\"{pt.strip()}\"")
        elif field(body,'url'):
            u=field(body,'url'); data=get(u)
            import subprocess,tempfile
            with tempfile.NamedTemporaryFile(suffix='.pdf') as f:
                f.write(data); f.flush()
                txt=subprocess.run(['pdftotext','-l','1',f.name,'-'],capture_output=True,text=True).stdout
            hit=norm(title).replace(' ','') in norm(txt).replace(' ','')  # OCR 层字母间有空格，去空格后比对
            st='PASS' if hit else 'FAIL'
            lines.append(f"{st}\t{key}\turl:{u}\t无 DOI，官方 PDF 可下载\t首页含题名={hit}")
        else:
            st='FAIL'; lines.append(f"FAIL\t{key}\t无 doi、number 或 url 字段")
    except Exception as e:
        st='FAIL'; lines.append(f"FAIL\t{key}\t{doi or num}\t查询出错: {e}")
    ok+=st=='PASS'; fail+=st!='PASS'
lines+=["",f"# 汇总: PASS {ok} / FAIL {fail} / 共 {len(ents)}"]
open(LOG,'w',encoding='utf-8').write("\n".join(lines)+"\n")
print("\n".join(lines[-3:]))
