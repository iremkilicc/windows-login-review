"""Build native and training dashboards; no runtime Python is shipped."""
import json
from pathlib import Path
import xml.etree.ElementTree as ET

ROOT=Path(__file__).resolve().parents[1]
VIEWS=ROOT/'soc_login_review/default/data/ui/views'
NORMALIZE='''| eval event_id=tonumber(coalesce(EventCode,EventID)), account=coalesce(nullif(nullif(trim(TargetUserName),""),"-"),nullif(nullif(trim(Target_User_Name),""),"-"),"bilinmiyor"), src_ip=coalesce(nullif(nullif(trim(IpAddress),""),"-"),nullif(nullif(trim(Source_Network_Address),""),"-"),"bilinmiyor"), device=coalesce(nullif(trim(extracted_host),""),host,"bilinmiyor"), logon_type=tostring(coalesce(LogonType,Logon_Type,"bilinmiyor"))
| eval sonuc=if(event_id=4624,"Başarılı","Başarısız"), giris_turu=case(logon_type="2","Yerel etkileşimli",logon_type="3","Ağ",logon_type="4","Toplu görev",logon_type="5","Hizmet",logon_type="7","Kilit açma",logon_type="8","Ağ / cleartext türü",logon_type="9","Yeni kimlik bilgileri",logon_type="10","Uzak etkileşimli / RDP",logon_type="11","Önbellekli etkileşimli",true(),"Diğer / bilinmiyor")
| search account=$account_filter|s$ src_ip=$ip_filter|s$'''
TRAINING='''| eval indexed_time=_time, parsed_time=strptime(replace(timestamp,"Z$","+0000"),"%Y-%m-%dT%H:%M:%S%z"), time_parse_failed=if(isnull(parsed_time),1,0)
| eval _time=coalesce(parsed_time,indexed_time)
| eval requested_start=$period.earliest|s$, requested_end=$period.latest|s$
| eval range_start=case(requested_start="",0,isnum(requested_start),tonumber(requested_start),true(),relative_time(now(),requested_start)), range_end=case(requested_end="",relative_time(now(),"+10y"),requested_end="now",now(),isnum(requested_end),tonumber(requested_end),true(),relative_time(now(),requested_end))
| where isnotnull(_time) AND _time>=range_start AND _time<range_end'''
BASE='index=$log_index|s$ (EventCode=4624 OR EventCode=4625 OR EventID=4624 OR EventID=4625)'
SEQUENCE='''| where account!="bilinmiyor" AND src_ip!="bilinmiyor" AND src_ip!="-" AND time_parse_failed=0
| sort 0 _time -event_id
| streamstats time_window=10m count(eval(event_id=4625)) as onceki_hatalar min(eval(if(event_id=4625,_time,null()))) as ilk_deneme max(eval(if(event_id=4625,_time,null()))) as son_hata by device account src_ip
| eval sure_saniye=round(_time-ilk_deneme,0)
| where event_id=4624 AND onceki_hatalar>=tonumber($failure_threshold|s$) AND son_hata<_time AND sure_saniye>0 AND sure_saniye<=600
| eval gerekce="Başarıdan önceki 10 dakikada ".onceki_hatalar." hata; ilk hatadan başarıya ".sure_saniye." saniye."
| sort 100 - _time'''
FAILED_PATTERN='| where event_id=4625 AND time_parse_failed=0 AND src_ip!="bilinmiyor" AND src_ip!="-" AND account!="bilinmiyor" | bin _time span=5m'
LOGON_LABEL='| eval giris_turu=if(logon_type="bilinmiyor",giris_turu,giris_turu." (".logon_type.")")'
TIME_FORMAT='%Y-%m-%d %H:%M:%S'
ORANGE,RED,GREEN='#F1813F','#DC4E41','#53A051'
BOTH=('account','src_ip')
LIMITS=['Bulgular inceleme adayıdır; doğrulanmış saldırı değildir. Hesap sahibini, kaynak cihazı ve hata nedenini doğrulayın. Eşik değişiklikleri sonuçları değiştirir.',
        'Tablolar en fazla 100 satır gösterir; sayaçlar tüm eşleşmeleri sayar. Seçili zaman aralığının başlangıcı önceki hataları kesebilir; incelemede aralığı genişletin.',
        'Büyük veride sort/streamstats sınırları değerlendirilmelidir. Uygulama otomatik engelleme, veri toplama veya dış servise gönderim yapmaz. Gerçek veri ekranı kayıtlı _time değerini kullanır.']
TRAINING_NOTE='Yalnızca küçük eğitim indexi: yanlış indekslenmiş zamanı telafi etmek için geniş dispatch taraması yapılır. Kalıcı kayıtlar değiştirilmez. Gerçek ortamda ingest zaman ayarını düzeltin.'
SEQUENCE_LIMIT='Hata sonrası başarı: arada başka başarılı girişler olabilir; aynı saniyedeki olayların sırası belirsizdir.'
# Layout only: spacing, type size and narrow-screen wrapping. Colours, searches and links are untouched.
# The rules live in an HTML panel; if Splunk strips the style block, the views still work in Splunk's default look.
# No "<", ">" or "&": Splunk inserts the panel as HTML, where an escaped character inside <style> would break the rule.
CSS='''
body{min-width:0}
.dashboard-body{padding:10px 16px 16px}
.dashboard-header{margin:0 0 6px;padding-top:2px}
.dashboard-header .description{margin:2px 0 0;max-width:1100px;font-size:13px;line-height:18px;color:#5c6773}
.fieldset{display:flex;flex-wrap:wrap;align-items:flex-start;gap:4px 10px;margin:0 0 6px}
.fieldset::before,.fieldset::after{display:none}
.fieldset .input{width:165px;margin:0}
.fieldset .input label{margin-bottom:2px;font-size:12px;line-height:16px;color:#5c6773}
.fieldset .splunk-dropdown div:not(.modal),.fieldset .splunk-dropdown button{max-width:100%}
.fieldset .form-submit{padding-top:18px;margin:0}
.fieldset .hide-global-filters{margin:26px 0 0 2px;line-height:16px}
.dashboard-panel{margin:0 6px 6px 0}
.dashboard-panel .panel-title{padding:8px 12px 2px;font-size:14px;line-height:18px;font-weight:600}
.dashboard-element.html p,.dashboard-element.html li{font-size:12px;line-height:17px;color:#5c6773}
.dashboard-element.html p{margin:0 0 6px}
.dashboard-element table th,.dashboard-element table td{padding:4px 8px;font-size:13px;line-height:18px}
.dashboard-element table td:nth-child(-n+4){white-space:nowrap}
#ozet td{font-size:20px;line-height:26px;font-weight:600}
#olaylar td:nth-child(9){min-width:180px;font-size:12px;word-break:break-all}
@media (max-width:1100px){#sayaclar{flex-wrap:wrap}#sayaclar .dashboard-cell{flex:0 0 50% !important;width:50% !important}}
@media (max-width:900px){.fieldset .hide-global-filters{flex-basis:100%;margin:0 0 0 2px}.dashboard-element table th,.dashboard-element table td{padding:3px 6px;font-size:12px;line-height:16px}.dashboard-element table td:nth-child(-n+4){white-space:normal}.dashboard-element table td:first-child{min-width:80px}}
@media (max-width:760px){.dashboard-row{flex-wrap:wrap}.dashboard-row .dashboard-cell{flex:0 0 100% !important;width:100% !important}.fieldset .input{width:200px}.fieldset .form-submit{flex-basis:100%;padding-top:0}}
'''

def present(columns,keep=()):
    """Readable labels for display. Technical drilldown fields stay in the results, hidden by <fields>."""
    lines=[];shown=[]
    for field,label in columns:
        if field=='_time':
            lines.append(f'| eval zaman_goster=strftime(_time,"{TIME_FORMAT}")');shown.append(('zaman_goster',label))
        elif field in keep:
            lines.append(f'| eval {field}_goster={field}');shown.append((field+'_goster',label))
        else:shown.append((field,label))
    lines.append('| table '+' '.join([f for f,_ in shown]+list(keep)))
    lines.append('| rename '+', '.join(f'{f} as "{l}"' for f,l in shown))
    return '\n'.join(lines)

def panel(title,kind,tail,click=None,note=None,columns=None,keep=(),labels=None,**extra):
    if columns:
        tail=tail+'\n'+present(columns,keep);labels=[label for _,label in columns]
    return dict(title=title,kind=kind,tail=tail,click=click,note=note,labels=labels,**extra)

def overview_rows(lab):
    health=[('eksik_hesap','Hesap alanı boş'),('eksik_ip','IP alanı boş')]+([('ayrismayan_zaman','Zamanı okunamayan')] if lab else [])
    health_query=('| stats count(eval(account="bilinmiyor")) as eksik_hesap count(eval(src_ip="bilinmiyor" OR src_ip="-")) as eksik_ip'
                  # count(eval()) returns 0 on an empty result; sum() would leave the cell blank.
                  +(' count(eval(time_parse_failed=1)) as ayrismayan_zaman' if lab else '')
                  +'\n| rename '+', '.join(f'{f} as "{l}"' for f,l in health))
    health_note='Boş alanlı kayıtlar sayaçlarda var, bulgu tablolarında yok.'+(' Zamanı okunamayanlar zaman tespitlerine girmez.' if lab else '')
    return [
        # Counters are short cards; the health note is one line so the row is not stretched.
        [panel('Toplam giriş olayı','single','| stats count as toplam',under='4624 + 4625 · seçili aralık'),
         panel('Başarılı giriş','single','| stats count(eval(event_id=4624)) as basarili',under='Olay kodu 4624'),
         panel('Başarısız giriş','single','| stats count(eval(event_id=4625)) as basarisiz',under='Olay kodu 4625',alert=True),
         panel('Veri sağlığı','table',health_query,note=health_note,labels=[l for _,l in health],threshold=True)],
        [panel('Önce bakın · hatalardan sonra başarılı giriş','table',SEQUENCE,'both',
               'Aynı cihaz, hesap ve IP için başarılı girişten önceki 10 dakikada en az hata eşiği kadar başarısız giriş. '
               'Parola denemesi olabilir; yazım hatası, eski kayıtlı parola veya izinli test de olabilir. Satıra tıklayınca kanıt ekranı açılır.',
               [('_time','Başarılı giriş zamanı'),('device','Cihaz'),('account','Hesap'),('src_ip','Kaynak IP'),('onceki_hatalar','Önceki hata'),('sure_saniye','İlk hatadan başarıya (sn)'),('gerekce','Gerekçe')],BOTH,heat='Önceki hata')],
        # The two five-minute findings get full-width rows: side by side, the long account lists left a tall empty panel.
        [panel('5 dakikada yoğun başarısız giriş','table',
               FAILED_PATTERN+' | stats count as deneme by _time device account src_ip | where deneme>=tonumber($failure_threshold|s$) | eval gerekce="Aynı cihaz, hesap ve IP için 5 dakikalık dilimde ".deneme." hata." | sort 100 - deneme','both',
               'Aynı cihaz, hesap ve IP için sabit 5 dakikalık dilimde en az hata eşiği kadar başarısız giriş. Dilim sınırına bölünen veya yavaş yayılan denemeler görünmeyebilir.',
               [('_time','5 dk dilim başlangıcı'),('device','Cihaz'),('account','Hesap'),('src_ip','Kaynak IP'),('deneme','Hata sayısı'),('gerekce','Gerekçe')],BOTH,heat='Hata sayısı')],
        # mvjoin only changes how the full account list is shown (one wrapped line instead of one line per account).
        [panel('5 dakikada birden çok hesabı deneyen IP','table',
               FAILED_PATTERN+' | stats count as deneme dc(account) as hesap_sayisi values(account) as hesaplar by _time src_ip | where hesap_sayisi>=tonumber($account_threshold|s$) | eval hesaplar=mvjoin(hesaplar,", ") | eval gerekce="Aynı 5 dakikalık dilimde ".hesap_sayisi." farklı hesap için ".deneme." hata." | sort 100 - hesap_sayisi','ip',
               'Tek IP aynı 5 dakikalık dilimde en az seçili sayıda farklı hesapta başarısız giriş üretmiş. Parola püskürtme ile uyumlu olabilir; aynı parolanın denendiği bu kayıtlardan anlaşılamaz.',
               [('_time','5 dk dilim başlangıcı'),('src_ip','Kaynak IP'),('hesap_sayisi','Farklı hesap'),('deneme','Hata sayısı'),('hesaplar','Denenen hesaplar'),('gerekce','Gerekçe')],('src_ip',),heat='Farklı hesap')],
        # cont=true fills hours without events between the first and last event; fillnull makes them 0,
        # so the line drops to zero instead of joining distant hours with a straight slope.
        [panel('Saatlik başarılı ve başarısız girişler','chart','| where time_parse_failed=0 | timechart span=1h fixedrange=false cont=true count by sonuc | fillnull value=0',
               note='Saat başına giriş sayısı. Kayıt olmayan saatler 0 çizilir; bu, log toplama kesintisi de olabilir.')],
        [panel("Kaynak IP'ye göre başarısız girişler",'table','| where event_id=4625 | stats count as deneme dc(eval(if(account!="bilinmiyor",account,null()))) as hesap_sayisi by src_ip | sort 100 - deneme','ip',
               "IP'ye tıklayın: o kaynaktan gelen tüm kayıtlar kanıt ekranında açılır. \"bilinmiyor\" IP alanı boş kayıtlardır.",
               [('src_ip','Kaynak IP'),('deneme','Başarısız deneme'),('hesap_sayisi','Farklı hesap')],('src_ip',),heat='Başarısız deneme'),
         panel('Hesaba göre başarısız girişler','table','| where event_id=4625 | stats count as deneme dc(eval(if(src_ip!="bilinmiyor" AND src_ip!="-",src_ip,null()))) as ip_sayisi by account | sort 100 - deneme','account',
               'Hesaba tıklayın: o hesabın tüm kayıtları kanıt ekranında açılır. "bilinmiyor" hesap alanı boş kayıtlardır.',
               [('account','Hesap'),('deneme','Başarısız deneme'),('ip_sayisi','Farklı kaynak IP')],('account',),heat='Başarısız deneme')],
        [panel('En yeni 100 olay','table','| sort 100 - _time\n'+LOGON_LABEL,'both',
               'Filtreye uyan en yeni 100 olay. Satıra tıklayınca aynı hesap ve kaynak IP için kanıt ekranı açılır.',
               [('_time','Zaman'),('device','Cihaz'),('sonuc','Sonuç'),('event_id','Olay kodu'),('account','Hesap'),('src_ip','Kaynak IP'),('giris_turu','Giriş türü')],BOTH,outcome=True)]]

def sub(parent,tag,text=None,**attrs):
    e=ET.SubElement(parent,tag,**attrs)
    if text is not None:e.text=text
    return e

def base(lab):
    return BASE+'\n'+(TRAINING if lab else '| eval time_parse_failed=0')+'\n'+NORMALIZE

def search(parent,query,lab):
    s=sub(parent,'search');sub(s,'query',query)
    sub(s,'earliest','0' if lab else '$period.earliest$')
    sub(s,'latest','+10y' if lab else '$period.latest$')
    return s

def inputs(form,lab,detail=False):
    fs=sub(form,'fieldset',submitButton='true',autoRun='false')
    for token,label,value in [('log_index','Index adı','soc_login_lab' if lab else 'windows_security'),('account_filter','Hesap (tümü: *)','*'),('ip_filter','Kaynak IP (tümü: *)','*')]:
        e=sub(fs,'input',type='text',token=token);sub(e,'label',label);sub(e,'default',value)
    if not detail:
        for token,label,values,default in [('failure_threshold','Hata eşiği',[5,10,20,30,50],'5'),('account_threshold','Farklı hesap eşiği',[3,5,10,20],'3')]:
            e=sub(fs,'input',type='dropdown',token=token);sub(e,'label',label)
            for val in values:sub(e,'choice',str(val),value=str(val))
            sub(e,'default',default)
    e=sub(fs,'input',type='time',token='period');sub(e,'label','Zaman aralığı');d=sub(e,'default')
    sub(d,'earliest','0' if lab else '-24h@h');sub(d,'latest','' if lab else 'now')

def drilldown(visual,kind,lab):
    sub(visual,'option','row',name='drilldown')
    d=sub(visual,'drilldown')
    target='training_investigation' if lab else 'login_investigation'
    # URL filtering escapes row values; no JavaScript or external navigation.
    url=target+'?form.log_index=$log_index|u$&form.account_filter='+('$row.account|u$' if kind in ('both','account') else '*')+'&form.ip_filter='+('$row.src_ip|u$' if kind in ('both','ip') else '*')+'&form.period.earliest=$period.earliest|u$&form.period.latest=$period.latest|u$'
    sub(d,'link',url)

def color(visual,field,palette_type,palette,scale=None,**palette_attrs):
    f=sub(visual,'format',type='color',field=field)
    sub(f,'colorPalette',palette,type=palette_type,**palette_attrs)
    if scale:sub(f,'scale',scale[1],type=scale[0])

def render(row,spec,lab):
    p=sub(row,'panel',**({'id':spec['pid']} if spec.get('pid') else {}));sub(p,'title',spec['title'])
    if spec.get('note'):sub(sub(p,'html'),'p',spec['note'])
    v=sub(p,spec['kind']);search(v,base(lab)+'\n'+spec['tail'],lab)
    if spec['kind']=='single':
        # 80 px keeps the number readable while the card no longer leaves a large empty band.
        options=[('drilldown','none'),('height','80'),('underLabel',spec['under']),('numberPrecision','0'),('useThousandSeparators','1')]
        if spec.get('alert'):
            # Zero failures stays green; any failure count is shown in orange for review, not as a verdict.
            options+=[('useColors','1'),('colorBy','value'),('colorMode','none'),('rangeValues','[0]'),('rangeColors','["0x53A051","0xF1813F"]')]
        for name,value in options:sub(v,'option',value,name=name)
    elif spec['kind']=='chart':
        for name,value in [('charting.chart','line'),('height','230'),('charting.fieldColors','{"Başarılı": 0x53A051, "Başarısız": 0xF1813F}'),
                           ('charting.axisTitleX.visibility','collapsed'),('charting.axisTitleY.text','Olay sayısı'),('charting.legend.placement','bottom')]:
            sub(v,'option',value,name=name)
    else:
        sub(v,'option',str(spec.get('count',10)),name='count')
        if spec.get('wrap'):sub(v,'option','true',name='wrap')
        if spec.get('labels'):sub(v,'fields',json.dumps(spec['labels'],ensure_ascii=False))
        if spec.get('heat'):color(v,spec['heat'],'minMidMax',None,('minMidMax',None),minColor='#FFFFFF',maxColor=ORANGE)
        if spec.get('outcome'):color(v,'Sonuç','map','{"Başarısız":'+RED+',"Başarılı":'+GREEN+'}')
        if spec.get('threshold'):
            for label in spec['labels']:color(v,label,'list',f'[{GREEN},{ORANGE}]',('threshold','1'))
    if spec.get('click'):drilldown(v,spec['click'],lab)

def write(form,name):
    ET.indent(form,space='  ');ET.ElementTree(form).write(VIEWS/(name+'.xml'),encoding='utf-8',xml_declaration=True)

def overview(lab):
    f=ET.Element('form',version='1.1',theme='light')
    sub(f,'label','Eğitim · Windows Giriş İnceleme' if lab else 'Windows Giriş İnceleme')
    sub(f,'description',"Kurgusal eğitim CSV'si: zaman, kayıttaki UTC timestamp alanından hesaplanır; gerçek loglar için ana ekranı kullanın. Filtreleri seçip Submit'e basın; satıra tıklayınca kanıt ekranı açılır." if lab
        else "Windows 4624/4625 girişleri. Index ve zaman aralığını seçip Submit'e basın; satıra tıklayınca kanıt ekranı açılır. Bulgular inceleme adayıdır, saldırı kanıtı değildir.")
    inputs(f,lab)
    for i,specs in enumerate(overview_rows(lab)):
        row=sub(f,'row',**({'id':'sayaclar'} if i==0 else {}))
        for spec in specs:render(row,spec,lab)
    p=sub(sub(f,'row'),'panel');sub(p,'title','Sınırlar ve yorum');html=sub(p,'html')
    for text in LIMITS+[SEQUENCE_LIMIT]:sub(html,'p',text)
    if lab:sub(html,'p',TRAINING_NOTE)
    sub(html,'style',CSS)
    write(f,'training_overview' if lab else 'login_overview')

def detail(lab):
    f=ET.Element('form',version='1.1',theme='light');sub(f,'label','Eğitim · Kanıt İnceleme' if lab else 'Kanıt İnceleme')
    # Splunk runs searches at once when the address already carries form values (as evidence links do).
    sub(f,'description',"Seçili hesap ve/veya kaynak IP için kayıtlar. Bağlantıyla açıldığında sonuçlar hemen yüklenir; filtreyi değiştirirseniz Submit'e basın. Birden fazla hedef cihaz olabilir; Cihaz sütununa bakın.")
    inputs(f,lab,detail=True)
    summary=[('toplam','Toplam olay'),('basarili','Başarılı (4624)'),('basarisiz','Başarısız (4625)'),('cihaz_sayisi','Hedef cihaz')]
    specs=[panel('Sonuç özeti','table','| stats count as toplam count(eval(event_id=4624)) as basarili count(eval(event_id=4625)) as basarisiz dc(device) as cihaz_sayisi\n| rename '+', '.join(f'{f} as "{l}"' for f,l in summary),
                 note='Seçili filtre ve zaman aralığındaki tüm eşleşmeler sayılır; 200 sınırı yalnızca aşağıdaki olay listesine uygulanır.',labels=[l for _,l in summary],pid='ozet'),
           panel('Olaylar · eskiden yeniye (en yeni 200)','table','| eval failure_reason=coalesce(FailureReason,Failure_Reason,Status,"bilinmiyor")\n| sort 200 - _time\n| sort 0 _time\n'+LOGON_LABEL,
                 note='Seçili aralıktaki en yeni 200 olay eskiden yeniye sıralanır. Ham kayıt kaynaktaki orijinal metindir. CSV için panelin Export düğmesini kullanın.',
                 columns=[('_time','Zaman'),('device','Cihaz'),('account','Hesap'),('src_ip','Kaynak IP'),('sonuc','Sonuç'),('event_id','Olay kodu'),('giris_turu','Giriş türü'),('failure_reason','Hata nedeni'),('_raw','Ham kayıt')],
                 outcome=True,count=20,wrap=True,pid='olaylar')]
    for spec in specs:render(sub(f,'row'),spec,lab)
    p=sub(sub(f,'row'),'panel');sub(p,'title','İnceleme sırası');h=sub(p,'html');ol=sub(h,'ol')
    for text in ['Kaynak beklenen bir cihaz veya servis mi?','Hesap sahibi bu girişi yaptı mı?','Giriş türü ve hata nedeni ne söylüyor?','Başarıdan sonra ilgili süreç veya ağ kayıtlarında ek bulgu var mı?']:sub(ol,'li',text)
    sub(h,'p','Dışa aktarılan tablo bir kanıt listesidir; otomatik olay kararı değildir.')
    sub(h,'style',CSS)
    write(f,'training_investigation' if lab else 'login_investigation')

for lab in (False,True):overview(lab);detail(lab)
nav=ET.Element('nav');sub(nav,'view',name='login_overview',default='true');sub(nav,'view',name='training_overview');sub(nav,'view',name='login_investigation')
ET.indent(nav,space='  ');ET.ElementTree(nav).write(ROOT/'soc_login_review/default/data/ui/nav/default.xml',encoding='utf-8',xml_declaration=True)
queries=ROOT/'searches';queries.mkdir(exist_ok=True)
for old in queries.glob('*.spl'):old.unlink()
for i,spec in enumerate([spec for row in overview_rows(True) for spec in row],1):
    text=(base(True)+'\n'+spec['tail']).replace('$log_index|s$','"soc_login_lab"').replace('$account_filter|s$','"*"').replace('$ip_filter|s$','"*"').replace('$period.earliest|s$','"0"').replace('$period.latest|s$','""').replace('$failure_threshold|s$','"5"').replace('$account_threshold|s$','"3"')
    (queries/f'{i:02d}.spl').write_text(text.replace('index="soc_login_lab"','index="soc_login_lab" earliest=0 latest=+10y',1)+'\n',encoding='utf-8')
print('Built native/training overview and evidence views (4 dashboards).')
