# -*- coding: utf-8 -*-
import html, re, os

OUT = os.path.dirname(os.path.abspath(__file__))
def esc(s): return html.escape(s, quote=False)
def slug(s): return re.sub(r'[^a-z0-9]+','-', s.lower()).strip('-')
def text(s): return s[2:] if s.startswith('@@') else esc(s)

# ---------------- shared CSS ----------------
CSS = r'''
:root{
  --dark-blue:#00203c;--night:#021027;--subtitle:#6a7282;--text-nav:#4b5565;--blue:#2c76ff;
  --stroke:#e2e8f0;--sidebar-border:rgba(0,32,60,0.08);--page-bg:#fafafa;
}
*{box-sizing:border-box}
html,body{margin:0}
body{background:var(--page-bg);font-family:"IBM Plex Sans",system-ui,-apple-system,sans-serif;color:var(--dark-blue);-webkit-font-smoothing:antialiased}
a{color:inherit}

/* nav */
.docs-nav{position:fixed;top:0;left:0;width:100%;height:64px;z-index:1000;display:flex;align-items:center;justify-content:space-between;padding:0 40px;box-sizing:border-box;background:rgba(250,250,250,.7);-webkit-backdrop-filter:blur(6px);backdrop-filter:blur(6px);border-bottom:1px solid rgba(15,23,42,.06)}
.nav-brand{display:flex;align-items:center;gap:14px}
.nav-logo{position:relative;display:block;width:125px;height:21px}
.nav-logo-base{display:block;width:125px;height:21px}
.nav-logo-shimmer{position:absolute;inset:0;background-image:url("assets/nav-logo-texture-sm.png");background-size:160% auto;background-position:center;-webkit-mask-image:url("assets/nav-logo-mask.svg");mask-image:url("assets/nav-logo-mask.svg");-webkit-mask-size:125px 21px;mask-size:125px 21px;-webkit-mask-repeat:no-repeat;mask-repeat:no-repeat;mix-blend-mode:plus-lighter;pointer-events:none}
.nav-brand .divider{width:1px;height:20px;background:var(--stroke)}
.nav-website{display:inline-flex;align-items:center;gap:4px;text-decoration:none;color:var(--subtitle);font-size:14px;line-height:20px}
.nav-website img{width:14px;height:14px;display:block}
.docs-search{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);width:440px;height:40px;display:flex;align-items:center;gap:10px;background:#fafafa;border:1px solid var(--stroke);border-radius:10px;padding:0 8px 0 14px}
.docs-search img{width:16px;height:16px;display:block}
.docs-search span{flex:1;color:var(--subtitle);font-size:14px}
.nav-right{display:flex;align-items:center;gap:12px}
.nav-lang{display:inline-flex;align-items:center;gap:6px;padding:8px 10px;border-radius:8px;background:none;border:none;cursor:pointer;font-family:"IBM Plex Sans","IBM Plex Sans Arabic",sans-serif;font-weight:500;font-size:14px;color:#475569}
.nav-lang img{width:16px;height:16px;display:block}
.nav-signup{height:38px;padding:0 24.6px;border:none;border-radius:8px;cursor:pointer;background:var(--night);color:#fafafa;font-family:"IBM Plex Sans",sans-serif;font-weight:500;font-size:16px;text-decoration:none;display:inline-flex;align-items:center}

/* layout */
.docs-body{display:flex;align-items:flex-start;margin-top:64px}
.docs-sidebar{width:300px;flex-shrink:0;border-right:1px solid var(--sidebar-border);padding:28px 20px 40px 32px;box-sizing:border-box;display:flex;flex-direction:column;gap:24px;position:sticky;top:64px;height:calc(100vh - 64px);overflow-y:auto}
.audience{display:flex;gap:2px;background:#f0f2f4;padding:3px;border-radius:10px}
.audience a{flex:1;text-align:center;text-decoration:none;cursor:pointer;background:transparent;padding:7px 10px;border-radius:8px;font-family:"IBM Plex Sans",sans-serif;font-weight:500;font-size:13px;line-height:18px;color:var(--subtitle)}
.audience a.active{background:#fff;color:var(--dark-blue);font-weight:600;box-shadow:0 1px 3px 0 rgba(15,23,41,.08)}
.nav-group{display:flex;flex-direction:column;gap:2px}
.nav-group .label{font-family:"Source Code Pro",monospace;font-weight:500;font-size:11px;line-height:16px;letter-spacing:1.32px;text-transform:uppercase;color:var(--subtitle);margin-bottom:6px}
.nav-item{display:flex;align-items:center;justify-content:space-between;padding:7px 10px;border-radius:8px;text-decoration:none;font-family:"IBM Plex Sans",sans-serif;font-weight:400;font-size:14px;line-height:20px;color:var(--text-nav);transition:background-color .12s,color .12s}
.nav-item:hover{background:rgba(0,32,60,.04)}
.nav-item.active{background:rgba(44,118,255,.08);color:var(--blue);font-weight:600}
.badge{font-family:"IBM Plex Sans",sans-serif;font-weight:500;font-size:11px;line-height:14px;padding:2px 7px;border-radius:999px}
.badge.live{background:rgba(22,163,74,.1);color:#15803d}
.badge.soon{background:rgba(0,32,60,.06);color:var(--subtitle)}

/* article */
.docs-article{flex:1 1 0;min-width:0;padding:48px 72px 80px;display:flex;flex-direction:column;gap:18px}
.breadcrumb{font-size:13px;line-height:18px;color:var(--subtitle);margin:0;white-space:pre}
.article-title{display:flex;align-items:center;justify-content:space-between;gap:20px}
.title-wrap{display:flex;align-items:center;gap:12px;min-width:0}
.article-title h1{margin:0;font-weight:600;font-size:40px;line-height:48px;color:var(--dark-blue)}
.title-badge{font-size:13px;font-weight:600;padding:3px 10px;border-radius:999px;flex-shrink:0}
.title-badge.live{background:rgba(22,163,74,.1);color:#15803d}
.title-badge.soon{background:rgba(0,32,60,.06);color:var(--subtitle)}
.copy-md{display:inline-flex;align-items:center;gap:8px;padding:9px 8px;border-radius:9px;border:none;background:transparent;cursor:pointer;font-family:"IBM Plex Sans",sans-serif;font-size:14px;line-height:20px;color:var(--subtitle);white-space:nowrap}
.copy-md:hover{background:rgba(0,32,60,.04)}
.copy-md img{width:16px;height:16px;display:block}
.lead{margin:0;font-family:"DM Sans",sans-serif;font-weight:400;font-size:18px;line-height:28px;color:var(--text-nav)}
.article-h2{margin:0;padding-top:36px;font-weight:600;font-size:22px;line-height:30px;color:var(--dark-blue)}
.article-p{margin:0;font-weight:400;font-size:16px;line-height:24px;color:var(--text-nav)}
.article-p a,.lead a,.page-footer .need a{color:var(--blue);text-decoration:none}
code.inline{font-family:"Source Code Pro",monospace;font-weight:500;font-size:15px;color:var(--blue)}

.cards{display:grid;grid-template-columns:1fr 1fr;gap:28px 40px}
.card{border-left:2px solid rgba(44,118,255,.5);padding-left:18px;display:flex;flex-direction:column;gap:6px}
.card h3{margin:0;font-weight:600;font-size:17px;line-height:26px;color:var(--dark-blue)}
.card.code h3{font-family:"Source Code Pro",monospace;font-size:14px;font-weight:500;color:var(--blue);word-break:break-word}
.card p{margin:0;font-weight:400;font-size:15px;line-height:22px;color:var(--text-nav)}

.steps{display:flex;flex-direction:column}
.step{display:flex;gap:16px;align-items:flex-start;padding:14px 0}
.step-num{width:30px;height:30px;border-radius:999px;background:rgba(44,118,255,.08);color:var(--blue);display:flex;align-items:center;justify-content:center;flex-shrink:0;font-weight:600;font-size:13px;line-height:18px}
.step-text{flex:1 1 0;min-width:0;display:flex;flex-direction:column;gap:4px}
.step-text h3{margin:0;font-weight:600;font-size:17px;line-height:26px;color:var(--dark-blue)}
.step-text p{margin:0;font-weight:400;font-size:15px;line-height:22px;color:var(--text-nav)}

.checklist{display:flex;flex-direction:column;gap:12px}
.check-item{display:flex;gap:12px;align-items:flex-start}
.check-item .box{width:18px;height:22px;display:flex;align-items:center;justify-content:center;flex-shrink:0}
.check-item .box img{width:14px;height:14px;display:block}
.check-item p{margin:0;font-weight:400;font-size:15px;line-height:22px;color:var(--dark-blue)}

.callout{display:flex;gap:12px;align-items:flex-start;padding:15px 18px;border-radius:12px}
.callout .ico{width:18px;height:18px;flex-shrink:0;margin-top:2px;display:block}
.callout p{margin:0;font-size:15px;line-height:22px}
.callout.tip{background:rgba(44,118,255,.06)}
.callout.tip .ico{color:var(--blue)}
.callout.tip p{color:var(--text-nav)}
.callout.warning{background:rgba(245,158,11,.1)}
.callout.warning .ico{color:#b45309}
.callout.warning p{color:#7c4a03}

.codeblock{border-radius:12px;overflow:hidden;background:#0b1324}
.codeblock-head{display:flex;align-items:center;justify-content:space-between;padding:12px 16px;border-bottom:1px solid rgba(255,255,255,.08)}
.codeblock-head .lang{font-family:"Source Code Pro",monospace;font-size:12px;color:#8fa4c4;text-transform:uppercase;letter-spacing:.5px}
.codeblock-head .copy{font-family:"IBM Plex Sans",sans-serif;font-size:12px;color:#8fa4c4;background:none;border:none;cursor:pointer;padding:3px 8px;border-radius:6px}
.codeblock-head .copy:hover{background:rgba(255,255,255,.08);color:#fff}
.codeblock pre{margin:0;padding:16px;overflow-x:auto}
.codeblock code{font-family:"Source Code Pro",monospace;font-size:13.5px;line-height:1.7;color:#c7d6ea;white-space:pre}

.page-footer{display:flex;align-items:center;justify-content:space-between;gap:20px;border-top:1px solid var(--sidebar-border);padding-top:24px;margin-top:6px}
.page-footer.end{justify-content:flex-end}
.page-footer.start{justify-content:flex-start}
.page-footer .need{margin:0;font-size:14px;line-height:20px;color:var(--subtitle)}
.pf-link{display:flex;flex-direction:column;gap:4px;text-decoration:none;padding:18px 0}
.pf-link .lbl{font-size:13px;line-height:18px;color:var(--subtitle)}
.pf-link .t{font-weight:600;font-size:16px;line-height:24px;color:var(--blue)}
.pf-prev{align-items:flex-start}
.pf-next{align-items:flex-end;text-align:right}

.docs-toc{width:240px;flex-shrink:0;padding:48px 32px 40px 24px;box-sizing:border-box;display:flex;flex-direction:column;gap:12px;position:sticky;top:64px;align-self:flex-start}
.docs-toc .label{font-family:"Source Code Pro",monospace;font-weight:500;font-size:11px;line-height:16px;letter-spacing:1.32px;text-transform:uppercase;color:var(--subtitle)}
.toc-links{display:flex;flex-direction:column}
.toc-links a{display:block;padding:6px 0 6px 12px;border-left:2px solid rgba(0,32,60,.08);text-decoration:none;font-family:"IBM Plex Sans",sans-serif;font-weight:400;font-size:13px;line-height:18px;color:var(--subtitle);transition:color .12s,border-color .12s}
.toc-links a.active{border-left-color:rgba(44,118,255,.5);color:var(--blue);font-weight:500}

@media (max-width:1180px){.docs-toc{display:none}}
@media (max-width:880px){.docs-nav{padding:0 20px}.docs-search{display:none}.docs-sidebar{display:none}.docs-article{padding:32px 24px 64px}.article-title h1{font-size:32px;line-height:1.2}.cards{grid-template-columns:1fr}}
'''

JS = r'''(function(){
  var copyBtn=document.getElementById('copyMd');
  if(copyBtn){copyBtn.addEventListener('click',function(){
    var parts=['# '+(document.querySelector('.article-title h1')||{}).textContent];
    var lead=document.querySelector('.lead'); if(lead)parts.push(lead.textContent);
    [].forEach.call(document.querySelectorAll('.article-h2'),function(h){parts.push('\n## '+h.textContent);});
    var md=parts.join('\n\n');
    if(navigator.clipboard)navigator.clipboard.writeText(md).catch(function(){});
    var n=copyBtn.querySelector('.lbl'); if(n){var o=n.textContent;n.textContent='Copied';setTimeout(function(){n.textContent=o;},1400);}
  });}
  [].forEach.call(document.querySelectorAll('.codeblock .copy'),function(b){
    b.addEventListener('click',function(){
      var code=b.closest('.codeblock').querySelector('code');
      if(code&&navigator.clipboard)navigator.clipboard.writeText(code.textContent).catch(function(){});
      var o=b.textContent;b.textContent='Copied';setTimeout(function(){b.textContent=o;},1400);
    });
  });
  var links=[].slice.call(document.querySelectorAll('.toc-links a'));
  var secs=links.map(function(a){return document.getElementById(a.getAttribute('href').slice(1));});
  links.forEach(function(a){a.addEventListener('click',function(e){e.preventDefault();var el=document.getElementById(a.getAttribute('href').slice(1));if(el)window.scrollTo({top:el.getBoundingClientRect().top+window.scrollY-90,behavior:'smooth'});});});
  function onScroll(){var pos=window.scrollY+140,act=0;secs.forEach(function(s,i){if(s&&s.offsetTop<=pos)act=i;});links.forEach(function(a,i){a.classList.toggle('active',i===act);});}
  window.addEventListener('scroll',onScroll,{passive:true});onScroll();
})();'''

TIP_ICON = '<svg class="ico" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M9 18h6"/><path d="M10 22h4"/><path d="M15.09 14c.18-.98.65-1.74 1.41-2.5A4.65 4.65 0 0 0 18 8 6 6 0 0 0 6 8c0 1 .23 2.23 1.5 3.5A4.61 4.61 0 0 1 8.91 14"/></svg>'
WARN_ICON = '<svg class="ico" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M10.29 3.86 1.82 18a2 2 0 0 0 1.71 3h16.94a2 2 0 0 0 1.71-3L13.71 3.86a2 2 0 0 0-3.42 0z"/><line x1="12" y1="9" x2="12" y2="13"/><line x1="12" y1="17" x2="12.01" y2="17"/></svg>'

# ---------------- sidebars ----------------
FILES={
 'getting-started':'docs.html','what-to-prepare':'docs-what-to-prepare.html','train-cleo':'docs-train-cleo.html',
 'logo-and-bot-name':'docs-logo-and-bot-name.html','add-cleo':'docs-add-cleo.html','dashboard-guide':'docs-dashboard-guide.html',
 'team-and-access':'docs-team-and-access.html','security-and-privacy':'docs-security-and-privacy.html','website':'docs-website.html',
 'whatsapp':'docs-whatsapp.html','instagram':'docs-instagram.html','roadmap':'docs-roadmap.html',
 'widget-integration':'docs-dev-widget-integration.html','configuration-attributes':'docs-dev-configuration-attributes.html',
 'runtime-api':'docs-dev-runtime-api.html','framework-examples':'docs-dev-framework-examples.html',
 'embedded-mode':'docs-dev-embedded-mode.html','branding-and-debugging':'docs-dev-branding-and-debugging.html',
}
BIZ_SIDE=[('Get started',[('getting-started','Getting started',None),('what-to-prepare','What to prepare',None)]),
 ('Set up Cleo',[('train-cleo','Train Cleo on your knowledge',None),('logo-and-bot-name','Logo and bot name',None),('add-cleo','Add Cleo to your website',None)]),
 ('Manage',[('dashboard-guide','Dashboard guide',None),('team-and-access','Team and access',None),('security-and-privacy','Security and privacy',None)]),
 ('Channels',[('website','Website','live'),('whatsapp','WhatsApp','soon'),('instagram','Instagram','soon'),('roadmap','Roadmap',None)])]
DEV_SIDE=[('Get started',[('widget-integration','Widget integration',None)]),
 ('Reference',[('configuration-attributes','Configuration attributes',None),('runtime-api','Runtime API and events',None),('framework-examples','Framework examples',None)]),
 ('Mobile apps',[('embedded-mode','Embedded mode',None)]),
 ('Branding',[('branding-and-debugging','Branding and debugging',None)]),
 ('More',[('security-and-privacy','Security and privacy',None),('roadmap','Roadmap',None)])]

def sidebar(dev,active):
  groups=DEV_SIDE if dev else BIZ_SIDE
  biz_cls='active' if not dev else ''
  dev_cls='active' if dev else ''
  out=['<aside class="docs-sidebar">',
   '<div class="audience"><a class="%s" href="docs.html">Business teams</a><a class="%s" href="docs-dev-widget-integration.html">Developers</a></div>'%(biz_cls,dev_cls)]
  for label,items in groups:
    out.append('<div class="nav-group"><div class="label">%s</div>'%esc(label))
    for key,lbl,bdg in items:
      cls='nav-item active' if key==active else 'nav-item'
      badge='<span class="badge %s">%s</span>'%(bdg,('Live' if bdg=='live' else 'Soon')) if bdg else ''
      out.append('<a class="%s" href="%s">%s%s</a>'%(cls,FILES[key],esc(lbl),badge))
    out.append('</div>')
  out.append('</aside>')
  return '\n'.join(out)

# ---------------- block rendering ----------------
def render_blocks(blocks):
  out=[]; toc=[]
  for b in blocks:
    t=b[0]
    if t=='h2':
      sid=slug(b[1]); toc.append((sid,b[1]))
      out.append('<h2 class="article-h2" id="%s">%s</h2>'%(sid,esc(b[1])))
    elif t=='p':
      out.append('<p class="article-p">%s</p>'%text(b[1]))
    elif t=='cards' or t=='cards_code':
      cc=' code' if t=='cards_code' else ''
      inner=''.join('<div class="card%s"><h3>%s</h3><p>%s</p></div>'%(cc,esc(ti),text(de)) for ti,de in b[1])
      out.append('<div class="cards">%s</div>'%inner)
    elif t=='steps':
      inner=''
      for i,(ti,de) in enumerate(b[1]):
        inner+='<div class="step"><div class="step-num">%d</div><div class="step-text"><h3>%s</h3><p>%s</p></div></div>'%(i+1,esc(ti),text(de))
      out.append('<div class="steps">%s</div>'%inner)
    elif t=='checklist':
      inner=''.join('<div class="check-item"><span class="box"><img src="assets/docs-check.svg" alt="" width="14" height="14"></span><p>%s</p></div>'%text(it) for it in b[1])
      out.append('<div class="checklist">%s</div>'%inner)
    elif t=='callout':
      ico=TIP_ICON if b[1]=='tip' else WARN_ICON
      out.append('<div class="callout %s">%s<p>%s</p></div>'%(b[1],ico,text(b[2])))
    elif t=='code':
      out.append('<div class="codeblock"><div class="codeblock-head"><span class="lang">%s</span><button class="copy" type="button">Copy</button></div><pre><code>%s</code></pre></div>'%(esc(b[1]),esc(b[2])))
  return '\n'.join(out),toc

PAGE='''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8"/>
<meta name="viewport" content="width=device-width, initial-scale=1.0"/>
<title>Kalamna Docs — {title}</title>
<link rel="preconnect" href="https://fonts.googleapis.com"/>
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin/>
<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@400;500;600&family=IBM+Plex+Sans+Arabic:wght@400;500&family=DM+Sans:opsz,wght@9..40,400&family=Source+Code+Pro:wght@400;500&display=swap" rel="stylesheet"/>
<link rel="stylesheet" href="docs.css"/>
</head>
<body>
<nav class="docs-nav">
  <div class="nav-brand">
    <a class="nav-logo" href="index.html" aria-label="Kalamna"><img class="nav-logo-base" src="assets/nav-logo.svg" alt="Kalamna" width="125" height="21"><span class="nav-logo-shimmer" aria-hidden="true"></span></a>
    <span class="divider"></span>
    <a class="nav-website" href="index.html">Website<img src="assets/icon-external.svg" alt="" width="14" height="14"></a>
  </div>
  <div class="docs-search"><img src="assets/docs-search.svg" alt="" width="16" height="16"><span>Search docs…</span></div>
  <div class="nav-right">
    <button class="nav-lang" type="button"><img src="assets/icon-globe.svg" alt="" width="16" height="16"><span dir="auto">عربي</span></button>
    <a class="nav-signup" href="index.html#contact">Sign up</a>
  </div>
</nav>
<div class="docs-body">
{sidebar}
<main class="docs-article">
<p class="breadcrumb">{crumb}</p>
<div class="article-title"><div class="title-wrap"><h1>{title}</h1>{badge}</div>
<button class="copy-md" type="button" id="copyMd"><img src="assets/docs-copy.svg" alt="" width="16" height="16"><span class="lbl">Copy as Markdown</span></button></div>
<p class="lead">{lead}</p>
{body}
{footer}
</main>
{toc}
</div>
<script src="docs.js"></script>
</body>
</html>
'''

def toc_html(toc):
  if not toc: return ''
  links=''.join('<a href="#%s">%s</a>'%(sid,esc(lbl)) for sid,lbl in toc)
  return '<aside class="docs-toc"><div class="label">On this page</div><nav class="toc-links">%s</nav></aside>'%links

def footer_html(p):
  if p.get('need'):
    nxt=p.get('next')
    nx='<a class="pf-link pf-next" href="%s"><span class="lbl">Next</span><span class="t">%s</span></a>'%(FILES[nxt[1]],esc(nxt[0])) if nxt else ''
    return '<div class="page-footer"><p class="need">Need a hand? <a href="index.html#contact">Contact support</a> or <a href="index.html#contact">book a demo</a>.</p>%s</div>'%nx
  prev=p.get('prev'); nxt=p.get('next')
  pv='<a class="pf-link pf-prev" href="%s"><span class="lbl">Previous</span><span class="t">← %s</span></a>'%(FILES[prev[1]],esc(prev[0])) if prev else ''
  nx='<a class="pf-link pf-next" href="%s"><span class="lbl">Next</span><span class="t">%s →</span></a>'%(FILES[nxt[1]],esc(nxt[0])) if nxt else ''
  cls='page-footer'
  if prev and not nxt: cls+=' start'
  if nxt and not prev: cls+=' end'
  return '<div class="%s">%s%s</div>'%(cls,pv,nx)

def build(p):
  body,toc=render_blocks(p['blocks'])
  badge=''
  if p.get('badge'):
    lbl,v=p['badge']; badge='<span class="title-badge %s">%s</span>'%(v,esc(lbl))
  h=PAGE.format(title=esc(p['title']),sidebar=sidebar(p['dev'],p['active']),crumb=esc(p['crumb']),
    badge=badge,lead=text(p['lead']),body=body,footer=footer_html(p),toc=toc_html(toc))
  with open(os.path.join(OUT,FILES[p['active']]),'w') as f: f.write(h)

# ---------------- code samples ----------------
HTML_LIGHT='''<script src="https://widget.kalamna.tech/widget.iife.js"
  data-kalamna-api-key="YOUR_API_KEY"
  data-kalamna-mode="floating"
  data-kalamna-theme="light"
  data-kalamna-language="ar"
  data-kalamna-position="bottom-right">
</script>'''
HTML_DARK=HTML_LIGHT.replace('theme="light"','theme="dark"')
JS_METHODS='''window.KalamnaWidgetAPI.open();
window.KalamnaWidgetAPI.close();
window.KalamnaWidgetAPI.toggle();
window.KalamnaWidgetAPI.setTheme('light'); // 'light' or 'dark'
window.KalamnaWidgetAPI.setLanguage('en'); // 'en' or 'ar'
window.KalamnaWidgetAPI.destroy();
window.KalamnaWidgetAPI.reinitialize();'''
JS_EVENTS='''window.dispatchEvent(new CustomEvent('kalamna:open'));
window.dispatchEvent(new CustomEvent('kalamna:close'));
window.dispatchEvent(new CustomEvent('kalamna:toggle'));
window.dispatchEvent(new CustomEvent('kalamna:setTheme', { detail: { theme: 'light' } }));
window.dispatchEvent(new CustomEvent('kalamna:setLanguage', { detail: { language: 'en' } }));'''
VANILLA='''if (!document.querySelector('script[data-kalamna-api-key]')) {
  const script = document.createElement('script');
  script.src = 'https://widget.kalamna.tech/widget.iife.js';
  script.async = true;
  script.setAttribute('data-kalamna-api-key', 'YOUR_API_KEY');
  script.setAttribute('data-kalamna-mode', 'floating');
  script.setAttribute('data-kalamna-theme', 'dark');
  script.setAttribute('data-kalamna-language', 'ar');
  script.setAttribute('data-kalamna-position', 'bottom-right');
  document.body.appendChild(script);
}'''
REACT='''import { useEffect } from 'react';

export function KalamnaWidgetScript() {
  useEffect(() => {
    if (document.querySelector('script[data-kalamna-api-key]')) return;
    const script = document.createElement('script');
    script.src = 'https://widget.kalamna.tech/widget.iife.js';
    script.async = true;
    script.setAttribute('data-kalamna-api-key', 'YOUR_API_KEY');
    script.setAttribute('data-kalamna-mode', 'floating');
    script.setAttribute('data-kalamna-theme', 'dark');
    script.setAttribute('data-kalamna-language', 'ar');
    document.body.appendChild(script);
    return () => window.KalamnaWidgetAPI?.destroy();
  }, []);
  return null;
}'''
VUE='''import { onMounted, onBeforeUnmount } from 'vue';

onMounted(() => {
  if (document.querySelector('script[data-kalamna-api-key]')) return;
  const script = document.createElement('script');
  script.src = 'https://widget.kalamna.tech/widget.iife.js';
  script.async = true;
  script.setAttribute('data-kalamna-api-key', 'YOUR_API_KEY');
  script.setAttribute('data-kalamna-mode', 'floating');
  script.setAttribute('data-kalamna-theme', 'dark');
  script.setAttribute('data-kalamna-language', 'ar');
  document.body.appendChild(script);
});
onBeforeUnmount(() => {
  window.KalamnaWidgetAPI?.destroy();
});'''
ANDROID='''webView.settings.javaScriptEnabled = true
webView.settings.domStorageEnabled = true
webView.settings.allowFileAccess = false
webView.settings.mixedContentMode = WebSettings.MIXED_CONTENT_NEVER_ALLOW

val html = """
<!doctype html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <style>html, body { margin: 0; padding: 0; background: transparent; }</style>
</head>
<body>
  <script src="https://widget.kalamna.tech/widget.iife.js"
    data-kalamna-api-key="YOUR_API_KEY"
    data-kalamna-mode="embedded"
    data-kalamna-show-embedded-close="true"
    data-kalamna-theme="dark"
    data-kalamna-language="ar">
  </script>
</body>
</html>
""".trimIndent()

webView.loadDataWithBaseURL(
  "https://widget.kalamna.tech",
  html, "text/html", "utf-8", null
)
// Control from native:
// webView.evaluateJavascript("window.KalamnaWidgetAPI?.open()", null)'''
FLUTTER='''import 'package:webview_flutter/webview_flutter.dart';

final controller = WebViewController()
  ..setJavaScriptMode(JavaScriptMode.unrestricted)
  ..loadHtmlString(\'\'\'
<!doctype html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
</head>
<body>
  <script src="https://widget.kalamna.tech/widget.iife.js"
    data-kalamna-api-key="YOUR_API_KEY"
    data-kalamna-mode="embedded"
    data-kalamna-show-embedded-close="true"
    data-kalamna-theme="dark"
    data-kalamna-language="ar">
  </script>
</body>
</html>
\'\'\');
// Control from Flutter:
// await controller.runJavaScript("window.KalamnaWidgetAPI?.open()");
return WebViewWidget(controller: controller);'''
RN='''import { WebView } from 'react-native-webview';

const html = `<!doctype html>
<html>
<body>
  <script src="https://widget.kalamna.tech/widget.iife.js"
    data-kalamna-api-key="YOUR_API_KEY"
    data-kalamna-mode="embedded"
    data-kalamna-show-embedded-close="true"
    data-kalamna-theme="dark"
    data-kalamna-language="ar">
  </script>
</body>
</html>`;

export default function SupportScreen() {
  return <WebView originWhitelist={['*']} source={{ html }} />;
}'''
EMB_HTML='''<script src="https://widget.kalamna.tech/widget.iife.js"
  data-kalamna-api-key="YOUR_API_KEY"
  data-kalamna-mode="embedded"
  data-kalamna-show-embedded-close="true"
  data-kalamna-theme="dark"
  data-kalamna-language="ar">
</script>'''
EMB_CLOSE='''window.addEventListener('kalamna:requestClose', () => {
  // close the surrounding WebView screen here
});'''
DEBUG_JS='''localStorage.setItem('kalamna.debug', 'true');
location.reload();'''

# ---------------- pages ----------------
PAGES=[
 {'active':'getting-started','dev':False,'crumb':'Docs  /  Get started','title':'Getting started',
  'lead':'Start here. This is the shortest path to putting Cleo to work for your business, from sign-up to your first real customer conversation.',
  'need':True,'next':('Train Cleo on your knowledge','train-cleo'),
  'blocks':[
   ('h2','How Kalamna works'),
   ('p','Kalamna has two parts. You set everything up in the dashboard, and your customers talk to Cleo through the widget on your website.'),
   ('cards',[('Dashboard','Where you set up Cleo, manage your team, upload knowledge, and review every conversation.'),
             ('Website widget','The chat your customers see on your site. Cleo answers there in Egyptian Arabic, Franco, or English.')]),
   ('h2','Recommended first setup'),
   ('steps',[('Sign in to the dashboard','@@Open <code class="inline">app.kalamna.tech</code> and sign in. Make sure the business owner account has access to configuration and API key management.'),
             ('Complete your business profile','Add your business name, description, industry, default language, and working hours so Cleo understands your context.'),
             ('Brief Cleo on your business','Upload FAQs, product details, pricing notes, and service policies. Cleo works only from the information you give it.'),
             ('Set up Cleo','Choose Cleo’s name, tone of voice, and response style, and turn on emotion-aware support.'),
             ('Choose how to publish','Paste one snippet into your site yourself, no code needed, or hand it to your developer for a custom integration.')]),
   ('h2','What to prepare before setup'),
   ('checklist',['A short description of your business and the main products or services you offer.',
                 'FAQs, policies, delivery or booking information, and pricing details you want Cleo to work from.',
                 'Your preferred tone of voice: friendly, professional, or empathetic.',
                 'The teammates who need dashboard access, and whether each should be an owner or staff.'])]},

 {'active':'what-to-prepare','dev':False,'crumb':'Docs  /  Get started','title':'What to prepare',
  'lead':'Ten minutes of prep makes Cleo’s first week much better. Gather these before you start.',
  'prev':('Getting started','getting-started'),'next':('Train Cleo on your knowledge','train-cleo'),
  'blocks':[
   ('h2','About your business'),
   ('checklist',['A short description of your business and the main products or services you offer',
                 'Your preferred tone: friendly, professional, or empathetic',
                 'Your operating hours and default language: Egyptian Arabic, Franco-Arabic, or English']),
   ('h2','For Cleo to learn from'),
   ('checklist',['FAQs, policies, delivery or booking information, and prices customers ask about',
                 'Every official support channel: website pages, Facebook, Instagram, WhatsApp numbers, email',
                 'Your logo as a square PNG or WebP, at least 256×256']),
   ('h2','Your team'),
   ('checklist',['Who needs dashboard access, and whether each person should be an owner or staff'])]},

 {'active':'train-cleo','dev':False,'crumb':'Docs  /  Set up Cleo','title':'Train Cleo on your knowledge',
  'lead':'Your knowledge base is the source of truth. Cleo answers only from what you upload.',
  'prev':('What to prepare','what-to-prepare'),'next':('Logo and bot name','logo-and-bot-name'),
  'blocks':[
   ('h2','Upload your knowledge'),
   ('steps',[('Open Knowledge Base','In the dashboard, go to Knowledge Base.'),
             ('Upload or paste','Upload PDF, DOCX, or TXT files, or paste text directly.'),
             ('Wait until it’s ready','Watch the processing status until each document is ready for Cleo to use.'),
             ('Test it','Ask Cleo a few real customer questions in Widget Preview.')]),
   ('h2','What to upload'),
   ('checklist',['Business overview, products, and services','FAQs and questions customers repeat',
                 'Policies: refunds, returns, delivery, booking, cancellation','Price lists, menus, packages, or catalogues',
                 'Official links: website, Facebook, Instagram, WhatsApp, contact forms','Rules your team wants Cleo to follow every time']),
   ('h2','Writing tips'),
   ('checklist',['Write in clear formal Arabic or clear English','Prefer several small, detailed files over one long file',
                 'Upload a file with the same name to replace it. Cleo uses the latest version','Be explicit about prices and policies, never implied']),
   ('callout','tip','Files teach Cleo about your business. Its name, tone, language, and hours stay in Configuration, and files can’t override them.')]},

 {'active':'logo-and-bot-name','dev':False,'crumb':'Docs  /  Set up Cleo','title':'Logo and bot name',
  'lead':'Make the widget yours. Upload your logo and name your agent from the dashboard, no code needed.',
  'prev':('Train Cleo on your knowledge','train-cleo'),'next':('Add Cleo to your website','add-cleo'),
  'blocks':[
   ('h2','Change your logo'),
   ('steps',[('Open Configuration','Go to Configuration → Bot Personality → Widget Logo.'),
             ('Upload or pick a logo','Upload a PNG, JPEG, or WebP up to 2 MB, or choose a ready-made Kalamna icon.'),
             ('Set the bot name','The name, like Cleo, shows at the top of the chat window.'),
             ('Reload your website','The new logo appears on the chat button and in the chat header.')]),
   ('h2','What makes a good logo'),
   ('checklist',['Square, at least 256×256 pixels, with about 10% padding','Circular or centered, because the widget crops it into a circle',
                 'Transparent background, so use PNG or WebP','No text: the button is about 40px wide','Readable on both light and dark websites']),
   ('callout','tip','Only the account owner can change the logo. Deleting it brings back the default Kalamna logo, and nothing breaks.')]},

 {'active':'add-cleo','dev':False,'crumb':'Docs  /  Set up Cleo','title':'Add Cleo to your website',
  'lead':'Cleo goes live on your site with one script tag. No developer or backend needed.',
  'prev':('Logo and bot name','logo-and-bot-name'),'next':('Dashboard guide','dashboard-guide'),
  'blocks':[
   ('h2','Add the snippet'),
   ('steps',[('Copy your API key','In the dashboard, open API Key and copy your active key.'),
             ('Choose the settings','Pick mode, theme, language, position, and whether the chat opens on its own.'),
             ('Paste the script','Paste it before </body>, or in your CMS custom code area (WordPress, Webflow, Shopify).'),
             ('Test and review','Open your site, send a message, then review the first chats in the dashboard.')]),
   ('code','HTML',HTML_LIGHT),
   ('h2','Widget options'),
   ('checklist',['Mode: floating for websites, embedded for mobile app WebViews','Theme: light, dark, or auto (follows the visitor’s system)',
                 'Language: Arabic or English. Arabic replies switch to right-to-left on their own','Position: any corner, in floating mode',
                 'Auto-open: open the chat on first load, or wait for a click']),
   ('callout','warning','Keep your API key private. If you regenerate it, the old key stops working right away.')]},

 {'active':'dashboard-guide','dev':False,'crumb':'Docs  /  Manage','title':'Dashboard guide',
  'lead':'Your control center for launching, monitoring, and improving support.',
  'prev':('Add Cleo to your website','add-cleo'),'next':('Team and access','team-and-access'),
  'blocks':[
   ('h2','What each section does'),
   ('cards',[('Overview','Total conversations, response time, satisfaction, active sessions, and reports.'),
             ('Chat History','Full transcripts, search, emotions, and urgent messages in each session.'),
             ('Feedback','Star ratings and comments, linked back to the original chat.'),
             ('Knowledge Base','Upload files or paste text, and track processing status.'),
             ('Configuration','Bot name, tone, style, language, hours, emotion detection, and auto reply.'),
             ('Widget Preview & API Key','Preview the widget in light or dark, and copy or regenerate the key.'),
             ('Employees','Invite owners and staff, and track pending invitations.'),
             ('Personal settings','Your theme, language, password, and profile.')]),
   ('h2','Your daily routine'),
   ('checklist',['Check Overview','Review Chat History and spot urgent sessions','Read Feedback next to the real conversations','Fill knowledge gaps you find'])]},

 {'active':'team-and-access','dev':False,'crumb':'Docs  /  Manage','title':'Team and access',
  'lead':'Invite your team so they can follow conversations and step in when it matters.',
  'prev':('Dashboard guide','dashboard-guide'),'next':('Security and privacy','security-and-privacy'),
  'blocks':[
   ('h2','Roles'),
   ('cards',[('Owner','Full access: configuration, employees, and API key.'),
             ('Staff','Reviews chats, feedback, and knowledge. Can’t change sensitive settings.')]),
   ('h2','Invite a teammate'),
   ('steps',[('Open Employees','In the dashboard, go to Employees.'),
             ('Send the invite','Enter their email and choose Owner or Staff.'),
             ('Track it','Pending invitations stay listed until they’re accepted.')]),
   ('callout','tip','Invite only the people who need dashboard access, and review permissions as your team changes.')]},

 {'active':'security-and-privacy','dev':False,'crumb':'Docs  /  Manage','title':'Security and privacy',
  'lead':'Your workspace, knowledge, and conversations stay tied to your own business.',
  'prev':('Team and access','team-and-access'),'next':('Website','website'),
  'blocks':[
   ('h2','How your data is kept'),
   ('checklist',['Knowledge, chat history, and settings belong to your business account only',
                 'Only owners and staff you invite can see support data','Configuration, employees, and the API key stay with owners']),
   ('h2','Good habits'),
   ('checklist',['Invite only the people who need access','Review permissions regularly',
                 'Regenerate the API key if it was shared too widely','Don’t upload internal material customers don’t need']),
   ('callout','tip','Simple rule: if someone shouldn’t see your support content, they shouldn’t have dashboard access.')]},

 {'active':'website','dev':False,'crumb':'Docs  /  Channels','title':'Website','badge':('Live','live'),
  'lead':'The website widget is live. It’s where your customers chat with Cleo today.',
  'prev':('Security and privacy','security-and-privacy'),'next':('WhatsApp','whatsapp'),
  'blocks':[
   ('h2','Two modes'),
   ('cards',[('Floating','For websites. A chat button sits in a corner and opens on click.'),
             ('Embedded','For mobile apps in a WebView. The chat fills the whole screen.')]),
   ('h2','What customers get'),
   ('checklist',['Replies in Egyptian Arabic, Franco-Arabic, or English','Right-to-left layout as soon as Arabic replies begin',
                 'A retry button if a message fails to send','After 1.5 minutes without activity the chat closes and asks for a star rating']),
   ('p','@@To set it up, follow <a href="docs-add-cleo.html">Add Cleo to your website</a>.')]},

 {'active':'whatsapp','dev':False,'crumb':'Docs  /  Channels','title':'WhatsApp','badge':('Soon','soon'),
  'lead':'Cleo on WhatsApp is planned, together with Messenger and Instagram.',
  'prev':('Website','website'),'next':('Instagram','instagram'),
  'blocks':[
   ('h2','What to expect'),
   ('checklist',['The same Cleo, answering from the same knowledge base','Your history and feedback in the same dashboard']),
   ('callout','tip','@@Interested in early access? <a href="index.html#contact">Contact us</a> to talk about rollout timing.')]},

 {'active':'instagram','dev':False,'crumb':'Docs  /  Channels','title':'Instagram','badge':('Soon','soon'),
  'lead':'Cleo in Instagram and Messenger DMs is planned as part of Meta integrations.',
  'prev':('WhatsApp','whatsapp'),'next':('Roadmap','roadmap'),
  'blocks':[
   ('h2','What to expect'),
   ('checklist',['The same Cleo, answering from the same knowledge base','Your history and feedback in the same dashboard']),
   ('callout','tip','@@Interested in early access? <a href="index.html#contact">Contact us</a> to talk about rollout timing.')]},

 {'active':'roadmap','dev':False,'crumb':'Docs  /  Channels','title':'Roadmap',
  'lead':'What’s live today and what we’re building next.',
  'prev':('Instagram','instagram'),
  'blocks':[
   ('h2','Live now'),
   ('checklist',['Dashboard setup and daily support management','Answers from your own business knowledge',
                 'Website widget with one script tag','Arabic and English, in light and dark','Chat history, feedback, and emotion-aware insights']),
   ('h2','Coming next'),
   ('cards',[('Meta integrations','WhatsApp, Facebook Messenger, and Instagram messaging.'),
             ('Voice support','Spoken conversations with your customers.'),
             ('Expanded analytics','Emotion trends over time and deeper reports.'),
             ('Native mobile SDKs','First-class Android and iOS support, beyond WebView.')]),
   ('callout','tip','@@Want one of these early? <a href="index.html#contact">Contact us</a> to talk about rollout timing.')]},

 # ---- Developers ----
 {'active':'widget-integration','dev':True,'crumb':'Docs / Developers / Get started','title':'Widget integration',
  'lead':'For frontend teams that want a controlled integration in a real website or app.',
  'next':('Configuration attributes','configuration-attributes'),
  'blocks':[
   ('h2','Before you start'),
   ('checklist',['The widget loads from the Kalamna CDN and works with static HTML, React, Angular, Vue, and similar stacks',
                 'Mount it once, high in your app, so it isn’t duplicated on route changes',
                 'For mobile apps, use embedded mode inside a WebView. It isn’t a native SDK',
                 'Using a coding assistant? Copy this page as Markdown so attribute names stay exact']),
   ('h2','Integration steps'),
   ('steps',[('Load the script once','In the app shell, root layout, or site footer.'),
             ('Pass the configuration','The API key is required. Mode defaults to floating. Theme, language, position, and auto-open are recommended.'),
             ('Test Arabic and English','Check the starting language, and that Arabic replies switch the widget to right-to-left.'),
             ('Use the runtime API if needed','Open, close, or change theme and language from your code.'),
             ('Document the setup','Save the final snippet and defaults so the business team knows what’s live.')]),
   ('code','HTML',HTML_DARK),
   ('callout','warning','Don’t commit a real API key to public source control. Keep YOUR_API_KEY as a placeholder in docs and samples.')]},

 {'active':'configuration-attributes','dev':True,'crumb':'Docs / Developers / Reference','title':'Configuration attributes',
  'lead':'Set these on the script tag. Only the API key is required.',
  'prev':('Widget integration','widget-integration'),'next':('Runtime API and events','runtime-api'),
  'blocks':[
   ('h2','Attributes'),
   ('cards_code',[('data-kalamna-api-key','Required. The API key from your dashboard.'),
                  ('data-kalamna-mode','floating (default) for websites, embedded for app WebViews.'),
                  ('data-kalamna-theme','dark (default), light, or auto.'),
                  ('data-kalamna-language','ar (default) or en. Starting language only.'),
                  ('data-kalamna-position','bottom-right (default), bottom-left, top-right, or top-left. Floating only.'),
                  ('data-kalamna-auto-open','true or false (default). Opens the widget on first load.'),
                  ('data-kalamna-show-embedded-close','true or false (default). Adds an X button in embedded mode.'),
                  ('data-kalamna-debug','Turns on console logging for troubleshooting.')]),
   ('h2','Before you ship'),
   ('checklist',['The widget uses Shadow DOM, so your page’s CSS can’t reach it',
                 'Arabic replies switch the widget to right-to-left, even if it started in English',
                 'After 1 minute of inactivity a warning shows; the session closes at 1.5 minutes',
                 'Each session ends with one star rating and an optional comment',
                 'Failed messages show a retry button automatically'])]},

 {'active':'runtime-api','dev':True,'crumb':'Docs / Developers / Reference','title':'Runtime API and events',
  'lead':'@@After the script loads, control the widget with <code class="inline">window.KalamnaWidgetAPI</code> or DOM events.',
  'prev':('Configuration attributes','configuration-attributes'),'next':('Framework examples','framework-examples'),
  'blocks':[
   ('h2','API methods'),('code','JS',JS_METHODS),
   ('h2','DOM events'),('code','JS',JS_EVENTS),
   ('callout','tip','@@In embedded mode, also listen for <code class="inline">kalamna:requestClose</code>. See <a href="docs-dev-embedded-mode.html">Embedded mode</a>.')]},

 {'active':'framework-examples','dev':True,'crumb':'Docs / Developers / Reference','title':'Framework examples',
  'lead':'Copy the example for your stack. Each one loads the script only once.',
  'prev':('Runtime API and events','runtime-api'),'next':('Embedded mode','embedded-mode'),
  'blocks':[
   ('h2','HTML'),('code','HTML',HTML_DARK),
   ('h2','Vanilla JS'),('code','JS',VANILLA),
   ('h2','React'),('code','JSX',REACT),
   ('h2','Vue'),('code','JS',VUE),
   ('h2','Android'),('code','Kotlin',ANDROID),
   ('h2','Flutter'),('code','Dart',FLUTTER),
   ('h2','React Native'),('code','JSX',RN)]},

 {'active':'embedded-mode','dev':True,'crumb':'Docs / Developers / Mobile apps','title':'Embedded mode',
  'lead':'For mobile apps. The chat fills the whole WebView, with no floating button.',
  'prev':('Framework examples','framework-examples'),'next':('Branding and debugging','branding-and-debugging'),
  'blocks':[
   ('h2','Set it up'),
   ('steps',[('Load it in a WebView','Android WebView, Flutter, or React Native WebView, with JavaScript enabled.'),
             ('Set embedded mode','@@<code class="inline">data-kalamna-mode="embedded"</code>'),
             ('Show the close button','@@<code class="inline">data-kalamna-show-embedded-close="true"</code>'),
             ('Handle closing','@@Listen for <code class="inline">kalamna:requestClose</code> and close the screen.')]),
   ('code','HTML',EMB_HTML),
   ('h2','Closing the screen'),
   ('p','@@When the user taps X or <code class="inline">close()</code> is called, the widget emits <code class="inline">kalamna:requestClose</code> before it closes. If your app doesn’t listen for it, the widget closes and leaves an empty screen.'),
   ('code','JS',EMB_CLOSE),
   ('callout','tip','@@Full Android, Flutter, and React Native examples are in <a href="docs-dev-framework-examples.html">Framework examples</a>.')]},

 {'active':'branding-and-debugging','dev':True,'crumb':'Docs / Developers / Branding','title':'Branding and debugging',
  'lead':'Nothing to integrate. Each business’s logo and bot name are applied automatically.',
  'prev':('Embedded mode','embedded-mode'),
  'blocks':[
   ('h2','How branding works'),
   ('checklist',['No new attributes, no extra calls, and no change to the snippet',
                 'The logo shows on the chat button and header; the bot name is the header title and accessibility label',
                 'When a business updates its branding, a page reload shows it',
                 'The same embed works on every site. Each API key gets its own branding']),
   ('h2','If something fails'),
   ('checklist',['Branding can’t load: the widget uses the default logo and name, and chat keeps working',
                 'The API key isn’t valid: the widget shows a configuration error','A logo fails to display: the default logo is used']),
   ('h2','Debugging'),
   ('p','@@Add <code class="inline">data-kalamna-debug</code> to the script tag, or set the debug flag below and reload. The console shows which branding was applied and why a logo was rejected. The API key is never printed, only a short fingerprint.'),
   ('code','JS',DEBUG_JS),
   ('callout','tip','Widget still shows the Kalamna logo? The business hasn’t uploaded one in Configuration → Bot Personality → Widget Logo, or the upload failed.')]},
]

with open(os.path.join(OUT,'docs.css'),'w') as f: f.write(CSS)
with open(os.path.join(OUT,'docs.js'),'w') as f: f.write(JS)
for p in PAGES: build(p)
print('Wrote docs.css, docs.js, and %d docs pages:'%len(PAGES))
for p in PAGES: print('  ',FILES[p['active']])
