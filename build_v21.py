# build_v21.py — يبنى الأوفلاين 21 من الإصدار 20: جسر من برنامج الصيانة (ملء الأقسام الفنية تلقائياً)
import pathlib, re, sys
src = pathlib.Path(sys.argv[1] if len(sys.argv)>1 else '/home/claude/offline_v20')
out = pathlib.Path(__file__).parent
html = (src/'index.html').read_text(encoding='utf-8')
sw = (src/'sw.js').read_text(encoding='utf-8')

assert 'الإصدار 20' in html
html = html.replace('الإصدار 20 · ✈️ أوفلاين', 'الإصدار 21 · ✈️ أوفلاين')
assert "const CACHE='canal-app-v27'" in sw
sw = sw.replace("canal-app-v27", "canal-app-v28")

BRIDGE_CSS = """
/* ── جسر برنامج الصيانة ── */
.bridged{background:#ECFDF5!important;border-color:#6EE7B7!important}
#bridge-banner{display:none;margin:0 0 12px;padding:11px 14px;border-radius:12px;background:#ECFDF5;border:1.5px solid #6EE7B7;color:#065F46;font-weight:800;font-size:13px;line-height:1.6}
#bridge-banner .sub{font-weight:600;color:#047857;font-size:12px}
#bridge-banner button{margin-top:6px;border:1px solid #10B981;background:#fff;color:#047857;border-radius:8px;padding:5px 12px;font-weight:800;cursor:pointer;font-family:inherit}
#bridge-hint{display:none;margin:0 0 12px;padding:9px 14px;border-radius:12px;background:#FFFBEB;border:1.5px solid #FCD34D;color:#92400E;font-weight:700;font-size:12.5px}
"""
BRIDGE_JS = r"""
// ═══════════════ جسر برنامج الصيانة → الأوفلاين (الإصدار 21) ═══════════════
// برنامج الصيانة (على نفس موقع GitHub) يحفظ بيان اليوم فى localStorage تحت maint_bridge_v1
// لو لقينا بيان لنفس المحطة ونفس التاريخ نملأ الأقسام الفنية ونسيب الفلوس للمشرف.
var BRIDGE_KEY='maint_bridge_v1';
function bridgeAll(){ try{ return JSON.parse(localStorage.getItem(BRIDGE_KEY)||'{}'); }catch(e){ return {}; } }
function bridgeFor(code, date){ var st=bridgeAll()[String(code)]; if(!st) return null; if(date) return st[date]||null; var ks=Object.keys(st).sort(); return ks.length? st[ks[ks.length-1]] : null; }
function bridgeDmy(s){ if(!s) return ''; var p=String(s).split('T'); var d=p[0].split('-'); var t=''; if(p[1]){ var H=+p[1].slice(0,2), M=p[1].slice(3,5); var h=H%12||12; t=' '+h+':'+M+' '+(H>=12?'م':'ص'); } return (+d[2])+'/'+(+d[1])+t; }
function bSet(id, val, fire){ var el=document.getElementById(id); if(!el) return false; if(val==null||val==='') return false; if(el.tagName==='SELECT'){ var has=Array.prototype.some.call(el.options,function(o){ return o.value===String(val)||o.text===String(val); }); if(!has){ var op=document.createElement('option'); op.value=val; op.text=val; el.appendChild(op); } el.value=val; } else el.value=val; el.classList.add('bridged'); if(fire!==false){ try{ el.dispatchEvent(new Event('input',{bubbles:true})); el.dispatchEvent(new Event('change',{bubbles:true})); }catch(e){} } return true; }
function bHM(prefix, idx, hours){ if(hours==null||isNaN(hours)) return; var h=Math.floor(hours), m=Math.round((hours-h)*60); if(m>=60){h++;m-=60;} try{ if(typeof setHMComp==='function') setHMComp(idx,'hm'); }catch(e){} bSet(prefix+'-h-'+idx, h); bSet(prefix+'-m-'+idx, m); }
function bTime(iso){ if(!iso) return null; var t=String(iso).slice(11,16); if(!t) return null; var H=+t.slice(0,2), M=+t.slice(3,5); var ap=H>=12?'pm':'am'; var h12=H%12; if(h12===0) h12=12; return {h:h12,m:M,a:ap}; }
function bridgeEnsureBanner(){
  var fs=document.getElementById('form-screen'); if(!fs) return;
  if(!document.getElementById('bridge-banner')){ var b=document.createElement('div'); b.id='bridge-banner'; var h=document.createElement('div'); h.id='bridge-hint'; var fd=document.getElementById('f-date'); var card=fd&&fd.closest('.section-card'); var par=card?card.parentNode:fs; var anchor=card||fs.firstChild; par.insertBefore(b, anchor); par.insertBefore(h, anchor); }
}
function bridgeCheck(){
  if(!currentStation) return; bridgeEnsureBanner();
  var banner=document.getElementById('bridge-banner'), hint=document.getElementById('bridge-hint');
  var dateEl=document.getElementById('f-date'); var date=dateEl&&dateEl.value;
  var p=bridgeFor(currentStation.code, date);
  if(!p){ banner.style.display='none'; var any=bridgeFor(currentStation.code, null); hint.style.display='block'; hint.innerHTML= any ? 'يوجد بيان صيانة لمحطتك بتاريخ '+bridgeDmy(any.date)+' — اختر نفس التاريخ فوق عشان تتملى الأقسام الفنية تلقائياً.' : 'لو دخلت بيان الصيانة الأول من برنامج الصيانة، الأقسام الفنية هنا هتتملى لوحدها.'; return; }
  hint.style.display='none'; bridgeApply(p);
}
function bridgeApply(p){
  var st=currentStation; if(!st||String(st.code)!==String(p.code)) return;
  var banner=document.getElementById('bridge-banner');
  // التاريخ
  var dateEl=document.getElementById('f-date'); if(dateEl && !dateEl.value){ dateEl.value=p.date; try{ dateEl.dispatchEvent(new Event('change',{bubbles:true})); }catch(e){} }
  // اختيار الضواغط الشغالة
  var act=(p.active||[]).slice(); if(!act.length) act=[0];
  if(st.comps.length>1){ var btns=document.getElementById('comp-selector-btns'); if(btns&&btns.children.length){ if(act.length>=2) btns.children[btns.children.length-1].click(); else btns.children[act[0]].click(); } }
  // نملا بعد ما البطاقات تتبنى
  setTimeout(function(){
    (p.comps||[]).forEach(function(c, idx){
      if(act.indexOf(idx)<0) return;
      bHM('th', idx, c.th); bHM('tf', idx, c.tf);
      if(c.starts!=null) bSet('starts-'+idx, c.starts);
      var modeTxt=function(m){ return m==='change'?'صيانة دورية':m==='fault'?'عطل':'تعويض'; };
      if(c.oil){ bSet('oil-type-'+idx, c.oil.type); bSet('oil-cons-type-'+idx, modeTxt(c.oil.mode), false); bSet('oil-cons-'+idx, c.oil.cons==null?0:c.oil.cons); bSet('oil-bal-'+idx, c.oil.balance); }
      if(c.oil2){ bSet('oil2-type-'+idx, c.oil2.type); bSet('oil2-cons-'+idx, c.oil2.cons==null?0:c.oil2.cons); bSet('oil2-bal-'+idx, c.oil2.balance); }
      if(c.engine_oil){ bSet('goil-type-'+idx, c.engine_oil.type); bSet('goil-cons-type-'+idx, modeTxt(c.engine_oil.mode), false); bSet('goil-cons-'+idx, c.engine_oil.cons==null?0:c.engine_oil.cons); bSet('goil-bal-'+idx, c.engine_oil.balance); }
      var mm=c.maint||{};
      if(mm.last_date) bSet('maint-date-'+idx, mm.last_date, false); if(mm.last_hours!=null) bSet('maint-hrs-'+idx, mm.last_hours, false); if(mm.cur!=null) bSet('maint-cur-'+idx, mm.cur, false);
      if(mm.lube_date) bSet('lube-date-'+idx, mm.lube_date, false); if(mm.lube_hours!=null) bSet('lube-hrs-'+idx, mm.lube_hours, false); if(mm.cur!=null) bSet('lube-cur-'+idx, mm.cur, false);
      if(mm.engine_date) bSet('gm-date-'+idx, mm.engine_date, false); if(mm.engine_hours!=null) bSet('gm-hrs-'+idx, mm.engine_hours, false); if(mm.engine_cur!=null) bSet('gm-cur-'+idx, mm.engine_cur, false);
      var m=c.maint||{};
      if(m.next) bSet('maint-next-'+idx, m.next, false);
      if(m.remaining!=null) bSet('maint-rem-'+idx, m.remaining<0?('متأخر '+Math.abs(m.remaining)+' ساعة'):m.remaining, false);
      if(m.lube_remaining!=null) bSet('lube-rem-'+idx, Math.max(0,m.lube_remaining), false);
      if(m.engine_next) bSet('gm-next-'+idx, m.engine_next, false);
      if(m.engine_remaining!=null) bSet('gm-rem-'+idx, m.engine_remaining<0?('متأخر '+Math.abs(m.engine_remaining)+' ساعة'):m.engine_remaining, false);
    });
    // الضغوط
    if(p.net_pres!=null) bSet('f-net-press', p.net_pres);
    var firstC=(p.comps||[])[act[0]]; if(firstC&&firstC.plc_pres!=null) bSet('f-plc-press', firstC.plc_pres);
    // الكهرباء
    var ea=(p.elec||{}).a||{}, eb=(p.elec||{}).b||{};
    var kwhOf=function(m){ if(m.kwh_ind!=null||m.kwh_com!=null) return {ind:m.kwh_ind, com:m.kwh_com}; return {ind:m.kwh, com:null}; };
    var A=kwhOf(ea); bSet('f-kwh-ind', A.ind==null?'':A.ind); bSet('f-kwh-com', A.com==null?0:A.com); if(ea.kvarh!=null) bSet('f-kvarh', ea.kvarh);
    if(st.meters2){ var B=kwhOf(eb); bSet('f-kwh-ind-b', B.ind==null?'':B.ind); bSet('f-kwh-com-b', B.com==null?0:B.com); if(eb.kvarh!=null) bSet('f-kvarh-b', eb.kvarh); }
    // فحص الأمان
    if(p.safety&&p.safety.last_date){ bSet('f-safety-date', p.safety.last_date, false); try{ calcSafety(p.safety.last_date); }catch(e){} }
    // التوقفات والهوزات (نمسح القديم ونبنى من البلاغات)
    var fc=document.getElementById('faults-container'); if(fc) fc.innerHTML='';
    var hc=document.getElementById('hoses-container'); if(hc) hc.innerHTML='';
    var stops=p.stops||[]; var hoseStops={};
    stops.forEach(function(s){
      if(s.equip==='hose'){ hoseStops[String(s.equip_no)]=s; return; }
      addFault(); var id=faultCount;
      var type = s.external ? 'all' : ('c'+(s.equip==='c2'?1:0));
      bSet('ft-type-'+id, type, false); try{ updateFT(id); }catch(e){}
      var reasonOpt = s.external ? (((s.reason||'')+(s.desc||'')).indexOf('كهرباء')>=0?'انقطاع الكهرباء':'') : ((s.reason||'')==='صيانة مجدولة'?'صيانة دورية':'عطل');
      if(reasonOpt) bSet('ft-stop-reason-'+id, reasonOpt, false);
      var prefix = (s.equip==='c1'||s.equip==='c2'||s.external) ? '' : ((s.equip_label||s.equip)+': ');
      bSet('ft-reason-'+id, prefix+[s.reason,s.desc].filter(Boolean).join(' — '), false);
      var f=bTime(s.stop_at), t=bTime(s.return_at);
      if(f){ bSet('ft-fh-'+id, f.h, false); bSet('ft-fm-'+id, f.m, false); bSet('ft-fa-'+id, f.a, false); }
      if(t){ bSet('ft-th-'+id, t.h, false); bSet('ft-tm-'+id, t.m, false); bSet('ft-ta-'+id, t.a, false); }
      try{ calcFD(id); }catch(e){}
      if(!s.external){
        if(s.status==='closed'){ try{ setRepairStatus(id,'fixed'); }catch(e){} var mt=[]; if(s.found) mt.push('العطل: '+s.found); if(s.parts) mt.push('القطع: '+s.parts); if(s.closed_by) mt.push('الفنى: '+s.closed_by); bSet('ft-maint-'+id, mt.join(' · '), false); if(f){ bSet('ft-rh1-'+id, f.h, false); bSet('ft-rm1-'+id, f.m, false); bSet('ft-ra1-'+id, f.a, false); } if(t){ bSet('ft-rh2-'+id, t.h, false); bSet('ft-rm2-'+id, t.m, false); bSet('ft-ra2-'+id, t.a, false); } try{ calcRepairDur(id); }catch(e){} }
        else { try{ setRepairStatus(id,'ongoing'); }catch(e){} bSet('ft-maint-'+id, s.status==='waiting'?('بلاغ #'+s.id+' مفتوح — ناقص '+(s.waiting_reason||'')):('بلاغ #'+s.id+' مفتوح — جارى الإصلاح'), false); }
      }
    });
    ((p.hoses&&p.hoses.stopped)||[]).forEach(function(n){ addHose(); var id=hoseCount; bSet('hose-num-'+id, n, false); var hs=hoseStops[String(n)]; var hd=(p.hoses&&p.hoses.desc&&p.hoses.desc[n])||''; var since=(p.hoses&&p.hoses.since&&p.hoses.since[n])||(hs&&hs.stop_at)||''; var sinceTxt=''; if(since){ var mins=Math.round((new Date()-new Date(String(since).replace(' ','T')))/60000); if(!isNaN(mins)&&mins>=0){ var dd=Math.floor(mins/1440), hh=Math.floor((mins%1440)/60); sinceTxt=' — متوقف منذ '+bridgeDmy(since)+' ('+(dd?dd+' يوم ':'')+hh+' س)'; } } bSet('hose-reason-'+id, (hd || (hs?([hs.reason,hs.desc].filter(Boolean).join(' — ')||'متوقف'):'متوقف — راجع البلاغ'))+sinceTxt, false); });
    try{ updateTotalDT(); }catch(e){}
    banner.style.display='block';
    banner.innerHTML='✓ الأقسام الفنية اتملت من برنامج الصيانة — بيان '+bridgeDmy(p.date)+' (حُفظ '+bridgeDmy(p.saved_at)+(p.by?' · '+p.by:'')+')<div class="sub">الساعات والضغوط والكهرباء والزيوت والصيانات والتوقفات جاهزة. راجعها وكمّل المبيعات والإيداع والمياه ثم انسخ التقرير.</div><button type="button" onclick="bridgeCheck()">↻ إعادة الملء من بيان الصيانة</button>';
  }, 350);
}
// تشغيل الجسر بعد فتح نموذج المحطة وعند تغيير التاريخ
(function(){
  var _lf=loadForm; loadForm=function(){ var r=_lf.apply(this,arguments); setTimeout(bridgeCheck, 700); return r; };
  document.addEventListener('change', function(e){ if(e.target&&e.target.id==='f-date'){ setTimeout(bridgeCheck, 50); } });
})();
"""

# CSS قبل </style> الأول
i = html.index('</style>')
html = html[:i] + BRIDGE_CSS + html[i:]
# JS قبل </body> الأخير
j = html.rindex('</body>')
html = html[:j] + '<script>' + BRIDGE_JS + '</script>\n' + html[j:]
(out/'index.html').write_text(html, encoding='utf-8')
(out/'sw.js').write_text(sw, encoding='utf-8')
print('v21 built:', len(html), 'chars')
