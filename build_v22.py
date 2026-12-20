# build_v22.py — بيان المحطات 22: مبنى من الأوفلاين 21 (v20 + الجسر) + هوية برنامج الصيانة + خطوات (المبيعات → الإيداع → المياه → التقرير)
# الفنى يأتى من برنامج الصيانة ويُخفى؛ لو مفيش بيان صيانة يظهر كخطوة «الفنى (يدوى)». المعايرة والتراخيص مخفيتان.
import pathlib, sys, subprocess
here = pathlib.Path(__file__).parent
v21 = pathlib.Path('/home/claude/offline_v21')
# نبنى v21 أولاً من v20 (الجسر) ثم نضيف عليه
subprocess.run([sys.executable, str(v21/'build_v21.py'), '/home/claude/offline_v20'], check=True)
html = (v21/'index.html').read_text(encoding='utf-8')
sw = (v21/'sw.js').read_text(encoding='utf-8')
assert 'الإصدار 21' in html and 'canal-app-v28' in sw
html = html.replace('الإصدار 21 · ✈️ أوفلاين', 'الإصدار 22 · ✈️ أوفلاين')
sw = sw.replace('canal-app-v28', 'canal-app-v29')
html = html.replace('<title>', '<title>بيان المحطات — ', 1) if '<title>' in html else html
html = html.replace('آلة حاسبة أوفلاين لمتابعة أداء ضواغط ومحطات القناة', 'بيان المحطات اليومى').replace('إدخال بيانات اليوم — المبيعات والكهرباء','المبيعات والإيداع والمياه — والفنى من برنامج الصيانة')

SKIN_CSS = r"""
/* ═══════════ هوية برنامج الصيانة (الإصدار 22) ═══════════ */
:root{--blue-dark:#0369A1;--blue-mid:#0369A1;--blue-light:#0284C7;--blue-pale:#E0F2FE;--border:#64748B;--radius:16px;--gray-pale:#F1F4F7;--gray-dark:#0B1F2A;--gray-mid:#334155;--gray-light:#64748B}
body{background:#F1F4F7!important;color:#0B1F2A;font-weight:800!important;font-size:14.5px}
.app-header{background:#fff!important;box-shadow:0 1px 0 #CBD5E1!important;padding:8px 14px!important}
.app-header .title{color:#0B1F2A!important;font-weight:900!important;font-size:16px!important}
.app-header .credit-badge{background:#E0F2FE!important;color:#0369A1!important;border:0!important}
.app-header .header-date{color:#475569!important}
.station-bar{background:#fff!important;color:#0B1F2A!important;border:2px solid #CBD5E1;border-radius:18px!important}
.station-bar .s-label{color:#475569!important}.station-bar .s-val{color:#0B1F2A!important;font-weight:900}
.login-card{border-radius:22px!important;border:2px solid #CBD5E1!important;box-shadow:0 2px 6px rgba(0,0,0,.06)}
.section-card{border-radius:18px!important;border:2px solid #CBD5E1!important;border-right-width:2px!important;box-shadow:0 1px 2px rgba(11,31,42,.06)!important;margin-bottom:12px!important}
.section-head{background:#fff!important;color:#0B1F2A!important;border-bottom:1.5px solid #E2E8F0!important;font-size:15px!important;font-weight:900!important;padding:12px 14px 8px!important}
.section-body{background:#fff!important}
.section-card .dot{background:#0369A1!important}
.sec-sales-top .section-head,.sec-sales .section-head,.sec-water .section-head{color:#C2410C!important}
.sec-sales-top .dot,.sec-sales .dot,.sec-water .dot{background:#C2410C!important}
.form-group label{color:#334155!important;font-weight:800!important;font-size:12.5px!important}
.form-control,.dual-input input,select.form-control,textarea.form-control{border:2px solid #64748B!important;border-radius:12px!important;font-weight:800!important;color:#0B1F2A!important;padding:9px 11px!important;font-size:14px!important}
.form-control:focus{border-color:#0369A1!important;box-shadow:0 0 0 3px rgba(3,105,161,.15)!important}
.form-control[readonly]{border-color:#CBD5E1!important;background:#E0F2FE!important;color:#0369A1!important}
.bridged{background:#ECFDF5!important;border-color:#059669!important}
.toggle-btn,.comp-btn{border:2px solid #64748B!important;border-radius:12px!important;font-weight:800!important;box-shadow:0 2px 0 #CBD5E1}
.toggle-btn.active,.comp-btn.active{background:#0369A1!important;color:#fff!important;border-color:#0369A1!important;box-shadow:0 2px 0 #075985}
.btn-submit,#report-copy-btn,button.btn3d{background:linear-gradient(180deg,#0284C7,#0369A1)!important;color:#fff!important;border:0!important;border-radius:14px!important;font-weight:900!important;box-shadow:0 3px 0 #075985,0 4px 10px rgba(3,105,161,.25)!important;transition:transform .05s}
.btn-submit:active,button.btn3d:active{transform:translateY(2px);box-shadow:0 1px 0 #075985!important}
#report-copy-btn{background:linear-gradient(180deg,#34D399,#25D366)!important;box-shadow:0 3px 0 #128C7E,0 4px 10px rgba(37,211,102,.3)!important}
#sup-hub > div[onclick]{background:#fff!important;color:#0B1F2A!important;border-radius:18px!important;border:2px solid #CBD5E1!important;border-right:8px solid #0369A1!important;box-shadow:0 1px 2px rgba(11,31,42,.06)!important}
#sup-hub > div[onclick] *{color:#0B1F2A!important;opacity:1!important}
#sup-hub > div[onclick="openSupSection('fire')"]{border-right-color:#B91C1C!important}
#sup-hub > div[onclick="openSupSection('holding')"]{border-right-color:#7C3AED!important}
#sup-hub > div[onclick="openSupSection('tadamon')"],#sup-hub > div[onclick="openSupSection('mycharts')"]{border-right-color:#0EA5E9!important}
#sup-hub > div[onclick="openSupSection('calib')"],#sup-hub > div[onclick="openSupSection('license')"],.sup-tab[data-tab="calib"],.sup-tab[data-tab="license"]{display:none!important}
.sup-tab{border:2px solid #CBD5E1!important;border-radius:12px!important;font-weight:900!important}
.sup-tab.active{background:#0369A1!important;color:#fff!important;border-color:#0369A1!important}
#dsub-main,#dsub-read{border:2px solid #64748B!important;border-radius:12px!important}
/* الخطوات */
.v22-steps{display:flex;flex-wrap:wrap;gap:4px;background:#E2E8F0;border-radius:14px;padding:4px;margin:4px 0 12px}
.v22-steps button{flex:1 1 22%;border:0;background:transparent;border-radius:11px;padding:8px 4px;font-family:Cairo;font-weight:900;font-size:12.5px;color:#475569;cursor:pointer;white-space:nowrap}
.v22-steps button.on{background:#fff;color:#0369A1;box-shadow:0 1px 2px rgba(0,0,0,.08)}
.v22-steps button.money{color:#C2410C}.v22-steps button.money.on{background:#C2410C;color:#fff}
.v22-steps button.tech{color:#7C3AED}.v22-steps button.tech.on{background:#7C3AED;color:#fff}
.v22-step{display:none}.v22-step.on{display:block}
.v22-next{display:block;width:100%;margin:6px 0 14px;padding:12px;border:0;border-radius:14px;font-family:Cairo;font-weight:900;font-size:15px;color:#fff;background:linear-gradient(180deg,#0284C7,#0369A1);box-shadow:0 3px 0 #075985,0 4px 10px rgba(3,105,161,.25);cursor:pointer}
.v22-next:active{transform:translateY(2px);box-shadow:0 1px 0 #075985}
.v22-tech-summary .row{display:flex;flex-direction:column;gap:2px;padding:7px 0;border-bottom:1px dashed #E2E8F0;font-size:13px}.v22-tech-summary .row span{color:#334155}
.v22-tech-summary .row:last-child{border-bottom:0}
.v22-footer{text-align:center;color:#0B1F2A;font-size:16px;font-weight:900;padding:14px 10px 10px;margin-top:10px;border-top:2px solid #CBD5E1;letter-spacing:.2px}
.station-bar{display:grid!important;grid-template-columns:1fr 1fr!important;gap:4px 14px!important;padding:10px 14px!important;margin-bottom:10px!important}
.station-bar .s-label{font-size:11px!important}.station-bar .s-val{font-size:14px!important}
.app-header .header-main{flex-wrap:nowrap!important;align-items:center!important}
.app-header .title{font-size:15px!important}
.container{padding-top:8px!important}
.back-hub-btn{padding:7px 14px!important;font-size:13px!important;margin:0 0 8px!important;display:inline-block}
.section-body{padding:10px 12px!important}.form-group{margin-bottom:8px!important}
.form-grid{display:grid!important;grid-template-columns:1fr 1fr!important;gap:8px!important}
.v22-steps button{font-size:12px;padding:7px 2px}
#daily-readings{margin-top:8px}
#bridge-hint{border-width:2px!important}
.back-hub-btn{background:#fff!important;color:#0369A1!important;border:2px solid #0369A1!important;border-radius:12px!important;font-weight:900!important;box-shadow:0 2px 0 #BAE6FD!important}
#bridge-banner button{box-shadow:0 2px 0 #6EE7B7}
"""

STEPS_JS = r"""
// ═══════════ خطوات البيان (الإصدار 22) ═══════════
var V22_STEPS=[
  {k:'sales', l:'💰 المبيعات', cls:'money', sel:['.sec-sales-top']},
  {k:'cash',  l:'💵 الإيداع',  cls:'money', sel:['.sec-sales']},
  {k:'water', l:'💧 المياه',   cls:'money', sel:['.sec-water','.sec-notes']},
  {k:'tech',  l:'⚙️ الفنى',    cls:'tech',  sel:['#comp-selector-wrap','#comps-container','.sec-elec','.sec-press','.sec-stop','.sec-safety']},
  {k:'report',l:'📄 التقرير',  cls:'',      sel:[]}
];
var v22Cur='sales', v22HasBridge=false;
function v22Layout(){
  var main=document.getElementById('daily-main'); if(!main || main.getAttribute('data-v22')) return;
  main.setAttribute('data-v22','1');
  var bar=document.createElement('div'); bar.className='v22-steps'; bar.id='v22-steps';
  V22_STEPS.forEach(function(s){ var b=document.createElement('button'); b.type='button'; b.textContent=s.l; b.className=(s.cls||''); b.setAttribute('data-k',s.k); b.onclick=function(){ v22Go(s.k); }; bar.appendChild(b); });
  main.parentNode.insertBefore(bar, main);
  V22_STEPS.forEach(function(s){ var box=document.createElement('div'); box.className='v22-step'; box.id='v22-step-'+s.k; s.sel.forEach(function(q){ document.querySelectorAll(q).forEach(function(el){ if(el.closest('#daily-main')) box.appendChild(el); }); }); main.appendChild(box); });
  // زر التقرير: نفس زر "عرض ملخص الأداء" القديم
  var sub=document.getElementById('submit-btn'); var rep=document.getElementById('v22-step-report');
  var info=document.createElement('div'); info.className='section-card'; info.innerHTML='<div class="section-head"><div class="dot"></div>التقرير</div><div class="section-body"><div id="v22-report-check" style="font-size:13px;color:#475569;margin-bottom:10px"></div></div>';
  rep.appendChild(info); if(sub){ sub.textContent='📄 عرض التقرير ونسخه'; rep.appendChild(sub); }
  // زر القراءات (ضغوط وحرارات) داخل الفنى اليدوى
  var tech=document.getElementById('v22-step-tech'); var rb=document.createElement('button'); rb.type='button'; rb.className='v22-next'; rb.style.background='linear-gradient(180deg,#8B5CF6,#7C3AED)'; rb.style.boxShadow='0 3px 0 #5B21B6'; rb.textContent='🧭 القراءات (ضغوط وحرارات المراحل) — إظهار/إخفاء'; var readEl=document.getElementById('daily-readings'); if(readEl){ tech.appendChild(readEl); readEl.style.display='none'; readEl.querySelectorAll('button').forEach(function(b){ if(/showDailySub\('main'\)/.test(b.getAttribute('onclick')||'')) b.style.display='none'; }); } rb.onclick=function(){ var r=document.getElementById('daily-readings'); if(!r) return; r.style.display=(r.style.display==='none')?'block':'none'; var m=document.getElementById('daily-main'); if(m) m.style.display='block'; }; tech.insertBefore(rb, tech.firstChild);
  var warn=document.createElement('div'); warn.id='v22-tech-warn'; warn.className='section-card'; warn.innerHTML='<div class="section-body" style="background:#FFF7ED!important;color:#9A3412;font-weight:800">⚠ مفيش بيان صيانة لنفس التاريخ من برنامج الصيانة — املا الفنى هنا يدوى، أو اعمل بيان الصيانة الأول وارجع تانى.</div>'; tech.insertBefore(warn, tech.firstChild);
  // أزرار التالى
  V22_STEPS.forEach(function(s,i){ if(s.k==='report') return; var nb=document.createElement('button'); nb.type='button'; nb.className='v22-next'; nb.setAttribute('data-next',s.k); nb.onclick=function(){ v22Go(v22NextOf(s.k)); }; document.getElementById('v22-step-'+s.k).appendChild(nb); });
  // أزرار التابتين القديمة (الأساسى/القراءات) نخفيها
  ['dsub-main','dsub-read'].forEach(function(id){ var el=document.getElementById(id); if(el) el.parentNode.style.display='none'; });
  // التذييل
  if(!document.getElementById('v22-footer')){ var f=document.createElement('div'); f.id='v22-footer'; f.className='v22-footer'; f.textContent='تصميم وتنفيذ : مهندس / محمد أبو النجا'; main.parentNode.appendChild(f); }
  v22Go('sales');
}
function v22Visible(){ return V22_STEPS.filter(function(s){ return s.k!=='tech' || !v22HasBridge; }); }
function v22NextOf(k){ var vis=v22Visible(); var i=vis.map(function(s){return s.k;}).indexOf(k); return vis[Math.min(i+1, vis.length-1)].k; }
function v22Go(k){
  v22Cur=k; var vis=v22Visible();
  document.querySelectorAll('#v22-steps button').forEach(function(b){ var kk=b.getAttribute('data-k'); b.classList.toggle('on', kk===k); b.style.display=(kk==='tech'&&v22HasBridge)?'none':''; });
  document.querySelectorAll('.v22-step').forEach(function(el){ el.classList.toggle('on', el.id==='v22-step-'+k); });
  document.querySelectorAll('.v22-next[data-next]').forEach(function(b){ var nk=v22NextOf(b.getAttribute('data-next')); var s=V22_STEPS.filter(function(x){return x.k===nk;})[0]; b.textContent='التالى ← '+(s?s.l:''); });
  var mainEl=document.getElementById('daily-main'), readEl=document.getElementById('daily-readings'); if(mainEl) mainEl.style.display='block'; if(readEl && !readEl.closest('#v22-step-tech')) readEl.style.display='none';
  if(k==='report') v22ReportCheck();
  window.scrollTo({top:0,behavior:'smooth'});
}
function v22ReportCheck(){
  var el=document.getElementById('v22-report-check'); if(!el) return; var miss=[];
  var g=function(id){ var e=document.getElementById(id); return e?(''+e.value).trim():''; };
  if(!g('f-date')) miss.push('تاريخ البيان');
  if(g('f-sales-int')===''&&g('f-sales')==='') miss.push('المبيعات');
  if(g('f-cash-int')===''&&g('f-cash')==='') miss.push('الإيداع النقدى');
  if(g('f-w-drink')==='') miss.push('مياه الشرب'); if(g('f-w-fire')==='') miss.push('مياه الحريق');
  el.innerHTML=(miss.length?'<div style="background:#FEE2E2;color:#B91C1C;border-radius:12px;padding:8px 12px;margin-bottom:8px">ناقص: '+miss.join(' · ')+'</div>':'<div style="background:#DCFCE7;color:#15803D;border-radius:12px;padding:8px 12px;margin-bottom:8px">كل الخانات المالية مكتملة ✓</div>')+
    (v22HasBridge?'<div style="background:#ECFDF5;color:#065F46;border-radius:12px;padding:8px 12px">الفنى جاى من بيان الصيانة ✓ — هيدخل التقرير زى ما هو.</div>':'<div style="background:#FFF7ED;color:#9A3412;border-radius:12px;padding:8px 12px">مفيش بيان صيانة لليوم ده — الفنى من خطوة «⚙️ الفنى».</div>')+
    '<div style="margin-top:8px;color:#475569">اضغط الزر تحت: هيتعمل فحص للبيانات ويظهر التقرير بنفس النص المعتاد مع زر النسخ.</div>';
}
// ملخص الفنى للاطلاع (يظهر فى خطوة المياه لما يكون فيه جسر)
function v22TechSummary(p){
  var w=document.getElementById('v22-tech-summary'); var water=document.getElementById('v22-step-water'); if(!water) return;
  if(!w){ w=document.createElement('div'); w.id='v22-tech-summary'; w.className='section-card v22-tech-summary'; var nb=water.querySelector('.v22-next'); water.insertBefore(w, nb||null); }
  if(!p){ w.style.display='none'; return; }
  var rows=[]; var dmy=bridgeDmy;
  (p.comps||[]).forEach(function(c,i){ if((p.active||[]).indexOf(i)<0) return; var hm=function(x){ if(x==null) return '—'; var h=Math.floor(x), m=Math.round((x-h)*60); return h+' س '+m+' د'; }; rows.push(['⏱ ضاغط '+(i+1), 'كلية '+hm(c.th)+' · فعلية '+hm(c.tf)+(c.starts!=null?' · Start/Stop '+c.starts:'')]); if(c.oil) rows.push(['🛢️ زيت ضاغط '+(i+1), (c.oil.type||'—')+' · استهلاك '+(c.oil.cons==null?0:c.oil.cons)+' ل · رصيد '+(c.oil.balance==null?'—':c.oil.balance)+' ل']); var m=c.maint||{}; if(m.next||m.remaining!=null) rows.push(['🔧 صيانة ضاغط '+(i+1), (m.next||'')+(m.remaining!=null?' · متبقى '+m.remaining+' س':'')+(m.lube_remaining!=null?' · تشحيم '+m.lube_remaining+' س':'')]); });
  var ea=(p.elec||{}).a||{}; var kwh=(ea.kwh_ind!=null||ea.kwh_com!=null)?((+ea.kwh_ind||0)+(+ea.kwh_com||0)):(+ea.kwh||0); if(kwh) rows.push(['⚡ الكهرباء', kwh+' KWH'+(ea.kvarh!=null?' · '+ea.kvarh+' KVARH':'')]);
  if(p.net_pres!=null) rows.push(['🧭 الضغوط', 'الشبكة '+p.net_pres+' بار'+(((p.comps||[])[0]||{}).plc_pres!=null?' · PLC '+p.comps[0].plc_pres+' بار':'')]);
  if(p.safety&&p.safety.remaining_days!=null) rows.push(['🛡️ فحص الأمان', 'متبقى '+p.safety.remaining_days+' يوم']);
  var st=(p.stops||[]); var oc=st.filter(function(s){return s.equip!=='hose';}).length, oh=(p.hoses&&p.hoses.stopped||[]).length; rows.push(['⚠️ الأعطال', (oc?oc+' توقف ضواغط':'لا توقفات ضواغط')+' · '+(oh?oh+' هوز متوقف':'كل الهوزات شغالة')]);
  w.style.display='block';
  w.innerHTML='<div class="section-head"><div class="dot" style="background:#059669!important"></div>الفنى — جاى من بيان الصيانة <span style="margin-right:auto;font-size:11px;background:#DCFCE7;color:#15803D;border-radius:999px;padding:1px 8px">'+dmy(p.saved_at)+'</span></div><div class="section-body"><div style="font-size:12px;color:#475569;margin-bottom:6px">للاطلاع بس — لو فيه غلط عدّله فى برنامج الصيانة واحفظ ثم اضغط «إعادة الملء».</div>'+rows.map(function(r){ return '<div class="row"><b>'+r[0]+'</b><span>'+r[1]+'</span></div>'; }).join('')+'<button type="button" class="v22-next" style="margin-top:10px;background:linear-gradient(180deg,#34D399,#059669);box-shadow:0 3px 0 #065F46" onclick="bridgeCheck()">↻ إعادة الملء من بيان الصيانة</button><button type="button" class="v22-next" style="background:#fff;color:#0369A1;border:2px solid #0369A1;box-shadow:none" onclick="v22HasBridge=false;v22Go(\'tech\')">عرض/تعديل الفنى يدوى</button></div>';
}
// ربط الجسر بالخطوات
(function(){
  var _bc=bridgeCheck; bridgeCheck=function(){ v22Layout(); var r=_bc.apply(this,arguments); setTimeout(function(){ var dateEl=document.getElementById('f-date'); var p=currentStation?bridgeFor(currentStation.code, dateEl&&dateEl.value):null; v22HasBridge=!!p; v22TechSummary(p); var tw=document.getElementById('v22-tech-warn'); if(tw) tw.style.display=p?'none':'block'; v22Go(v22Cur==='tech'&&p?'water':v22Cur); }, 500); return r; };
  var _lf=loadForm; loadForm=function(){ var r=_lf.apply(this,arguments); setTimeout(v22Layout, 50); return r; };
})();
"""
i = html.rindex('</style>')  # آخر <style> قبل الجسر؟ نضيف قبل </head> كـ style جديد
j = html.index('</head>')
html = html[:j] + '<style>' + SKIN_CSS + '</style>\n' + html[j:]
k = html.rindex('</body>')
html = html[:k] + '<script>' + STEPS_JS + '</script>\n' + html[k:]

html = html.replace('<div style="background:var(--green);border-radius:var(--radius);padding:14px 18px;margin-bottom:14px;text-align:center;color:white">','<div style="background:#fff;border:2px solid #CBD5E1;border-radius:18px;padding:14px 18px;margin-bottom:12px;text-align:center;color:#0369A1">')
html = html.replace('<div style="font-size:15px;font-weight:800">تم إنشاء ملخص الأداء</div>','<div style="font-size:16px;font-weight:900">التقرير جاهز — انسخه وابعته على الواتس</div>')
html = html.replace('<div style="background:#0F5132;border-radius:var(--radius) var(--radius) 0 0;color:#fff;padding:12px 16px;display:flex;align-items:center;justify-content:space-between;gap:10px;flex-wrap:wrap">','<div style="background:#0369A1;border-radius:18px 18px 0 0;color:#fff;padding:12px 16px;display:flex;align-items:center;justify-content:space-between;gap:10px;flex-wrap:wrap">')
html = html.replace("border:2px solid #0F5132;border-top:none;border-radius:0 0 var(--radius) var(--radius);","border:2px solid #0369A1;border-top:none;border-radius:0 0 18px 18px;font-weight:800;")
(here/'index.html').write_text(html, encoding='utf-8')
(here/'sw.js').write_text(sw, encoding='utf-8')
# manifest كما هو من v20 لو موجود
m = pathlib.Path('/home/claude/offline_v20/manifest.webmanifest')
if m.exists(): (here/'manifest.webmanifest').write_text(m.read_text(encoding='utf-8'), encoding='utf-8')
print('v22 built:', len(html))
