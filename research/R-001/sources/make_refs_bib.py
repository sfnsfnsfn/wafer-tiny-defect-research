import json,os,re,html
CR='/workspace/wafer-tiny-defect-research/research/R-001/sources/crossref/'
entries=[
('zontak2010defect','10.1007/s00138-008-0146-y','article','A',None),
# key, doi, type, grade, year_override
('hiroi1994precise','10.1109/ACV.1994.341284','inproceedings','B',1994),
('hiroi2002pattern','10.1109/ACV.2002.1182191','inproceedings','B',2002),
('xie2000golden','10.1007/s001380050133','article','B',None),
('guan2003golden','10.1007/s00138-002-0086-x','article','B',None),
('onishi2002pattern','10.1109/IECON.2002.1185315','inproceedings','B',2002),
('buades2005review','10.1137/040616024','article','A',None),
('buades2005denoising','10.1109/AVSS.2005.1577245','inproceedings','B',2005),
('goldman2004anomaly','10.1016/j.sigpro.2004.04.004','article','A',None),
('radke2005image','10.1109/TIP.2004.838698','article','A',None),
('rosin2002thresholding','10.1006/cviu.2002.0960','article','B',None),
('rosin2003evaluation','10.1016/S0167-8655(03)00060-6','article','A',None),
('reed1990adaptive','10.1109/29.60107','article','B',None),
('dom1995recent','10.1007/BF01213634','article','B',None),
('zontak2009multichannel','10.1016/j.sigpro.2009.02.010','article','A',None),
('zontak2009kernel','10.1109/MLSP.2009.5306256','inproceedings','A',None),
('tsai2012shift','10.1109/TII.2011.2166797','article','B',None),
('kim2014feature','10.1007/s10044-012-0305-7','article','B',None),
('ehret2019anomalies','10.1007/s10851-019-00885-0','article','A',None),
('mishne2013multiscale','10.1109/JSTSP.2012.2232279','article','B',None),
('cai2025dynamic','10.1109/TIM.2025.3604128','article','B',None),
('theiler2012local','10.1109/TGRS.2011.2179942','article','A',None),
('matsuyama1990precise','10.1002/scj.4690210910','article','B',None),
('maeda2013highly','10.2493/jjspe.79.325','article','A',None),
('benjamini1995fdr','10.1111/j.2517-6161.1995.tb02031.x','article','A',None),
('genovese2002fdr','10.1006/nimg.2001.1037','article','A',None),
('grosjean2009acontrario','10.1007/s10851-008-0111-4','article','A',None),
('rousseeuw1993mad','10.1080/01621459.1993.10476408','article','A',None),
('huttenlocher1993hausdorff','10.1109/34.232073','article','A',None),
('guizar2008subpixel','10.1364/OL.33.000156','article','A',None),
('foroosh2002phase','10.1109/83.988953','article','A',None),
('farneback2003polynomial','10.1007/3-540-45103-X_50','inproceedings','A',None),
('deshpande1999maxmedian','10.1117/12.364049','inproceedings','B',None),
('chen2014lcm','10.1109/TGRS.2013.2242477','article','B',None),
('dai1998misregistration','10.1109/36.718860','article','B',None),
('bovolo2009registration','10.1109/TGRS.2009.2017014','article','A',None),
('bruzzone2000difference','10.1109/36.843009','article','A',None),
]
def fn(d):
    for f in os.listdir(CR):
        if f.lower()==d.replace('/','_').lower()+'.json': return CR+f
    return None
def tex(s):
    s=re.sub(r'<[^>]+>','',html.unescape(s)).strip()
    s=s.replace('&','\\&').replace('%','\\%').replace('_','\\_')
    return s
out=[]
for key,doi,typ,grade,yo in entries:
    r=json.load(open(fn(doi)))
    title=tex(r['title'][0])
    au=' and '.join(f"{tex(a.get('family',''))}, {tex(a.get('given',''))}".strip(', ') if a.get('given') else tex(a.get('family',a.get('name',''))) for a in r.get('author',[]))
    # fix Matsuyama crossref artifact
    au=au.replace('Nonmembers, Yasuo Nakagawa','Nakagawa, Yasuo').replace('MAEDA, Shunji','Maeda, Shunji').replace('SAKAI, Kaoru','Sakai, Kaoru').replace('URANO, Takahiro','Urano, Takahiro')
    dp=(r.get('published-print') or r.get('published-online') or r.get('issued'))['date-parts'][0]
    year=yo or dp[0]
    ct=tex((r.get('container-title') or [''])[0])
    f=[f"  title = {{{{{title}}}}}",f"  author = {{{au}}}",f"  year = {{{year}}}"]
    f.append(f"  {'journal' if typ=='article' else 'booktitle'} = {{{ct}}}")
    if r.get('volume'): f.append(f"  volume = {{{r['volume']}}}")
    if r.get('issue'): f.append(f"  number = {{{r['issue']}}}")
    if r.get('page'): f.append(f"  pages = {{{r['page'].replace('-','--')}}}")
    if key=='farneback2003polynomial': f.append("  series = {Lecture Notes in Computer Science, Image Analysis (SCIA 2003)}")
    if key=='matsuyama1990precise': f.append("  annote = {Crossref 作者字段把第四作者记为 'Nonmembers Yasuo Nakagawa,'，此处按题录更正为 Nakagawa, Yasuo}")
    f.append(f"  doi = {{{r['DOI']}}}")
    f.append(f"  note = {{R-001 S2 证据等级 {grade}{'（锚点，S1 已读全文）' if key=='zontak2010defect' else ''}}}")
    out.append(f"@{typ}{{{key},\n"+",\n".join(f)+"\n}\n")
pat=[
("@misc{kla2018us10043265b2,\n  title = {{System, method and computer program product for identifying fabricated component defects using a local adaptive threshold}},\n  author = {Huang, Tong and Jiang, Xuguang and Zhang, Yong},\n  year = {2018},\n  howpublished = {US Patent US10043265B2, granted 2018-08-07, assignee KLA Tencor Corp},\n  number = {US10043265B2},\n  url = {https://patents.google.com/patent/US10043265B2/en},\n  note = {R-001 S2 证据等级 A（说明书正文及 Table 1--3 已读）}\n}\n"),
("@misc{amat2023us11688055b2,\n  title = {{Methods and systems for analysis of wafer scan data}},\n  author = {Shwartz, Guy and Almog, Ido},\n  year = {2023},\n  howpublished = {US Patent US11688055B2, granted 2023-06-27, assignee Applied Materials Israel Ltd.},\n  number = {US11688055B2},\n  url = {https://patents.google.com/patent/US11688055B2/en},\n  note = {R-001 S2 证据等级 A（说明书相关段落已读，未通读权利要求）}\n}\n"),
]
hdr="% R-001 S2 refs.bib  v1.0  2026-11-29 (UTC+8)\n% 只收 Crossref 已查到 DOI 的文献和 Google Patents 已查到号码的专利。\n% 书目字段由 Crossref 元数据生成；证据等级定义见 routes.md。\n\n"
open('/workspace/wafer-tiny-defect-research/research/R-001/refs.bib','w').write(hdr+"\n".join(out)+"\n"+"\n".join(pat))
print(len(out),'+',len(pat))
