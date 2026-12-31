import json
from pathlib import Path

root = Path(__file__).resolve().parent
data_path = root / "academy-data.json"
out_path = root / "deskready-l1-academy.html"
site_out_path = root / "deskready-site" / "index.html"
public_out_path = root / "deskready-site" / "public" / "index.html"

data = json.loads(data_path.read_text(encoding="utf-8"))
data_json = json.dumps(data, ensure_ascii=False, separators=(",", ":"))

html = r"""<!doctype html>
<html lang="en" data-theme="dark">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="theme-color" content="#111110">
<title>TierOne — Free L1 Desktop Support Engineer Prep Course &amp; 427 Interview Q&amp;As</title>
<meta name="description" content="Free self-paced L1 Desktop Support Engineer preparation course, study roadmap, 90 safe Windows 11 &amp; Active Directory labs, 427 real interview questions &amp; answers, and an AI Mock Interview Coach.">
<meta name="keywords" content="L1 desktop support engineer, desktop support interview questions and answers, desktop support preparation, L1 IT support course free, helpdesk L1 troubleshooting, Active Directory L1 support, Windows 11 desktop support roadmap, desktop support engineer fresher India, TierOne">
<meta name="author" content="TierOne">
<meta name="robots" content="index, follow, max-snippet:-1, max-image-preview:large, max-video-preview:-1">
<link rel="canonical" href="https://tierone-prep.web.app/">
<meta property="og:type" content="website">
<meta property="og:locale" content="en_IN">
<meta property="og:site_name" content="TierOne">
<meta property="og:title" content="TierOne — Free L1 Desktop Support Engineer Prep Course &amp; Interview Guide">
<meta property="og:description" content="Custom-pace L1 Desktop Support study roadmap with 45 core topics, 90 hands-on Windows &amp; Active Directory labs, 427 real interview Q&amp;As, and an AI Mock Interview Coach.">
<meta property="og:url" content="https://tierone-prep.web.app/">
<meta property="og:image" content="https://tierone-prep.web.app/assets/og-banner.jpg">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="TierOne — L1 Desktop Support Engineer Prep &amp; 427 Interview Q&amp;As">
<meta name="twitter:description" content="Customizable-pace roadmap, 90 safe Windows &amp; AD labs, 427 real interview Q&amp;As + AI Mock Coach — 100% free.">
<meta name="twitter:image" content="https://tierone-prep.web.app/assets/og-banner.jpg">
<script type="application/ld+json">__SEO_LD_JSON__</script>
<link rel="icon" type="image/svg+xml" href="data:image/svg+xml,%3Csvg%20xmlns='http://www.w3.org/2000/svg'%20viewBox='0%200%2036%2036'%3E%3Crect%20width='36'%20height='36'%20rx='9.5'%20fill='%23e8683e'/%3E%3Cpath%20d='M10.5%2014.3L18%208.9L25.5%2014.3M10.5%2020.3L18%2014.9L25.5%2020.3M10.5%2026.3L18%2020.9L25.5%2026.3'%20fill='none'%20stroke='%23ffffff'%20stroke-width='3.2'%20stroke-linecap='round'%20stroke-linejoin='round'/%3E%3C/svg%3E">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Comic+Neue:wght@400;700&family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500;600&family=Lora:ital,wght@0,400;0,600;0,700;1,400&family=Merriweather:ital,wght@0,400;0,700;1,400&family=Outfit:wght@500;600;700;800&family=Work+Sans:wght@400;500;600;700&display=swap" rel="stylesheet">
<style>
:root{
  color-scheme:light;
  --bg:#f4f3ef;
  --surface:#ffffff;
  --surface2:#faf9f6;
  --hover:#efece6;
  --ink:#141413;
  --ink2:#3d3c38;
  --muted:#57534e;
  --line:#e5e2da;
  --line-strong:#cfcbc0;
  --primary:#141413;
  --primary-hover:#2c2c29;
  --on-primary:#ffffff;
  --accent:#c84b24;
  --accent-hover:#ad3d1a;
  --accent-soft:rgba(200,75,36,.09);
  --accent-border:rgba(200,75,36,.28);
  --green:#1e7a4e;
  --green-soft:#ecf7f1;
  --green-border:#b6e3ca;
  --amber:#a86400;
  --amber-soft:#fef6e4;
  --amber-border:#f7dc9c;
  --red:#b42318;
  --red-soft:#fef2f2;
  --red-border:#fecaca;
  --code-bg:#efece6;
  --code-border:#e5e2dc;
  --h1-color:#c84b24;
  --h1-line:rgba(200,75,36,.32);
  --h2-color:#1d5fa7;
  --h3-color:#154673;
  --h4-color:#1d5fa7;
  --h5-color:#4b5563;
  --h6-color:#6b7280;
  --header-h:60px;
  --shadow:0 1px 2px rgba(20,20,19,.04);
  --shadow-lg:0 18px 40px rgba(20,20,19,.12);
  --radius:12px;
  --radius-sm:8px;
  --heading:"Outfit",-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif;
  --sans:"Work Sans",-apple-system,BlinkMacSystemFont,"Segoe UI",Inter,Roboto,sans-serif;
  --mono:ui-monospace,SFMono-Regular,Menlo,Consolas,"Liberation Mono",monospace;
}
[data-theme="dark"]{
  color-scheme:dark;
  --bg:#111110;
  --surface:#191917;
  --surface2:#22221f;
  --hover:#2b2b27;
  --ink:#f5f4f0;
  --ink2:#d4d2ca;
  --muted:#9b988f;
  --line:#2d2c28;
  --line-strong:#42403a;
  --primary:#f5f4f0;
  --primary-hover:#e2e0d8;
  --on-primary:#141413;
  --accent:#e8683e;
  --accent-hover:#f17d56;
  --accent-soft:rgba(232,104,62,.14);
  --accent-border:rgba(232,104,62,.34);
  --green:#34d399;
  --green-soft:rgba(52,211,153,.13);
  --green-border:rgba(52,211,153,.3);
  --amber:#fbbf24;
  --amber-soft:rgba(251,191,36,.13);
  --amber-border:rgba(251,191,36,.3);
  --red:#f87171;
  --red-soft:rgba(248,113,113,.13);
  --red-border:rgba(248,113,113,.3);
  --code-bg:#252420;
  --code-border:#34322d;
  --h1-color:#f17d56;
  --h1-line:rgba(232,104,62,.38);
  --h2-color:#6cb6ff;
  --h3-color:#8ecae6;
  --h4-color:#7cc4fa;
  --h5-color:#b8b4aa;
  --h6-color:#9b988f;
  --shadow:0 1px 2px rgba(0,0,0,.35);
  --shadow-lg:0 18px 42px rgba(0,0,0,.55);
}
*{box-sizing:border-box;scrollbar-width:thin;scrollbar-color:var(--line-strong) transparent}
[hidden]{display:none !important}
::-webkit-scrollbar{width:7px;height:7px}
::-webkit-scrollbar-track{background:transparent}
::-webkit-scrollbar-thumb{background:var(--line-strong);border-radius:99px}
::-webkit-scrollbar-thumb:hover{background:var(--muted)}
html{scroll-behavior:smooth;scroll-padding-top:calc(var(--header-h) + 16px)}
body{
  margin:0;
  background:var(--bg);
  color:var(--ink);
  font:14px/1.55 var(--sans);
  -webkit-font-smoothing:antialiased;
}
h1,h2,h3{font-family:var(--heading)}
button,input,select,textarea{font:inherit;color:inherit}
button{cursor:pointer}
button:focus-visible,a:focus-visible,input:focus-visible,select:focus-visible,textarea:focus-visible,[tabindex]:focus-visible{
  outline:2px solid var(--accent);
  outline-offset:2px;
}
a{color:var(--accent);text-decoration:none}
a:hover{text-decoration:underline}
code{
  font-family:var(--mono);font-size:12px;
  background:var(--surface2);border:1px solid var(--line);
  padding:2px 6px;border-radius:5px;
}
.ico{width:16px;height:16px;flex:none;display:inline-block;vertical-align:middle}
.ico-sm{width:14px;height:14px;flex:none;display:inline-block;vertical-align:middle}

@media(prefers-reduced-motion:reduce){
  html{scroll-behavior:auto}
  *,*::before,*::after{transition-duration:.01ms !important;animation-duration:.01ms !important}
}

/* Modern Top-Nav Studio Shell (Zero AI-Dashboard Sidebar Clutter) */
.shell{min-height:100vh;display:flex;flex-direction:column}
.topbar{
  height:var(--header-h);
  background:var(--surface);
  border-bottom:1px solid var(--line);
  position:sticky;top:0;z-index:30;
}
.topbar-inner{
  max-width:1280px;height:100%;margin:0 auto;padding:0 24px;
  display:flex;align-items:center;justify-content:space-between;gap:12px;flex-wrap:nowrap;
}
.top-left{display:flex;align-items:center;gap:18px;min-width:0;flex:1 1 auto}
.brand,.brand:hover,.brand:focus{display:flex;align-items:center;gap:10px;text-decoration:none;color:var(--ink);flex:none}
.brand:hover .brand-mark{filter:brightness(1.08)}
.brand-mark{
  width:34px;height:34px;color:var(--accent);
  display:grid;place-items:center;flex:none;
}
.brand-mark svg,.auth-head-mark svg{width:100%;height:100%;display:block}
.brand-text b{font-family:var(--heading);font-size:17px;font-weight:800;letter-spacing:-.03em;display:block;line-height:1.1}
.brand-accent{color:var(--accent)}

.topnav{display:flex;align-items:center;gap:2px;height:100%;min-width:0;flex:0 1 auto}
.nav-btn{
  position:relative;height:100%;display:inline-flex;align-items:center;gap:6px;
  border:0;background:transparent;color:var(--muted);
  padding:0 10px;font-size:13px;font-weight:600;white-space:nowrap;flex-shrink:0;
  transition:color .15s;
}
.nav-btn:hover{color:var(--ink)}
.nav-btn.active{color:var(--ink);font-weight:700}
.nav-btn.active::after{
  content:"";position:absolute;left:10px;right:10px;bottom:0;height:2.5px;
  background:var(--accent);border-radius:2px 2px 0 0;
}
.nav-badge{
  font-family:var(--mono);font-size:10px;font-weight:700;padding:1px 6px;border-radius:99px;
  background:var(--surface2);border:1px solid var(--line);color:var(--ink2);
}
.nav-badge.amber{background:var(--amber-soft);border-color:var(--amber-border);color:var(--amber)}

.top-right{display:flex;align-items:center;gap:8px;position:relative;flex:none;min-width:0}
.search-wrap{position:relative;width:min(256px,24vw);min-width:0;flex:0 1 auto}
.icon-btn.search-compact-btn{display:none;white-space:nowrap;font-size:12px;gap:5px}
.search-compact-btn .compact-kbd{
  font-family:var(--mono);font-size:10px;color:var(--muted);
  border:1px solid var(--line);background:var(--surface2);border-radius:4px;padding:1px 5px;
}
.search-global{
  width:100%;border:1px solid var(--line);background:var(--surface2);
  border-radius:8px;padding:7px 54px 7px 30px;font-size:12.5px;outline:none;
  text-overflow:ellipsis;transition:border-color .15s,box-shadow .15s;
}
.search-ico{position:absolute;left:9px;top:50%;transform:translateY(-50%);color:var(--muted);pointer-events:none}
.search-global:focus,.field:focus{
  border-color:var(--accent);box-shadow:0 0 0 3px var(--accent-soft);outline:none;
}
.kbd-hint{
  position:absolute;right:7px;top:50%;transform:translateY(-50%);
  font-family:var(--mono);font-size:10px;color:var(--muted);border:1px solid var(--line);
  background:var(--surface);border-radius:4px;padding:1px 5px;pointer-events:none;
}
.search-dropdown{
  position:absolute;top:calc(100% + 6px);left:0;right:0;min-width:300px;
  background:var(--surface);border:1px solid var(--line-strong);border-radius:10px;
  box-shadow:var(--shadow-lg);z-index:45;max-height:380px;overflow:auto;display:none;
}
.search-dropdown.open{display:block}
.search-group-label{
  font-size:10px;font-weight:700;text-transform:uppercase;letter-spacing:.08em;
  color:var(--muted);padding:8px 12px 4px;background:var(--surface2);border-bottom:1px solid var(--line);
}
.search-item{
  width:100%;text-align:left;border:0;background:transparent;
  padding:9px 12px;display:flex;flex-direction:column;gap:2px;border-bottom:1px solid var(--line);
}
.search-item:last-child{border-bottom:0}
.search-item:hover{background:var(--hover)}
.search-item b{font-size:12.5px;color:var(--ink)}
.search-item small{font-size:11px;color:var(--muted)}

.icon-btn{
  border:1px solid var(--line);background:var(--surface);color:var(--ink2);
  border-radius:8px;min-width:34px;height:34px;padding:0 10px;
  display:inline-flex;align-items:center;justify-content:center;gap:6px;
  font-size:12px;font-weight:600;transition:background .15s,border-color .15s;
}
.icon-btn:hover{background:var(--hover);border-color:var(--line-strong)}
.cloud-pill{max-width:165px}
.cloud-pill span{white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.cloud-dot{width:7px;height:7px;border-radius:50%;background:var(--muted);flex:none}
.cloud-dot.online{background:var(--green)}

.menu-wrap{position:relative}
.popover-menu{
  position:absolute;right:0;top:calc(100% + 6px);min-width:210px;
  background:var(--surface);border:1px solid var(--line-strong);border-radius:10px;
  box-shadow:var(--shadow-lg);padding:6px;z-index:45;display:none;
}
.popover-menu.open{display:block}
.pop-item{
  width:100%;text-align:left;border:0;background:transparent;border-radius:7px;
  padding:8px 10px;font-size:12.5px;font-weight:600;display:flex;align-items:center;justify-content:space-between;
}
.pop-item:hover{background:var(--hover)}
.pop-item.danger{color:var(--red)}
.pop-item.accent{color:var(--accent)}
.pop-divider{height:1px;background:var(--line);margin:5px 4px}
.pop-meta{font-size:11px;color:var(--muted);padding:6px 10px;border-bottom:1px solid var(--line);margin-bottom:4px;display:flex;align-items:center;gap:6px}

.mobile-menu{display:none}
.mobile-drawer{
  display:none;background:var(--surface);border-bottom:1px solid var(--line);
  padding:10px 16px;gap:6px;flex-direction:column;
}
.mobile-drawer.open{display:flex}
.mobile-drawer .nav-btn{height:auto;padding:10px 12px;border-radius:8px;justify-content:space-between}
.mobile-drawer .nav-btn.active{background:var(--accent-soft);color:var(--accent)}
.mobile-drawer .nav-btn.active::after{display:none}

/* Main Content */
.content{max-width:1280px;width:100%;margin:0 auto;padding:24px 24px 36px;flex:1}
.site-footer{
  max-width:1280px;width:100%;margin:0 auto;padding:14px 24px 24px;
  border-top:1px solid var(--line);display:flex;align-items:center;justify-content:space-between;
  gap:12px;flex-wrap:wrap;font-size:12px;color:var(--muted);
}
.site-footer-links{display:flex;align-items:center;gap:14px;flex-wrap:wrap}
.site-footer-links a{color:var(--muted);text-decoration:none;transition:color .14s}
.site-footer-links a:hover{color:var(--ink)}
.view{display:none}
.view.active{display:block}
.eyebrow{font-family:var(--mono);font-size:10.5px;letter-spacing:.07em;color:var(--accent);font-weight:700;text-transform:uppercase}
.page-head{display:flex;justify-content:space-between;align-items:flex-end;gap:16px;margin-bottom:20px;flex-wrap:wrap}
.page-head h1{font-size:24px;line-height:1.25;margin:4px 0 0;letter-spacing:-.025em;font-weight:600}
.page-head p{margin:4px 0 0;color:var(--muted);font-size:13.5px;max-width:650px}

.btn{
  border:1px solid var(--line);background:var(--surface);color:var(--ink);
  border-radius:8px;padding:8px 14px;font-weight:600;font-size:12.5px;min-height:36px;
  display:inline-flex;align-items:center;justify-content:center;gap:6px;
  transition:background .15s,border-color .15s;
}
.btn:hover{background:var(--hover);border-color:var(--line-strong)}
.btn.primary{background:var(--primary);border-color:var(--primary);color:var(--on-primary)}
.btn.primary:hover{background:var(--primary-hover);border-color:var(--primary-hover)}
.btn.accent{background:var(--accent);border-color:var(--accent);color:#fff}
.btn.accent:hover{background:var(--accent-hover);border-color:var(--accent-hover)}
.btn.soft{background:var(--accent-soft);border-color:var(--accent-border);color:var(--accent)}
.btn.green{background:var(--green-soft);border-color:var(--green-border);color:var(--green)}
.btn.amber{background:var(--amber-soft);border-color:var(--amber-border);color:var(--amber)}
.btn.danger{background:var(--red);border-color:var(--red);color:#fff}
.btn.danger:hover{opacity:.92}
.btn.small{padding:5px 10px;font-size:11.5px;border-radius:7px;min-height:30px}
.btn:disabled{opacity:.45;cursor:not-allowed}
.link-btn{
  border:0;background:transparent;padding:0;font-size:12px;font-weight:600;
  color:var(--accent);cursor:pointer;display:inline-flex;align-items:center;gap:4px;
}
.link-btn:hover{text-decoration:underline}

.card{
  background:var(--surface);border:1px solid var(--line);
  border-radius:var(--radius);box-shadow:var(--shadow);padding:20px;
}
.muted{color:var(--muted)}
.small{font-size:12px;color:var(--muted)}
.progress{height:6px;background:var(--surface2);border:1px solid var(--line);border-radius:99px;overflow:hidden}
.progress>span{display:block;height:100%;background:var(--accent);border-radius:99px;transition:width .25s}

.pill{
  display:inline-flex;align-items:center;gap:5px;padding:3px 8px;border-radius:6px;
  background:var(--surface2);border:1px solid var(--line);color:var(--ink2);
  font-size:11px;font-weight:650;white-space:nowrap;
}
.pill.high{background:var(--amber-soft);border-color:var(--amber-border);color:var(--amber)}
.pill.done{background:var(--green-soft);border-color:var(--green-border);color:var(--green)}
.pill.brand{background:var(--accent-soft);border-color:var(--accent-border);color:var(--accent)}

/* Asymmetric Editorial Today Workspace (Replaces AI-Template Dark Hero + 4 Boxes) */
.today-grid{display:grid;grid-template-columns:1.55fr .95fr;gap:16px;align-items:start}
.focus-card{
  background:var(--surface);border:1px solid var(--line);border-top:3px solid var(--accent);
  border-radius:var(--radius);box-shadow:var(--shadow);padding:24px;
}
.focus-card-top{display:flex;justify-content:space-between;align-items:center;gap:10px;flex-wrap:wrap}
.plan-pill-btn{
  display:inline-flex;align-items:center;gap:5px;padding:4px 10px;border-radius:99px;
  border:1px solid var(--line-strong);background:var(--surface2);color:var(--ink2);
  font-size:11.5px;font-weight:650;cursor:pointer;transition:border-color .15s,background .15s,color .15s;
}
.plan-pill-btn:hover{border-color:var(--accent-border);background:var(--accent-soft);color:var(--accent)}
.plan-popover{width:min(335px,calc(100vw - 24px));padding:10px}
.plan-pop-title{font-size:11px;font-weight:700;text-transform:uppercase;letter-spacing:.06em;color:var(--muted);padding:3px 6px 6px}
.plan-scope-seg{
  display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:4px;padding:3px;
  background:var(--surface2);border:1px solid var(--line);border-radius:8px;margin-bottom:6px;
}
.plan-scope-seg button{
  border:0;background:transparent;color:var(--muted);font-size:11.5px;font-weight:650;
  padding:6px 4px;border-radius:6px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;
  transition:background .12s,color .12s,box-shadow .12s;
}
.plan-scope-seg button:hover{color:var(--ink)}
.plan-scope-seg button.active{background:var(--surface);color:var(--ink);box-shadow:0 1px 2px rgba(0,0,0,.18)}
.plan-scope-sub{
  display:flex;justify-content:space-between;align-items:center;gap:8px;
  padding:2px 6px 6px;font-size:11.5px;color:var(--muted);
}
.plan-opt-list{display:grid;gap:2px}
.plan-opt-btn{
  width:100%;display:flex;justify-content:space-between;align-items:center;gap:8px;
  border:0;background:transparent;color:var(--ink2);padding:7px 8px;border-radius:6px;
  font-size:12.5px;font-weight:600;text-align:left;
}
.plan-opt-btn:hover{background:var(--hover);color:var(--ink)}
.plan-opt-btn.active{background:var(--accent-soft);color:var(--accent);font-weight:700}
.plan-opt-btn span.small{font-size:11px;white-space:nowrap}
.plan-custom-row{display:flex;gap:6px;padding:6px 4px 2px;align-items:center}
.plan-custom-row input{flex:1;min-width:0;padding:6px 8px}
.plan-pace-hint{font-size:11.5px;line-height:1.4;padding:4px 6px 2px;color:var(--muted)}
.plan-pace-hint.warn{color:var(--amber)}
.plan-pace-hint.good{color:var(--green)}
.rail-plan-row{
  display:flex;align-items:center;justify-content:space-between;gap:8px;
  padding-bottom:6px;border-bottom:1px solid var(--line);margin-bottom:2px;
}
.rail-plan-row select{flex:1;min-width:0;padding:6px 8px;font-size:12px;font-weight:600}
.topic-row.is-outside-plan{opacity:.58}
.focus-card h1{font-size:24px;line-height:1.25;margin:10px 0 14px;letter-spacing:-.025em;font-weight:600}
.focus-card p{color:var(--muted);margin:0 0 16px;font-size:14px;max-width:600px}
.today-meta-strip{display:flex;flex-wrap:wrap;align-items:center;gap:8px;margin:0 0 18px}

.readiness-card{display:flex;flex-direction:column;gap:12px}
.readiness-head{display:flex;justify-content:space-between;align-items:baseline;gap:10px}
.readiness-bar{height:8px;background:var(--surface2);border:1px solid var(--line);border-radius:99px;overflow:hidden}
.readiness-bar>span{display:block;height:100%;background:var(--accent);border-radius:99px;transition:width .35s}
.metric-mini-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:7px}
.metric-row{
  width:100%;display:flex;justify-content:space-between;align-items:center;gap:8px;
  border:1px solid var(--line);background:var(--surface2);border-radius:8px;
  padding:8px 10px;text-align:left;transition:border-color .15s,background .15s;
}
.metric-row:hover{border-color:var(--line-strong);background:var(--hover)}
.metric-row.warn{border-color:var(--amber-border);background:var(--amber-soft)}
.metric-row.full{grid-column:1 / -1}
.metric-row-val{font-family:var(--mono);font-weight:750;font-size:12.5px}

.phase-rows{display:grid;gap:2px}
.phase-row{
  width:100%;border:0;background:transparent;text-align:left;
  display:grid;grid-template-columns:minmax(0,2.2fr) 74px minmax(80px,.85fr) 44px;
  gap:12px;align-items:center;padding:10px 8px;border-bottom:1px solid var(--line);
  border-radius:6px;transition:background .12s;
}
.phase-row:hover{background:var(--hover)}
.phase-row:last-child{border-bottom:0}
.phase-row-name{
  font-size:13px;font-weight:600;color:var(--ink);line-height:1.35;
  display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden;
}
.phase-row-days{font-family:var(--mono);font-size:11px;color:var(--muted)}
.phase-row-count{font-family:var(--mono);font-size:12px;text-align:right;font-weight:650;color:var(--ink2)}

/* Curriculum */
.curriculum-wrap{display:grid;grid-template-columns:288px minmax(0,1fr);gap:16px;align-items:start}
.curriculum-wrap.is-notes-expanded{grid-template-columns:minmax(0,1fr)}
.curriculum-wrap.is-notes-expanded .topic-rail{display:none}
.topic-rail{position:sticky;top:calc(var(--header-h) + 16px);max-height:calc(100vh - var(--header-h) - 32px);display:flex;flex-direction:column;padding:12px}
.rail-filters{display:grid;gap:7px;margin-bottom:10px}
.field{
  width:100%;border:1px solid var(--line);border-radius:8px;
  background:var(--surface2);padding:8px 10px;color:var(--ink);font-size:12.5px;
}
.rail-status-pills{display:flex;gap:4px;flex-wrap:wrap}
.chip-filter{
  border:1px solid var(--line);background:var(--surface);color:var(--muted);
  border-radius:6px;padding:4px 9px;font-size:11px;font-weight:650;min-height:28px;
}
.chip-filter:hover{background:var(--hover);color:var(--ink)}
.chip-filter.active{background:var(--accent-soft);border-color:var(--accent-border);color:var(--accent)}

.rail-list{overflow:auto;display:grid;gap:4px;padding-right:2px}
.rail-notes-bar-btn{
  width:100%;display:flex;align-items:center;justify-content:space-between;gap:8px;
  border:1px solid var(--line);background:var(--surface2);color:var(--ink);
  border-radius:8px;padding:7px 10px;font-size:12px;font-weight:650;cursor:pointer;
  transition:border-color .15s,background .15s,color .15s;
}
.rail-notes-bar-btn:hover{border-color:var(--accent-border);background:var(--hover);color:var(--accent)}
.rail-notes-bar-btn.has-notes{border-color:var(--accent-border);background:var(--accent-soft)}
.rail-notes-bar-left{display:inline-flex;align-items:center;gap:6px;min-width:0}
.rail-notes-bar-count{font-family:var(--mono);font-size:11px;font-weight:700;color:var(--muted)}
.rail-notes-bar-btn.has-notes .rail-notes-bar-count{color:var(--accent)}
.topic-row{
  width:100%;display:grid;grid-template-columns:36px minmax(0,1fr) auto;align-items:center;gap:8px;
  background:var(--surface);border:1px solid var(--line);border-radius:8px;
  padding:10px 10px 10px 12px;text-align:left;cursor:pointer;transition:border-color .15s,background .15s;
}
.topic-row:hover{border-color:var(--line-strong);background:var(--hover)}
.topic-row.active{border-color:var(--accent);background:var(--accent-soft)}
.topic-row:focus-visible{outline:2px solid var(--accent);outline-offset:1px}
.day-badge{
  font-family:var(--mono);background:var(--surface2);border:1px solid var(--line);border-radius:6px;
  padding:4px 2px;text-align:center;font-size:10px;font-weight:700;color:var(--ink2);
  font-variant-numeric:tabular-nums;
}
.topic-row.active .day-badge{background:var(--accent);border-color:var(--accent);color:#fff}
.topic-row b{
  font-size:12px;line-height:1.3;font-weight:650;
  display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden;
}
.topic-row small{font-size:10.5px;color:var(--muted);display:block}
.rail-row-icons{display:flex;align-items:center;gap:4px;flex:none}
.rail-note-btn{
  width:22px;height:22px;border:1px solid transparent;border-radius:6px;padding:0;
  background:transparent;color:var(--accent);display:grid;place-items:center;cursor:pointer;
  transition:background .14s,border-color .14s,transform .12s;
}
.rail-note-btn:hover{background:var(--accent-soft);border-color:var(--accent-border);transform:translateY(-1px)}
.rail-note-btn svg{width:13px;height:13px;display:block}
.row-status-icon{display:grid;place-items:center;width:16px}
.row-status-icon.completed{color:var(--green)}
.row-status-icon.in-progress{color:var(--accent)}
.row-status-icon.doubt{color:var(--amber)}
.row-status-icon.pending{color:var(--muted);opacity:.4}

.lesson{padding:24px;width:100%}
.lesson-top{display:flex;justify-content:space-between;align-items:flex-start;gap:14px;flex-wrap:wrap}
.lesson-meta{display:flex;gap:6px;flex-wrap:wrap;align-items:center;margin-bottom:6px}
.lesson h2{font-size:21px;line-height:1.25;margin:2px 0 5px;letter-spacing:-.02em;font-weight:800}
.lesson-objective{font-size:13.5px;color:var(--muted);margin:0}

.seg{
  display:inline-flex;background:var(--surface2);border:1px solid var(--line);
  border-radius:8px;padding:3px;gap:2px;flex-wrap:wrap;
}
.seg button{
  border:0;background:transparent;color:var(--muted);
  padding:5px 10px;border-radius:6px;font-size:11.5px;font-weight:650;min-height:28px;
  transition:background .15s,color .15s;
}
.seg button:hover{color:var(--ink)}
.seg button.active{background:var(--surface);color:var(--ink);box-shadow:0 1px 2px rgba(0,0,0,.08)}
.seg button.active[data-val="completed"]{background:var(--green-soft);color:var(--green)}
.seg button.active[data-val="doubt"]{background:var(--amber-soft);color:var(--amber)}
.seg button.active[data-val="in-progress"]{background:var(--accent-soft);color:var(--accent)}

.lesson-intro{
  margin-top:14px;padding:12px 14px;border-radius:8px;
  background:var(--surface2);border-left:3px solid var(--accent);
  border-top:1px solid var(--line);border-right:1px solid var(--line);border-bottom:1px solid var(--line);
  font-size:13.5px;color:var(--ink2);
}
.tabs{
  display:inline-flex;gap:3px;padding:3px;border-radius:10px;
  background:var(--surface2);border:1px solid var(--line);
  margin:16px 0 16px;flex-wrap:wrap;
}
.tab{
  border:1px solid transparent;background:transparent;color:var(--muted);
  border-radius:7px;padding:6px 12px;font-size:12.5px;font-weight:600;min-height:32px;
  display:inline-flex;align-items:center;gap:6px;transition:background .15s,color .15s,border-color .15s,box-shadow .15s;
}
.tab:hover{background:var(--hover);color:var(--ink)}
.tab.active{background:var(--surface);border-color:var(--line-strong);color:var(--ink);font-weight:700;box-shadow:var(--shadow)}

.learn-list{list-style:none;padding:0;margin:0;display:grid;gap:8px}
.learn-item{
  background:var(--surface2);border:1px solid var(--line);border-radius:9px;
  transition:border-color .15s;overflow:hidden;
}
.learn-item:hover{border-color:var(--line-strong)}
.learn-item.open{border-color:var(--accent-border);background:var(--surface)}
.learn-head{display:flex;align-items:flex-start;gap:10px;padding:10px 12px}
.learn-head input{margin-top:4px;accent-color:var(--green);flex:none;cursor:pointer;width:15px;height:15px}
.learn-trigger{
  flex:1;min-width:0;border:0;background:transparent;padding:0;text-align:left;
  display:flex;align-items:flex-start;justify-content:space-between;gap:10px;
  font-size:13.5px;font-weight:500;line-height:1.45;color:var(--ink);
}
.learn-item.checked .learn-trigger-txt{text-decoration:line-through;color:var(--muted)}
.learn-chev{color:var(--muted);flex:none;margin-top:3px;transition:transform .15s}
.learn-item.open .learn-chev{transform:rotate(180deg);color:var(--accent)}
.learn-guide{
  padding:10px 14px 12px 37px;border-top:1px solid var(--line);
  background:var(--surface2);font-size:13px;line-height:1.55;
}
.learn-scope-label{
  font-family:var(--mono);font-size:10px;font-weight:700;text-transform:uppercase;
  letter-spacing:.07em;color:var(--accent);margin-bottom:5px;
}
.learn-bullets{margin:0 0 8px;padding-left:18px;color:var(--ink);display:grid;gap:5px}
.learn-skip{
  font-size:12px;color:var(--muted);background:var(--surface);
  border:1px solid var(--line);border-radius:6px;padding:6px 10px;
}
.net-diagram-card{
  margin-bottom:14px;padding:12px 14px;border-radius:10px;
  background:var(--surface2);border:1px solid var(--line);
}
.net-diagram-card svg{width:100%;height:auto;display:block}

.resource-links{display:flex;flex-wrap:wrap;gap:8px;margin-top:16px;align-items:center}
.resource-links a{
  font-size:12px;font-weight:600;border:1px solid var(--line);border-radius:8px;
  padding:7px 11px;background:var(--surface);color:var(--ink2);display:inline-flex;align-items:center;gap:5px;
}
.resource-links a:hover{border-color:var(--accent-border);color:var(--accent);text-decoration:none}
.video-recap-note{
  margin-top:8px;font-size:12px;color:var(--muted);line-height:1.45;
  display:inline-flex;align-items:center;gap:6px;flex-wrap:wrap;
  padding:5px 10px;border-radius:7px;background:var(--surface2);border:1px solid var(--line);
}
.video-recap-note b{color:var(--ink);font-weight:650}

.note-shell{
  border:1px solid var(--line);border-radius:12px;background:var(--surface2);
  box-shadow:var(--shadow);
}
.note-top{
  display:flex;justify-content:space-between;align-items:center;gap:10px;flex-wrap:wrap;
  padding:10px 14px;border-bottom:1px solid var(--line);background:var(--surface);
  border-radius:11px 11px 0 0;
}
.note-title-wrap{display:flex;align-items:center;gap:8px;flex:1;min-width:200px}
.note-title-icon{
  width:26px;height:26px;border-radius:7px;flex:none;
  display:grid;place-items:center;color:var(--accent);
  background:var(--accent-soft);border:1px solid var(--accent-border);
}
.note-title-input{
  width:100%;max-width:460px;border:1px solid transparent;background:transparent;color:var(--ink);
  font:700 14px/1.3 var(--heading);padding:4px 8px;border-radius:7px;outline:none;
  transition:border-color .14s,background .14s;
}
.note-title-input:hover{border-color:var(--line)}
.note-title-input:focus{border-color:var(--accent);background:var(--surface2)}
.note-title-input::placeholder{color:var(--muted);font-weight:600}
.note-toolbar{
  position:sticky;top:var(--header-h);z-index:20;
  display:flex;align-items:center;gap:6px;flex-wrap:wrap;
  padding:8px 12px;border-bottom:1px solid var(--line);background:var(--surface2);
  box-shadow:0 4px 14px -8px rgba(0,0,0,.22);
}
.note-tool-group{
  display:inline-flex;align-items:center;gap:1px;padding:2px;
  background:var(--surface);border:1px solid var(--line);border-radius:8px;
}
.note-tool-group.is-right{margin-left:auto}
@media(max-width:980px){.note-tool-group.is-right{margin-left:0}}
.note-tool-vsep{width:1px;height:18px;background:var(--line);margin:0 2px;flex:none}
.note-tool-sep{width:1px;height:18px;background:var(--line-strong);margin:0 3px;flex:none}
.note-tool-btn{
  border:1px solid transparent;background:transparent;color:var(--ink2);
  border-radius:6px;min-width:28px;height:28px;padding:0 7px;
  display:inline-flex;align-items:center;justify-content:center;gap:4px;
  font-size:12px;font-weight:650;transition:background .12s,border-color .12s,color .12s;
}
.note-tool-btn:hover{background:var(--hover);border-color:transparent;color:var(--ink)}
.note-tool-btn.active{background:var(--accent-soft);border-color:var(--accent-border);color:var(--accent)}
.note-tool-btn:disabled{opacity:.35;cursor:not-allowed;pointer-events:none}
.note-tool-select{
  height:28px;padding:0 6px;border:1px solid transparent;border-radius:6px;
  background:transparent;color:var(--ink2);font-size:12px;font-weight:600;cursor:pointer;
  transition:background .12s,color .12s,border-color .12s;
}
.note-tool-select:hover,.note-tool-select:focus{background:var(--hover);color:var(--ink);outline:none}
.note-tool-select option{background:var(--surface);color:var(--ink)}
.note-font-select{max-width:136px}
.note-size-select{min-width:56px;font-variant-numeric:tabular-nums}
.note-float-bar .note-tool-select{
  height:28px;font-size:11.5px;padding:0 5px;background:var(--surface2);border:1px solid var(--line);
}
.note-float-bar .note-font-select{max-width:112px}
.note-float-bar .note-size-select{min-width:48px}
.note-color-letter{
  display:inline-flex;flex-direction:column;align-items:center;line-height:1;font-weight:750;font-size:12.5px;
}
.note-color-bar{width:13px;height:2.5px;border-radius:2px;margin-top:1px}
.note-swatch-custom{
  width:22px;height:22px;padding:0;border:1px solid var(--line-strong);border-radius:999px;
  background:transparent;cursor:pointer;overflow:hidden;
}
.note-inline-bar{
  position:sticky;top:calc(var(--header-h) + 46px);z-index:19;
  display:flex;align-items:center;gap:8px;flex-wrap:wrap;
  padding:9px 12px;border-bottom:1px solid var(--line);background:var(--surface);
}
.note-float-bar{
  position:fixed;z-index:85;
  display:flex;flex-direction:column;gap:6px;
  padding:5px;border-radius:10px;
  background:var(--surface);border:1px solid var(--line-strong);
  box-shadow:var(--shadow-lg);
  max-width:calc(100vw - 20px);
}
.note-float-bar[hidden]{display:none !important}
.note-float-row{display:flex;align-items:center;gap:2px;flex-wrap:wrap}
.note-float-bar .note-tool-btn{min-width:28px;height:28px;padding:0 7px;font-size:12px}
.note-float-bar .note-tool-sep{height:16px;margin:0 3px}
.note-float-link{
  display:flex;align-items:center;gap:6px;padding:4px 3px 2px;border-top:1px solid var(--line);
}
.note-float-link[hidden]{display:none !important}
.note-float-link input{width:min(230px,56vw);padding:5px 8px;font-size:12px;min-height:30px}
.note-color-wrap{position:relative;display:inline-flex;align-items:center}
.note-color-pop{
  position:absolute;top:calc(100% + 6px);left:0;z-index:45;
  width:min(308px,calc(100vw - 24px));max-height:calc(100vh - 130px);overflow-y:auto;padding:9px 10px;
  background:var(--surface);border:1px solid var(--line-strong);
  border-radius:11px;box-shadow:var(--shadow-lg);display:grid;gap:7px;white-space:normal;
}
.note-color-pop[hidden]{display:none !important}
.note-color-head{
  display:flex;align-items:center;justify-content:space-between;gap:8px;
  padding-bottom:6px;border-bottom:1px solid var(--line);
}
.note-color-head span{font-size:11.5px;font-weight:700;color:var(--ink)}
.note-color-sec-label{
  font-size:10px;font-weight:700;text-transform:uppercase;letter-spacing:.05em;
  color:var(--muted);margin-bottom:4px;display:flex;align-items:center;justify-content:space-between;gap:6px;
}
.note-shade-cols{display:grid;grid-template-columns:repeat(10,1fr);gap:3px}
.note-shade-col{display:grid;gap:1px}
.note-shade-cell{
  width:100%;height:15px;border:1px solid rgba(128,128,128,.22);padding:0;cursor:pointer;
  transition:transform .1s,box-shadow .1s,z-index .1s;border-radius:2px;position:relative;
}
.note-shade-col .note-shade-cell:first-child{margin-bottom:4px;border-radius:3px}
.note-shade-cell:hover{transform:scale(1.18);z-index:2;box-shadow:0 0 0 1.5px var(--ink)}
.note-std-grid{display:grid;grid-template-columns:repeat(10,1fr);gap:3px}
.note-std-grid .note-shade-cell{height:16px;border-radius:4px}
.note-fav-row{display:flex;flex-wrap:wrap;gap:5px;align-items:center}
.note-fav-item{position:relative;display:inline-flex}
.note-fav-chip{
  width:21px;height:21px;border-radius:6px;border:1px solid var(--line-strong);
  padding:0;cursor:pointer;transition:transform .12s,border-color .12s;
}
.note-fav-chip:hover{transform:scale(1.12);border-color:var(--ink)}
.note-fav-del{
  position:absolute;top:-5px;right:-5px;width:13px;height:13px;border-radius:999px;
  border:1px solid var(--line-strong);background:var(--surface);color:var(--ink);
  font-size:9px;line-height:1;padding:0;display:none;place-items:center;cursor:pointer;
}
.note-fav-item:hover .note-fav-del{display:grid}
.note-custom-studio{
  padding:8px;border-radius:8px;background:var(--surface2);border:1px solid var(--line);display:grid;gap:6px;
}
.note-sv-box{
  position:relative;width:100%;height:72px;border-radius:6px;cursor:crosshair;overflow:hidden;
  border:1px solid var(--line-strong);touch-action:none;user-select:none;
}
.note-sv-white{position:absolute;inset:0;background:linear-gradient(to right,#fff,transparent)}
.note-sv-black{position:absolute;inset:0;background:linear-gradient(to top,#000,transparent)}
.note-sv-thumb{
  position:absolute;width:12px;height:12px;border-radius:999px;
  border:2px solid #fff;box-shadow:0 0 0 1px rgba(0,0,0,.65);
  transform:translate(-50%,-50%);pointer-events:none;
}
.note-hue-slider{
  width:100%;height:10px;border-radius:999px;appearance:none;-webkit-appearance:none;cursor:pointer;
  background:linear-gradient(to right,#ff0000 0%,#ffff00 17%,#00ff00 33%,#00ffff 50%,#0000ff 67%,#ff00ff 83%,#ff0000 100%);
  outline:none;border:1px solid var(--line-strong);
}
.note-hue-slider::-webkit-slider-thumb{
  appearance:none;-webkit-appearance:none;width:14px;height:14px;border-radius:999px;
  background:#fff;border:2px solid var(--ink);box-shadow:0 1px 3px rgba(0,0,0,.45);
}
.note-studio-controls{display:flex;align-items:center;gap:6px;flex-wrap:wrap}
.note-studio-preview{
  width:24px;height:24px;border-radius:6px;border:1px solid var(--line-strong);flex:none;
}
.note-hex-input{
  width:78px;min-height:26px;padding:2px 6px;border-radius:6px;border:1px solid var(--line);
  background:var(--surface);color:var(--ink);font-family:var(--mono);font-size:11.5px;text-transform:uppercase;
}
.note-alpha-row{display:flex;align-items:center;gap:7px;font-size:11px;color:var(--muted)}
.note-alpha-slider{flex:1;accent-color:var(--accent);cursor:pointer}
.note-ai-wrap{position:relative;display:inline-flex;align-items:center;gap:2px}
.note-ai-btn{color:var(--accent);border-color:var(--accent-border);background:var(--accent-soft);gap:5px}
.note-ai-btn:hover:not(:disabled){background:var(--accent);color:#fff;border-color:var(--accent)}
.note-ai-btn:disabled{opacity:.62;cursor:not-allowed}
.note-ai-key-btn{position:relative;padding:0 7px}
.note-ai-key-dot{
  position:absolute;top:4px;right:4px;width:6px;height:6px;border-radius:999px;
  background:var(--green);box-shadow:0 0 0 1.5px var(--surface2);
}
.note-ai-pop{
  position:absolute;top:calc(100% + 6px);left:0;z-index:45;
  width:min(280px,calc(100vw - 32px));padding:6px;
  background:var(--surface);border:1px solid var(--line-strong);
  border-radius:10px;box-shadow:var(--shadow-lg);display:grid;gap:3px;
}
.note-ai-pop[hidden]{display:none !important}
.note-ai-item{
  width:100%;border:0;background:transparent;text-align:left;padding:8px 10px;border-radius:7px;
  display:grid;gap:2px;color:var(--ink);transition:background .12s;
}
.note-ai-item:hover:not(:disabled){background:var(--hover)}
.note-ai-item:disabled{opacity:.55;cursor:not-allowed}
.note-ai-item strong{font-size:12.5px;font-weight:650;color:var(--ink)}
.note-ai-item span{font-size:11px;color:var(--muted);line-height:1.35}
.note-split-wrap{position:relative;display:inline-flex;align-items:center}
.note-split-caret{
  border:1px solid transparent;background:transparent;color:var(--muted);
  border-radius:5px;width:16px;height:28px;padding:0;margin-left:-1px;
  display:inline-grid;place-items:center;font-size:10px;line-height:1;
  transition:background .12s,color .12s;
}
.note-split-caret:hover{background:var(--hover);color:var(--ink)}
.note-list-pop{
  position:absolute;top:calc(100% + 6px);left:0;z-index:46;
  width:min(296px,calc(100vw - 24px));padding:10px;
  background:var(--surface);border:1px solid var(--line-strong);
  border-radius:11px;box-shadow:var(--shadow-lg);display:grid;gap:8px;
}
.note-list-pop[hidden]{display:none !important}
.note-list-grid{display:grid;grid-template-columns:repeat(4,1fr);gap:6px}
.note-list-grid.is-num{grid-template-columns:repeat(3,1fr)}
.note-list-tile{
  border:1px solid var(--line);background:var(--surface2);color:var(--ink);
  border-radius:8px;padding:7px 4px;display:grid;justify-items:center;gap:4px;
  cursor:pointer;transition:background .12s,border-color .12s,transform .1s;
}
.note-list-tile:hover{background:var(--hover);border-color:var(--line-strong);transform:translateY(-1px)}
.note-list-tile.active{background:var(--accent-soft);border-color:var(--accent);color:var(--accent)}
.note-list-glyph{font-size:15px;line-height:1.1;font-weight:700}
.note-list-lines{display:grid;gap:2.5px;width:28px}
.note-list-lines i{display:block;height:2px;border-radius:2px;background:var(--line-strong);font-style:normal}
.note-list-lines i:last-child{width:20px}
.note-list-tile small{font-size:10px;color:var(--muted);line-height:1;font-weight:600;white-space:nowrap}
.note-list-tile.active small{color:var(--accent)}
.note-editor ul[data-bullet="disc"],.note-print-body ul[data-bullet="disc"],.note-ai-preview-box ul[data-bullet="disc"]{list-style-type:disc}
.note-editor ul[data-bullet="circle"],.note-print-body ul[data-bullet="circle"],.note-ai-preview-box ul[data-bullet="circle"]{list-style-type:circle}
.note-editor ul[data-bullet="square"],.note-print-body ul[data-bullet="square"],.note-ai-preview-box ul[data-bullet="square"]{list-style-type:square}
.note-editor ul[data-bullet="diamond"],.note-print-body ul[data-bullet="diamond"],.note-ai-preview-box ul[data-bullet="diamond"]{list-style-type:"◆\00a0\00a0"}
.note-editor ul[data-bullet="fourdiamond"],.note-print-body ul[data-bullet="fourdiamond"],.note-ai-preview-box ul[data-bullet="fourdiamond"]{list-style-type:"❖\00a0\00a0"}
.note-editor ul[data-bullet="arrow"],.note-print-body ul[data-bullet="arrow"],.note-ai-preview-box ul[data-bullet="arrow"]{list-style-type:"➤\00a0\00a0"}
.note-editor ul[data-bullet="check"],.note-print-body ul[data-bullet="check"],.note-ai-preview-box ul[data-bullet="check"]{list-style-type:"✓\00a0\00a0"}
.note-editor ul[data-bullet="dash"],.note-print-body ul[data-bullet="dash"],.note-ai-preview-box ul[data-bullet="dash"]{list-style-type:"—\00a0\00a0"}
.note-editor ul[data-bullet="check"] > li::marker,.note-print-body ul[data-bullet="check"] > li::marker{color:var(--green);font-weight:700}
.note-editor ul[data-bullet="arrow"] > li::marker,.note-editor ul[data-bullet="diamond"] > li::marker,.note-editor ul[data-bullet="fourdiamond"] > li::marker{color:var(--accent)}
.note-editor ol[data-num="decimal"],.note-print-body ol[data-num="decimal"],.note-ai-preview-box ol[data-num="decimal"]{list-style-type:decimal}
.note-editor ol[data-num="upper-alpha"],.note-print-body ol[data-num="upper-alpha"],.note-ai-preview-box ol[data-num="upper-alpha"]{list-style-type:upper-alpha}
.note-editor ol[data-num="lower-alpha"],.note-print-body ol[data-num="lower-alpha"],.note-ai-preview-box ol[data-num="lower-alpha"]{list-style-type:lower-alpha}
.note-editor ol[data-num="upper-roman"],.note-print-body ol[data-num="upper-roman"],.note-ai-preview-box ol[data-num="upper-roman"]{list-style-type:upper-roman}
.note-editor ol[data-num="lower-roman"],.note-print-body ol[data-num="lower-roman"],.note-ai-preview-box ol[data-num="lower-roman"]{list-style-type:lower-roman}
.note-share-wrap{position:relative;display:inline-flex;align-items:center}
.note-share-pop{
  position:absolute;top:calc(100% + 6px);right:0;z-index:46;
  width:min(276px,calc(100vw - 24px));padding:6px;
  background:var(--surface);border:1px solid var(--line-strong);
  border-radius:10px;box-shadow:var(--shadow-lg);display:grid;gap:3px;
}
.note-share-pop[hidden]{display:none !important}
.note-print-sheet{display:none}
@media print{
  @page{size:A4;margin:16mm 18mm}
  body.is-printing-note > *:not(#notePrintSheet){display:none !important}
  body.is-printing-note{
    background:#fff !important;color:#141413 !important;margin:0 !important;
    -webkit-print-color-adjust:exact;print-color-adjust:exact;
  }
  body.is-printing-note #notePrintSheet{
    display:block !important;font-family:"Work Sans",-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif;
    color:#141413;background:#fff;font-size:13.5px;line-height:1.65;
  }
}
.note-print-head{
  padding-bottom:12px;margin-bottom:16px;border-bottom:2px solid #e5e2da;
}
.note-print-meta{font-size:11px;font-weight:700;color:#c84b24;text-transform:uppercase;letter-spacing:.05em;margin-bottom:4px}
.note-print-title{font-family:"Outfit",sans-serif;font-size:22px;font-weight:800;margin:0 0 4px;color:#141413}
.note-print-sub{font-size:12px;color:#57534e;margin:0}
.note-print-body h1{font-size:24px;font-weight:800;margin:16px 0 8px;color:#c84b24;border-bottom:1.5px solid #e5b8a7;padding-bottom:3px}
.note-print-body h2{font-size:19px;font-weight:750;margin:14px 0 6px;color:#1d5fa7}
.note-print-body h3{font-size:16px;font-weight:700;margin:12px 0 5px;color:#154673}
.note-print-body h4{font-size:14px;font-weight:600;font-style:italic;margin:10px 0 4px;color:#1d5fa7}
.note-print-body h5{font-size:12.5px;font-weight:600;margin:9px 0 3px;color:#4b5563}
.note-print-body h6{font-size:11px;font-weight:700;font-style:italic;text-transform:uppercase;letter-spacing:.06em;margin:8px 0 3px;color:#6b7280}
.note-print-body p{margin:0 0 8px}
.note-print-body ul,.note-print-body ol{margin:6px 0 10px;padding-left:22px}
.note-print-body li{margin:3px 0}
.note-print-body code{font-family:var(--mono);font-size:12px;padding:1px 5px;border-radius:4px;background:#f4f3ef;border:1px solid #e5e2da}
.note-print-body pre{font-family:var(--mono);font-size:12px;padding:10px 12px;border-radius:6px;background:#f4f3ef;border:1px solid #e5e2da;white-space:pre-wrap;break-inside:avoid}
.note-print-body blockquote{margin:10px 0;padding:8px 12px;border-left:3px solid #c84b24;background:#faf9f6;color:#3d3c38}
.note-print-body mark{padding:1px 3px;border-radius:3px}
.note-print-body a{color:#c84b24;text-decoration:underline}
.note-print-body img{display:block;max-width:100%;max-height:520px;height:auto;margin:10px 0;border-radius:6px;border:1px solid #e5e2da;break-inside:avoid}
.note-print-body [style*="text-align:center"] img,.note-print-body [style*="text-align: center"] img{margin-left:auto;margin-right:auto}
.note-print-body [style*="text-align:right"] img,.note-print-body [style*="text-align: right"] img{margin-left:auto;margin-right:0}
.note-ai-backdrop{
  position:fixed;inset:0;z-index:68;background:rgba(16,16,15,.62);
  backdrop-filter:blur(3px);display:none;place-items:center;padding:16px;
}
.note-ai-backdrop.open{display:grid}
.note-ai-backdrop[hidden]{display:none !important}
.note-ai-panel{
  width:min(680px,100%);max-height:min(86vh,760px);
  display:flex;flex-direction:column;
  border:1px solid var(--line-strong);border-radius:14px;
  background:var(--surface);overflow:hidden;box-shadow:var(--shadow-lg);
}
.note-ai-panel.is-wide{width:min(900px,100%)}
.note-ai-panel-head{
  flex:none;display:flex;align-items:center;justify-content:space-between;gap:10px;flex-wrap:wrap;
  padding:12px 16px;background:var(--surface2);border-bottom:1px solid var(--line);
}
.note-ai-panel-title{display:flex;align-items:center;gap:8px;font-size:13.5px;font-weight:700;color:var(--ink)}
.note-ai-model-pill{
  font-family:var(--mono);font-size:10.5px;padding:2px 7px;border-radius:999px;
  background:var(--surface);border:1px solid var(--line);color:var(--muted);font-weight:500;
}
.note-ai-panel-body{flex:1;min-height:0;overflow-y:auto;padding:16px;display:grid;gap:14px;align-content:start}
.note-ai-panel-foot{
  flex:none;display:flex;align-items:center;justify-content:space-between;gap:10px;flex-wrap:wrap;
  padding:11px 16px;border-top:1px solid var(--line);background:var(--surface2);
}
.note-ai-loading{display:flex;align-items:center;gap:10px;font-size:13px;color:var(--ink2);padding:6px 2px}
.note-ai-spinner{
  width:16px;height:16px;border-radius:999px;flex:none;
  border:2px solid var(--line-strong);border-top-color:var(--accent);
  animation:noteAiSpin .75s linear infinite;
}
@keyframes noteAiSpin{to{transform:rotate(360deg)}}
.note-ai-error{
  padding:12px 14px;border-radius:9px;background:var(--red-soft);border:1px solid var(--red-border);
  color:var(--ink);display:grid;gap:10px;font-size:12.5px;line-height:1.5;
}
.note-ai-sec-label{
  font-size:11px;font-weight:700;text-transform:uppercase;letter-spacing:.05em;color:var(--muted);
  margin-bottom:6px;display:flex;align-items:center;justify-content:space-between;gap:8px;
}
.note-ai-covered{display:flex;flex-wrap:wrap;gap:6px}
.note-ai-covered-chip{
  display:inline-flex;align-items:center;gap:5px;padding:4px 9px;border-radius:999px;font-size:12px;
  background:var(--green-soft);border:1px solid var(--green-border);color:var(--green);font-weight:550;
}
.note-ai-gap-list{display:grid;gap:8px}
.note-ai-gap-card{
  display:flex;align-items:flex-start;justify-content:space-between;gap:12px;flex-wrap:wrap;
  padding:10px 12px;border-radius:8px;background:var(--surface2);border:1px solid var(--line);
}
.note-ai-gap-copy{flex:1 1 260px;min-width:0;font-size:12.5px;line-height:1.5;color:var(--ink2)}
.note-ai-gap-copy strong{display:block;color:var(--ink);font-size:13px;margin-bottom:2px}
.note-ai-gap-copy code{font-family:var(--mono);font-size:11.5px;padding:1px 5px;border-radius:4px;background:var(--code-bg);border:1px solid var(--code-border)}
.note-ai-loc-pill{
  display:inline-flex;align-items:center;gap:4px;margin-top:6px;padding:2px 8px;border-radius:999px;
  font-size:11px;font-weight:600;background:var(--accent-soft);border:1px solid var(--accent-border);color:var(--accent);
}
.note-ai-loc-pill.is-end{background:var(--surface);border-color:var(--line);color:var(--muted)}
.note-ai-gap-actions{display:flex;flex-direction:column;align-items:flex-end;gap:4px;flex:none}
.note-ai-done-card{
  display:flex;align-items:flex-start;gap:12px;padding:14px 16px;border-radius:10px;
  background:var(--green-soft);border:1px solid var(--green-border);color:var(--ink);
}
.note-ai-done-ico{
  width:28px;height:28px;border-radius:999px;flex:none;display:grid;place-items:center;
  background:var(--green);color:#fff;font-size:15px;font-weight:800;
}
.note-ai-done-card h4{margin:0 0 3px;font-size:14px;font-weight:750;color:var(--ink)}
.note-ai-done-card p{margin:0;font-size:12.5px;color:var(--ink2);line-height:1.5}
.note-ai-warn-box{
  padding:10px 12px;border-radius:8px;background:var(--amber-soft);border:1px solid var(--amber-border);
  font-size:12.5px;line-height:1.5;color:var(--ink);
}
.note-ai-offtopic-card{
  padding:12px 14px;border-radius:10px;background:var(--amber-soft);border:1px solid var(--amber-border);
  display:grid;gap:8px;font-size:12.5px;line-height:1.5;color:var(--ink);
}
.note-ai-offtopic-head{display:flex;align-items:flex-start;justify-content:space-between;gap:10px;flex-wrap:wrap}
.note-ai-offtopic-target{
  display:inline-flex;align-items:center;gap:5px;padding:3px 9px;border-radius:999px;font-size:11.5px;font-weight:700;
  background:var(--surface);border:1px solid var(--amber-border);color:var(--amber);
}
.note-ai-offtopic-actions{display:flex;align-items:center;gap:8px;flex-wrap:wrap}
.note-offtopic-bar{background:var(--amber-soft);border-bottom:1px solid var(--amber-border)}
.note-editor .note-offtopic-mark{
  position:relative;border-left:3px solid var(--amber) !important;background:var(--amber-soft) !important;
  padding:4px 8px !important;border-radius:0 6px 6px 0;
}
.note-editor .note-offtopic-mark[data-offtopic-label]::before{
  content:attr(data-offtopic-label);display:inline-block;margin:0 7px 3px 0;padding:1px 7px;border-radius:999px;
  font-size:10.5px;font-weight:700;letter-spacing:.01em;background:var(--amber);color:#111;vertical-align:middle;
}
.note-ai-summary-banner{
  padding:10px 12px;border-radius:8px;background:var(--accent-soft);border:1px solid var(--accent-border);
  font-size:12.5px;line-height:1.5;color:var(--ink);
}
.note-ai-diff-grid{display:grid;grid-template-columns:1fr;gap:10px}
@media(min-width:780px){.note-ai-diff-grid{grid-template-columns:1fr 1fr}}
.note-ai-diff-col{border:1px solid var(--line);border-radius:9px;background:var(--surface2);overflow:hidden;display:flex;flex-direction:column}
.note-ai-diff-col-head{
  padding:7px 11px;border-bottom:1px solid var(--line);font-size:11.5px;font-weight:700;
  color:var(--muted);display:flex;align-items:center;justify-content:space-between;
}
.note-ai-preview-box{
  padding:12px 14px;font-size:13px;line-height:1.6;color:var(--ink);
  max-height:46vh;overflow-y:auto;background:var(--surface);overflow-wrap:anywhere;word-break:break-word;
}
.note-ai-preview-box h1{font-family:var(--heading);font-size:21px;font-weight:800;margin:12px 0 7px;color:var(--h1-color);border-bottom:1.5px solid var(--h1-line);padding-bottom:3px}
.note-ai-preview-box h2{font-family:var(--heading);font-size:17.5px;font-weight:750;margin:11px 0 5px;color:var(--h2-color)}
.note-ai-preview-box h3{font-size:15px;font-weight:700;margin:9px 0 4px;color:var(--h3-color)}
.note-ai-preview-box h4{font-size:13.5px;font-weight:600;font-style:italic;margin:8px 0 3px;color:var(--h4-color)}
.note-ai-preview-box h5{font-size:12.5px;font-weight:600;margin:7px 0 3px;color:var(--h5-color)}
.note-ai-preview-box h6{font-size:11px;font-weight:700;font-style:italic;text-transform:uppercase;letter-spacing:.06em;margin:7px 0 3px;color:var(--h6-color)}
.note-ai-preview-box h1:first-child,.note-ai-preview-box h2:first-child,.note-ai-preview-box h3:first-child,.note-ai-preview-box h4:first-child,.note-ai-preview-box h5:first-child,.note-ai-preview-box h6:first-child,.note-ai-preview-box p:first-child{margin-top:0}
.note-ai-preview-box p{margin:0 0 7px}
.note-ai-preview-box ul,.note-ai-preview-box ol{margin:4px 0 8px;padding-left:18px}
.note-ai-preview-box code{font-family:var(--mono);font-size:11.5px;padding:1px 5px;border-radius:4px;background:var(--code-bg);border:1px solid var(--code-border)}
.note-ai-preview-box pre{margin:8px 0;padding:9px 11px;border-radius:7px;overflow-x:auto;font-family:var(--mono);font-size:11.5px;background:var(--code-bg);border:1px solid var(--code-border)}
.note-ai-preview-box blockquote{margin:8px 0;padding:6px 10px;border-left:3px solid var(--accent);background:var(--surface2);border-radius:0 6px 6px 0}
.note-ai-preview-box img{display:block;max-width:100%;max-height:140px;height:auto;object-fit:contain;margin:8px 0;border-radius:6px;border:1px solid var(--line)}
.note-ai-panel-actions{display:flex;align-items:center;justify-content:space-between;gap:10px;flex-wrap:wrap}
.note-ai-quiz-list{display:grid;gap:9px}
.note-ai-quiz-card{
  padding:12px 14px;border-radius:9px;background:var(--surface2);border:1px solid var(--line);display:grid;gap:8px;
}
.note-ai-quiz-q{font-size:13.5px;font-weight:650;color:var(--ink);line-height:1.45}
.note-ai-quiz-ans{
  padding:10px 12px;border-radius:7px;background:var(--surface);border:1px solid var(--line);
  font-size:12.5px;line-height:1.6;color:var(--ink2);
}
.note-ai-quiz-ans[hidden]{display:none !important}
.note-swatch-row{
  display:grid;gap:8px;padding:8px 6px 4px;border-top:1px solid var(--line);
  width:min(292px,calc(100vw - 32px));
}
.note-swatch-row[hidden]{display:none !important}
.note-swatch{
  width:20px;height:20px;border-radius:999px;border:1px solid var(--line-strong);
  padding:0;display:inline-grid;place-items:center;font-size:11px;font-weight:700;
  color:var(--ink2);background:var(--surface2);transition:transform .12s,border-color .12s;
}
.note-swatch:hover{transform:scale(1.12);border-color:var(--ink)}
.note-editor mark{padding:1px 3px;border-radius:4px;color:inherit}
.note-inline-bar[hidden]{display:none !important}
.note-inline-bar input{flex:1 1 180px;min-width:0}
.note-editor{
  min-height:clamp(340px,50vh,580px);padding:20px 22px 52px;outline:none;
  font-size:14px;line-height:1.7;color:var(--ink);background:var(--surface);
  overflow-wrap:anywhere;word-break:break-word;cursor:text;
}
.curriculum-wrap.is-notes-expanded .note-editor{min-height:clamp(430px,64vh,760px)}
.note-editor.is-dragover{background:var(--accent-soft);box-shadow:inset 0 0 0 2px var(--accent)}
.note-editor[data-empty="true"]::before{
  content:attr(data-placeholder);color:var(--muted);pointer-events:none;
}
.note-style-wrap{position:relative;display:inline-flex;align-items:center}
.note-style-btn{
  border:1px solid var(--line);background:var(--surface2);color:var(--ink);
  border-radius:6px;padding:0 9px;height:28px;font-size:12px;font-weight:600;
  display:inline-flex;align-items:center;gap:6px;min-width:96px;justify-content:space-between;
  cursor:pointer;transition:background .12s,border-color .12s;
}
.note-style-btn:hover{background:var(--hover);border-color:var(--line-strong)}
.note-style-pop{
  position:absolute;top:calc(100% + 6px);left:0;z-index:47;
  width:min(286px,calc(100vw - 24px));max-height:70vh;overflow-y:auto;padding:8px;
  background:var(--surface);border:1px solid var(--line-strong);
  border-radius:11px;box-shadow:var(--shadow-lg);display:grid;gap:3px;
}
.note-style-pop[hidden]{display:none !important}
.note-style-head{
  font-size:10px;font-weight:700;text-transform:uppercase;letter-spacing:.07em;
  color:var(--muted);padding:3px 8px 5px;display:flex;justify-content:space-between;align-items:center;
}
.note-style-item{
  width:100%;border:1px solid transparent;background:transparent;border-radius:8px;
  padding:7px 9px;display:flex;align-items:center;justify-content:space-between;gap:10px;
  text-align:left;cursor:pointer;color:var(--ink);transition:background .12s,border-color .12s;
}
.note-style-item:hover{background:var(--hover)}
.note-style-item.active{background:var(--accent-soft);border-color:var(--accent-border)}
.note-style-sample{line-height:1.25;min-width:0;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.note-style-sample.is-p{font-size:13px;font-weight:400;color:var(--ink)}
.note-style-sample.is-h1{font-family:var(--heading);font-size:20px;font-weight:800;letter-spacing:-.02em;color:var(--h1-color);border-bottom:1.5px solid var(--h1-line);padding-bottom:1px}
.note-style-sample.is-h2{font-family:var(--heading);font-size:17px;font-weight:750;letter-spacing:-.01em;color:var(--h2-color)}
.note-style-sample.is-h3{font-size:15px;font-weight:700;color:var(--h3-color)}
.note-style-sample.is-h4{font-size:13.5px;font-weight:600;font-style:italic;color:var(--h4-color)}
.note-style-sample.is-h5{font-size:12.5px;font-weight:600;color:var(--h5-color)}
.note-style-sample.is-h6{font-size:11px;font-weight:700;font-style:italic;text-transform:uppercase;letter-spacing:.07em;color:var(--h6-color)}
.note-style-sample.is-blockquote{font-size:12.5px;font-style:italic;border-left:2.5px solid var(--accent);padding-left:7px;color:var(--ink2)}
.note-style-sample.is-pre{font-family:var(--mono);font-size:11.5px;background:var(--code-bg);padding:2px 6px;border-radius:4px;color:var(--ink)}
.note-style-kbd{font-family:var(--mono);font-size:10px;color:var(--muted);flex:none}
.note-style-item.active .note-style-kbd{color:var(--accent)}
.all-notes-toolbar{display:flex;gap:8px;flex-wrap:wrap;margin-bottom:10px;align-items:center}
.all-notes-toolbar .field{flex:1 1 200px;min-width:0}
.all-notes-list{display:grid;gap:9px;max-height:58vh;overflow-y:auto;padding-right:2px}
.all-notes-card{
  border:1px solid var(--line);background:var(--surface2);border-radius:10px;
  padding:12px 14px;display:grid;gap:6px;transition:border-color .14s,background .14s;
}
.all-notes-card:hover{border-color:var(--accent-border);background:var(--hover)}
.all-notes-card-top{display:flex;align-items:center;justify-content:space-between;gap:8px;flex-wrap:wrap}
.all-notes-card-title{
  border:0;background:transparent;padding:0;text-align:left;cursor:pointer;
  font-size:14px;font-weight:700;color:var(--ink);line-height:1.35;
}
.all-notes-card-title:hover{color:var(--accent)}
.all-notes-snippet{font-size:12.5px;color:var(--ink2);line-height:1.5;margin:0;overflow-wrap:anywhere}
.all-notes-snippet mark{background:rgba(250,204,21,.38);color:inherit;padding:0 2px;border-radius:3px}
.all-notes-outline{display:flex;flex-wrap:wrap;gap:5px}
.all-notes-hchip{
  border:1px solid var(--line);background:var(--surface);color:var(--ink2);
  border-radius:999px;padding:2px 8px;font-size:11px;font-weight:600;cursor:pointer;
  max-width:220px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;
}
.all-notes-hchip:hover{border-color:var(--accent);color:var(--accent)}
.all-notes-mod-group{display:grid;gap:6px}
.all-notes-mod-head{
  display:flex;justify-content:space-between;align-items:center;gap:8px;
  font-size:11.5px;font-weight:750;color:var(--muted);text-transform:uppercase;letter-spacing:.05em;
  padding:6px 2px 2px;position:sticky;top:0;background:var(--surface);z-index:2;
}
.all-notes-status-row{
  display:flex;align-items:center;justify-content:space-between;gap:10px;
  border:1px solid var(--line);background:var(--surface2);border-radius:9px;
  padding:9px 12px;transition:border-color .14s,background .14s;
}
.all-notes-status-row:hover{border-color:var(--accent-border);background:var(--hover)}
.all-notes-status-row.is-saved{border-color:var(--accent-border)}
.all-notes-status-main{min-width:0;display:grid;gap:2px;flex:1}
.all-notes-status-title-line{display:flex;align-items:center;gap:7px;min-width:0;flex-wrap:wrap}
.all-notes-status-title{font-size:13px;font-weight:650;color:var(--ink);overflow:hidden;text-overflow:ellipsis;white-space:nowrap;max-width:100%}
.all-notes-status-row.is-missing .all-notes-status-title{color:var(--ink2)}
.all-notes-saved-pill{
  font-size:10.5px;font-weight:700;padding:1px 7px;border-radius:999px;
  background:var(--green-soft);border:1px solid var(--green-border);color:var(--green);white-space:nowrap;
}
.all-notes-empty-pill{
  font-size:10.5px;font-weight:600;padding:1px 7px;border-radius:999px;
  background:var(--surface);border:1px solid var(--line);color:var(--muted);white-space:nowrap;
}
.all-notes-action-btn{flex:none;white-space:nowrap}
.note-heading-pulse{animation:noteHeadingPulse 1.4s ease}
@keyframes noteHeadingPulse{0%{background:var(--accent-soft);box-shadow:0 0 0 3px var(--accent-soft);border-radius:5px}100%{background:transparent;box-shadow:none}}
.note-editor h1{font-family:var(--heading);font-size:28px;font-weight:800;margin:22px 0 10px;line-height:1.2;letter-spacing:-.025em;color:var(--h1-color);padding-bottom:5px;border-bottom:1.5px solid var(--h1-line)}
.note-editor h2{font-family:var(--heading);font-size:22px;font-weight:750;margin:18px 0 8px;line-height:1.28;letter-spacing:-.015em;color:var(--h2-color)}
.note-editor h3{font-size:18px;font-weight:700;margin:15px 0 6px;line-height:1.35;color:var(--h3-color)}
.note-editor h4{font-size:16px;font-weight:600;font-style:italic;margin:12px 0 5px;line-height:1.4;color:var(--h4-color)}
.note-editor h5{font-size:14px;font-weight:600;margin:10px 0 4px;line-height:1.45;color:var(--h5-color)}
.note-editor h6{font-size:12px;font-weight:700;font-style:italic;margin:9px 0 4px;line-height:1.4;text-transform:uppercase;letter-spacing:.07em;color:var(--h6-color)}
.note-editor h1:first-child,.note-editor h2:first-child,.note-editor h3:first-child,.note-editor h4:first-child,.note-editor h5:first-child,.note-editor h6:first-child,.note-editor p:first-child{margin-top:0}
.note-editor p{margin:0 0 8px}
.note-editor blockquote{
  margin:10px 0;padding:8px 14px;border-left:3px solid var(--accent);
  background:var(--surface2);border-radius:0 7px 7px 0;color:var(--ink2);
}
.note-editor pre{
  margin:10px 0;padding:12px 14px;border-radius:8px;overflow-x:auto;
  font-family:var(--mono);font-size:12.5px;line-height:1.55;
  background:var(--code-bg);border:1px solid var(--code-border);color:var(--ink);
}
.note-editor ul,.note-editor ol{margin:6px 0 10px;padding-left:22px}
.note-editor li{margin:3px 0}
.note-editor code{
  font-family:var(--mono);font-size:12.5px;padding:2px 6px;border-radius:5px;
  background:var(--code-bg);border:1px solid var(--code-border);
}
.note-editor a{color:var(--accent);text-decoration:underline;text-underline-offset:2px}
.note-editor img{
  display:block;max-width:100%;height:auto;max-height:460px;object-fit:contain;
  margin:10px 0;border-radius:8px;border:1px solid var(--line);background:var(--surface2);
  cursor:pointer;user-select:none;-webkit-user-drag:none;
  transition:box-shadow .15s,border-color .15s,outline-color .15s;
}
.note-editor [style*="text-align:center"] img,.note-editor [style*="text-align: center"] img{margin-left:auto;margin-right:auto}
.note-editor [style*="text-align:right"] img,.note-editor [style*="text-align: right"] img{margin-left:auto;margin-right:0}
.note-editor img.selected{
  border-color:var(--accent);outline:2.5px solid var(--accent);outline-offset:2px;
  box-shadow:0 0 0 6px var(--accent-soft);
}
/* Theme-aware semantic editorial styling produced by Clean & Format AI (WCAG crisp in dark, light & print) */
.note-editor .nt-c-accent,.note-ai-preview-box .nt-c-accent,.note-print-sheet .nt-c-accent{color:#c2410c;font-weight:600}
.note-editor .nt-c-blue,.note-ai-preview-box .nt-c-blue,.note-print-sheet .nt-c-blue{color:#1d4ed8;font-weight:600}
.note-editor .nt-c-green,.note-ai-preview-box .nt-c-green,.note-print-sheet .nt-c-green{color:#15803d;font-weight:600}
.note-editor .nt-c-amber,.note-ai-preview-box .nt-c-amber,.note-print-sheet .nt-c-amber{color:#b45309;font-weight:600}
.note-editor .nt-c-red,.note-ai-preview-box .nt-c-red,.note-print-sheet .nt-c-red{color:#b91c1c;font-weight:600}
.note-editor .nt-c-purple,.note-ai-preview-box .nt-c-purple,.note-print-sheet .nt-c-purple{color:#6d28d9;font-weight:600}
[data-theme="dark"] .note-editor .nt-c-accent,[data-theme="dark"] .note-ai-preview-box .nt-c-accent{color:#fb923c}
[data-theme="dark"] .note-editor .nt-c-blue,[data-theme="dark"] .note-ai-preview-box .nt-c-blue{color:#60a5fa}
[data-theme="dark"] .note-editor .nt-c-green,[data-theme="dark"] .note-ai-preview-box .nt-c-green{color:#4ade80}
[data-theme="dark"] .note-editor .nt-c-amber,[data-theme="dark"] .note-ai-preview-box .nt-c-amber{color:#fbbf24}
[data-theme="dark"] .note-editor .nt-c-red,[data-theme="dark"] .note-ai-preview-box .nt-c-red{color:#f87171}
[data-theme="dark"] .note-editor .nt-c-purple,[data-theme="dark"] .note-ai-preview-box .nt-c-purple{color:#c084fc}
.note-editor mark.nt-hl-key,.note-ai-preview-box mark.nt-hl-key,.note-print-sheet mark.nt-hl-key{background:rgba(250,204,21,.34);color:inherit;padding:1px 4px;border-radius:4px}
.note-editor mark.nt-hl-warn,.note-ai-preview-box mark.nt-hl-warn,.note-print-sheet mark.nt-hl-warn{background:rgba(244,63,94,.2);color:inherit;padding:1px 4px;border-radius:4px}
.note-editor mark.nt-hl-tip,.note-ai-preview-box mark.nt-hl-tip,.note-print-sheet mark.nt-hl-tip{background:rgba(16,185,129,.22);color:inherit;padding:1px 4px;border-radius:4px}
.note-editor u,.note-ai-preview-box u,.note-print-sheet u{text-decoration:underline;text-underline-offset:3px;text-decoration-thickness:1.5px;text-decoration-color:var(--accent-border)}
.note-ai-cleanup-card{
  border:1px solid var(--line);background:var(--surface2);border-radius:9px;padding:10px 12px;
  display:grid;gap:6px;font-size:12px;line-height:1.45;
}
.note-ai-cleanup-row{display:flex;align-items:flex-start;gap:6px;flex-wrap:wrap}
.note-ai-cleanup-tag{
  font-size:10.5px;font-weight:700;padding:1px 7px;border-radius:999px;flex:none;
  border:1px solid var(--line);background:var(--surface);color:var(--ink2);
}
.note-ai-cleanup-tag.is-dup{border-color:var(--amber-border);background:var(--amber-soft);color:var(--amber)}
.note-ai-cleanup-tag.is-style{border-color:var(--accent-border);background:var(--accent-soft);color:var(--accent)}
.note-task{
  display:flex;align-items:flex-start;gap:8px;margin:4px 0;
}
.note-task input[type="checkbox"]{
  margin-top:5px;width:15px;height:15px;flex:none;accent-color:var(--green);cursor:pointer;
}
.note-task span{flex:1;min-width:0}
.note-task.is-checked span{text-decoration:line-through;color:var(--muted)}
.note-foot{
  display:flex;justify-content:space-between;align-items:center;gap:10px;flex-wrap:wrap;
  padding:8px 14px;border-top:1px solid var(--line);background:var(--surface2);
  font-size:11.5px;color:var(--muted);border-radius:0 0 9px 9px;
}

.lab-item{
  display:flex;gap:11px;align-items:flex-start;
  padding:12px;border:1px solid var(--line);border-radius:9px;
  background:var(--surface2);margin-bottom:8px;
}
.lab-item input{margin-top:3px;accent-color:var(--green);width:16px;height:16px;flex:none;cursor:pointer}
.lab-item-body{flex:1;min-width:0}
.lab-item-text{font-size:13px}
.cmd-chips{display:flex;flex-wrap:wrap;gap:6px;margin-top:8px}
.cmd-chip{
  display:inline-flex;align-items:center;gap:6px;
  font-family:var(--mono);font-size:11.5px;
  background:var(--surface);border:1px solid var(--line);border-radius:6px;
  padding:4px 9px;color:var(--ink2);
}
.cmd-chip:hover{border-color:var(--accent);color:var(--accent)}

.lesson-footer{
  display:flex;justify-content:space-between;align-items:center;gap:12px;flex-wrap:wrap;
  margin-top:22px;padding-top:16px;border-top:1px solid var(--line);
}

/* Interview & Question Cards */
.mode-switch{display:inline-flex;flex-wrap:wrap;background:var(--surface);border:1px solid var(--line);border-radius:9px;padding:3px;gap:3px}
.mode-switch button{border:0;background:transparent;padding:6px 13px;border-radius:6px;font-size:12px;font-weight:650;color:var(--muted);min-height:32px}
.mode-switch button.active{background:var(--primary);color:var(--on-primary)}

/* Rapid Quiz & Live Ticket Triage */
.quiz-card{max-width:820px;margin:0 auto}
.quiz-opts{display:grid;gap:8px;margin:14px 0}
.quiz-opt{
  width:100%;text-align:left;border:1px solid var(--line);background:var(--surface2);
  border-radius:9px;padding:11px 14px;font-size:13.5px;display:flex;align-items:flex-start;gap:10px;
  transition:border-color .15s,background .15s;
}
.quiz-opt:hover:not(:disabled){border-color:var(--accent);background:var(--hover)}
.quiz-opt:disabled{cursor:default}
.quiz-key{
  width:24px;height:24px;border-radius:6px;border:1px solid var(--line-strong);background:var(--surface);
  font-family:var(--mono);font-size:11.5px;font-weight:700;display:grid;place-items:center;flex:none;margin-top:1px;
}
.quiz-opt.correct{border-color:var(--green-border);background:var(--green-soft);color:var(--ink)}
.quiz-opt.correct .quiz-key{background:var(--green);border-color:var(--green);color:#fff}
.quiz-opt.wrong{border-color:var(--red-border);background:var(--red-soft);color:var(--ink)}
.quiz-opt.wrong .quiz-key{background:var(--red);border-color:var(--red);color:#fff}
.quiz-exp{
  margin-top:12px;padding:12px 14px;border-radius:9px;
  background:var(--surface2);border:1px solid var(--line);font-size:13px;line-height:1.6;
}
.ticket-tpl-box{
  margin-top:10px;padding:12px;border-radius:8px;background:var(--surface2);
  border:1px solid var(--line);font-family:var(--mono);font-size:11.5px;
  white-space:pre-wrap;line-height:1.6;color:var(--ink2);
}

.stats-strip{display:flex;gap:7px;flex-wrap:wrap;margin-bottom:12px;align-items:center}
.stat-pill{
  border:1px solid var(--line);background:var(--surface);color:var(--ink2);
  border-radius:7px;padding:5px 11px;font-size:12px;font-weight:650;min-height:32px;
  display:inline-flex;align-items:center;gap:6px;transition:border-color .15s,background .15s;
}
.stat-pill span{font-family:var(--mono);font-size:11px}
.stat-pill:hover{border-color:var(--line-strong)}
.stat-pill.active{background:var(--accent-soft);border-color:var(--accent-border);color:var(--accent)}
.stat-pill.active.green{background:var(--green-soft);border-color:var(--green-border);color:var(--green)}
.stat-pill.active.amber{background:var(--amber-soft);border-color:var(--amber-border);color:var(--amber)}

.filter-bar{display:grid;grid-template-columns:1.4fr 1fr 1fr auto;gap:8px;margin-bottom:10px;align-items:center}
.type-pills{display:flex;gap:6px;flex-wrap:wrap;align-items:center;justify-content:space-between;margin-bottom:16px}

.question-list{display:grid;gap:9px}
.q-card{
  background:var(--surface);border:1px solid var(--line);border-radius:10px;
  padding:14px 16px;transition:border-color .15s;
}
.q-card.is-completed{border-left:3px solid var(--green)}
.q-card.is-doubt{border-left:3px solid var(--amber)}
.q-top{display:flex;justify-content:space-between;gap:10px;align-items:center;flex-wrap:wrap}
.q-topic{font-size:11.5px;color:var(--muted);font-weight:600}
.q-card h3{font-family:var(--sans);font-size:14.5px;line-height:1.45;margin:7px 0 10px;font-weight:650}
.answer-toggle summary{
  cursor:pointer;font-size:12px;color:var(--accent);font-weight:650;
  list-style:none;display:inline-flex;align-items:center;gap:5px;user-select:none;
}
.answer-toggle summary::-webkit-details-marker{display:none}
.answer-body{
  font-size:13px;color:var(--ink2);margin-top:8px;padding:10px 12px;
  background:var(--surface2);border:1px solid var(--line);border-radius:8px;
  white-space:pre-line;line-height:1.6;
}
.q-foot{display:flex;justify-content:space-between;align-items:center;gap:10px;margin-top:11px;padding-top:10px;border-top:1px solid var(--line);flex-wrap:wrap}

/* Mock Simulator */
.mock-card{max-width:820px;margin:0 auto}
.mock-card.is-split{max-width:1120px}
.mock-split{display:grid;grid-template-columns:1fr 1.08fr;gap:20px;margin-top:16px;align-items:start}
.mock-split-left{display:flex;flex-direction:column;gap:12px}
.mock-split-right{min-width:0}
.mock-stepper{
  display:flex;align-items:center;gap:8px;margin:0 auto 14px;max-width:820px;
  font-size:11.5px;color:var(--muted);font-weight:650;
}
.mock-stepper.is-wide{max-width:1120px}
.mock-step{display:inline-flex;align-items:center;gap:6px;padding:4px 10px;border-radius:6px;border:1px solid var(--line);background:var(--surface)}
.mock-step.active{background:var(--accent-soft);border-color:var(--accent-border);color:var(--accent)}
.mock-step.done{background:var(--green-soft);border-color:var(--green-border);color:var(--green)}
.mock-setup-grid{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin:14px 0 16px}
.mock-topic-wrap{grid-column:1 / -1}
.mock-topic-wrap[hidden]{display:none !important}
.ai-config-box{
  margin-top:14px;padding:12px 14px;border-radius:9px;
  background:var(--surface2);border:1px solid var(--line);
}
.ai-config-grid{display:grid;grid-template-columns:1fr 1.4fr 1fr;gap:8px;margin-top:10px}
.mock-header{display:flex;justify-content:space-between;align-items:center;gap:10px;flex-wrap:wrap;margin-bottom:12px}
.timer-pill{
  font-family:var(--mono);font-size:12px;font-weight:700;padding:4px 10px;border-radius:7px;
  background:var(--surface2);border:1px solid var(--line);display:inline-flex;align-items:center;gap:8px;
}
.timer-pill.warn{background:var(--amber-soft);border-color:var(--amber-border);color:var(--amber)}
.timer-pill.over{background:var(--red-soft);border-color:var(--red-border);color:var(--red)}
.mock-question-text{font-family:var(--heading);font-size:18px;font-weight:700;line-height:1.35;margin:14px 0;letter-spacing:-.01em}

.ai-practice-box{
  background:var(--surface2);border:1px solid var(--line);border-radius:10px;
  padding:12px;margin:12px 0;
}
.ai-practice-top{display:flex;justify-content:space-between;align-items:center;gap:8px;flex-wrap:wrap;margin-bottom:8px}
.ai-practice-actions{display:flex;justify-content:space-between;align-items:center;gap:8px;flex-wrap:wrap;margin-top:8px}
.ai-feedback-card{
  margin-top:12px;padding:14px;border-radius:10px;
  background:var(--surface);border:1px solid var(--accent-border);
}
.ai-feedback-head{display:flex;justify-content:space-between;align-items:center;gap:10px;flex-wrap:wrap;margin-bottom:10px}
.ai-score-pill{font-family:var(--mono);font-size:12px;font-weight:700;padding:3px 9px;border-radius:6px}
.ai-score-pill.good{background:var(--green-soft);color:var(--green);border:1px solid var(--green-border)}
.ai-score-pill.mid{background:var(--amber-soft);color:var(--amber);border:1px solid var(--amber-border)}
.ai-score-pill.low{background:var(--red-soft);color:var(--red);border:1px solid var(--red-border)}
.ai-fb-section{margin-top:10px;font-size:12.5px}
.ai-fb-section b{display:block;font-size:11px;text-transform:uppercase;letter-spacing:.06em;color:var(--muted);margin-bottom:4px}
.ai-chip-row{display:flex;flex-wrap:wrap;gap:5px}
.ai-chip{font-size:11px;font-weight:600;padding:2px 8px;border-radius:5px;border:1px solid var(--line);background:var(--surface2)}
.ai-chip.hit{background:var(--green-soft);border-color:var(--green-border);color:var(--green)}
.ai-chip.miss{background:var(--amber-soft);border-color:var(--amber-border);color:var(--amber)}
.ai-chip.warn{background:var(--red-soft);border-color:var(--red-border);color:var(--red)}
.mic-active{background:var(--red-soft) !important;border-color:var(--red-border) !important;color:var(--red) !important}

.mock-summary-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;margin:16px 0}
.mock-stat-box{background:var(--surface2);border:1px solid var(--line);border-radius:9px;padding:14px;text-align:center}
.mock-stat-box strong{font-family:var(--mono);display:block;font-size:24px}

/* Career & Cheat Sheet */
.career-grid{display:grid;grid-template-columns:1.15fr .85fr;gap:14px}
.cheat-table{width:100%;border-collapse:collapse;font-size:12px}
.cheat-table th{text-align:left;font-size:11px;color:var(--muted);padding:8px 10px;border-bottom:1px solid var(--line)}
.cheat-table td{padding:10px;border-bottom:1px solid var(--line);vertical-align:top}
.cheat-table tr:last-child td{border-bottom:0}
#cmdCheatTable td{vertical-align:middle}
#cmdCheatTable code{
  display:inline-block;padding:2px 8px;border-radius:4px;
  font-family:var(--mono);font-size:12px;line-height:1.4;
  background:var(--code-bg);border:1px solid var(--code-border);
}
.check-list{display:grid;gap:7px}
.check-row{
  display:flex;gap:10px;align-items:flex-start;padding:9px 11px;
  border:1px solid var(--line);border-radius:8px;background:var(--surface2);font-size:12.5px;cursor:pointer;
}
.check-row input{margin-top:2px;accent-color:var(--green)}
.resource-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:9px}
.resource-item{
  display:flex;justify-content:space-between;align-items:center;gap:10px;
  border:1px solid var(--line);border-radius:8px;padding:10px 12px;background:var(--surface2);
}
.resource-item b{font-size:12.5px;display:block}
.resource-item small{font-size:11px;color:var(--muted)}

.empty{padding:32px 16px;text-align:center;color:var(--muted);font-size:13px}
.modal-backdrop{
  position:fixed;inset:0;background:rgba(20,20,19,.58);z-index:70;
  display:none;place-items:center;padding:16px;backdrop-filter:blur(2px);
}
.modal-backdrop.open{display:grid}
.modal-card{
  width:min(440px,100%);background:var(--surface);border:1px solid var(--line-strong);
  border-radius:12px;box-shadow:var(--shadow-lg);padding:20px;
}
.modal-card.wide{width:min(640px,100%);max-height:min(88vh,740px);display:flex;flex-direction:column}
.focus-picker-controls{display:grid;gap:8px;margin-bottom:10px}
.focus-picker-quick{display:flex;flex-wrap:wrap;gap:6px}
.focus-picker-list{
  overflow-y:auto;flex:1;min-height:200px;max-height:46vh;
  border:1px solid var(--line);border-radius:9px;padding:8px;background:var(--surface2);display:grid;gap:10px;
}
.focus-group-head{
  display:flex;justify-content:space-between;align-items:center;gap:8px;
  padding:4px 4px 6px;border-bottom:1px solid var(--line);font-size:12px;font-weight:700;color:var(--ink);
}
.focus-item-row{
  display:flex;align-items:center;gap:9px;padding:6px 6px;border-radius:7px;cursor:pointer;
  font-size:12.5px;transition:background .12s;
}
.focus-item-row:hover{background:var(--hover)}
.focus-item-row input{accent-color:var(--accent);width:15px;height:15px;flex:none;cursor:pointer}
.focus-item-num{font-family:var(--mono);font-size:11px;color:var(--muted);width:26px;flex:none}
.focus-item-title{flex:1;min-width:0;line-height:1.35}
.focus-picker-foot{
  display:flex;justify-content:space-between;align-items:center;gap:10px;flex-wrap:wrap;
  margin-top:12px;padding-top:12px;border-top:1px solid var(--line);
}
.modal-card h3{margin:0 0 6px;font-size:17px;font-weight:750}
.modal-card p{margin:0 0 14px;font-size:13px;color:var(--muted)}
.modal-actions{display:flex;justify-content:flex-end;gap:8px;margin-top:16px}
.auth-card{width:min(420px,100%);padding:26px;position:relative;border-radius:16px}
.auth-close-x{
  position:absolute;top:16px;right:16px;width:30px;height:30px;
  border:1px solid transparent;background:transparent;color:var(--muted);
  border-radius:8px;display:grid;place-items:center;transition:background .15s,color .15s;
}
.auth-close-x:hover{background:var(--hover);color:var(--ink)}
.auth-head{display:flex;align-items:center;gap:12px;margin-bottom:18px;padding-right:32px}
.auth-head-mark{
  width:40px;height:40px;color:var(--accent);
  display:grid;place-items:center;flex:none;
}
.auth-head h3{margin:0;font-size:19px;font-weight:800;letter-spacing:-.02em}
.auth-head p{margin:3px 0 0;font-size:12.5px;color:var(--muted)}
.auth-tabs{
  display:grid;grid-template-columns:1fr 1fr;gap:4px;padding:4px;
  background:var(--surface2);border:1px solid var(--line);border-radius:10px;margin-bottom:16px;
}
.auth-tabs button{
  border:0;background:transparent;color:var(--muted);font-size:12.5px;font-weight:650;
  padding:8px 10px;border-radius:7px;transition:background .15s,color .15s,box-shadow .15s;
}
.auth-tabs button.active{background:var(--surface);color:var(--ink);box-shadow:0 1px 3px rgba(0,0,0,.22)}
.oauth-row{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-bottom:14px}
.oauth-btn{
  min-height:40px;border-radius:9px;font-size:13px;font-weight:650;
  background:var(--surface2);border:1px solid var(--line-strong);color:var(--ink);
  gap:8px;justify-content:center;
}
.oauth-btn:hover{background:var(--hover);border-color:var(--muted)}
.auth-divider{
  display:flex;align-items:center;gap:10px;margin:0 0 14px;
  font-size:11px;color:var(--muted);text-transform:uppercase;letter-spacing:.06em;
}
.auth-divider::before,.auth-divider::after{content:"";flex:1;height:1px;background:var(--line)}
.auth-field{display:grid;gap:6px}
.auth-label-row{display:flex;justify-content:space-between;align-items:center;gap:8px}
.auth-label{font-size:12px;font-weight:650;color:var(--ink2)}
.input-icon-wrap{position:relative;display:flex;align-items:center}
.input-icon-wrap .in-ico{position:absolute;left:12px;color:var(--muted);pointer-events:none;display:flex}
.input-icon-wrap .field{padding-left:36px;min-height:42px;border-radius:9px}
.input-icon-wrap.has-right .field{padding-right:40px}
.pw-toggle{
  position:absolute;right:7px;width:30px;height:30px;border:0;background:transparent;
  color:var(--muted);border-radius:6px;display:grid;place-items:center;
}
.pw-toggle:hover{color:var(--ink);background:var(--hover)}
.auth-submit{width:100%;min-height:42px;font-size:13.5px;font-weight:700;border-radius:9px;margin-top:4px}
.auth-msg{font-size:12px;min-height:18px;line-height:1.4}
.auth-trust{
  margin-top:14px;padding-top:12px;border-top:1px solid var(--line);
  display:flex;align-items:center;justify-content:center;gap:6px;
  font-size:11.5px;color:var(--muted);
}
.auth-profile-card{
  display:flex;align-items:center;gap:12px;padding:14px;border-radius:11px;
  background:var(--surface2);border:1px solid var(--line);margin-bottom:14px;
}
.auth-avatar{
  width:40px;height:40px;border-radius:50%;background:var(--accent-soft);
  border:1px solid var(--accent-border);color:var(--accent);
  display:grid;place-items:center;font-family:var(--heading);font-weight:800;font-size:15px;flex:none;
}
.toast-wrap{
  position:fixed;top:calc(var(--header-h) + 12px);right:16px;
  pointer-events:none;z-index:80;display:flex;justify-content:flex-end;
}
.toast{
  background:var(--primary);color:var(--on-primary);
  border-radius:8px;padding:10px 14px;font-size:12.5px;font-weight:600;
  box-shadow:var(--shadow-lg);opacity:0;transform:translateY(-8px);
  pointer-events:none;transition:.2s;max-width:min(360px,calc(100vw - 32px));
}
.toast.show{opacity:1;transform:translateY(0);pointer-events:auto}

/* Responsive */
@media(max-width:1150px){
  .topbar-inner{padding:0 16px;gap:10px}
  .top-left{gap:12px}
  .nav-btn{padding:0 8px;font-size:12.5px}
  .icon-btn.search-compact-btn{display:inline-flex}
  .search-wrap{display:none}
  .search-wrap.expanded{
    display:block;position:absolute;right:0;top:50%;transform:translateY(-50%);
    width:min(320px,calc(100vw - 28px));z-index:46;background:var(--surface);
    border-radius:8px;box-shadow:var(--shadow-lg);
  }
  .search-wrap.expanded .kbd-hint{display:none}
  .search-wrap.expanded .search-global{padding-right:12px;background:var(--surface)}
}
@media(max-width:1020px){
  .topnav{display:none}
  .mobile-menu{display:inline-flex}
  .kbd-hint{display:none}
  .search-global{padding-right:12px}
  .today-grid{grid-template-columns:1fr}
  .mock-split{grid-template-columns:1fr}
  .curriculum-wrap{grid-template-columns:248px minmax(0,1fr)}
  .career-grid{grid-template-columns:1fr}
  .ai-config-grid{grid-template-columns:1fr}
}
@media(max-width:760px){
  .topbar-inner{padding:0 14px}
  .content{padding:18px 14px 48px}
  .page-head h1,.focus-card h1{font-size:20px}
  .lesson{padding:16px}
  .note-editor{min-height:280px;padding:14px}
  .note-tool-sep{display:none}
  .brand-text small{display:none}
  .search-compact-btn .compact-kbd,.search-compact-label{display:none}
  .cloud-pill span:not(.cloud-dot){display:none}
  .today-checklist{grid-template-columns:1fr}
  .curriculum-wrap{grid-template-columns:1fr}
  .topic-rail{position:static;max-height:330px}
  .filter-bar{grid-template-columns:1fr}
  .resource-grid{grid-template-columns:1fr}
  .mock-setup-grid{grid-template-columns:1fr}
  .mock-summary-grid{grid-template-columns:1fr}
  .phase-row{grid-template-columns:minmax(0,1fr) auto;gap:6px 10px}
  .phase-row-days{display:none}
  .phase-row .progress{grid-column:1/-1;order:3}
}
</style>
</head>
<body>
<div class="shell">
  <header class="topbar">
    <div class="topbar-inner">
      <div class="top-left">
        <button class="icon-btn mobile-menu" id="mobileMenu" aria-label="Toggle navigation menu" aria-expanded="false">
          <svg class="ico" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><line x1="3" y1="6" x2="21" y2="6"/><line x1="3" y1="12" x2="21" y2="12"/><line x1="3" y1="18" x2="21" y2="18"/></svg>
        </button>
        <a href="#" class="brand" id="brandHomeLink" aria-label="TierOne Home">
          <div class="brand-mark" aria-hidden="true">
            <svg viewBox="0 0 36 36" fill="none" xmlns="http://www.w3.org/2000/svg"><rect width="36" height="36" rx="9.5" fill="currentColor"/><path d="M10.5 14.3L18 8.9L25.5 14.3M10.5 20.3L18 14.9L25.5 20.3M10.5 26.3L18 20.9L25.5 26.3" stroke="#ffffff" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"/></svg>
          </div>
          <div class="brand-text"><b>Tier<span class="brand-accent">One</span></b></div>
        </a>
        <nav class="topnav" aria-label="Main workspace">
          <button class="nav-btn active" data-view="overview">Today</button>
          <button class="nav-btn" data-view="curriculum">Curriculum <span class="nav-badge" id="navTopicBadge">0/45</span></button>
          <button class="nav-btn" data-view="interview">Mock &amp; Q&amp;A <span class="nav-badge" id="navDoubtBadge">0</span></button>
          <button class="nav-btn" data-view="career">Playbooks</button>
        </nav>
      </div>

      <div class="top-right">
        <button type="button" class="icon-btn search-compact-btn" id="searchCompactBtn" title="Search topics, Qs, commands (Ctrl+K)" aria-label="Search (Ctrl+K)">
          <svg class="ico-sm" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="11" cy="11" r="8"/><line x1="21" y1="21" x2="16.65" y2="16.65"/></svg>
          <span class="search-compact-label">Search</span>
          <span class="compact-kbd" aria-hidden="true">⌘K</span>
        </button>
        <div class="search-wrap" id="searchWrap">
          <svg class="ico-sm search-ico" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="11" cy="11" r="8"/><line x1="21" y1="21" x2="16.65" y2="16.65"/></svg>
          <input class="search-global" id="globalSearch" placeholder="Search topics, Qs…" autocomplete="off" aria-label="Global search">
          <span class="kbd-hint" aria-hidden="true">Ctrl K</span>
          <div class="search-dropdown" id="searchDropdown"></div>
        </div>

        <div class="menu-wrap">
          <button type="button" class="icon-btn cloud-pill" id="accountBtn" title="Account, Cloud Sync &amp; Data" aria-expanded="false">
            <span class="cloud-dot" id="cloudDot" aria-hidden="true"></span>
            <span id="accountBtnLabel">Sign In / Sync</span>
            <svg class="ico-sm" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="6 9 12 15 18 9"/></svg>
          </button>
          <div class="popover-menu" id="accountPopover">
            <div class="pop-meta" id="saveMetaRow" hidden><span class="cloud-dot" id="saveDot" style="background:var(--green)"></span><span id="saveState">Cloud sync active</span></div>
            <button type="button" class="pop-item accent" id="openAuthModalBtn">Sign In / Cloud Sync…</button>
            <button type="button" class="pop-item" id="popSignOutBtn" hidden>Sign Out</button>
            <div class="pop-divider"></div>
            <button type="button" class="pop-item" id="exportBtn">Export JSON backup</button>
            <button type="button" class="pop-item" id="importBtn">Import JSON backup</button>
            <button type="button" class="pop-item danger" id="resetBtn">Reset all progress…</button>
            <input type="file" id="importFile" accept="application/json" hidden>
          </div>
        </div>

        <button class="icon-btn" id="themeToggle" title="Toggle light or dark theme" aria-label="Toggle light or dark theme">
          <span id="themeIconWrap" aria-hidden="true"></span>
        </button>
      </div>
    </div>
    <div class="mobile-drawer" id="mobileDrawer">
      <button class="nav-btn active" data-view="overview">Today</button>
      <button class="nav-btn" data-view="curriculum">Curriculum <span class="nav-badge" id="mobTopicBadge">0/45</span></button>
      <button class="nav-btn" data-view="interview">Mock &amp; Q&amp;A <span class="nav-badge" id="mobDoubtBadge">0</span></button>
      <button class="nav-btn" data-view="career">Playbooks</button>
    </div>
  </header>

  <main class="content">
    <!-- VIEW 1: TODAY / EDITORIAL OVERVIEW -->
    <section class="view active" id="view-overview">
      <div class="today-grid">
        <div>
          <div class="focus-card">
            <div class="focus-card-top">
              <div class="eyebrow" id="heroEyebrow">Up Next · Module 1 · Topic 1</div>
              <div class="menu-wrap" id="planMenuWrap">
                <button type="button" class="plan-pill-btn" id="planPickerBtn" aria-expanded="false" title="Optional self-paced study speed guide">
                  <span id="planBtnLabel">Self-Paced</span>
                  <svg class="ico-sm" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="6 9 12 15 18 9"/></svg>
                </button>
                <div class="popover-menu plan-popover" id="planPopover">
                  <div class="plan-pop-title">Study Scope</div>
                  <div class="plan-scope-seg" id="planScopeSeg" role="group" aria-label="Study scope">
                    <button type="button" data-plan-scope="all" class="active">All Topics</button>
                    <button type="button" data-plan-scope="remaining" id="scopeRemainingBtn">Remaining</button>
                    <button type="button" data-plan-scope="custom" id="scopeCustomBtn">Pick Topics</button>
                  </div>
                  <div class="plan-scope-sub" id="planScopeSub" hidden>
                    <span id="planScopeSubText">Studying selected topics</span>
                    <button type="button" class="link-btn" id="planEditFocusBtn">Edit topics</button>
                  </div>
                  <div class="pop-divider"></div>
                  <div class="plan-pop-title">Optional Study Speed Guide</div>
                  <div class="plan-opt-list" id="planPresetList"></div>
                  <div class="pop-divider"></div>
                  <div class="plan-custom-row">
                    <input type="number" id="customPlanInput" class="field" min="1" max="120" placeholder="Target days (optional)" aria-label="Optional target study duration in days">
                    <button type="button" class="btn small accent" id="customPlanApplyBtn">Set</button>
                  </div>
                  <div class="plan-pace-hint warn" id="planPaceHint" hidden></div>
                </div>
              </div>
            </div>
            <h1 id="nextTitle">Topic 1 · Hardware vs software; input, processing, output and storage</h1>
            <div class="today-meta-strip" id="todayPreview">
              <span class="pill" id="prevConcepts">5 core concepts</span>
              <span class="pill" id="prevLabs">2 hands-on tasks</span>
              <span class="pill" id="prevQs">5 topic questions</span>
            </div>
            <div style="display:flex;gap:10px;flex-wrap:wrap">
              <button class="btn accent" id="continueBtn">Start Topic 1 →</button>
              <button class="btn" id="heroMockBtn">Launch AI Mock</button>
            </div>
          </div>

          <div class="card" style="margin-top:16px">
            <div style="display:flex;justify-content:space-between;align-items:center;gap:12px;margin-bottom:10px;flex-wrap:wrap">
              <h2 style="margin:0;font-size:16px;font-weight:750">6-Module Roadmap Overview</h2>
              <button class="btn small" id="overviewToCurriculum">All 45 Topics →</button>
            </div>
            <div id="dashboardPhases" class="phase-rows"></div>
          </div>
        </div>

        <div style="display:grid;gap:14px">
          <div class="card readiness-card">
            <div class="readiness-head">
              <span class="eyebrow">Overall Readiness</span>
              <span style="font-family:var(--heading);font-size:22px;font-weight:800;line-height:1" id="sideReadinessPct">0%</span>
            </div>
            <div class="readiness-bar" role="progressbar" aria-valuemin="0" aria-valuemax="100" aria-valuenow="0" id="readinessBarWrap">
              <span id="readinessBar" style="width:0%"></span>
            </div>
            <div class="small" id="heroCount" style="margin-top:-4px">0 of 45 topics completed · Self-paced</div>

            <div class="metric-mini-grid">
              <button type="button" class="metric-row" id="kpiTopicsCard">
                <span class="small" style="font-weight:650;color:var(--ink)">Topics</span>
                <span class="metric-row-val" id="kpiTopics">0 / 45</span>
              </button>
              <button type="button" class="metric-row" id="kpiLabsCard">
                <span class="small" style="font-weight:650;color:var(--ink)">Labs</span>
                <span class="metric-row-val" id="kpiLabs">0 / 90</span>
              </button>
              <button type="button" class="metric-row" id="kpiQuestionsCard">
                <span class="small" style="font-weight:650;color:var(--ink)">Mastered</span>
                <span class="metric-row-val" id="kpiQuestions">0 / 427</span>
              </button>
              <button type="button" class="metric-row" id="kpiDoubtCard">
                <span class="small" style="font-weight:650;color:var(--ink)">Doubts</span>
                <span class="metric-row-val" id="kpiDoubts">0</span>
              </button>
              <button type="button" class="metric-row full" id="kpiNotesCard" title="View which topics have saved notes or are still blank">
                <span class="small" style="font-weight:650;color:var(--ink);display:inline-flex;align-items:center;gap:6px">
                  <svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" style="color:var(--accent)"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><polyline points="14 2 14 8 20 8"/><line x1="8" y1="13" x2="16" y2="13"/><line x1="8" y1="17" x2="13" y2="17"/></svg>
                  My Notes
                </span>
                <span class="metric-row-val" id="kpiNotes">0 / 45 written</span>
              </button>
            </div>
          </div>

          <div class="card" id="todayQueueCard">
            <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:8px">
              <h3 style="margin:0;font-size:15px">Focus Queue</h3>
              <span class="pill brand" id="queueBadge">Fresh Start</span>
            </div>
            <div id="todayQueueBody" class="small"></div>
          </div>
        </div>
      </div>
    </section>

    <!-- VIEW 2: CURRICULUM WORKSPACE -->
    <section class="view" id="view-curriculum">
      <div class="curriculum-wrap">
        <aside class="card topic-rail" aria-label="Curriculum lessons">
          <div class="rail-filters">
            <div class="rail-plan-row">
              <label for="railPlanSelect" class="small" style="font-weight:650;white-space:nowrap">Study Pace</label>
              <select id="railPlanSelect" class="field" aria-label="Optional study speed guide">
                <option value="30">30 Days (Intensive)</option>
                <option value="45" selected>Self-Paced (45 Topics)</option>
                <option value="60">60 Days (Balanced)</option>
                <option value="90">90 Days (Light)</option>
                <option value="custom" id="railCustomPlanOpt" hidden>Custom</option>
              </select>
            </div>
            <select id="railPhase" class="field" aria-label="Filter by module"></select>
            <input id="railSearch" class="field" placeholder="Filter topics by keyword…" aria-label="Filter topics">
            <button type="button" class="rail-notes-bar-btn" id="railAllNotesBtn" title="See which topics have saved notes and jump directly to any note">
              <span class="rail-notes-bar-left">
                <svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><polyline points="14 2 14 8 20 8"/><line x1="8" y1="13" x2="16" y2="13"/><line x1="8" y1="17" x2="13" y2="17"/></svg>
                All My Notes
              </span>
              <span class="rail-notes-bar-count" id="railAllNotesCount">0 / 45</span>
            </button>
            <div class="rail-status-pills" id="railStatusPills">
              <button class="chip-filter active" data-rail-status="">All</button>
              <button class="chip-filter" data-rail-status="focus" id="railFocusChip" hidden>Focus</button>
              <button class="chip-filter" data-rail-status="pending">Pending</button>
              <button class="chip-filter" data-rail-status="doubt">Doubt</button>
              <button class="chip-filter" data-rail-status="completed">Done</button>
              <button class="chip-filter" id="railResetBtn" hidden style="margin-left:auto;color:var(--accent)">Clear</button>
            </div>
          </div>
          <div class="rail-list" id="railList"></div>
        </aside>
        <article class="card lesson" id="lessonPane"></article>
      </div>
    </section>

    <!-- VIEW 3: INTERVIEW & AI MOCK -->
    <section class="view" id="view-interview">
      <div class="page-head">
        <div>
          <h1>Interview &amp; AI Mock</h1>
        </div>
        <div class="mode-switch" id="interviewModeSwitch">
          <button class="active" data-mode="bank">Question Bank</button>
          <button data-mode="quiz">Rapid Quiz &amp; Tickets</button>
          <button data-mode="mock">AI Mock Simulator</button>
        </div>
      </div>

      <div id="bankPanel">
        <div class="stats-strip" id="qStatsStrip">
          <button class="stat-pill active" data-qstatus="">All <span id="qTotalCount">427</span></button>
          <button class="stat-pill green" data-qstatus="completed">Mastered <span id="qMasteredCount">0</span></button>
          <button class="stat-pill amber" data-qstatus="doubt">Doubt <span id="qDoubtCount">0</span></button>
          <button class="stat-pill" data-qstatus="pending">Pending <span id="qPendingCount">427</span></button>
          <button class="btn small" id="qResetRatingsBtn" hidden style="margin-left:auto">Reset Q&amp;A to Pending</button>
        </div>

        <div class="filter-bar">
          <input id="qSearch" class="field" placeholder="Search question, answer, or topic…" aria-label="Search questions">
          <select id="qPhase" class="field" aria-label="Filter by module"></select>
          <select id="qTopic" class="field" aria-label="Filter by topic"></select>
          <button class="btn small" id="qResetFilters" hidden>Clear filters</button>
        </div>

        <div class="type-pills">
          <div class="rail-status-pills" id="qTypePills">
            <button class="chip-filter active" data-qtype="">All Types</button>
            <button class="chip-filter" data-qtype="Technical">Technical</button>
            <button class="chip-filter" data-qtype="Troubleshooting">Troubleshooting</button>
            <button class="chip-filter" data-qtype="HR / General">HR / Behavioural</button>
          </div>
          <div style="display:flex;align-items:center;gap:10px;flex-wrap:wrap">
            <span class="small" id="qResultCount">Showing 0 questions</span>
            <button type="button" class="btn small" id="qToggleAllBtn">Expand all</button>
          </div>
        </div>

        <div class="question-list" id="questionList"></div>
        <div id="qPagination" style="display:flex;justify-content:center;gap:10px;margin-top:16px"></div>
      </div>

      <div id="quizPanel" hidden>
        <div class="card quiz-card">
          <div class="mock-header" style="margin-bottom:10px">
            <div class="rail-status-pills" id="quizCatPills">
              <button type="button" class="chip-filter active" data-qcat="">All (32)</button>
              <button type="button" class="chip-filter" data-qcat="Live Ticket">Live Ticket (10)</button>
              <button type="button" class="chip-filter" data-qcat="Commands">Commands (9)</button>
              <button type="button" class="chip-filter" data-qcat="Ports & Network">Ports &amp; Network (7)</button>
              <button type="button" class="chip-filter" data-qcat="L1 Safety & ITSM">Safety &amp; ITSM (6)</button>
            </div>
            <div style="display:flex;align-items:center;gap:8px">
              <span class="pill brand" id="quizScorePill">Score: 0 / 0</span>
              <button type="button" class="btn small" id="quizShuffleBtn">Shuffle</button>
              <button type="button" class="btn small" id="quizResetBtn">Reset</button>
            </div>
          </div>
          <div id="quizBody"></div>
        </div>
      </div>

      <div id="mockPanel" hidden>
        <div class="mock-stepper" id="mockStepper" aria-label="Mock progress stages">
          <span class="mock-step active" data-step="setup">1. Configure</span>
          <span class="mock-step" data-step="active">2. Live Interview</span>
          <span class="mock-step" data-step="summary">3. Mentor Debrief</span>
        </div>

        <div class="card mock-card" id="mockSetupCard">
          <div style="display:flex;justify-content:space-between;align-items:center;gap:10px;flex-wrap:wrap">
            <div>
              <div class="eyebrow">AI Mock Interview Coach</div>
              <h2 style="margin:6px 0 0;font-size:20px">Configure Your Practice Session</h2>
            </div>
            <button class="btn small" id="toggleAiConfigBtn">AI Coach: Built-in ▾</button>
          </div>

          <div class="ai-config-box" id="aiConfigBox" hidden>
            <div style="display:flex;justify-content:space-between;align-items:center;gap:8px;flex-wrap:wrap">
              <strong style="font-size:12.5px">Optional Cloud AI Mentor (Gemini / OpenAI)</strong>
              <span class="small">Works 100% offline with the built-in L1 rubric if left empty.</span>
            </div>
            <div class="ai-config-grid">
              <select id="aiProvider" class="field" aria-label="AI provider">
                <option value="builtin">Built-in Offline L1 Coach (Free)</option>
                <option value="gemini">Google Gemini API (Live Follow-ups)</option>
                <option value="openai">OpenAI / Compatible API</option>
              </select>
              <input id="aiApiKey" type="password" class="field" placeholder="Paste API key (stored in this browser only)…">
              <div style="display:flex;gap:6px">
                <button class="btn small primary" id="saveAiConfigBtn" style="flex:1">Save AI</button>
                <button class="btn small" id="clearAiConfigBtn">Clear</button>
              </div>
            </div>
          </div>

          <div class="mock-setup-grid">
            <div>
              <label class="small" for="mockScope" style="display:block;margin-bottom:5px;font-weight:650">Question Pool</label>
              <select id="mockScope" class="field">
                <option value="smart">All Topics (Smart Mix)</option>
                <option value="topic">By Topic</option>
                <option value="plan" id="mockPlanOpt" hidden>My Focus Plan</option>
                <option value="doubt">My Doubts</option>
                <option value="hr">HR &amp; Behavioural</option>
              </select>
            </div>
            <div>
              <label class="small" for="mockCount" style="display:block;margin-bottom:5px;font-weight:650">Questions</label>
              <select id="mockCount" class="field">
                <option value="5">5 Questions</option>
                <option value="10" selected>10 Questions</option>
                <option value="20">20 Questions</option>
              </select>
            </div>
            <div id="mockTopicWrap" class="mock-topic-wrap" hidden>
              <label class="small" for="mockTopicSelect" style="display:block;margin-bottom:5px;font-weight:650">Topic</label>
              <select id="mockTopicSelect" class="field" aria-label="Select topic for AI mock practice"></select>
            </div>
          </div>
          <button class="btn accent" id="launchMockBtn">Start AI Mock Interview →</button>
        </div>

        <div class="card mock-card is-split" id="mockActiveCard" hidden>
          <div class="mock-header">
            <div>
              <div class="eyebrow" id="mockTopicLabel">Topic</div>
              <div class="small" id="mockProgressText">Question 1 of 10</div>
            </div>
            <div style="display:flex;align-items:center;gap:8px">
              <span class="pill brand" id="mockAiBadge">Built-in Coach</span>
              <div class="timer-pill" id="mockTimerPill">
                <span id="mockTimerText">00:00</span>
                <button class="link-btn" id="mockTimerToggle" style="color:inherit">Pause</button>
              </div>
              <button class="btn small" id="mockEndEarly">Exit</button>
            </div>
          </div>
          <div class="progress" style="height:5px"><span id="mockProgressBar" style="width:10%"></span></div>

          <div class="mock-split">
            <div class="mock-split-left">
              <div class="mock-question-text" id="mockQText" style="margin:0"></div>
              <details class="answer-toggle" id="mockAnswerBox">
                <summary>Reveal Official Suggested Answer</summary>
                <div class="answer-body" id="mockAText"></div>
              </details>
              <div class="q-foot" style="margin-top:auto">
                <div class="seg" id="mockRateSeg">
                  <button data-val="pending">Pending</button>
                  <button data-val="doubt">Doubt</button>
                  <button data-val="completed">Mastered</button>
                </div>
                <div style="display:flex;gap:8px">
                  <button class="btn small" id="mockPrevBtn">← Prev</button>
                  <button class="btn primary small" id="mockNextBtn">Next →</button>
                </div>
              </div>
            </div>

            <div class="mock-split-right">
              <div class="ai-practice-box" style="margin:0">
                <div class="ai-practice-top">
                  <label class="small" for="mockUserAnswer" style="font-weight:650">Your Answer (practice before revealing solution)</label>
                  <button type="button" class="btn small" id="mockMicBtn" hidden>
                    <svg class="ico-sm" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 1a3 3 0 0 0-3 3v8a3 3 0 0 0 6 0V4a3 3 0 0 0-3-3z"/><path d="M19 10v2a7 7 0 0 1-14 0v-2"/><line x1="12" y1="19" x2="12" y2="23"/><line x1="8" y1="23" x2="16" y2="23"/></svg>
                    <span id="mockMicLabel">Speak Answer</span>
                  </button>
                </div>
                <textarea id="mockUserAnswer" class="field" rows="6" placeholder="Type or speak your step-by-step L1 answer here (e.g., check physical cable, ncpa.cpl, ipconfig /all, ping gateway, nslookup, escalate)…"></textarea>
                <div class="ai-practice-actions">
                  <span class="small" id="mockWordHint">Ctrl+Enter to evaluate</span>
                  <div style="display:flex;gap:7px">
                    <button type="button" class="btn small" id="mockClearAnsBtn">Clear</button>
                    <button type="button" class="btn small accent" id="mockEvalBtn">Evaluate My Answer</button>
                  </div>
                </div>
                <div id="mockAiFeedback" hidden></div>
              </div>
            </div>
          </div>
        </div>

        <div class="card mock-card" id="mockSummaryCard" hidden>
          <div class="eyebrow">Session Complete · Mentor Debrief</div>
          <h2 style="margin:6px 0 4px;font-size:21px">Mock Interview Feedback</h2>
          <p class="small" id="mockMentorVerdict" style="margin:0">Review your strengths, weaknesses, and next focus areas below.</p>
          <div class="mock-summary-grid" id="mockSummaryStats"></div>
          <div id="mockMentorReport"></div>
          <div id="mockSessionReviewWrap" style="margin-top:12px"></div>
          <div style="display:flex;gap:10px;flex-wrap:wrap;margin-top:16px">
            <button class="btn primary" id="mockRestartBtn">Start Another Mock</button>
            <button class="btn amber" id="mockDrillDoubtsBtn" hidden>Review My Doubts →</button>
            <button class="btn" id="mockBackToBankBtn">Back to Question Bank</button>
          </div>
        </div>
      </div>
    </section>

    <!-- VIEW 4: PLAYBOOKS -->
    <section class="view" id="view-career">
      <div class="page-head">
        <div>
          <h1>Playbooks</h1>
          <p>60-second intro builder, walk-up playbooks, Run/CLI commands &amp; common ports.</p>
        </div>
        <div class="mode-switch" id="careerModeSwitch" role="tablist" aria-label="Playbooks sections">
          <button type="button" class="active" data-ctab="intro" role="tab" aria-selected="true">Career &amp; Intro</button>
          <button type="button" data-ctab="playbooks" role="tab" aria-selected="false">Walk-Up Playbooks</button>
          <button type="button" data-ctab="commands" role="tab" aria-selected="false">Commands, Ports &amp; Docs</button>
        </div>
      </div>

      <div id="careerPanelIntro">
        <div class="career-grid">
          <div class="card">
            <div style="display:flex;justify-content:space-between;align-items:center;gap:10px;flex-wrap:wrap;margin-bottom:10px">
              <h3 style="margin:0;font-size:15.5px">60-Second Self-Introduction</h3>
              <div style="display:flex;gap:6px">
                <button class="btn small" id="loadIntroTemplate">Load Template</button>
                <button class="btn small soft" id="copyIntroBtn">Copy</button>
              </div>
            </div>
            <textarea id="introNotes" class="field" rows="8" style="min-height:185px" placeholder="Hello, my name is… I am preparing for an internal L1 Desktop Support role…"></textarea>
            <div style="display:flex;justify-content:space-between;margin-top:8px" class="small">
              <span id="introWordCount">0 words · ~0 sec speaking time</span>
            </div>
          </div>

          <div class="card">
            <h3 style="margin:0 0 10px;font-size:15.5px">Recruiter Screening Checklist</h3>
            <div class="check-list" id="roleChecklist"></div>
          </div>
        </div>
      </div>

      <div id="careerPanelPlaybooks" hidden>
        <div class="card">
          <div style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:8px;margin-bottom:10px">
            <h3 style="margin:0;font-size:15.5px">Desk-Side Walk-Up Playbooks</h3>
            <button type="button" class="btn small soft" id="copyTicketTplBtn">Copy Escalation Note Template</button>
          </div>
          <div class="check-list" id="playbookList"></div>
          <details class="answer-toggle" style="margin-top:10px">
            <summary>Preview L1 → L2 Ticket Escalation Note Format</summary>
            <pre class="ticket-tpl-box" id="ticketTplPreview"></pre>
          </details>
        </div>
      </div>

      <div id="careerPanelCommands" hidden>
        <div class="career-grid">
          <div class="card">
            <h3 style="margin:0 0 10px;font-size:15.5px">Run (Win + R) &amp; CLI Commands</h3>
            <table class="cheat-table" id="cmdCheatTable"></table>
          </div>
          <div class="card">
            <h3 style="margin:0 0 10px;font-size:15.5px">Common Service Ports</h3>
            <table class="cheat-table" id="portCheatTable"></table>
          </div>
        </div>

        <div class="card" style="margin-top:24px">
          <h3 style="margin:0 0 10px;font-size:15.5px">Official Free Learning Resources</h3>
          <div class="resource-grid" id="resourceList"></div>
        </div>
      </div>
    </section>
  </main>
  <footer class="site-footer" aria-label="Study guides and directory">
    <span>TierOne · Free L1 Desktop Support Engineer Preparation</span>
    <nav class="site-footer-links" aria-label="Indexable study guides">
      <a href="/l1-desktop-support-course-roadmap.html">45-Topic L1 Syllabus</a>
      <a href="/l1-desktop-support-interview-questions.html">427 Interview Q&amp;As</a>
      <a href="/desktop-support-commands-ports-cheatsheet.html">Windows Commands &amp; Ports</a>
    </nav>
  </footer>
</div>

<div class="modal-backdrop" id="authModal" role="dialog" aria-modal="true" aria-labelledby="authTitle">
  <div class="modal-card auth-card">
    <button type="button" class="auth-close-x" id="authCloseBtn" aria-label="Close cloud account modal">
      <svg class="ico" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><line x1="18" y1="6" x2="6" y2="18"/><line x1="6" y1="6" x2="18" y2="18"/></svg>
    </button>

    <div class="auth-head">
      <div class="auth-head-mark" aria-hidden="true">
        <svg viewBox="0 0 36 36" fill="none" xmlns="http://www.w3.org/2000/svg"><rect width="36" height="36" rx="9.5" fill="currentColor"/><path d="M10.5 14.3L18 8.9L25.5 14.3M10.5 20.3L18 14.9L25.5 20.3M10.5 26.3L18 20.9L25.5 26.3" stroke="#ffffff" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"/></svg>
      </div>
      <div>
        <h3 id="authTitle">Welcome back</h3>
        <p id="authSubtitle">Sync your L1 prep across phone and laptop.</p>
      </div>
    </div>

    <div id="authFormSection">
      <div class="oauth-row">
        <button type="button" class="btn oauth-btn" id="googleAuthBtn">
          <svg class="ico" viewBox="0 0 24 24" aria-hidden="true"><path fill="#EA4335" d="M12 10.2v3.9h5.5c-.24 1.25-.96 2.31-2.04 3.02l3.3 2.56c1.92-1.77 3.04-4.38 3.04-7.48 0-.72-.06-1.41-.19-2.07H12z"/><path fill="#34A853" d="M12 22c2.75 0 5.06-.91 6.75-2.46l-3.3-2.56c-.91.61-2.08.98-3.45.98-2.65 0-4.9-1.79-5.7-4.2H2.89v2.64C4.57 19.73 8.01 22 12 22z"/><path fill="#4A90E2" d="M6.3 13.76A5.98 5.98 0 0 1 5.98 12c0-.61.11-1.2.32-1.76V7.6H2.89A9.97 9.97 0 0 0 2 12c0 1.61.39 3.13 1.09 4.4l3.21-2.64z"/><path fill="#FBBC05" d="M12 6.04c1.5 0 2.84.52 3.9 1.53l2.92-2.92C17.05 3.01 14.74 2 12 2 8.01 2 4.57 4.27 2.89 7.6l3.41 2.64c.8-2.41 3.05-4.2 5.7-4.2z"/></svg>
          <span>Google</span>
        </button>
        <button type="button" class="btn oauth-btn" id="githubAuthBtn">
          <svg class="ico" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path fill-rule="evenodd" clip-rule="evenodd" d="M12 2C6.477 2 2 6.484 2 12.017c0 4.425 2.865 8.18 6.839 9.504.5.092.682-.217.682-.483 0-.237-.008-.868-.013-1.703-2.782.605-3.369-1.343-3.369-1.343-.454-1.158-1.11-1.466-1.11-1.466-.908-.62.069-.608.069-.608 1.003.07 1.53 1.032 1.53 1.032.892 1.53 2.341 1.088 2.91.832.092-.647.35-1.088.636-1.338-2.22-.253-4.555-1.113-4.555-4.951 0-1.093.39-1.988 1.029-2.688-.103-.253-.446-1.272.098-2.65 0 0 .84-.27 2.75 1.026A9.564 9.564 0 0 1 12 6.844c.85.004 1.705.115 2.504.337 1.909-1.296 2.747-1.027 2.747-1.027.546 1.379.202 2.398.1 2.651.64.7 1.028 1.595 1.028 2.688 0 3.848-2.339 4.695-4.566 4.943.359.309.678.92.678 1.855 0 1.338-.012 2.419-.012 2.747 0 .268.18.58.688.482A10.019 10.019 0 0 0 22 12.017C22 6.484 17.522 2 12 2z"/></svg>
          <span>GitHub</span>
        </button>
      </div>
      <div class="auth-divider"><span>or continue with email</span></div>
      <div class="auth-tabs" id="authModeTabs" role="tablist">
        <button type="button" class="active" data-authmode="signin">Sign In</button>
        <button type="button" data-authmode="signup">Create Account</button>
      </div>
      <form id="authForm" style="display:grid;gap:14px">
        <div class="auth-field">
          <label class="auth-label" for="authEmail">Email address</label>
          <div class="input-icon-wrap">
            <span class="in-ico" aria-hidden="true"><svg class="ico-sm" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="2" y="4" width="20" height="16" rx="2"/><polyline points="22,6 12,13 2,6"/></svg></span>
            <input id="authEmail" type="email" class="field" placeholder="you@example.com" autocomplete="email">
          </div>
        </div>
        <div class="auth-field">
          <div class="auth-label-row">
            <label class="auth-label" for="authPassword">Password</label>
            <button type="button" class="link-btn" id="authResetPwBtn" style="color:var(--accent);font-size:11.5px">Forgot password?</button>
          </div>
          <div class="input-icon-wrap has-right">
            <span class="in-ico" aria-hidden="true"><svg class="ico-sm" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="11" width="18" height="11" rx="2"/><path d="M7 11V7a5 5 0 0 1 10 0v4"/></svg></span>
            <input id="authPassword" type="password" class="field" placeholder="Minimum 6 characters" autocomplete="current-password">
            <button type="button" class="pw-toggle" id="authPwToggle" aria-label="Show password">
              <svg class="ico-sm" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M1 12s4-8 11-8 11 8 11 8-4 8-11 8-11-8-11-8z"/><circle cx="12" cy="12" r="3"/></svg>
            </button>
          </div>
        </div>
        <div class="auth-msg" id="authStatusMsg" role="alert"></div>
        <button type="submit" class="btn accent auth-submit" id="authSubmitBtn">Sign In to TierOne</button>
      </form>
      <div class="auth-trust">
        <svg class="ico-sm" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/></svg>
        <span>Secured by Firebase Auth · Instant cloud backup</span>
      </div>
    </div>

    <div id="authSignedInSection" hidden>
      <div class="auth-profile-card">
        <div class="auth-avatar" id="authAvatar">U</div>
        <div style="min-width:0;flex:1">
          <div style="display:flex;align-items:center;gap:6px;flex-wrap:wrap">
            <span class="pill done" style="font-size:10.5px;padding:2px 7px">Auto-Sync Active</span>
          </div>
          <div id="authUserEmail" style="font-size:13.5px;font-weight:700;margin-top:4px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis"></div>
          <div id="authLastSync" class="small" style="margin-top:2px">Ready to sync</div>
        </div>
      </div>
      <div style="display:flex;gap:8px;flex-wrap:wrap">
        <button type="button" class="btn accent" id="syncNowBtn" style="flex:1">Sync Now</button>
        <button type="button" class="btn" id="pullCloudBtn" style="flex:1">Pull Cloud</button>
      </div>
      <button type="button" class="btn" id="signOutBtn" style="width:100%;margin-top:8px;color:var(--muted)">Sign Out</button>
    </div>
  </div>
</div>

<div class="modal-backdrop" id="focusModal" role="dialog" aria-modal="true" aria-labelledby="focusModalTitle">
  <div class="modal-card wide">
    <div style="display:flex;justify-content:space-between;align-items:center;gap:12px;margin-bottom:10px">
      <h3 id="focusModalTitle" style="margin:0">Pick Topics You Need Help With</h3>
      <button type="button" class="auth-close-x" id="focusCloseBtn" style="position:static" aria-label="Close topic picker">
        <svg class="ico-sm" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><line x1="18" y1="6" x2="6" y2="18"/><line x1="6" y1="6" x2="18" y2="18"/></svg>
      </button>
    </div>
    <div class="focus-picker-controls">
      <input id="focusSearchInput" class="field" placeholder="Search topics (e.g. Active Directory, DHCP, BitLocker, Outlook)…" aria-label="Search focus topics">
      <div class="focus-picker-quick">
        <button type="button" class="chip-filter" data-focus-quick="unfinished">All Unfinished</button>
        <button type="button" class="chip-filter" data-focus-quick="doubt">Doubts Only</button>
        <button type="button" class="chip-filter" data-focus-quick="completed">Completed (Revise)</button>
        <button type="button" class="chip-filter" data-focus-quick="clear">Clear All</button>
      </div>
    </div>
    <div class="focus-picker-list" id="focusPickerList"></div>
    <div class="focus-picker-foot">
      <div class="small" id="focusPickerSummary">0 topics selected</div>
      <div style="display:flex;gap:8px">
        <button type="button" class="btn small" id="focusCancelBtn">Cancel</button>
        <button type="button" class="btn small accent" id="focusApplyBtn">Apply Focus Plan →</button>
      </div>
    </div>
  </div>
</div>

<div class="modal-backdrop" id="confirmModal" role="dialog" aria-modal="true" aria-labelledby="confirmTitle">
  <div class="modal-card">
    <h3 id="confirmTitle">Confirm action</h3>
    <p id="confirmBody"></p>
    <label class="check-row" id="confirmExtraWrap" hidden style="margin-bottom:8px">
      <input type="checkbox" id="confirmExtraCheck">
      <span id="confirmExtraLabel"></span>
    </label>
    <div class="modal-actions">
      <button type="button" class="btn" id="confirmCancelBtn">Cancel</button>
      <button type="button" class="btn danger" id="confirmOkBtn">Confirm</button>
    </div>
  </div>
</div>

<div class="modal-backdrop" id="noteAiKeyModal" role="dialog" aria-modal="true" aria-labelledby="noteAiKeyTitle">
  <div class="modal-card auth-card" style="width:min(450px,100%)">
    <button type="button" class="auth-close-x" id="noteAiKeyCloseX" aria-label="Close Gemini API key settings">
      <svg class="ico-sm" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><line x1="18" y1="6" x2="6" y2="18"/><line x1="6" y1="6" x2="18" y2="18"/></svg>
    </button>
    <div class="auth-head" style="margin-bottom:14px">
      <div class="auth-head-mark" style="background:var(--accent-soft);border:1px solid var(--accent-border);border-radius:10px" aria-hidden="true">
        <svg class="ico" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 2l-2 2m-7.61 7.61a5.5 5.5 0 1 1-7.778 7.778 5.5 5.5 0 0 1 7.777-7.777zm0 0L15.5 7.5m0 0l3 3L22 7l-3-3m-3.5 3.5L19 4"/></svg>
      </div>
      <div>
        <h3 id="noteAiKeyTitle">Gemini API Key (BYOK)</h3>
        <p>Free tier powered by <code style="font-family:var(--mono);font-size:11.5px">gemini-4-hydrogen</code> + auto-fallback</p>
      </div>
    </div>
    <div class="note-ai-summary-banner" id="noteAiKeyContextNote" hidden style="margin-bottom:12px"></div>
    <div style="display:grid;gap:8px;margin-bottom:10px">
      <label class="small" for="noteAiKeyInput" style="font-weight:650;color:var(--ink)">Google Gemini API Key</label>
      <div style="display:flex;gap:6px;align-items:center">
        <input id="noteAiKeyInput" type="password" class="field" placeholder="Paste your Gemini API key (AIza…)" autocomplete="off" spellcheck="false" style="flex:1">
        <button type="button" class="btn small" id="noteAiKeyVisBtn" aria-label="Show or hide API key">Show</button>
      </div>
    </div>
    <div style="display:grid;gap:6px;margin-bottom:12px">
      <label class="small" for="noteAiModelSelect" style="font-weight:650;color:var(--ink)">Gemini Model (Free Tier)</label>
      <select id="noteAiModelSelect" class="field" aria-label="Select Gemini model">
        <option value="auto">Auto — 4 Hydrogen → 3.8 Flash → 3.5 Flash-Lite (Recommended)</option>
        <option value="gemini-4-hydrogen">Gemini 4 Hydrogen (Smartest · Free Tier)</option>
        <option value="gemini-3.8-flash">Gemini 3.8 Flash (Balanced · Free Tier)</option>
        <option value="gemini-3.5-flash-lite">Gemini 3.5 Flash-Lite (Fastest · Free Tier)</option>
      </select>
    </div>
    <p style="font-size:12px;line-height:1.5;margin-bottom:14px">
      Stored only in this browser's <code style="font-family:var(--mono);font-size:11px">localStorage</code>—never committed to GitHub or uploaded to TierOne servers.
      <a href="https://aistudio.google.com/apikey" target="_blank" rel="noopener noreferrer" style="color:var(--accent);font-weight:650;text-decoration:underline">Get a free key in Google AI Studio ↗</a>
    </p>
    <div class="modal-actions" style="justify-content:space-between;flex-wrap:wrap">
      <button type="button" class="btn small" id="noteAiKeyClearBtn" style="color:var(--red)" hidden>Clear Key</button>
      <div style="display:flex;gap:8px;margin-left:auto">
        <button type="button" class="btn" id="noteAiKeyCancelBtn">Cancel</button>
        <button type="button" class="btn primary" id="noteAiKeySaveBtn">Save Key</button>
      </div>
    </div>
  </div>
</div>

<div class="modal-backdrop" id="allNotesModal" role="dialog" aria-modal="true" aria-labelledby="allNotesTitle">
  <div class="modal-card wide" style="width:min(760px,100%)">
    <div style="display:flex;justify-content:space-between;align-items:center;gap:12px;margin-bottom:10px">
      <div>
        <h3 id="allNotesTitle" style="margin:0">All Study Notes</h3>
        <div class="small" id="allNotesSummary">Search across all saved topic notes</div>
      </div>
      <button type="button" class="auth-close-x" id="allNotesCloseBtn" style="position:static" aria-label="Close All Notes hub">
        <svg class="ico-sm" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><line x1="18" y1="6" x2="6" y2="18"/><line x1="6" y1="6" x2="18" y2="18"/></svg>
      </button>
    </div>
    <div class="all-notes-toolbar">
      <input id="allNotesSearch" class="field" placeholder="Search keyword, heading, command, or topic…" aria-label="Search all saved notes">
      <select id="allNotesModule" class="field" style="flex:0 1 215px" aria-label="Filter notes by module"></select>
      <div class="rail-status-pills" id="allNotesFilterPills">
        <button type="button" class="chip-filter active" data-notes-filter="saved">Saved Notes (0)</button>
        <button type="button" class="chip-filter" data-notes-filter="missing">Missing (45)</button>
        <button type="button" class="chip-filter" data-notes-filter="images">Has Images (0)</button>
        <button type="button" class="chip-filter" data-notes-filter="all-topics">All 45 Topics</button>
      </div>
    </div>
    <div class="all-notes-list" id="allNotesList"></div>
  </div>
</div>

<div class="toast-wrap" aria-live="polite"><div class="toast" id="toast" role="status"></div></div>
<div class="note-print-sheet" id="notePrintSheet" aria-hidden="true"></div>

<script src="services/aiNotes.js"></script>
<script id="academy-data" type="application/json">__ACADEMY_DATA__</script>
<script>
(() => {
  const DATA = JSON.parse(document.getElementById('academy-data').textContent);
  const { phases, topics, questions, resources } = DATA;
  const totalLabs = topics.reduce((sum, t) => sum + (t.labs ? t.labs.length : 0), 0);

  const STORAGE_KEY = 'l1-desktop-academy-state-v2';
  const NOTE_HIST_KEY = 'l1-academy-note-history-v1';
  const AI_KEY = 'l1-academy-ai-config';
  const CLOUD_SESS_KEY = 'l1-academy-cloud-session';
  const THEME_KEY = 'l1-academy-theme';

  // Live Firebase project (Auth + Cloud Firestore) provisioned for DeskReady
  const FIREBASE_CONFIG = {
    projectId: 'deskready-l1-2026',
    apiKey: 'AIzaSyDNRHolaLX-UZHzUm0VxxBxHARRQQR58U0',
    authDomain: 'deskready-l1-2026.firebaseapp.com',
    appId: '1:273628509308:web:9001a900272f5881c045f9'
  };

  let S = {
    topicStatus: {},
    checks: {},
    notes: {},
    noteTitles: {},
    doubts: {},
    ratings: {},
    labs: {},
    intro: '',
    roleChecks: {},
    topicStatusManualVersion: 2
  };
  let aiCfg = { provider: 'builtin', apiKey: '' };
  let cloudSession = null;
  let cloudSyncTimer = null;
  let cloudSyncPending = false;
  let storageMode = 'local';
  let hasStoredData = false;

  const SVG = {
    checkCircle: '<svg class="ico-sm" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><polyline points="8.5 12.5 11 15 15.5 9.5"/></svg>',
    progressCircle: '<svg class="ico-sm" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 3a9 9 0 0 1 9 9" stroke-width="2.6"/></svg>',
    doubtCircle: '<svg class="ico-sm" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M9.5 9.5a2.5 2.5 0 0 1 5 .8c0 1.5-2.5 2.2-2.5 2.2"/><line x1="12" y1="16.5" x2="12.01" y2="16.5"/></svg>',
    emptyCircle: '<svg class="ico-sm" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="12" cy="12" r="9"/></svg>',
    moon: '<svg class="ico" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 12.79A9 9 0 1 1 11.21 3 7 7 0 0 0 21 12.79z"/></svg>',
    sun: '<svg class="ico" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="5"/><line x1="12" y1="1" x2="12" y2="3"/><line x1="12" y1="21" x2="12" y2="23"/><line x1="4.22" y1="4.22" x2="5.64" y2="5.64"/><line x1="18.36" y1="18.36" x2="19.78" y2="19.78"/><line x1="1" y1="12" x2="3" y2="12"/><line x1="21" y1="12" x2="23" y2="12"/><line x1="4.22" y1="19.78" x2="5.64" y2="18.36"/><line x1="18.36" y1="5.64" x2="19.78" y2="4.22"/></svg>'
  };

  function loadState() {
    try {
      const raw = localStorage.getItem(STORAGE_KEY);
      if (raw) { S = { ...S, ...JSON.parse(raw) }; hasStoredData = true; }
    } catch {
      storageMode = 'session';
      try {
        const raw = sessionStorage.getItem(STORAGE_KEY);
        if (raw) { S = { ...S, ...JSON.parse(raw) }; hasStoredData = true; }
      } catch {
        storageMode = 'memory';
      }
    }
    try {
      const rawAi = localStorage.getItem(AI_KEY);
      if (rawAi) aiCfg = { ...aiCfg, ...JSON.parse(rawAi) };
    } catch {}
    try {
      const rawSess = localStorage.getItem(CLOUD_SESS_KEY);
      if (rawSess) {
        const parsed = JSON.parse(rawSess);
        if (parsed && parsed.uid && (parsed.idToken || parsed.refreshToken)) cloudSession = parsed;
      }
    } catch {}
    sanitizeState();
  }

  function sanitizeState() {
    S.topicStatus = S.topicStatus && typeof S.topicStatus === 'object' ? S.topicStatus : {};
    S.checks = S.checks && typeof S.checks === 'object' ? S.checks : {};
    S.notes = S.notes && typeof S.notes === 'object' ? S.notes : {};
    S.noteTitles = S.noteTitles && typeof S.noteTitles === 'object' ? S.noteTitles : {};
    S.doubts = S.doubts && typeof S.doubts === 'object' ? S.doubts : {};
    S.ratings = S.ratings && typeof S.ratings === 'object' ? S.ratings : {};
    S.labs = S.labs && typeof S.labs === 'object' ? S.labs : {};
    S.roleChecks = S.roleChecks && typeof S.roleChecks === 'object' ? S.roleChecks : {};
    if (typeof S.intro !== 'string') S.intro = '';
    if (S.updatedAt !== undefined) {
      const ut = Number(S.updatedAt);
      if (Number.isFinite(ut) && ut > 0) S.updatedAt = ut;
      else delete S.updatedAt;
    }
    if (S.planDays !== undefined) {
      const pd = Math.round(Number(S.planDays));
      if (Number.isFinite(pd)) S.planDays = Math.min(120, Math.max(1, pd));
      else delete S.planDays;
    }
    if (S.planScope !== undefined && !['all', 'remaining', 'custom'].includes(S.planScope)) {
      delete S.planScope;
    }
    if (S.focusIds !== undefined) {
      if (Array.isArray(S.focusIds)) {
        const clean = [...new Set(S.focusIds.filter(id => typeof id === 'string'))];
        if (clean.length) S.focusIds = clean;
        else delete S.focusIds;
      } else {
        delete S.focusIds;
      }
    }

    Object.keys(S.topicStatus).forEach(id => {
      if (!['pending', 'in-progress', 'doubt', 'completed'].includes(S.topicStatus[id])) {
        delete S.topicStatus[id];
      }
    });
    Object.keys(S.notes).forEach(id => {
      if (typeof S.notes[id] !== 'string') delete S.notes[id];
    });
    Object.keys(S.noteTitles).forEach(id => {
      if (typeof S.noteTitles[id] !== 'string' || !S.noteTitles[id].trim()) delete S.noteTitles[id];
    });
    Object.keys(S.doubts).forEach(id => {
      const extra = typeof S.doubts[id] === 'string' ? S.doubts[id].trim() : '';
      if (extra) {
        const existing = typeof S.notes[id] === 'string' ? S.notes[id].trim() : '';
        if (!existing) S.notes[id] = extra;
        else if (!existing.includes(extra)) S.notes[id] = `${existing}\n\nDoubts / Follow-ups:\n${extra}`;
      }
      delete S.doubts[id];
    });
    Object.keys(S.ratings).forEach(id => {
      if (S.ratings[id] === 'known') S.ratings[id] = 'completed';
      else if (S.ratings[id] === 'revise') S.ratings[id] = 'doubt';
      else if (!['completed', 'doubt', 'pending'].includes(S.ratings[id])) delete S.ratings[id];
    });
  }

  const $ = s => document.querySelector(s);
  const $$ = s => [...document.querySelectorAll(s)];
  const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));

  let currentView = 'overview';
  let currentTopicId = 'D01';
  let currentLessonTab = 'learn';
  let currentInterviewMode = 'bank';
  let currentCareerTab = 'intro';
  let urlSyncSuspended = false;
  let railStatusFilter = '';
  let qStatusFilter = '';
  let qTypeFilter = '';
  let qPageLimit = 25;
  let qBankExpanded = false;
  let noteSaveTimer = null;
  let flushPendingNotes = null;
  let cleanupNoteListeners = null;
  let noteFocusMode = false;
  let noteHistoryByTopic = {};
  let lastFocusBeforeModal = null;

  try {
    const rawHist = sessionStorage.getItem(NOTE_HIST_KEY);
    if (rawHist) {
      const parsedHist = JSON.parse(rawHist);
      if (parsedHist && typeof parsedHist === 'object') noteHistoryByTopic = parsedHist;
    }
  } catch {}

  function persistNoteHistory() {
    try {
      sessionStorage.setItem(NOTE_HIST_KEY, JSON.stringify(noteHistoryByTopic));
    } catch {
      try {
        Object.values(noteHistoryByTopic).forEach(entry => {
          if (Array.isArray(entry?.stack) && entry.stack.length > 10) {
            const cut = entry.stack.length - 10;
            entry.stack = entry.stack.slice(cut);
            entry.index = Math.max(0, entry.index - cut);
          }
        });
        sessionStorage.setItem(NOTE_HIST_KEY, JSON.stringify(noteHistoryByTopic));
      } catch {}
    }
  }

  // Mock & AI Coach state
  let mockSet = [];
  let mockIndex = 0;
  let mockSessionRatings = {};
  let mockSessionDetails = {};
  let mockSeconds = 0;
  let mockTimerId = null;
  let mockTimerPaused = false;
  let mockQuestionStartMs = 0;
  let speechRec = null;
  let isListening = false;

  const topicMap = new Map(topics.map(t => [t.id, t]));
  const topicIndexMap = new Map(topics.map((t, idx) => [t.id, idx]));
  const topicById = id => topicMap.get(id);
  const qForTopic = id => questions.filter(q => q.topicId === id);
  const topicStatus = id => S.topicStatus[id] || 'pending';
  const qStatus = q => S.ratings[typeof q === 'string' ? q : q.id] || 'pending';

  // 6-Module self-paced structure (keeps original topic IDs D01–D45 untouched for zero data loss)
  const MODULES = [
    {
      id: 'mod-1',
      name: 'Module 1: Hardware & Mobile Foundations',
      shortName: 'Hardware & Mobile Foundations',
      topicIds: ['D01', 'D02', 'D03', 'D04']
    },
    {
      id: 'mod-2',
      name: 'Module 2: Windows OS & System Administration',
      shortName: 'Windows OS & System Administration',
      topicIds: ['D05', 'D06', 'D07', 'D08', 'D09', 'D10', 'D11', 'D12', 'D19', 'D36']
    },
    {
      id: 'mod-3',
      name: 'Module 3: Networking, Printers & Remote Tools',
      shortName: 'Networking, Printers & Remote Tools',
      topicIds: ['D13', 'D14', 'D15', 'D16', 'D17', 'D18', 'D20', 'D21', 'D33']
    },
    {
      id: 'mod-4',
      name: 'Module 4: Active Directory, Identity & M365',
      shortName: 'Active Directory, Identity & M365',
      topicIds: ['D22', 'D23', 'D24', 'D25', 'D26', 'D27', 'D28', 'D29']
    },
    {
      id: 'mod-5',
      name: 'Module 5: Service Desk, Security & Endpoint Management',
      shortName: 'Service Desk, Security & Endpoint Management',
      topicIds: ['D30', 'D31', 'D32', 'D34', 'D35', 'D37', 'D38']
    },
    {
      id: 'mod-6',
      name: 'Module 6: Real-World Scenarios, Ops & Interviews',
      shortName: 'Real-World Scenarios, Ops & Interviews',
      topicIds: ['D39', 'D40', 'D41', 'D42', 'D43', 'D44', 'D45']
    }
  ];
  const topicModuleIndexMap = new Map();
  MODULES.forEach((m, mi) => m.topicIds.forEach(id => topicModuleIndexMap.set(id, mi)));
  const topicModuleIndex = topicOrId => {
    const id = typeof topicOrId === 'string' ? topicOrId : topicOrId?.id;
    return topicModuleIndexMap.has(id) ? topicModuleIndexMap.get(id) : 0;
  };
  const topicModule = topicOrId => MODULES[topicModuleIndex(topicOrId)] || MODULES[0];
  const formatTopicCode = id => String(id || '').replace(/^D(\d+)$/i, 'T$1');

  function getPlanScope() {
    if (S.planScope === 'custom' && Array.isArray(S.focusIds) && S.focusIds.some(id => topicMap.has(id))) return 'custom';
    if (S.planScope === 'remaining') return 'remaining';
    return 'all';
  }

  function getPlanTopics() {
    const scope = getPlanScope();
    if (scope === 'custom') {
      const pickSet = new Set(S.focusIds);
      return topics.filter(t => pickSet.has(t.id));
    }
    if (scope === 'remaining') {
      return topics.filter(t => topicStatus(t.id) !== 'completed');
    }
    return topics;
  }

  function getPlanTopicIndexMap() {
    const active = getPlanTopics();
    const map = new Map();
    active.forEach((t, idx) => map.set(t.id, idx));
    return map;
  }

  function recommendedPlanDays(topicCount) {
    const m = Math.max(1, Number(topicCount) || topics.length);
    if (m === topics.length) return 45;
    return Math.min(120, Math.max(1, m));
  }

  function getPracticalPresets(topicCount) {
    const m = Math.max(1, Number(topicCount) || 1);
    const tiers = m >= 25
      ? [
          { days: Math.max(7, Math.round(m * 0.67)), tag: 'Intensive', desc: '~1.5/day · ~2 hrs/day' },
          { days: m, tag: 'Standard', desc: '1/day · ~75 min/day' },
          { days: Math.min(120, Math.round(m * 1.33)), tag: 'Balanced', desc: '~5/wk · ~50 min/day' },
          { days: Math.min(120, m * 2), tag: 'Light', desc: 'Every 2d · ~35 min/day' }
        ]
      : [
          { days: Math.max(1, Math.round(m * 0.67)), tag: 'Focused', desc: m <= 2 ? 'Same day sprint' : '~1.5/day · ~2 hrs/day' },
          { days: m, tag: 'Standard', desc: '1/day · ~75 min/day' },
          { days: Math.min(120, Math.max(m + 1, Math.round(m * 1.4))), tag: 'Balanced', desc: '~5/wk · ~50 min/day' },
          { days: Math.min(120, Math.max(m + 2, m * 2)), tag: 'Light', desc: 'Every 2d · ~35 min/day' }
        ];
    const seen = new Set();
    return tiers.filter(t => {
      if (seen.has(t.days)) return false;
      seen.add(t.days);
      return true;
    });
  }

  function assessPace(topicCount, days) {
    const m = Math.max(0, Number(topicCount) || 0);
    const d = Math.max(1, Number(days) || 1);
    if (!m) return { level: 'good', text: 'All current topics completed — pick specific topics to revise.' };
    const perDay = m / d;
    const mins = Math.round(perDay * 75);
    const hrsLabel = mins >= 90 ? `~${(mins / 60).toFixed(1)} hrs/day` : `~${mins} min/day`;
    if (perDay <= 0.75) return { level: 'good', text: `Comfortable pace (${hrsLabel}) — fits well with work or college.` };
    if (perDay <= 1.25) return { level: 'good', text: `Balanced (~1 topic/day · ${hrsLabel}) — genuine sweet spot.` };
    if (perDay <= 1.75) return { level: 'ok', text: `Focused (~${perDay.toFixed(1)} topics/day · ${hrsLabel}) — full-time study.` };
    if (perDay <= 2.25) return { level: 'warn', text: `Heavy (${perDay.toFixed(1)} topics/day · ${hrsLabel}) — consider more days or Pick Topics.` };
    return { level: 'warn', text: `Very tight (${perDay.toFixed(1)} topics/day · ${hrsLabel}) — add days or narrow your topics.` };
  }

  function getNextActiveTopic() {
    const scope = getPlanScope();
    const planTopics = getPlanTopics();
    if (scope === 'custom' && planTopics.length) {
      return planTopics.find(t => topicStatus(t.id) !== 'completed')
        || planTopics.find(t => qForTopic(t.id).some(q => qStatus(q) !== 'completed'))
        || planTopics[0];
    }
    if (scope === 'remaining') {
      return planTopics[0] || null;
    }
    return topics.find(t => topicStatus(t.id) !== 'completed') || topics[topics.length - 1];
  }

  function getPlanDays() {
    const pd = Number(S.planDays);
    if (Number.isFinite(pd) && pd >= 1 && pd <= 120) return Math.round(pd);
    return recommendedPlanDays(getPlanTopics().length || topics.length);
  }

  function scheduledDayForIndex(idx, totalCount) {
    const N = getPlanDays();
    const total = Math.max(1, Number(totalCount) || getPlanTopics().length || topics.length);
    if (N === total) return idx + 1;
    if (N < total) return Math.floor((idx * N) / total) + 1;
    if (total === 1) return 1;
    return Math.round((idx * (N - 1)) / Math.max(1, total - 1)) + 1;
  }

  function topicScheduleDay(topicOrId) {
    const id = typeof topicOrId === 'string' ? topicOrId : topicOrId?.id;
    const planMap = getPlanTopicIndexMap();
    if (!planMap.has(id)) return null;
    return scheduledDayForIndex(planMap.get(id), planMap.size);
  }

  function getPhaseDayRange(topicIds) {
    if (!topicIds || !topicIds.length) return '';
    const scheduled = topicIds.map(id => topicScheduleDay(id)).filter(d => d !== null);
    if (!scheduled.length) {
      const allDone = topicIds.every(id => topicStatus(id) === 'completed');
      return allDone ? 'Done' : 'Skipped';
    }
    const d1 = Math.min(...scheduled);
    const d2 = Math.max(...scheduled);
    return d1 === d2 ? `Day ${d1}` : `Days ${d1}–${d2}`;
  }

  function renderPlanHint(daysVal) {
    const hintEl = $('#planPaceHint');
    if (!hintEl) return;
    const count = getPlanTopics().length;
    const checkDays = Number(daysVal) || getPlanDays();
    const assessment = assessPace(count, checkDays);
    if (assessment.level !== 'warn') {
      hintEl.hidden = true;
      hintEl.textContent = '';
      return;
    }
    hintEl.hidden = false;
    hintEl.textContent = assessment.text;
    hintEl.className = 'plan-pace-hint warn';
  }

  function syncPlanControlsUI() {
    const scope = getPlanScope();
    const active = getPlanTopics();
    const activeCount = active.length;
    const remainingCount = topics.filter(t => topicStatus(t.id) !== 'completed').length;
    const N = getPlanDays();
    const presets = getPracticalPresets(activeCount);

    const lbl = $('#planBtnLabel');
    if (lbl) {
      if (scope === 'custom') lbl.textContent = `Focus · ${activeCount} Topic${activeCount === 1 ? '' : 's'}`;
      else if (scope === 'remaining') lbl.textContent = `Remaining · ${activeCount} Topics`;
      else if (Number(S.planDays) && Number(S.planDays) !== topics.length) lbl.textContent = `Pace: ${N}d target`;
      else lbl.textContent = 'Self-Paced';
    }

    const remBtn = $('#scopeRemainingBtn');
    if (remBtn) remBtn.textContent = 'Remaining';
    const custBtn = $('#scopeCustomBtn');
    if (custBtn) custBtn.textContent = 'Pick Topics';
    $$('[data-plan-scope]').forEach(b => b.classList.toggle('active', b.dataset.planScope === scope));

    const scopeSub = $('#planScopeSub');
    if (scopeSub) {
      scopeSub.hidden = (scope === 'all');
      const subTxt = $('#planScopeSubText');
      if (scope === 'custom' && subTxt) subTxt.textContent = `Focusing on ${activeCount} selected topic${activeCount === 1 ? '' : 's'}`;
      else if (scope === 'remaining' && subTxt) subTxt.textContent = remainingCount ? `Skipping ${topics.length - remainingCount} completed topic${topics.length - remainingCount === 1 ? '' : 's'}` : 'All 45 topics finished';
      const editBtn = $('#planEditFocusBtn');
      if (editBtn) editBtn.hidden = (scope !== 'custom');
    }

    const presetHost = $('#planPresetList');
    if (presetHost) {
      presetHost.innerHTML = presets.map(p => `
        <button type="button" class="plan-opt-btn ${p.days === N ? 'active' : ''}" data-plan-preset="${p.days}">
          <span>${p.days} Day${p.days === 1 ? '' : 's'} · ${p.tag}</span>
          <span class="small">${p.desc}</span>
        </button>`).join('');
      $$('[data-plan-preset]').forEach(btn => {
        btn.onclick = () => {
          closePlanPopover();
          setPlanDays(Number(btn.dataset.planPreset));
        };
      });
    }

    const sel = $('#railPlanSelect');
    if (sel) {
      const presetDays = presets.map(p => p.days);
      sel.innerHTML = presets.map(p => {
        const label = (scope === 'all' && p.days === topics.length) ? `Self-Paced (${topics.length} Topics)` : `${p.days} Days (${p.tag.split(' · ')[0]})`;
        return `<option value="${p.days}">${label}</option>`;
      }).join('') +
        `<option value="custom" id="railCustomPlanOpt" hidden>Custom</option>`;
      const customOpt = $('#railCustomPlanOpt');
      if (presetDays.includes(N)) {
        if (customOpt) customOpt.hidden = true;
        sel.value = String(N);
      } else if (customOpt) {
        customOpt.hidden = false;
        customOpt.textContent = `${N} Days (Custom)`;
        sel.value = 'custom';
      }
    }

    const focusChip = $('#railFocusChip');
    if (focusChip) {
      focusChip.hidden = (scope === 'all');
      focusChip.textContent = scope === 'custom' ? `Focus (${activeCount})` : 'Remaining';
      if (scope === 'all' && railStatusFilter === 'focus') {
        railStatusFilter = '';
        $$('#railStatusPills [data-rail-status]').forEach(x => x.classList.toggle('active', x.dataset.railStatus === ''));
      }
    }

    const mockPlanOpt = $('#mockPlanOpt');
    if (mockPlanOpt) {
      mockPlanOpt.hidden = (scope === 'all' || !activeCount);
      mockPlanOpt.textContent = `My Focus Plan (${activeCount} topic${activeCount === 1 ? '' : 's'})`;
      if (mockPlanOpt.hidden && $('#mockScope')?.value === 'plan') $('#mockScope').value = 'smart';
    }
    const todayT = getNextActiveTopic() || topics[0];
    const mockSel = $('#mockTopicSelect');
    if (mockSel && todayT) {
      const prevVal = mockSel.value;
      mockSel.innerHTML = topics.map(tp => {
        const modNum = topicModuleIndex(tp) + 1;
        const todayTag = tp.id === todayT.id ? ' (Up Next)' : '';
        return `<option value="${tp.id}">M${modNum} · Topic ${tp.day} · ${esc(tp.title)}${todayTag}</option>`;
      }).join('');
      if (prevVal && topicMap.has(prevVal)) mockSel.value = prevVal;
      else mockSel.value = todayT.id;
    }

    const custIn = $('#customPlanInput');
    if (custIn && document.activeElement !== custIn) {
      custIn.value = presets.some(p => p.days === N) ? '' : String(N);
    }
    renderPlanHint(custIn && custIn.value ? Number(custIn.value) : N);
  }

  function setPlanScope(nextScope) {
    if (!['all', 'remaining', 'custom'].includes(nextScope)) return;
    if (nextScope === 'custom' && (!Array.isArray(S.focusIds) || !S.focusIds.length)) {
      closePlanPopover();
      openFocusModal();
      return;
    }
    if (nextScope === 'all') delete S.planScope;
    else S.planScope = nextScope;
    const active = getPlanTopics();
    S.planDays = recommendedPlanDays(active.length || topics.length);
    if (nextScope === 'all' && railStatusFilter === 'focus') {
      railStatusFilter = '';
    } else if (nextScope !== 'all') {
      railStatusFilter = 'focus';
    }
    $$('#railStatusPills [data-rail-status]').forEach(x => x.classList.toggle('active', x.dataset.railStatus === railStatusFilter));
    if (active.length && !active.some(t => t.id === currentTopicId)) {
      currentTopicId = active[0].id;
    }
    save();
    syncPlanControlsUI();
    renderPhaseCards();
    renderRail();
    renderLesson(topicById(currentTopicId), currentLessonTab);
  }

  function setPlanDays(days) {
    const parsed = Math.round(Number(days));
    if (!Number.isFinite(parsed) || parsed < 1 || parsed > 120) {
      toast('Choose a duration between 1 and 120 days.');
      return;
    }
    S.planDays = parsed;
    save();
    syncPlanControlsUI();
    renderPhaseCards();
    renderRail();
    renderLesson(topicById(currentTopicId), currentLessonTab);
    toast(`Course pace updated to ${parsed} day${parsed === 1 ? '' : 's'}.`);
  }

  let toastTimer = null;
  function toast(msg) {
    const el = $('#toast');
    if (!el) return;
    el.textContent = msg;
    el.classList.add('show');
    clearTimeout(toastTimer);
    toastTimer = setTimeout(() => el.classList.remove('show'), 2200);
  }

  function save(quiet = true, skipCloud = false) {
    S.updatedAt = Date.now();
    const payload = JSON.stringify(S);
    let ok = false;
    let quotaHit = false;
    try {
      localStorage.setItem(STORAGE_KEY, payload);
      storageMode = 'local';
      hasStoredData = true;
      ok = true;
    } catch {
      quotaHit = true;
      try {
        sessionStorage.setItem(STORAGE_KEY, payload);
        storageMode = 'session';
        hasStoredData = true;
        ok = true;
      } catch {
        storageMode = 'memory';
      }
    }
    updateGlobalStats();
    updateSaveLabel();
    if (quotaHit) {
      toast(ok
        ? 'Note too large for permanent storage — remove extra images or use Cloud Sync.'
        : 'Browser storage is full — export backup or remove large images.');
    } else if (!ok && !quiet) {
      toast('Browser storage unavailable — export a backup.');
    }
    if (!skipCloud) scheduleCloudPush();
  }

  function updateSaveLabel() {
    const row = $('#saveMetaRow');
    const el = $('#saveState');
    const dot = $('#saveDot');
    if (!row || !el) return;
    if (cloudSession && cloudSession.email) {
      row.hidden = false;
      el.textContent = 'Cloud sync active';
      if (dot) dot.style.background = 'var(--green)';
    } else {
      row.hidden = true;
    }
  }

  function stats() {
    const done = topics.filter(t => topicStatus(t.id) === 'completed').length;
    const inProg = topics.filter(t => topicStatus(t.id) === 'in-progress').length;
    const qDone = questions.filter(q => qStatus(q) === 'completed').length;
    const qDoubt = questions.filter(q => qStatus(q) === 'doubt').length;
    const qPend = questions.length - qDone - qDoubt;
    let labDone = 0;
    topics.forEach(t => t.labs.forEach((_, i) => { if (S.labs[`${t.id}_${i}`]) labDone++; }));
    const readiness = Math.round(((done / topics.length) * 0.4 + (labDone / totalLabs) * 0.25 + (qDone / questions.length) * 0.35) * 100);
    return {
      done, inProg, qDone, qDoubt, qPend, labDone,
      topicPct: Math.round((done / topics.length) * 100),
      readiness
    };
  }

  function renderTodayQueue(st) {
    const badge = $('#queueBadge');
    const body = $('#todayQueueBody');
    const scope = getPlanScope();
    const planTopics = getPlanTopics();
    const doubtQs = questions.filter(q => qStatus(q) === 'doubt');
    const doubtTopics = topics.filter(t => topicStatus(t.id) === 'doubt');

    if (scope !== 'all') {
      badge.textContent = scope === 'custom' ? `${planTopics.length} Focus Topic${planTopics.length === 1 ? '' : 's'}` : `${planTopics.length} Left`;
      badge.className = 'pill brand';
      const items = [
        ...planTopics.slice(0, 4).map(t => {
          const modNum = topicModuleIndex(t) + 1;
          const doneTag = topicStatus(t.id) === 'completed' ? 'Revise' : (topicStatus(t.id) === 'doubt' ? 'Doubt' : `Mod ${modNum}`);
          return `<button type="button" class="metric-row" data-jump-today-topic="${t.id}"><span><b>Topic ${t.day}</b> · ${esc(t.title)}</span><span class="pill ${topicStatus(t.id) === 'doubt' ? 'high' : ''}">${doneTag}</span></button>`;
        }),
        ...doubtQs.slice(0, 2).map(q => `<div style="padding:7px 9px;border:1px solid var(--line);border-radius:7px;background:var(--surface2);font-size:12px"><b>Doubt (${esc(formatTopicCode(q.topicId))}):</b> ${esc(q.question)}</div>`)
      ];
      const moreCount = Math.max(0, planTopics.length - 4);
      body.innerHTML = (items.length
        ? `<div style="display:grid;gap:6px">${items.join('')}</div>` + (moreCount ? `<div class="small" style="margin-top:6px">+ ${moreCount} more in your focus plan</div>` : '')
        : 'All remaining topics are finished. Want help revising specific topics?') +
        `<div style="display:flex;gap:6px;flex-wrap:wrap;margin-top:10px">
          <button type="button" class="btn small" id="todayEditFocusBtn" style="flex:1">${scope === 'custom' ? 'Edit Focus Topics' : 'Pick Specific Topics'}</button>
          ${planTopics.length ? `<button type="button" class="btn small soft" id="todayMockFocusBtn" style="flex:1">AI Mock Focus →</button>` : ''}
        </div>`;
      $$('[data-jump-today-topic]').forEach(b => b.onclick = () => openTopic(b.dataset.jumpTodayTopic));
      $('#todayEditFocusBtn')?.addEventListener('click', openFocusModal);
      $('#todayMockFocusBtn')?.addEventListener('click', () => {
        setInterviewMode('mock');
        nav('interview');
        $('#mockScope').value = 'plan';
        startMock();
      });
    } else if (doubtQs.length || doubtTopics.length) {
      badge.textContent = `${doubtQs.length + doubtTopics.length} to review`;
      badge.className = 'pill high';
      const items = [
        ...doubtTopics.slice(0, 2).map(t => `<button type="button" class="metric-row" data-jump-today-topic="${t.id}"><span><b>Topic ${t.day}</b> · ${esc(t.title)}</span><span class="pill high">Topic</span></button>`),
        ...doubtQs.slice(0, 3).map(q => `<div style="padding:7px 9px;border:1px solid var(--line);border-radius:7px;background:var(--surface2);font-size:12px"><b>${esc(formatTopicCode(q.topicId))}:</b> ${esc(q.question)}</div>`)
      ];
      body.innerHTML = `<div style="display:grid;gap:6px">${items.join('')}</div>` +
        `<div style="display:flex;gap:6px;flex-wrap:wrap;margin-top:10px">
          ${doubtQs.length ? `<button type="button" class="btn small amber" id="todayDrillDoubtsBtn" style="flex:1">Drill ${doubtQs.length} Doubt${doubtQs.length > 1 ? 's' : ''} →</button>` : ''}
          <button type="button" class="btn small" id="todayPickHelpBtn">Pick Help Topics</button>
        </div>`;
      $$('[data-jump-today-topic]').forEach(b => b.onclick = () => openTopic(b.dataset.jumpTodayTopic));
      $('#todayPickHelpBtn')?.addEventListener('click', openFocusModal);
      $('#todayDrillDoubtsBtn')?.addEventListener('click', () => {
        setInterviewMode('mock');
        nav('interview');
        $('#mockScope').value = 'doubt';
        startMock();
      });
    } else if (st.done === 0 && st.inProg === 0 && st.qDone === 0) {
      badge.textContent = 'Fresh Start';
      badge.className = 'pill brand';
      body.innerHTML = 'Mark any question as <b>Doubt</b> during practise, or only need help on certain areas?' +
        `<button type="button" class="btn small" id="todayPickHelpBtn" style="margin-top:10px;width:100%">Pick Specific Topics I Need Help With →</button>`;
      $('#todayPickHelpBtn')?.addEventListener('click', openFocusModal);
    } else {
      badge.textContent = 'On Track';
      badge.className = 'pill done';
      body.innerHTML = `No unresolved doubts right now. Need targeted help on just a few topics?` +
        `<button type="button" class="btn small" id="todayPickHelpBtn" style="margin-top:10px;width:100%">Pick Specific Topics to Focus On →</button>`;
      $('#todayPickHelpBtn')?.addEventListener('click', openFocusModal);
    }
  }

  function updateGlobalStats() {
    const st = stats();
    const scope = getPlanScope();
    const planTopics = getPlanTopics();
    const N = getPlanDays();
    const nextTopic = getNextActiveTopic();
    const nextSched = nextTopic ? (topicScheduleDay(nextTopic) || 1) : 1;

    $('#navTopicBadge').textContent = `${st.done}/${topics.length}`;
    $('#mobTopicBadge').textContent = `${st.done}/${topics.length}`;
    ['#navDoubtBadge', '#mobDoubtBadge'].forEach(sel => {
      const db = $(sel);
      if (!db) return;
      db.textContent = String(st.qDoubt);
      db.classList.toggle('amber', st.qDoubt > 0);
    });

    $('#readinessBar').style.width = `${st.readiness}%`;
    $('#readinessBarWrap').setAttribute('aria-valuenow', String(st.readiness));
    $('#sideReadinessPct').textContent = `${st.readiness}%`;

    if (scope === 'remaining' && planTopics.length === 0) {
      $('#heroEyebrow').textContent = `All 45 Topics Completed · Need Revision?`;
      $('#nextTitle').textContent = `Every Topic Finished!`;
      $('#prevConcepts').textContent = `${st.done} / ${topics.length} topics`;
      $('#prevLabs').textContent = `${st.labDone} / ${totalLabs} done`;
      $('#prevQs').textContent = `${st.qDone} / ${questions.length} mastered`;
      $('#continueBtn').textContent = 'Pick Topics to Review →';
      $('#continueBtn').onclick = openFocusModal;
    } else if (scope === 'all' && st.done === topics.length) {
      $('#heroEyebrow').textContent = `Curriculum Complete · 6 Modules`;
      $('#nextTitle').textContent = `All ${topics.length} Topics Completed!`;
      $('#prevConcepts').textContent = `${st.done} / ${topics.length} topics`;
      $('#prevLabs').textContent = `${st.labDone} / ${totalLabs} done`;
      $('#prevQs').textContent = `${st.qDone} / ${questions.length} mastered`;
      $('#continueBtn').textContent = 'Pick Topics to Review →';
      $('#continueBtn').onclick = openFocusModal;
    } else {
      const started = st.done > 0 || st.inProg > 0;
      const planTotal = planTopics.length || topics.length;
      const modIdx = nextTopic ? topicModuleIndex(nextTopic) : 0;
      const modePrefix = scope === 'custom' ? 'Focus Help' : (scope === 'remaining' ? 'Remaining' : 'Up Next');
      $('#heroEyebrow').textContent = `${modePrefix} · Module ${modIdx + 1} · Topic ${nextTopic.day}${scope !== 'all' ? ` (${planTopics.findIndex(x => x.id === nextTopic.id) + 1}/${planTotal})` : ''}`;
      $('#nextTitle').textContent = `Topic ${nextTopic.day} · ${nextTopic.title}`;
      $('#prevConcepts').textContent = `${nextTopic.focus.length} core concepts`;
      $('#prevLabs').textContent = `${nextTopic.labs.length} hands-on tasks`;
      $('#prevQs').textContent = `${nextTopic.questionCount} topic questions`;
      $('#continueBtn').textContent = `${topicStatus(nextTopic.id) === 'completed' ? 'Review' : (started ? 'Continue' : 'Start')} Topic ${nextTopic.day} →`;
      $('#continueBtn').onclick = () => openTopic(nextTopic.id);
    }

    const scopeSummary = scope === 'custom'
      ? `${planTopics.length} focus topic${planTopics.length === 1 ? '' : 's'} · Self-paced`
      : (scope === 'remaining' ? `${planTopics.length} remaining · Self-paced` : (Number(S.planDays) && Number(S.planDays) !== topics.length ? `Target: ${N} days · Self-paced` : 'Self-paced'));
    $('#heroCount').textContent = `${st.done} of ${topics.length} topics completed · ${scopeSummary}`;
    $('#kpiTopics').textContent = `${st.done} / ${topics.length}`;
    syncPlanControlsUI();
    $('#kpiLabs').textContent = `${st.labDone} / ${totalLabs}`;
    $('#kpiQuestions').textContent = `${st.qDone} / ${questions.length}`;
    $('#kpiDoubts').textContent = String(st.qDoubt);
    $('#kpiDoubtCard').classList.toggle('warn', st.qDoubt > 0);

    $('#qTotalCount').textContent = String(questions.length);
    $('#qMasteredCount').textContent = String(st.qDone);
    $('#qDoubtCount').textContent = String(st.qDoubt);
    $('#qPendingCount').textContent = String(st.qPend);
    const resetQBtn = $('#qResetRatingsBtn');
    if (resetQBtn) resetQBtn.hidden = (st.qDone === 0 && st.qDoubt === 0);

    renderTodayQueue(st);
    updateNotesHubBadges();
  }

  /* Navigation & URL Query Sync */
  const VIEW_TO_PARAM = { overview: 'today', curriculum: 'curriculum', interview: 'mock', career: 'playbooks' };
  const PARAM_TO_VIEW = { today: 'overview', overview: 'overview', curriculum: 'curriculum', mock: 'interview', interview: 'interview', playbooks: 'career', career: 'career' };
  const SUB_TO_PARAM = { learn: 'learn', labs: 'practise', interview: 'qa', notes: 'notes' };
  const PARAM_TO_SUB = { learn: 'learn', labs: 'labs', practise: 'labs', interview: 'interview', qa: 'interview', notes: 'notes' };

  function syncAnswerSummary(d) {
    const sum = d?.querySelector('summary');
    if (!sum) return;
    const txt = sum.textContent.trim();
    if (txt === 'Show suggested answer' || txt === 'Hide suggested answer') {
      sum.textContent = d.open ? 'Hide suggested answer' : 'Show suggested answer';
    } else if (txt === 'Reveal Official Suggested Answer' || txt === 'Hide Official Suggested Answer') {
      sum.textContent = d.open ? 'Hide Official Suggested Answer' : 'Reveal Official Suggested Answer';
    }
  }
  document.addEventListener('toggle', e => {
    if (e.target && e.target.matches('details.answer-toggle')) syncAnswerSummary(e.target);
  }, true);

  function buildUrlQuery() {
    const params = new URLSearchParams();
    params.set('tab', VIEW_TO_PARAM[currentView] || 'today');
    if (currentView === 'curriculum') {
      const t = topicById(currentTopicId);
      params.set('topic', String(t ? t.day : 1));
      params.set('sub', SUB_TO_PARAM[currentLessonTab] || 'learn');
    } else if (currentView === 'interview') {
      params.set('mode', currentInterviewMode || 'bank');
    } else if (currentView === 'career') {
      params.set('sub', currentCareerTab || 'intro');
    }
    return '?' + params.toString();
  }

  function syncUrlState(replace = false) {
    if (urlSyncSuspended) return;
    try {
      const nextSearch = buildUrlQuery();
      if (window.location.search === nextSearch) return;
      const url = window.location.pathname + nextSearch + window.location.hash;
      if (replace) window.history.replaceState({ view: currentView }, '', url);
      else window.history.pushState({ view: currentView }, '', url);
    } catch {}
  }

  function applyUrlParams(renderNow = true) {
    const params = new URLSearchParams(window.location.search);
    const rawTab = (params.get('tab') || '').toLowerCase();
    const view = PARAM_TO_VIEW[rawTab] || 'overview';
    if (view === 'curriculum') {
      const topicNum = parseInt(params.get('topic') || params.get('day') || '', 10);
      if (topicNum >= 1 && topicNum <= topics.length) {
        const found = topics.find(t => t.day === topicNum);
        if (found) currentTopicId = found.id;
      }
      const rawSub = (params.get('sub') || '').toLowerCase();
      currentLessonTab = PARAM_TO_SUB[rawSub] || 'learn';
    } else if (view === 'interview') {
      const rawMode = (params.get('mode') || '').toLowerCase();
      currentInterviewMode = ['bank', 'quiz', 'mock'].includes(rawMode) ? rawMode : 'bank';
      const rawQ = params.get('q');
      if (rawQ !== null && $('#qSearch')) $('#qSearch').value = rawQ.slice(0, 120);
    } else if (view === 'career') {
      const rawCtab = (params.get('sub') || '').toLowerCase();
      currentCareerTab = ['intro', 'playbooks', 'commands'].includes(rawCtab) ? rawCtab : 'intro';
    }
    if (!renderNow) return view;
    urlSyncSuspended = true;
    try {
      setCareerTab(currentCareerTab, false);
      setInterviewMode(currentInterviewMode, false);
      nav(view, { pushUrl: false });
    } finally {
      urlSyncSuspended = false;
    }
    return view;
  }

  function updateRouteSeoMeta() {
    let title = 'TierOne — Free L1 Desktop Support Engineer Prep Course & 427 Interview Q&As';
    let desc = 'Free self-paced L1 Desktop Support Engineer preparation course, study roadmap, 90 Windows & Active Directory labs, 427 real interview Q&As, and an AI Mock Coach.';
    if (currentView === 'curriculum') {
      const t = topicById(currentTopicId);
      if (t) {
        title = `Topic ${t.day}: ${t.title} — TierOne L1 Desktop Support Prep`;
        desc = `${t.desc} Includes ${t.focus.length} core concepts, ${t.labs.length} hands-on labs, and ${t.questionCount} L1 Desktop Support interview questions.`;
      }
    } else if (currentView === 'interview') {
      title = currentInterviewMode === 'mock'
        ? 'AI Mock Interview Simulator — L1 Desktop Support | TierOne'
        : (currentInterviewMode === 'quiz'
          ? 'Rapid L1 IT Ticket & Command Quiz — TierOne'
          : '427 L1 Desktop Support Interview Questions & Answers — TierOne');
      desc = 'Practise 427 real in-house L1 Desktop Support Engineer interview questions covering Windows 11, networking, Active Directory, Outlook, BitLocker & HR scenarios.';
    } else if (currentView === 'career') {
      title = 'Desk-Side Playbooks, Windows Commands & Ports Cheat Sheet — TierOne';
      desc = 'Quick reference for L1 Desktop Support Engineers: 21 Windows CLI/Run commands, common enterprise ports, 6 troubleshooting playbooks & L1-to-L2 escalation template.';
    }
    document.title = title;
    const descEl = document.querySelector('meta[name="description"]');
    if (descEl) descEl.setAttribute('content', desc);
  }

  window.addEventListener('popstate', () => {
    applyUrlParams(true);
  });

  function nav(view, opts = {}) {
    const pushUrl = opts.pushUrl !== false;
    if (flushPendingNotes) flushPendingNotes();
    if (cleanupNoteListeners && view !== 'curriculum') { cleanupNoteListeners(); cleanupNoteListeners = null; }
    currentView = view;
    $$('.view').forEach(v => v.classList.toggle('active', v.id === `view-${view}`));
    $$('.nav-btn').forEach(b => b.classList.toggle('active', b.dataset.view === view));
    $('#mobileDrawer').classList.remove('open');
    $('#mobileMenu').setAttribute('aria-expanded', 'false');
    if (view === 'overview') renderPhaseCards();
    if (view === 'curriculum') { renderRail(); renderLesson(topicById(currentTopicId), currentLessonTab); }
    if (view === 'interview') renderQuestions();
    if (view === 'career') setCareerTab(currentCareerTab, false);
    if (pushUrl) syncUrlState(false);
    updateRouteSeoMeta();
    window.scrollTo({ top: 0, behavior: 'auto' });
  }

  $('#mobileMenu').onclick = () => {
    const open = $('#mobileDrawer').classList.toggle('open');
    $('#mobileMenu').setAttribute('aria-expanded', String(open));
  };
  $('#brandHomeLink').onclick = e => { e.preventDefault(); nav('overview'); };

  $$('.nav-btn').forEach(b => b.onclick = () => nav(b.dataset.view));
  $('#kpiTopicsCard').onclick = () => nav('curriculum');
  $('#kpiLabsCard').onclick = () => {
    const pool = getPlanTopics();
    const list = pool.length ? pool : topics;
    const nextTopic = list.find(t => topicStatus(t.id) !== 'completed') || list[0];
    openTopic(nextTopic.id, 'labs');
  };
  $('#kpiQuestionsCard').onclick = () => {
    setInterviewMode('bank', false);
    nav('interview');
  };
  $('#kpiDoubtCard').onclick = () => {
    qStatusFilter = 'doubt';
    syncQStatusPills();
    setInterviewMode('bank', false);
    nav('interview');
  };
  $('#kpiNotesCard')?.addEventListener('click', openAllNotesModal);
  $('#overviewToCurriculum').onclick = () => nav('curriculum');
  $('#heroMockBtn').onclick = () => {
    if ($('#mockScope')) $('#mockScope').value = (getPlanScope() !== 'all' && getPlanTopics().length) ? 'plan' : 'smart';
    setInterviewMode('mock', false);
    nav('interview');
  };

  /* Account & Data Dropdown Menu */
  function closePlanPopover() {
    const pop = $('#planPopover');
    const btn = $('#planPickerBtn');
    if (pop) pop.classList.remove('open');
    if (btn) btn.setAttribute('aria-expanded', 'false');
  }
  $('#planPickerBtn').onclick = e => {
    e.stopPropagation();
    closeAccountPopover();
    syncPlanControlsUI();
    const open = $('#planPopover').classList.toggle('open');
    $('#planPickerBtn').setAttribute('aria-expanded', String(open));
  };
  $$('[data-plan-scope]').forEach(btn => {
    btn.onclick = () => {
      const nextScope = btn.dataset.planScope;
      if (nextScope === 'custom') {
        closePlanPopover();
        openFocusModal();
      } else {
        setPlanScope(nextScope);
      }
    };
  });
  $('#planEditFocusBtn')?.addEventListener('click', () => {
    closePlanPopover();
    openFocusModal();
  });
  $('#customPlanInput').addEventListener('input', () => {
    const raw = $('#customPlanInput').value.trim();
    renderPlanHint(raw ? Number(raw) : getPlanDays());
  });
  $('#customPlanApplyBtn').onclick = () => {
    const val = Number($('#customPlanInput').value);
    if (!Number.isFinite(val) || val < 1 || val > 120) {
      toast('Enter any number of days from 1 to 120.');
      return;
    }
    closePlanPopover();
    setPlanDays(val);
  };
  $('#customPlanInput').addEventListener('keydown', e => {
    if (e.key === 'Enter') { e.preventDefault(); $('#customPlanApplyBtn').click(); }
  });
  $('#railPlanSelect').addEventListener('change', e => {
    const val = e.target.value;
    if (val !== 'custom') setPlanDays(Number(val));
  });

  /* Custom Focus Topic Picker Modal */
  let focusDraftIds = new Set();

  function updateFocusPickerSummary() {
    const sum = $('#focusPickerSummary');
    if (!sum) return;
    const count = focusDraftIds.size;
    if (!count) {
      sum.textContent = '0 topics selected (pick at least 1 topic)';
      return;
    }
    const rec = recommendedPlanDays(count);
    sum.textContent = `${count} topic${count === 1 ? '' : 's'} selected · Recommended pace: ${rec} day${rec === 1 ? '' : 's'} (~1 topic/day, ~75 min/day)`;
  }

  function renderFocusPickerList() {
    const host = $('#focusPickerList');
    if (!host) return;
    const term = ($('#focusSearchInput')?.value || '').trim().toLowerCase();
    const groupsHtml = MODULES.map((m, mi) => {
      const mTopics = m.topicIds
        .map(id => topicById(id))
        .filter(Boolean)
        .filter(t => !term || `module ${mi + 1} topic ${t.day} ${t.id} ${t.title} ${t.desc}`.toLowerCase().includes(term));
      if (!mTopics.length) return '';
      const allInGroup = mTopics.every(t => focusDraftIds.has(t.id));
      const rowsHtml = mTopics.map(t => {
        const st = topicStatus(t.id);
        const stLabel = st === 'completed' ? 'Done' : (st === 'doubt' ? 'Doubt' : (st === 'in-progress' ? 'In Prog' : 'Pending'));
        const stCls = st === 'completed' ? 'done' : (st === 'doubt' ? 'high' : '');
        return `
          <label class="focus-item-row">
            <input type="checkbox" data-focus-tid="${t.id}" ${focusDraftIds.has(t.id) ? 'checked' : ''}>
            <span class="focus-item-num">T${String(t.day).padStart(2, '0')}</span>
            <span class="focus-item-title">${esc(t.title)}</span>
            <span class="pill ${stCls}" style="font-size:10px;padding:2px 6px">${stLabel}</span>
          </label>`;
      }).join('');
      return `
        <div>
          <div class="focus-group-head">
            <span>${esc(m.name)} (${mTopics.length})</span>
            <button type="button" class="link-btn" data-focus-group="${mi}">${allInGroup ? 'Deselect module' : 'Select module'}</button>
          </div>
          <div>${rowsHtml}</div>
        </div>`;
    }).filter(Boolean).join('') || '<div class="empty">No topics match that search.</div>';

    host.innerHTML = groupsHtml;
    $$('#focusPickerList [data-focus-tid]').forEach(cb => {
      cb.onchange = () => {
        if (cb.checked) focusDraftIds.add(cb.dataset.focusTid);
        else focusDraftIds.delete(cb.dataset.focusTid);
        renderFocusPickerList();
        updateFocusPickerSummary();
      };
    });
    $$('#focusPickerList [data-focus-group]').forEach(btn => {
      btn.onclick = () => {
        const m = MODULES[Number(btn.dataset.focusGroup)];
        const termNow = ($('#focusSearchInput')?.value || '').trim().toLowerCase();
        const ids = m.topicIds
          .filter(id => {
            const t = topicById(id);
            return t && (!termNow || `module ${Number(btn.dataset.focusGroup) + 1} topic ${t.day} ${t.id} ${t.title} ${t.desc}`.toLowerCase().includes(termNow));
          });
        const allChecked = ids.every(id => focusDraftIds.has(id));
        ids.forEach(id => { if (allChecked) focusDraftIds.delete(id); else focusDraftIds.add(id); });
        renderFocusPickerList();
        updateFocusPickerSummary();
      };
    });
    updateFocusPickerSummary();
  }

  function openFocusModal() {
    lastFocusBeforeModal = document.activeElement;
    if (Array.isArray(S.focusIds) && S.focusIds.length) {
      focusDraftIds = new Set(S.focusIds.filter(id => topicMap.has(id)));
    } else {
      focusDraftIds = new Set(topics.filter(t => topicStatus(t.id) !== 'completed').map(t => t.id));
    }
    if ($('#focusSearchInput')) $('#focusSearchInput').value = '';
    renderFocusPickerList();
    $('#focusModal').classList.add('open');
    $('#focusSearchInput')?.focus();
  }

  function closeFocusModal() {
    const m = $('#focusModal');
    if (!m || !m.classList.contains('open')) return;
    m.classList.remove('open');
    if (lastFocusBeforeModal && typeof lastFocusBeforeModal.focus === 'function') lastFocusBeforeModal.focus();
  }

  $('#focusCloseBtn').onclick = closeFocusModal;
  $('#focusCancelBtn').onclick = closeFocusModal;
  $('#focusModal').onclick = e => { if (e.target === $('#focusModal')) closeFocusModal(); };
  $('#focusSearchInput').addEventListener('input', renderFocusPickerList);
  $$('[data-focus-quick]').forEach(btn => {
    btn.onclick = () => {
      const mode = btn.dataset.focusQuick;
      focusDraftIds.clear();
      if (mode === 'unfinished') {
        topics.filter(t => topicStatus(t.id) !== 'completed').forEach(t => focusDraftIds.add(t.id));
      } else if (mode === 'doubt') {
        const doubtQTopics = new Set(questions.filter(q => qStatus(q) === 'doubt').map(q => q.topicId));
        topics.filter(t => topicStatus(t.id) === 'doubt' || doubtQTopics.has(t.id)).forEach(t => focusDraftIds.add(t.id));
        if (!focusDraftIds.size) toast('No topics or questions are marked Doubt yet.');
      } else if (mode === 'completed') {
        topics.filter(t => topicStatus(t.id) === 'completed').forEach(t => focusDraftIds.add(t.id));
        if (!focusDraftIds.size) toast('No completed topics yet.');
      }
      renderFocusPickerList();
    };
  });
  $('#focusApplyBtn').onclick = () => {
    if (!focusDraftIds.size) {
      toast('Select at least 1 topic for your focus plan.');
      return;
    }
    const ordered = topics.filter(t => focusDraftIds.has(t.id)).map(t => t.id);
    S.focusIds = ordered;
    S.planScope = 'custom';
    S.planDays = recommendedPlanDays(ordered.length);
    railStatusFilter = 'focus';
    $$('#railStatusPills [data-rail-status]').forEach(x => x.classList.toggle('active', x.dataset.railStatus === railStatusFilter));
    if (!ordered.includes(currentTopicId)) currentTopicId = ordered[0];
    save();
    closeFocusModal();
    syncPlanControlsUI();
    renderPhaseCards();
    renderRail();
    renderLesson(topicById(currentTopicId), currentLessonTab);
    toast(`Focus plan set: ${ordered.length} topic${ordered.length === 1 ? '' : 's'} over ${S.planDays} day${S.planDays === 1 ? '' : 's'}.`);
  };

  function closeAccountPopover() {
    $('#accountPopover').classList.remove('open');
    $('#accountBtn').setAttribute('aria-expanded', 'false');
  }
  $('#accountBtn').onclick = e => {
    e.stopPropagation();
    closePlanPopover();
    const open = $('#accountPopover').classList.toggle('open');
    $('#accountBtn').setAttribute('aria-expanded', String(open));
  };
  document.addEventListener('click', e => {
    if (!e.target.closest('.menu-wrap')) {
      closeAccountPopover();
      closePlanPopover();
    }
  });

  /* Theme */
  function applyTheme(theme) {
    document.documentElement.setAttribute('data-theme', theme);
    $('#themeIconWrap').innerHTML = theme === 'dark' ? SVG.sun : SVG.moon;
  }
  $('#themeToggle').onclick = () => {
    const next = document.documentElement.getAttribute('data-theme') === 'dark' ? 'light' : 'dark';
    applyTheme(next);
    try { localStorage.setItem(THEME_KEY, next); } catch {}
  };
  try {
    const savedTheme = localStorage.getItem(THEME_KEY);
    applyTheme(savedTheme === 'light' ? 'light' : 'dark');
  } catch {
    applyTheme('dark');
  }

  /* 6-Module Self-Paced Roadmap Overview */
  function renderPhaseCards() {
    $('#dashboardPhases').innerHTML = MODULES.map((m, i) => {
      const topicIds = m.topicIds.filter(id => topicMap.has(id));
      const done = topicIds.filter(id => topicStatus(id) === 'completed').length;
      const pct = topicIds.length ? Math.round((done / topicIds.length) * 100) : 0;
      const countLabel = `${topicIds.length} Topic${topicIds.length === 1 ? '' : 's'}`;
      return `
        <button type="button" class="phase-row" data-macro-jump="${i}" title="${esc(m.name)}">
          <span class="phase-row-name" title="${esc(m.name)}">${esc(m.name)}</span>
          <span class="phase-row-days">${esc(countLabel)}</span>
          <span class="progress" style="height:6px"><span style="width:${pct}%"></span></span>
          <span class="phase-row-count">${done}/${topicIds.length}</span>
        </button>`;
    }).join('');
    $$('[data-macro-jump]').forEach(btn => {
      btn.onclick = () => {
        const idx = Number(btn.dataset.macroJump);
        const m = MODULES[idx];
        if (!m) return;
        const topicIds = m.topicIds.filter(id => topicMap.has(id));
        const target = topicIds.find(id => topicStatus(id) !== 'completed') || topicIds[0];
        $('#railPhase').value = String(idx);
        openTopic(target, 'learn');
      };
    });
  }

  /* Extract commands */
  const KNOWN_CMDS = [
    'ipconfig /all', 'ipconfig /release', 'ipconfig /renew', 'ipconfig /flushdns', 'ipconfig /registerdns',
    'manage-bde -status', 'gpresult /r', 'gpupdate /force', 'Get-ComputerInfo', 'Get-Process',
    'Get-Service', 'Get-Help Get-Process', 'Test-NetConnection', 'Test-ComputerSecureChannel -Repair', 'Select-Object',
    'Export-Csv', 'perfmon /rel', 'msinfo32', 'winver', 'nslookup', 'tracert',
    'netstat', 'ping 127.0.0.1', 'outlook.exe /safe', 'services.msc', 'devmgmt.msc',
    'diskmgmt.msc', 'eventvwr.msc', 'dsa.msc', 'ncpa.cpl', 'appwiz.cpl', 'sysdm.cpl',
    'sfc /scannow', 'DISM', 'net stop spooler', 'net start spooler', 'arp -a', 'net use',
    'control /name Microsoft.CredentialManager', 'C:\\Windows\\System32\\spool\\PRINTERS',
    'Ctrl+Shift+Esc', 'Shift+Restart', 'Event ID 41', 'Win+R', 'Win+P', 'regedit', 'HKLM', 'HKCU'
  ];
  const CMD_HIGHLIGHT_RE = new RegExp(
    '(' + [...KNOWN_CMDS].sort((a, b) => b.length - a.length).map(c => c.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')).join('|') + ')',
    'g'
  );
  function formatRichText(text) {
    const tokens = [];
    const withPlaceholders = esc(text).replace(/`([^`]+)`/g, (_, inner) => {
      const idx = tokens.push(`<code>${inner}</code>`) - 1;
      return `\uE000${idx}\uE001`;
    });
    const highlighted = withPlaceholders.replace(CMD_HIGHLIGHT_RE, '<code>$1</code>');
    return highlighted.replace(/\uE000(\d+)\uE001/g, (_, i) => tokens[Number(i)]);
  }
  function extractCommands(text) {
    const found = [];
    for (const cmd of KNOWN_CMDS) {
      if (text.includes(cmd) && !found.some(f => f.includes(cmd))) found.push(cmd);
    }
    return found;
  }

  function copyText(text, customMsg = '') {
    const okMsg = customMsg || `Copied: ${text}`;
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(text).then(() => toast(okMsg)).catch(() => fallbackCopy(text, okMsg));
    } else {
      fallbackCopy(text, okMsg);
    }
  }
  function fallbackCopy(text, customMsg = '') {
    const ta = document.createElement('textarea');
    ta.value = text;
    ta.style.position = 'fixed';
    ta.style.opacity = '0';
    document.body.appendChild(ta);
    ta.select();
    try { document.execCommand('copy'); toast(customMsg || `Copied: ${text}`); } catch { toast('Copy failed'); }
    ta.remove();
  }

  /* Curriculum Rail & Classroom */
  function renderRail() {
    const phaseVal = $('#railPhase').value;
    const term = $('#railSearch').value.trim().toLowerCase();
    const hasRailFilters = Boolean(phaseVal !== '' || term || railStatusFilter);
    $('#railResetBtn').hidden = !hasRailFilters;

    const N = getPlanDays();
    const scope = getPlanScope();
    const planMap = getPlanTopicIndexMap();
    const list = topics.filter(t => {
      const modIdx = topicModuleIndex(t.id);
      const inPlan = planMap.has(t.id);
      if (phaseVal !== '' && String(modIdx) !== phaseVal) return false;
      if (railStatusFilter === 'focus') {
        if (!inPlan) return false;
      } else if (railStatusFilter && topicStatus(t.id) !== railStatusFilter) {
        return false;
      }
      if (term && !(`module ${modIdx + 1} topic ${t.day} day ${t.day} ${t.id} ${t.title} ${t.desc} ${topicModule(t.id).name}`).toLowerCase().includes(term)) return false;
      return true;
    });

    const icons = {
      completed: SVG.checkCircle,
      'in-progress': SVG.progressCircle,
      doubt: SVG.doubtCircle,
      pending: SVG.emptyCircle
    };
    const noteRowSvg = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><polyline points="14 2 14 8 20 8"/><line x1="8" y1="13" x2="16" y2="13"/><line x1="8" y1="17" x2="13" y2="17"/></svg>';
    $('#railList').innerHTML = list.map(t => {
      const st = topicStatus(t.id);
      const modIdx = topicModuleIndex(t.id);
      const inPlan = planMap.has(t.id);
      const hasNote = hasNoteContent(S.notes[t.id]) || Boolean(S.noteTitles?.[t.id]?.trim());
      const badgeTxt = `T${String(t.day).padStart(2, '0')}`;
      return `
        <div role="button" tabindex="0" class="topic-row ${t.id === currentTopicId ? 'active' : ''} ${inPlan ? '' : 'is-outside-plan'}" data-topic-pick="${t.id}" title="Module ${modIdx + 1} · Topic ${t.day} · ${esc(t.title)}${hasNote ? ' (has saved note)' : ''}">
          <span class="day-badge">${badgeTxt}</span>
          <span>
            <b title="${esc(t.title)}">${esc(t.title)}</b>
            <small>M${modIdx + 1} · ${t.questionCount} Qs · ${esc(t.learnTime)}</small>
          </span>
          <span class="rail-row-icons">
            ${hasNote ? `<button type="button" class="rail-note-btn" data-rail-note-open="${t.id}" title="Saved note — click to open Notes tab" aria-label="Open saved notes for Topic ${t.day}">${noteRowSvg}</button>` : ''}
            <span class="row-status-icon ${st}" title="${st}">${icons[st]}</span>
          </span>
        </div>`;
    }).join('') || '<div class="empty">No lessons match this filter.</div>';

    $$('[data-rail-note-open]').forEach(btn => {
      btn.onclick = (e) => {
        e.stopPropagation();
        openTopic(btn.dataset.railNoteOpen, 'notes');
      };
    });
    $$('[data-topic-pick]').forEach(btn => {
      const pick = () => {
        currentTopicId = btn.dataset.topicPick;
        currentLessonTab = 'learn';
        renderRail();
        renderLesson(topicById(currentTopicId), 'learn');
        syncUrlState(false);
      };
      btn.onclick = pick;
      btn.onkeydown = (e) => {
        if (e.key === 'Enter' || e.key === ' ') {
          e.preventDefault();
          pick();
        }
      };
    });
  }

  let pendingNoteHeadingScroll = '';

  function openTopic(id, tab = 'learn', opts = {}) {
    const t = topicById(id);
    if (!t) return;
    currentTopicId = id;
    currentLessonTab = tab;
    if (opts.scrollHeadingText) pendingNoteHeadingScroll = String(opts.scrollHeadingText);
    if (currentView !== 'curriculum') nav('curriculum', opts);
    else {
      renderRail();
      renderLesson(t, tab);
      if (opts.pushUrl !== false) syncUrlState(false);
    }
  }

  function sanitizeNoteUrl(raw, allowDataImg = false) {
    const val = String(raw || '').trim();
    if (!val) return '';
    if (allowDataImg && /^data:image\/(png|jpeg|jpg|webp|gif);base64,[a-z0-9+/=]+$/i.test(val)) return val;
    let candidate = val;
    if (!/^[a-z][a-z0-9+.-]*:/i.test(candidate)) {
      if (candidate.startsWith('//')) candidate = 'https:' + candidate;
      else if (candidate.includes('.') && !/\s/.test(candidate)) candidate = 'https://' + candidate;
    }
    try {
      const u = new URL(candidate);
      if (['http:', 'https:', 'mailto:'].includes(u.protocol)) return u.href;
    } catch {}
    return '';
  }

  const FAV_COLORS_KEY = 'l1-academy-note-fav-colors';
  const WORD_THEME_COLUMNS = [
    ['#ffffff', '#f2f2f2', '#d9d9d9', '#bfbfbf', '#a6a6a6', '#808080'],
    ['#141413', '#7f7f7f', '#595959', '#404040', '#262626', '#0d0d0d'],
    ['#44546a', '#d6dce4', '#adb9ca', '#8497b0', '#333f4f', '#222a35'],
    ['#4472c4', '#d9e1f2', '#b4c6e7', '#8ea9db', '#2f5597', '#203764'],
    ['#e8683e', '#fce4d6', '#f8cbad', '#f4b084', '#c65911', '#833c0c'],
    ['#c00000', '#fbd9d9', '#f4aaaa', '#ea6e6e', '#940000', '#600000'],
    ['#ffc000', '#fff2cc', '#ffe699', '#ffd966', '#bf9000', '#806000'],
    ['#70ad47', '#e2efda', '#c6e0b4', '#a9d08e', '#548235', '#375623'],
    ['#00b0f0', '#d9f4fd', '#ace6fb', '#7fd8f9', '#0083b3', '#005777'],
    ['#7030a0', '#eadcf5', '#d2b4ea', '#b98ce0', '#542478', '#381850']
  ];
  const WORD_STD_COLORS = [
    ['#8b0000', 'Dark Red'], ['#ef4444', 'Red'], ['#f97316', 'Orange'], ['#facc15', 'Yellow'],
    ['#84cc16', 'Light Green'], ['#22c55e', 'Green'], ['#06b6d4', 'Cyan'], ['#3b82f6', 'Blue'],
    ['#1d4ed8', 'Dark Blue'], ['#a855f7', 'Purple']
  ];

  function loadFavColors() {
    try {
      const raw = localStorage.getItem(FAV_COLORS_KEY);
      if (!raw) return { fore: [], hl: [] };
      const parsed = JSON.parse(raw);
      return {
        fore: Array.isArray(parsed?.fore) ? parsed.fore.filter(c => sanitizeCssColor(c)) : [],
        hl: Array.isArray(parsed?.hl) ? parsed.hl.filter(c => sanitizeCssColor(c)) : []
      };
    } catch {
      return { fore: [], hl: [] };
    }
  }

  function saveFavColors(obj) {
    try {
      const clean = {
        fore: (obj.fore || []).filter(c => sanitizeCssColor(c)).slice(0, 16),
        hl: (obj.hl || []).filter(c => sanitizeCssColor(c)).slice(0, 16)
      };
      if (!clean.fore.length && !clean.hl.length) localStorage.removeItem(FAV_COLORS_KEY);
      else localStorage.setItem(FAV_COLORS_KEY, JSON.stringify(clean));
    } catch {}
  }

  function hsvToHex(h, s, v) {
    const f = (n, k = (n + h / 60) % 6) => v - v * s * Math.max(Math.min(k, 4 - k, 1), 0);
    const toHex = x => Math.round(x * 255).toString(16).padStart(2, '0');
    return `#${toHex(f(5))}${toHex(f(3))}${toHex(f(1))}`;
  }

  function hexToHsv(hex) {
    const m = String(hex || '').trim().match(/^#?([0-9a-f]{6})$/i);
    if (!m) return { h: 16, s: 0.74, v: 0.91 };
    const r = parseInt(m[1].slice(0, 2), 16) / 255;
    const g = parseInt(m[1].slice(2, 4), 16) / 255;
    const b = parseInt(m[1].slice(4, 6), 16) / 255;
    const max = Math.max(r, g, b), min = Math.min(r, g, b), d = max - min;
    let h = 0;
    if (d !== 0) {
      if (max === r) h = 60 * (((g - b) / d) % 6);
      else if (max === g) h = 60 * ((b - r) / d + 2);
      else h = 60 * ((r - g) / d + 4);
    }
    if (h < 0) h += 360;
    return { h, s: max === 0 ? 0 : d / max, v: max };
  }

  function hexToRgbaColor(hex, alpha = 0.42) {
    const m = String(hex || '').trim().match(/^#?([0-9a-f]{6})$/i);
    if (!m) return String(hex || '');
    const r = parseInt(m[1].slice(0, 2), 16);
    const g = parseInt(m[1].slice(2, 4), 16);
    const b = parseInt(m[1].slice(4, 6), 16);
    return `rgba(${r},${g},${b},${Number(alpha).toFixed(2)})`;
  }

  const NOTE_FONT_FAMILIES = [
    { key: 'default', label: 'Default (Sans)', css: '' },
    { key: 'calibri', label: 'Calibri / Inter', css: '"Inter", Calibri, "Segoe UI", sans-serif' },
    { key: 'arial', label: 'Arial', css: 'Arial, Helvetica, sans-serif' },
    { key: 'verdana', label: 'Verdana', css: 'Verdana, Geneva, sans-serif' },
    { key: 'trebuchet', label: 'Trebuchet MS', css: '"Trebuchet MS", sans-serif' },
    { key: 'outfit', label: 'Outfit', css: '"Outfit", sans-serif' },
    { key: 'georgia', label: 'Georgia', css: 'Georgia, serif' },
    { key: 'times', label: 'Times New Roman', css: '"Times New Roman", Times, serif' },
    { key: 'lora', label: 'Lora / Garamond', css: '"Lora", Garamond, serif' },
    { key: 'merriweather', label: 'Merriweather', css: '"Merriweather", Georgia, serif' },
    { key: 'consolas', label: 'Consolas / Mono', css: '"JetBrains Mono", Consolas, monospace' },
    { key: 'courier', label: 'Courier New', css: '"Courier New", Courier, monospace' },
    { key: 'comic', label: 'Comic Sans', css: '"Comic Neue", "Comic Sans MS", cursive' }
  ];
  const NOTE_BLOCK_STYLES = [
    { tag: 'p', label: 'Normal', short: 'Normal', kbd: 'Ctrl+Alt+0' },
    { tag: 'h1', label: 'Heading 1', short: 'Heading 1', kbd: 'Ctrl+Alt+1' },
    { tag: 'h2', label: 'Heading 2', short: 'Heading 2', kbd: 'Ctrl+Alt+2' },
    { tag: 'h3', label: 'Heading 3', short: 'Heading 3', kbd: 'Ctrl+Alt+3' },
    { tag: 'h4', label: 'Heading 4', short: 'Heading 4', kbd: 'Ctrl+Alt+4' },
    { tag: 'h5', label: 'Heading 5', short: 'Heading 5', kbd: 'Ctrl+Alt+5' },
    { tag: 'h6', label: 'Heading 6', short: 'Heading 6', kbd: 'Ctrl+Alt+6' },
    { tag: 'blockquote', label: 'Quote', short: 'Quote', kbd: '' },
    { tag: 'pre', label: 'Code block', short: 'Code block', kbd: '' }
  ];
  const NOTE_FONT_SIZES = [8, 9, 10, 11, 12, 14, 16, 18, 20, 22, 24, 26, 28, 36, 48, 72];
  const NOTE_BULLET_STYLES = [
    { key: 'disc', glyph: '●', label: 'Circle' },
    { key: 'circle', glyph: '○', label: 'Hollow' },
    { key: 'square', glyph: '■', label: 'Square' },
    { key: 'diamond', glyph: '◆', label: 'Diamond' },
    { key: 'fourdiamond', glyph: '❖', label: '4-Diamond' },
    { key: 'arrow', glyph: '➤', label: 'Arrow' },
    { key: 'check', glyph: '✓', label: 'Check' },
    { key: 'dash', glyph: '—', label: 'Dash' }
  ];
  const NOTE_NUMBER_STYLES = [
    { key: 'decimal', type: '1', glyph: '1. 2. 3.', label: 'Numbers' },
    { key: 'upper-alpha', type: 'A', glyph: 'A. B. C.', label: 'Upper ABC' },
    { key: 'lower-alpha', type: 'a', glyph: 'a. b. c.', label: 'Lower abc' },
    { key: 'upper-roman', type: 'I', glyph: 'I. II. III.', label: 'Roman I' },
    { key: 'lower-roman', type: 'i', glyph: 'i. ii. iii.', label: 'Roman i' }
  ];
  let noteLastBulletShape = 'disc';
  let noteLastNumberStyle = 'decimal';
  let gapCacheByTopic = {};

  function sanitizeCssColor(raw) {
    const val = String(raw || '').trim().replace(/\s+/g, '');
    if (/^#[0-9a-f]{3}([0-9a-f]{3})?$/i.test(val)) return val;
    if (/^rgba?\(\d{1,3},\d{1,3},\d{1,3}(,(0?\.\d+|1(\.0+)?|0))?\)$/i.test(val)) return val;
    return '';
  }

  function sanitizeCssFontSize(raw) {
    const val = String(raw || '').trim();
    if (/^([89]|[1-6]\d|7[0-2])(\.\d+)?px$/i.test(val)) return val;
    return '';
  }

  function findNoteFontEntry(raw) {
    const norm = String(raw || '').toLowerCase().replace(/["']/g, '').trim();
    if (!norm) return null;
    for (const f of NOTE_FONT_FAMILIES) {
      if (f.key === 'default') continue;
      if (f.key === norm) return f;
      const tokens = f.css.toLowerCase().replace(/["']/g, '').split(',').map(s => s.trim()).filter(Boolean);
      const firstToken = tokens[0];
      const secondToken = tokens[1];
      if (firstToken && norm.includes(firstToken)) return f;
      if (secondToken && !['sans-serif', 'serif', 'monospace', 'cursive', 'helvetica', 'times', 'geneva', 'courier'].includes(secondToken) && norm.includes(secondToken)) return f;
    }
    return null;
  }

  function sanitizeCssFontFamily(raw) {
    const entry = findNoteFontEntry(raw);
    return entry ? entry.css : '';
  }

  function sanitizeCssTextAlign(raw) {
    const val = String(raw || '').toLowerCase().trim();
    if (['left', 'center', 'right', 'justify'].includes(val)) return val;
    if (val === 'start') return 'left';
    if (val === 'end') return 'right';
    return '';
  }

  function sanitizeNoteHtml(raw) {
    const str = String(raw || '');
    if (!str.trim()) return '';
    const looksHtml = /<\/?(p|div|h[1-6]|ul|ol|li|b|strong|i|em|u|s|code|pre|a|img|br|blockquote|hr|label|input|span|mark|font)\b/i.test(str);
    if (!looksHtml) {
      return str.split(/\r?\n/).map(line => line.trim() ? `<p>${esc(line)}</p>` : '<p><br></p>').join('');
    }
    const parser = new DOMParser();
    const doc = parser.parseFromString(`<div>${str}</div>`, 'text/html');
    const root = doc.body.firstElementChild;
    const ALLOWED = new Set(['P', 'BR', 'DIV', 'H1', 'H2', 'H3', 'H4', 'H5', 'H6', 'B', 'STRONG', 'I', 'EM', 'U', 'S', 'STRIKE', 'CODE', 'PRE', 'UL', 'OL', 'LI', 'A', 'IMG', 'BLOCKQUOTE', 'HR', 'LABEL', 'INPUT', 'SPAN', 'MARK']);
    const cleanNode = node => {
      if (node.nodeType === 3) return document.createTextNode(node.textContent);
      if (node.nodeType !== 1) return null;
      let tag = node.tagName.toUpperCase();
      if (tag === 'STRIKE') tag = 'S';
      let forcedColor = '';
      let forcedFont = '';
      if (tag === 'FONT') {
        forcedColor = sanitizeCssColor(node.getAttribute('color') || '');
        forcedFont = sanitizeCssFontFamily(node.getAttribute('face') || '');
        tag = 'SPAN';
      }
      if (!ALLOWED.has(tag)) {
        const frag = document.createDocumentFragment();
        [...node.childNodes].forEach(c => {
          const cleaned = cleanNode(c);
          if (cleaned) frag.appendChild(cleaned);
        });
        return frag;
      }
      const el = document.createElement(tag.toLowerCase());
      if (tag === 'SPAN' || tag === 'MARK') {
        const cVal = forcedColor || sanitizeCssColor(node.style?.color || '');
        const bgVal = sanitizeCssColor(node.style?.backgroundColor || '');
        const fsVal = tag === 'SPAN' ? sanitizeCssFontSize(node.style?.fontSize || '') : '';
        const ffVal = tag === 'SPAN' ? (forcedFont || sanitizeCssFontFamily(node.style?.fontFamily || '')) : '';
        if (cVal) el.style.color = cVal;
        if (bgVal) el.style.backgroundColor = bgVal;
        if (fsVal) el.style.fontSize = fsVal;
        if (ffVal) el.style.fontFamily = ffVal;
        const safeToneCls = [...(node.classList || [])].filter(cn => tag === 'SPAN'
          ? /^nt-c-(accent|blue|green|amber|red|purple)$/.test(cn)
          : /^nt-hl-(key|warn|tip)$/.test(cn));
        if (safeToneCls.length) el.className = safeToneCls.join(' ');
      } else if (['P', 'DIV', 'H1', 'H2', 'H3', 'H4', 'H5', 'H6', 'LI', 'BLOCKQUOTE'].includes(tag)) {
        const alignVal = sanitizeCssTextAlign(node.style?.textAlign || node.getAttribute('align') || '');
        if (alignVal && alignVal !== 'left') el.style.textAlign = alignVal;
      }
      if (tag === 'A') {
        const href = sanitizeNoteUrl(node.getAttribute('href'), false);
        if (!href) {
          const frag = document.createDocumentFragment();
          [...node.childNodes].forEach(c => { const cl = cleanNode(c); if (cl) frag.appendChild(cl); });
          return frag;
        }
        el.setAttribute('href', href);
        el.setAttribute('target', '_blank');
        el.setAttribute('rel', 'noopener noreferrer');
      } else if (tag === 'IMG') {
        const src = sanitizeNoteUrl(node.getAttribute('src'), true);
        if (!src) return null;
        el.setAttribute('src', src);
        el.setAttribute('alt', (node.getAttribute('alt') || 'Note image').slice(0, 120));
        return el;
      } else if (tag === 'INPUT') {
        if ((node.getAttribute('type') || '').toLowerCase() !== 'checkbox') return null;
        el.setAttribute('type', 'checkbox');
        if (node.hasAttribute('checked')) el.setAttribute('checked', 'checked');
        return el;
      } else if (tag === 'UL') {
        const bStyle = String(node.getAttribute('data-bullet') || node.style?.listStyleType || '').toLowerCase().trim();
        const validB = NOTE_BULLET_STYLES.find(b => b.key === bStyle);
        if (validB) el.setAttribute('data-bullet', validB.key);
      } else if (tag === 'OL') {
        const nStyle = String(node.getAttribute('data-num') || node.style?.listStyleType || '').toLowerCase().trim();
        const typeAttr = String(node.getAttribute('type') || '').trim();
        const validN = NOTE_NUMBER_STYLES.find(n => n.key === nStyle || (typeAttr && n.type === typeAttr));
        if (validN) {
          el.setAttribute('data-num', validN.key);
          el.setAttribute('type', validN.type);
        }
      } else if (tag === 'LABEL') {
        if (node.classList.contains('note-task')) {
          el.className = 'note-task';
          if (node.classList.contains('is-checked')) el.classList.add('is-checked');
        }
      }
      [...node.childNodes].forEach(c => {
        const cleaned = cleanNode(c);
        if (cleaned) el.appendChild(cleaned);
      });
      return el;
    };
    const holder = document.createElement('div');
    [...root.childNodes].forEach(c => {
      const cleaned = cleanNode(c);
      if (cleaned) holder.appendChild(cleaned);
    });
    return holder.innerHTML.trim();
  }

  function hasNoteContent(raw) {
    if (!raw || typeof raw !== 'string') return false;
    if (/<(img|input)\b/i.test(raw)) return true;
    const tmp = document.createElement('div');
    tmp.innerHTML = raw;
    return tmp.textContent.replace(/\u200B/g, '').trim().length > 0;
  }

  function countSavedNotes() {
    return topics.filter(t => hasNoteContent(S.notes[t.id]) || Boolean(S.noteTitles?.[t.id]?.trim())).length;
  }

  function syncRailNoteIcons() {
    const iconSvg = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><polyline points="14 2 14 8 20 8"/><line x1="8" y1="13" x2="16" y2="13"/><line x1="8" y1="17" x2="13" y2="17"/></svg>';
    $$('#railList .topic-row[data-topic-pick]').forEach(row => {
      const tid = row.dataset.topicPick;
      const t = topicById(tid);
      if (!t) return;
      const hasNote = hasNoteContent(S.notes[tid]) || Boolean(S.noteTitles?.[tid]?.trim());
      const box = row.querySelector('.rail-row-icons');
      if (!box) return;
      const existing = box.querySelector('.rail-note-btn');
      if (hasNote && !existing) {
        const b = document.createElement('button');
        b.type = 'button';
        b.className = 'rail-note-btn';
        b.dataset.railNoteOpen = tid;
        b.title = 'Saved note — click to open Notes tab';
        b.setAttribute('aria-label', `Open saved notes for Topic ${t.day}`);
        b.innerHTML = iconSvg;
        b.onclick = (e) => {
          e.stopPropagation();
          openTopic(tid, 'notes');
        };
        box.insertBefore(b, box.firstChild);
      } else if (!hasNote && existing) {
        existing.remove();
      }
      const modIdx = topicModuleIndex(tid);
      row.title = `Module ${modIdx + 1} · Topic ${t.day} · ${t.title}${hasNote ? ' (has saved note)' : ''}`;
    });
  }

  function updateNotesHubBadges() {
    const n = countSavedNotes();
    const total = topics.length;
    const rBtn = $('#railAllNotesBtn');
    if (rBtn) rBtn.classList.toggle('has-notes', n > 0);
    const rCnt = $('#railAllNotesCount');
    if (rCnt) rCnt.textContent = `${n} / ${total}`;
    const topBtn = $('#noteAllNotesBtn');
    if (topBtn) topBtn.textContent = n ? `All Notes (${n})` : 'All Notes';
    const kpiNotes = $('#kpiNotes');
    if (kpiNotes) kpiNotes.textContent = `${n} / ${total} written`;
    const kpiNotesCard = $('#kpiNotesCard');
    if (kpiNotesCard) kpiNotesCard.classList.toggle('has-notes', n > 0);
    syncRailNoteIcons();
  }

  function extractNoteIndexEntry(t) {
    const raw = S.notes[t.id] || '';
    const titleCustom = (S.noteTitles && typeof S.noteTitles[t.id] === 'string' && S.noteTitles[t.id].trim()) ? S.noteTitles[t.id].trim() : '';
    if (!hasNoteContent(raw) && !titleCustom) return null;
    const holder = document.createElement('div');
    holder.innerHTML = sanitizeNoteHtml(raw);
    const imgCount = holder.querySelectorAll('img').length;
    const headings = [...holder.querySelectorAll('h1,h2,h3,h4,h5,h6')]
      .map(h => ({ level: Number(h.tagName[1]), text: h.textContent.replace(/\u200B/g, '').trim() }))
      .filter(h => h.text)
      .slice(0, 6);
    const plainSource = holder.innerHTML.replace(/<br\s*\/?>/gi, ' ').replace(/<\/(h[1-6]|p|div|li|blockquote|pre)>/gi, ' </$1>');
    const plainHolder = document.createElement('div');
    plainHolder.innerHTML = plainSource;
    const plain = (plainHolder.textContent || '').replace(/\u200B/g, '').replace(/\s+/g, ' ').trim();
    const words = plain ? plain.split(/\s+/).length : 0;
    return {
      topic: t,
      modIndex: topicModuleIndex(t.id),
      modName: topicModule(t.id).name,
      noteTitle: titleCustom || `Study Notes · Topic ${t.day}`,
      plain,
      headings,
      words,
      imgCount
    };
  }

  function makeHighlightedSnippet(plain, qLower) {
    const txt = String(plain || '').trim();
    if (!txt) return '';
    if (!qLower) return esc(txt.slice(0, 140)) + (txt.length > 140 ? '…' : '');
    const lower = txt.toLowerCase();
    const idx = lower.indexOf(qLower);
    if (idx === -1) return esc(txt.slice(0, 140)) + (txt.length > 140 ? '…' : '');
    const start = Math.max(0, idx - 42);
    const end = Math.min(txt.length, idx + qLower.length + 88);
    const prefix = start > 0 ? '…' : '';
    const suffix = end < txt.length ? '…' : '';
    return `${prefix}${esc(txt.slice(start, idx))}<mark>${esc(txt.slice(idx, idx + qLower.length))}</mark>${esc(txt.slice(idx + qLower.length, end))}${suffix}`;
  }

  let allNotesFilter = 'saved';

  function bindAllNotesOpenButtons(host) {
    host.querySelectorAll('[data-open-note]').forEach(btn => {
      btn.onclick = () => {
        const tid = btn.dataset.openNote;
        const hTxt = btn.dataset.openHeading || '';
        closeAllNotesModal();
        openTopic(tid, 'notes', hTxt ? { scrollHeadingText: hTxt } : {});
      };
    });
  }

  function renderAllNotesList() {
    const host = $('#allNotesList');
    const sumEl = $('#allNotesSummary');
    if (!host) return;
    const term = ($('#allNotesSearch')?.value || '').trim().toLowerCase();
    const modVal = $('#allNotesModule')?.value || '';

    const entryMap = new Map();
    topics.forEach(t => {
      const en = extractNoteIndexEntry(t);
      if (en) entryMap.set(t.id, en);
    });
    const savedEntries = [...entryMap.values()];
    const imgCountTotal = savedEntries.filter(en => en.imgCount > 0).length;
    const missingCount = topics.length - savedEntries.length;

    const pillLabels = {
      saved: `Saved Notes (${savedEntries.length})`,
      missing: `Missing (${missingCount})`,
      images: `Has Images (${imgCountTotal})`,
      'all-topics': `All ${topics.length} Topics`
    };
    $$('#allNotesFilterPills [data-notes-filter]').forEach(b => {
      const key = b.dataset.notesFilter;
      if (pillLabels[key]) b.textContent = pillLabels[key];
      b.classList.toggle('active', key === allNotesFilter);
    });

    if (sumEl) {
      sumEl.textContent = savedEntries.length
        ? `${savedEntries.length} of ${topics.length} topics have saved notes · ${missingCount} missing`
        : `0 of ${topics.length} topics have notes yet — pick any topic below to start`;
    }

    if (allNotesFilter === 'saved' || allNotesFilter === 'images') {
      const filtered = savedEntries.filter(en => {
        if (modVal !== '' && String(en.modIndex) !== modVal) return false;
        if (allNotesFilter === 'images' && en.imgCount === 0) return false;
        if (term) {
          const hay = `${formatTopicCode(en.topic.id)} topic ${en.topic.day} ${en.topic.title} ${en.modName} ${en.noteTitle} ${en.plain}`.toLowerCase();
          if (!hay.includes(term)) return false;
        }
        return true;
      });
      if (!filtered.length) {
        if (!savedEntries.length) {
          host.innerHTML = `
            <div class="empty" style="display:grid;gap:10px;justify-items:center;padding:24px 16px">
              <div>No saved notes yet across your ${topics.length} topics.</div>
              <div style="display:flex;gap:8px;flex-wrap:wrap;justify-content:center">
                <button type="button" class="btn small primary" data-open-note="${topics[0].id}">+ Write Note for Topic 1 →</button>
                <button type="button" class="btn small" id="allNotesJumpAllBtn">Browse All ${topics.length} Topics</button>
              </div>
            </div>`;
          bindAllNotesOpenButtons(host);
          host.querySelector('#allNotesJumpAllBtn')?.addEventListener('click', () => {
            allNotesFilter = 'all-topics';
            renderAllNotesList();
          });
        } else {
          host.innerHTML = `<div class="empty">${allNotesFilter === 'images' ? 'No saved notes contain images for this filter.' : 'No saved notes match this search or filter.'}</div>`;
        }
        return;
      }
      host.innerHTML = filtered.map(en => `
        <article class="all-notes-card">
          <div class="all-notes-card-top">
            <div style="display:flex;align-items:center;gap:7px;flex-wrap:wrap;min-width:0">
              <span class="pill brand">${esc(formatTopicCode(en.topic.id))}</span>
              <span class="small">${esc(en.modName)}</span>
            </div>
            <span class="small">${en.words} ${en.words === 1 ? 'word' : 'words'}${en.imgCount ? ` · ${en.imgCount} img` : ''}</span>
          </div>
          <div style="display:flex;justify-content:space-between;align-items:flex-start;gap:8px">
            <button type="button" class="all-notes-card-title" data-open-note="${en.topic.id}">${esc(en.noteTitle)}</button>
            <button type="button" class="btn small all-notes-action-btn" data-open-note="${en.topic.id}">Open Note →</button>
          </div>
          <div class="small" style="margin-top:-3px">${esc(en.topic.title)}</div>
          ${en.plain ? `<p class="all-notes-snippet">${makeHighlightedSnippet(en.plain, term)}</p>` : '<p class="all-notes-snippet" style="color:var(--muted)">(No body text yet)</p>'}
          ${en.headings.length ? `<div class="all-notes-outline">${en.headings.map(h => `<button type="button" class="all-notes-hchip" data-open-note="${en.topic.id}" data-open-heading="${esc(h.text)}" title="Jump to H${h.level}: ${esc(h.text)}">H${h.level} · ${esc(h.text)}</button>`).join('')}</div>` : ''}
        </article>`).join('');
      bindAllNotesOpenButtons(host);
      return;
    }

    const matchingTopics = topics.filter(t => {
      const mIdx = topicModuleIndex(t.id);
      const en = entryMap.get(t.id);
      if (modVal !== '' && String(mIdx) !== modVal) return false;
      if (allNotesFilter === 'missing' && en) return false;
      if (term) {
        const hay = `${formatTopicCode(t.id)} topic ${t.day} ${t.title} ${topicModule(t.id).name} ${en ? en.noteTitle + ' ' + en.plain : ''}`.toLowerCase();
        if (!hay.includes(term)) return false;
      }
      return true;
    });
    if (!matchingTopics.length) {
      host.innerHTML = `<div class="empty">${allNotesFilter === 'missing' && !term && modVal === '' ? 'Nice — every single topic has saved notes.' : 'No topics match this search or filter.'}</div>`;
      return;
    }

    const groups = new Map();
    matchingTopics.forEach(t => {
      const mIdx = topicModuleIndex(t.id);
      if (!groups.has(mIdx)) groups.set(mIdx, []);
      groups.get(mIdx).push(t);
    });

    host.innerHTML = [...groups.entries()].sort((a, b) => a[0] - b[0]).map(([mIdx, list]) => {
      const mod = MODULES[mIdx];
      const modAll = topics.filter(t => topicModuleIndex(t.id) === mIdx);
      const modSaved = modAll.filter(t => entryMap.has(t.id)).length;
      return `
        <div class="all-notes-mod-group">
          <div class="all-notes-mod-head">
            <span>${esc(mod.name)}</span>
            <span style="font-family:var(--mono);font-size:11px;color:${modSaved > 0 ? 'var(--accent)' : 'var(--muted)'}">${modSaved} / ${modAll.length} saved</span>
          </div>
          ${list.map(t => {
            const en = entryMap.get(t.id);
            if (en) {
              return `
                <div class="all-notes-status-row is-saved">
                  <div class="all-notes-status-main">
                    <div class="all-notes-status-title-line">
                      <span class="pill brand">${esc(formatTopicCode(t.id))}</span>
                      <span class="all-notes-status-title" title="${esc(t.title)}">${esc(t.title)}</span>
                      <span class="all-notes-saved-pill">Saved · ${en.words}w${en.imgCount ? ` · ${en.imgCount} img` : ''}</span>
                    </div>
                    ${en.plain ? `<div class="small" style="overflow:hidden;text-overflow:ellipsis;white-space:nowrap">${makeHighlightedSnippet(en.plain, term)}</div>` : ''}
                  </div>
                  <button type="button" class="btn small all-notes-action-btn" data-open-note="${t.id}">Open Note →</button>
                </div>`;
            }
            return `
              <div class="all-notes-status-row is-missing">
                <div class="all-notes-status-main">
                  <div class="all-notes-status-title-line">
                    <span class="pill">${esc(formatTopicCode(t.id))}</span>
                    <span class="all-notes-status-title" title="${esc(t.title)}">${esc(t.title)}</span>
                    <span class="all-notes-empty-pill">No note</span>
                  </div>
                </div>
                <button type="button" class="btn small all-notes-action-btn" data-open-note="${t.id}">+ Write Note →</button>
              </div>`;
          }).join('')}
        </div>`;
    }).join('');
    bindAllNotesOpenButtons(host);
  }

  function openAllNotesModal(preferredFilter) {
    if (flushPendingNotes) flushPendingNotes();
    lastFocusBeforeModal = document.activeElement;
    if ($('#allNotesSearch')) $('#allNotesSearch').value = '';
    if ($('#allNotesModule')) $('#allNotesModule').value = '';
    const savedCount = countSavedNotes();
    const validFilters = ['saved', 'missing', 'images', 'all-topics'];
    allNotesFilter = (typeof preferredFilter === 'string' && validFilters.includes(preferredFilter))
      ? preferredFilter
      : (savedCount > 0 ? 'saved' : 'all-topics');
    renderAllNotesList();
    $('#allNotesModal')?.classList.add('open');
    setTimeout(() => $('#allNotesSearch')?.focus(), 20);
  }

  function closeAllNotesModal() {
    const m = $('#allNotesModal');
    if (!m || !m.classList.contains('open')) return;
    m.classList.remove('open');
    if (lastFocusBeforeModal && typeof lastFocusBeforeModal.focus === 'function') lastFocusBeforeModal.focus();
  }

  $('#allNotesCloseBtn')?.addEventListener('click', closeAllNotesModal);
  $('#allNotesModal')?.addEventListener('click', e => { if (e.target === $('#allNotesModal')) closeAllNotesModal(); });
  $('#allNotesSearch')?.addEventListener('input', renderAllNotesList);
  $('#allNotesModule')?.addEventListener('change', renderAllNotesList);
  $$('#allNotesFilterPills [data-notes-filter]').forEach(btn => {
    btn.onclick = () => {
      allNotesFilter = btn.dataset.notesFilter;
      $$('#allNotesFilterPills [data-notes-filter]').forEach(b => b.classList.toggle('active', b.dataset.notesFilter === allNotesFilter));
      renderAllNotesList();
    };
  });
  $('#railAllNotesBtn')?.addEventListener('click', openAllNotesModal);

  function compressImageToDataUrl(file) {
    return new Promise((resolve, reject) => {
      if (!file || !file.type.startsWith('image/')) return reject(new Error('Please choose an image file.'));
      const reader = new FileReader();
      reader.onerror = () => reject(new Error('Could not read image file.'));
      reader.onload = () => {
        const img = new Image();
        img.onerror = () => reject(new Error('Unsupported image format.'));
        img.onload = () => {
          const maxW = 760;
          const scale = img.width > maxW ? (maxW / img.width) : 1;
          const w = Math.max(1, Math.round(img.width * scale));
          const h = Math.max(1, Math.round(img.height * scale));
          const canvas = document.createElement('canvas');
          canvas.width = w;
          canvas.height = h;
          const ctx = canvas.getContext('2d');
          ctx.drawImage(img, 0, 0, w, h);
          let out = canvas.toDataURL('image/webp', 0.72);
          if (!out.startsWith('data:image/webp')) out = canvas.toDataURL('image/jpeg', 0.75);
          resolve(out);
        };
        img.src = reader.result;
      };
      reader.readAsDataURL(file);
    });
  }

  function renderLesson(t, tab = 'learn') {
    if (!t) return;
    if (flushPendingNotes) flushPendingNotes();
    if (cleanupNoteListeners) { cleanupNoteListeners(); cleanupNoteListeners = null; }
    if (tab !== 'notes') noteFocusMode = false;
    const wrapEl = $('.curriculum-wrap');
    if (wrapEl) wrapEl.classList.toggle('is-notes-expanded', tab === 'notes' && noteFocusMode);
    currentLessonTab = tab;
    const qs = qForTopic(t.id);
    const labs = t.labs || [];
    const res = resources[t.phaseIndex] || resources[10];
    const st = topicStatus(t.id);
    const scope = getPlanScope();
    const planTopics = getPlanTopics();
    const inPlanIdx = planTopics.findIndex(x => x.id === t.id);
    const navList = (scope !== 'all' && inPlanIdx !== -1) ? planTopics : topics;
    const idx = navList.findIndex(x => x.id === t.id);
    const prevT = idx > 0 ? navList[idx - 1] : null;
    const nextT = idx >= 0 && idx < navList.length - 1 ? navList[idx + 1] : null;
    const topicChecks = S.checks[t.id] || {};
    const qDone = qs.filter(q => qStatus(q) === 'completed').length;
    const labDoneCount = labs.filter((_, i) => S.labs[`${t.id}_${i}`]).length;

    const modIdx = topicModuleIndex(t.id);
    const modObj = topicModule(t.id);
    const schedDay = topicScheduleDay(t);
    const inPlan = schedDay !== null;
    const lessonTag = `Topic ${t.day}`;
    const prevLabel = prevT ? `← Topic ${prevT.day}` : '← Start';
    const nextCompleteLabel = nextT
      ? `Mark Completed &amp; Topic ${nextT.day} →`
      : `Mark Topic ${t.day} Completed ✓`;
    const nextOnlyLabel = nextT ? `Next: Topic ${nextT.day} →` : '';
    const metaBadgeText = inPlan
      ? `Module ${modIdx + 1} · Topic ${t.day} of ${topics.length}${scope === 'custom' ? ' · Focus' : ''}`
      : `Module ${modIdx + 1} · Topic ${t.day} of ${topics.length} · Reference`;

    $('#lessonPane').innerHTML = `
      <div class="lesson-top">
        <div style="flex:1;min-width:240px">
          <div class="lesson-meta">
            <span class="pill brand">${metaBadgeText}</span>
            <span class="pill ${t.priority === 'High focus' ? 'high' : ''}">${esc(t.priority)}</span>
            <span class="small">${esc(modObj.shortName)} · ${esc(t.learnTime)}</span>
          </div>
          <h2>${esc(t.title)}</h2>
        </div>
        <div class="seg" id="topicStatusSeg" aria-label="Topic status">
          <button data-val="pending" class="${st === 'pending' ? 'active' : ''}">Pending</button>
          <button data-val="in-progress" class="${st === 'in-progress' ? 'active' : ''}">In Progress</button>
          <button data-val="doubt" class="${st === 'doubt' ? 'active' : ''}">Doubt</button>
          <button data-val="completed" class="${st === 'completed' ? 'active' : ''}">Completed</button>
        </div>
      </div>

      <div class="tabs" role="tablist">
        <button class="tab ${tab === 'learn' ? 'active' : ''}" data-tab="learn" role="tab" aria-selected="${tab === 'learn'}">Learn (${t.focus.length})</button>
        <button class="tab ${tab === 'labs' ? 'active' : ''}" data-tab="labs" role="tab" aria-selected="${tab === 'labs'}">Practise (${labDoneCount}/${labs.length})</button>
        <button class="tab ${tab === 'interview' ? 'active' : ''}" data-tab="interview" role="tab" aria-selected="${tab === 'interview'}">Q&amp;A (${qDone}/${qs.length})</button>
        <button class="tab ${tab === 'notes' ? 'active' : ''}" data-tab="notes" role="tab" aria-selected="${tab === 'notes'}">Notes${(hasNoteContent(S.notes[t.id]) || Boolean(S.noteTitles?.[t.id])) ? ' •' : ''}</button>
      </div>

      <div id="lessonTabBody"></div>

      <div class="lesson-footer">
        <button class="btn" id="prevDayBtn" ${prevT ? '' : 'disabled'}>${prevLabel}</button>
        <div style="display:flex;gap:8px;flex-wrap:wrap">
          ${st !== 'completed'
            ? `<button class="btn accent" id="completeNextBtn">${nextCompleteLabel}</button>`
            : (nextT ? `<button class="btn primary" id="nextDayBtn">${nextOnlyLabel}</button>` : `<button class="btn green" id="finishAllBtn">Go to Interview Studio →</button>`)}
        </div>
      </div>
    `;

    const body = $('#lessonTabBody');
    if (tab === 'learn') {
      const guides = t.focusGuides || [];
      let allGuidesOpen = false;
      const showNetFlow = (t.id === 'D13' || t.id === 'D17');
      const netFlowHtml = showNetFlow ? `
        <div class="net-diagram-card">
          <div class="learn-scope-label" style="margin-bottom:6px">Simple Network Path — How L1 Checks Step by Step</div>
          <svg viewBox="0 0 680 108" fill="none" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Network path from Laptop to Router, DNS, and Internet">
            <rect x="6" y="14" width="140" height="78" rx="10" fill="var(--surface)" stroke="var(--line-strong)" stroke-width="1.4"/>
            <text x="76" y="42" text-anchor="middle" fill="var(--ink)" font-family="Outfit,sans-serif" font-size="13.5" font-weight="700">1. Laptop / PC</text>
            <text x="76" y="61" text-anchor="middle" fill="var(--accent)" font-family="monospace" font-size="11" font-weight="700">ipconfig /all</text>
            <text x="76" y="77" text-anchor="middle" fill="var(--muted)" font-family="sans-serif" font-size="10.5">Check IP &amp; cable</text>

            <path d="M152 53 H178" stroke="var(--accent)" stroke-width="2" stroke-dasharray="3 3"/>
            <polygon points="178,48 186,53 178,58" fill="var(--accent)"/>

            <rect x="190" y="14" width="140" height="78" rx="10" fill="var(--surface)" stroke="var(--line-strong)" stroke-width="1.4"/>
            <text x="260" y="42" text-anchor="middle" fill="var(--ink)" font-family="Outfit,sans-serif" font-size="13.5" font-weight="700">2. Office Router</text>
            <text x="260" y="61" text-anchor="middle" fill="var(--accent)" font-family="monospace" font-size="11" font-weight="700">ping gateway</text>
            <text x="260" y="77" text-anchor="middle" fill="var(--muted)" font-family="sans-serif" font-size="10.5">Local LAN exit</text>

            <path d="M336 53 H362" stroke="var(--accent)" stroke-width="2" stroke-dasharray="3 3"/>
            <polygon points="362,48 370,53 362,58" fill="var(--accent)"/>

            <rect x="374" y="14" width="140" height="78" rx="10" fill="var(--surface)" stroke="var(--line-strong)" stroke-width="1.4"/>
            <text x="444" y="42" text-anchor="middle" fill="var(--ink)" font-family="Outfit,sans-serif" font-size="13.5" font-weight="700">3. DNS Lookup</text>
            <text x="444" y="61" text-anchor="middle" fill="var(--accent)" font-family="monospace" font-size="11" font-weight="700">nslookup</text>
            <text x="444" y="77" text-anchor="middle" fill="var(--muted)" font-family="sans-serif" font-size="10.5">Name to IP (8.8.8.8)</text>

            <path d="M520 53 H546" stroke="var(--accent)" stroke-width="2" stroke-dasharray="3 3"/>
            <polygon points="546,48 554,53 546,58" fill="var(--accent)"/>

            <rect x="558" y="14" width="116" height="78" rx="10" fill="var(--surface)" stroke="var(--accent-border)" stroke-width="1.6"/>
            <text x="616" y="42" text-anchor="middle" fill="var(--ink)" font-family="Outfit,sans-serif" font-size="13.5" font-weight="700">4. Internet</text>
            <text x="616" y="61" text-anchor="middle" fill="var(--accent)" font-family="monospace" font-size="11" font-weight="700">ping 8.8.8.8</text>
            <text x="616" y="77" text-anchor="middle" fill="var(--muted)" font-family="sans-serif" font-size="10.5">Web &amp; M365</text>
          </svg>
        </div>` : '';
      const ytHref = t.videoUrl || '';
      const ytTitle = t.videoTitle ? `${t.videoTitle}${t.channelName ? ' — ' + t.channelName : ''}` : 'Watch YouTube walkthrough';
      const ytLabel = t.channelName ? `YouTube Walkthrough · ${t.channelName}` : 'YouTube Walkthrough';
      const recapHtml = t.coveredInTopic
        ? `<div class="video-recap-note">Covered in <b>Topic ${esc(t.coveredInTopic.day)} – ${esc(t.coveredInTopic.title)}</b> video &bull; Click capsule to recap</div>`
        : '';
      body.innerHTML = `
        ${netFlowHtml}
        <div style="display:flex;justify-content:flex-end;margin-bottom:10px">
          <button type="button" class="btn small" id="learnExpandAllBtn">Expand all</button>
        </div>
        <div class="learn-list">
          ${t.focus.map((pt, i) => {
            const g = guides[i];
            const guideHtml = g ? `
              <div class="learn-guide" hidden>
                <div class="learn-scope-label">L1 Scope</div>
                <ul class="learn-bullets">
                  ${(g.cover || []).map(b => `<li>${formatRichText(b)}</li>`).join('')}
                </ul>
                ${g.skip ? `<div class="learn-skip"><b>Skip:</b> ${formatRichText(g.skip)}</div>` : ''}
              </div>` : '';
            return `
              <div class="learn-item ${topicChecks[i] ? 'checked' : ''}" data-learn-row="${i}">
                <div class="learn-head">
                  <input type="checkbox" data-concept="${i}" ${topicChecks[i] ? 'checked' : ''} aria-label="Mark concept ${i + 1} understood">
                  <button type="button" class="learn-trigger" data-guide-toggle="${i}" aria-expanded="false">
                    <span class="learn-trigger-txt"><b>${i + 1}.</b> ${esc(pt)}</span>
                    <svg class="ico-sm learn-chev" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="6 9 12 15 18 9"/></svg>
                  </button>
                </div>
                ${guideHtml}
              </div>`;
          }).join('')}
        </div>
        <div class="resource-links">
          ${res.map(r => `<a href="${esc(r[1])}" target="_blank" rel="noopener noreferrer">${esc(r[0])} ↗</a>`).join('')}
          <a href="${esc(ytHref)}" target="_blank" rel="noopener noreferrer" title="${esc(ytTitle)}">${esc(ytLabel)} ↗</a>
        </div>
        ${recapHtml}`;

      $$('[data-concept]').forEach(cb => {
        cb.onchange = () => {
          S.checks[t.id] = S.checks[t.id] || {};
          S.checks[t.id][cb.dataset.concept] = cb.checked;
          cb.closest('.learn-item').classList.toggle('checked', cb.checked);
          save();
        };
      });
      $$('[data-guide-toggle]').forEach(btn => {
        btn.onclick = () => {
          const item = btn.closest('.learn-item');
          const guide = item.querySelector('.learn-guide');
          if (!guide) return;
          const willOpen = guide.hidden;
          guide.hidden = !willOpen;
          item.classList.toggle('open', willOpen);
          btn.setAttribute('aria-expanded', String(willOpen));
        };
      });
      $('#learnExpandAllBtn').onclick = () => {
        allGuidesOpen = !allGuidesOpen;
        $$('#lessonTabBody .learn-item').forEach(item => {
          const guide = item.querySelector('.learn-guide');
          const btn = item.querySelector('[data-guide-toggle]');
          if (!guide || !btn) return;
          guide.hidden = !allGuidesOpen;
          item.classList.toggle('open', allGuidesOpen);
          btn.setAttribute('aria-expanded', String(allGuidesOpen));
        });
        $('#learnExpandAllBtn').textContent = allGuidesOpen ? 'Collapse all' : 'Expand all';
      };
    } else if (tab === 'labs') {
      body.innerHTML = `
        <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:10px;flex-wrap:wrap;gap:8px">
          <strong style="font-size:13px">Hands-On Tasks</strong>
        </div>
        ${labs.map((lab, i) => {
          const cmds = extractCommands(lab);
          const key = `${t.id}_${i}`;
          return `
            <div class="lab-item">
              <input type="checkbox" data-lab-check="${key}" ${S.labs[key] ? 'checked' : ''}>
              <div class="lab-item-body">
                <div class="lab-item-text"><b>Task ${i + 1}.</b> ${esc(lab)}</div>
                ${cmds.length ? `<div class="cmd-chips">${cmds.map(c => `<button type="button" class="cmd-chip" data-copy="${esc(c)}" title="Copy command"><span>${esc(c)}</span><span style="opacity:.65">Copy</span></button>`).join('')}</div>` : ''}
              </div>
            </div>`;
        }).join('')}`;

      $$('[data-lab-check]').forEach(cb => {
        cb.onchange = () => {
          S.labs[cb.dataset.labCheck] = cb.checked;
          save();
          const newDone = labs.filter((_, i) => S.labs[`${t.id}_${i}`]).length;
          const labTab = $('.tab[data-tab="labs"]');
          if (labTab) labTab.textContent = `Practise (${newDone}/${labs.length})`;
        };
      });
      $$('#lessonTabBody [data-copy]').forEach(btn => btn.onclick = () => copyText(btn.dataset.copy));
    } else if (tab === 'interview') {
      body.innerHTML = `
        <div style="display:flex;justify-content:space-between;align-items:center;gap:10px;flex-wrap:wrap;margin-bottom:12px">
          <div>
            <strong style="font-size:13px">${qs.length} Interview Questions for ${lessonTag}</strong>
            <div class="small" id="topicQSummary">${qDone} mastered · ${qs.filter(q => qStatus(q) === 'doubt').length} doubt · ${qs.filter(q => qStatus(q) === 'pending').length} pending</div>
          </div>
          <div style="display:flex;gap:8px">
            <button class="btn small" id="toggleAllAnswersBtn">Expand all</button>
            <button class="btn small soft" id="drillTopicBtn">AI Drill this topic →</button>
          </div>
        </div>
        <div class="question-list">${qs.map((q, i) => renderQuestionCard(q, i + 1, qs.length, false)).join('')}</div>`;

      bindQuestionCardEvents('#lessonTabBody', () => {
        const doneNow = qs.filter(q => qStatus(q) === 'completed').length;
        const doubtNow = qs.filter(q => qStatus(q) === 'doubt').length;
        const pendNow = qs.length - doneNow - doubtNow;
        const sumEl = $('#topicQSummary');
        if (sumEl) sumEl.textContent = `${doneNow} mastered · ${doubtNow} doubt · ${pendNow} pending`;
        const qTab = $('.tab[data-tab="interview"]');
        if (qTab) qTab.textContent = `Q&A (${doneNow}/${qs.length})`;
      });

      let allOpen = false;
      $('#toggleAllAnswersBtn').onclick = () => {
        allOpen = !allOpen;
        $$('#lessonTabBody details.answer-toggle').forEach(d => {
          d.open = allOpen;
          syncAnswerSummary(d);
        });
        $('#toggleAllAnswersBtn').textContent = allOpen ? 'Collapse all' : 'Expand all';
      };
      $('#drillTopicBtn').onclick = () => {
        setInterviewMode('mock', false);
        nav('interview');
        startMock(t.id);
      };
    } else if (tab === 'notes') {
      const initialHtml = sanitizeNoteHtml(S.notes[t.id] || S.doubts[t.id] || '');
      const defaultTitle = `Study Notes · ${lessonTag}`;
      const savedTitle = (S.noteTitles && typeof S.noteTitles[t.id] === 'string' && S.noteTitles[t.id].trim()) ? S.noteTitles[t.id] : defaultTitle;
      const fontOptsHtml = NOTE_FONT_FAMILIES.map(f =>
        `<option value="${esc(f.key)}"${f.css ? ` style="font-family:${esc(f.css)}"` : ''}>${esc(f.label)}</option>`
      ).join('');
      const sizeOptsHtml = NOTE_FONT_SIZES.map(sz =>
        `<option value="${sz}px"${sz === 14 ? ' selected' : ''}>${sz}</option>`
      ).join('');
      body.innerHTML = `
        <div class="note-shell">
          <div class="note-top">
            <div class="note-title-wrap">
              <span class="note-title-icon" aria-hidden="true">
                <svg class="ico-sm" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><polyline points="14 2 14 8 20 8"/><line x1="16" y1="13" x2="8" y2="13"/><line x1="16" y1="17" x2="8" y2="17"/></svg>
              </span>
              <input type="text" id="noteTitleInput" class="note-title-input" value="${esc(savedTitle)}" placeholder="${esc(defaultTitle)}" maxlength="90" aria-label="Note heading" title="Click to rename this note">
            </div>
            <div style="display:flex;align-items:center;gap:6px">
              <button type="button" class="btn small" id="noteAllNotesBtn" title="Browse and search all saved topic notes">All Notes</button>
              <button type="button" class="btn small" id="noteRemoveImgBtn" hidden>Remove selected image</button>
              <div class="note-share-wrap">
                <button type="button" class="btn small" id="noteShareBtn" aria-expanded="false" title="Share or export note as PDF, Word (.doc), or Markdown">
                  <svg class="ico-sm" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" y1="15" x2="12" y2="3"/></svg>
                  <span>Share / Export</span>
                </button>
                <div class="note-share-pop" id="noteSharePop" role="menu" aria-label="Share and export options" hidden>
                  <button type="button" class="note-ai-item" data-note-export="pdf" role="menuitem">
                    <strong>Export as PDF (.pdf)</strong>
                    <span>Print-ready white document with images &amp; colors</span>
                  </button>
                  <button type="button" class="note-ai-item" data-note-export="doc" role="menuitem">
                    <strong>Export as Word (.doc)</strong>
                    <span>Opens in Microsoft Word / Docs with styles &amp; images</span>
                  </button>
                  <button type="button" class="note-ai-item" data-note-export="md" role="menuitem">
                    <strong>Export as Markdown (.md)</strong>
                    <span>Clean .md file for Notion, Obsidian, or GitHub</span>
                  </button>
                  <button type="button" class="note-ai-item" data-note-export="copy" role="menuitem">
                    <strong>Copy Formatted Text</strong>
                    <span>Paste into Word, Docs, or email keeping formatting</span>
                  </button>
                  <button type="button" class="note-ai-item" data-note-export="share" role="menuitem">
                    <strong>Share Note…</strong>
                    <span>Send via device Share menu or copy quick summary</span>
                  </button>
                </div>
              </div>
              <button type="button" class="btn small" id="noteFocusBtn" title="Expand or collapse editor width">${noteFocusMode ? 'Show sidebar' : 'Expand ⤢'}</button>
            </div>
          </div>

          <div class="note-toolbar" id="noteToolbar" role="toolbar" aria-label="Note formatting tools">
            <div class="note-tool-group" aria-label="History">
              <button type="button" class="note-tool-btn" id="noteUndoBtn" title="Undo (Ctrl+Z)" aria-label="Undo" disabled>
                <svg class="ico-sm" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9 14L4 9l5-5"/><path d="M4 9h10.5a5.5 5.5 0 0 1 5.5 5.5a5.5 5.5 0 0 1-5.5 5.5H11"/></svg>
              </button>
              <button type="button" class="note-tool-btn" id="noteRedoBtn" title="Redo (Ctrl+Y / Ctrl+Shift+Z)" aria-label="Redo" disabled>
                <svg class="ico-sm" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M15 14l5-5-5-5"/><path d="M20 9H9.5A5.5 5.5 0 0 0 4 14.5A5.5 5.5 0 0 0 9.5 20H13"/></svg>
              </button>
            </div>

            <div class="note-tool-group" aria-label="Typography">
              <div class="note-style-wrap">
                <button type="button" class="note-style-btn" id="noteStyleBtn" aria-expanded="false" aria-haspopup="menu" title="Headings & paragraph styles (Ctrl+Alt+0 to 6)">
                  <span id="noteStyleLabel">Normal</span>
                  <svg class="ico-sm" style="width:12px;height:12px;color:var(--muted)" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="6 9 12 15 18 9"/></svg>
                </button>
                <div class="note-style-pop" id="noteStylePop" role="menu" aria-label="Text styles and headings" hidden>
                  <div class="note-style-head"><span>Styles Gallery</span><span>H1 – H6</span></div>
                  ${NOTE_BLOCK_STYLES.map(s => `
                    <button type="button" class="note-style-item${s.tag === 'p' ? ' active' : ''}" data-block-style="${s.tag}" role="menuitem">
                      <span class="note-style-sample is-${s.tag}">${esc(s.label)}</span>
                      ${s.kbd ? `<span class="note-style-kbd">${esc(s.kbd)}</span>` : ''}
                    </button>`).join('')}
                </div>
              </div>
              <span class="note-tool-vsep" aria-hidden="true"></span>
              <select id="noteFontSelect" class="note-tool-select note-font-select" title="Font family" aria-label="Font family">
                ${fontOptsHtml}
              </select>
              <span class="note-tool-vsep" aria-hidden="true"></span>
              <select id="noteSizeSelect" class="note-tool-select note-size-select" title="Font size (px)" aria-label="Font size">
                ${sizeOptsHtml}
              </select>
            </div>

            <div class="note-tool-group" aria-label="Text styling">
              <button type="button" class="note-tool-btn" data-cmd="bold" title="Bold (Ctrl+B)" aria-label="Bold"><b>B</b></button>
              <button type="button" class="note-tool-btn" data-cmd="italic" title="Italic (Ctrl+I)" aria-label="Italic"><i>I</i></button>
              <button type="button" class="note-tool-btn" data-cmd="underline" title="Underline (Ctrl+U)" aria-label="Underline"><u>U</u></button>
              <button type="button" class="note-tool-btn" data-cmd="strike" title="Strikethrough" aria-label="Strikethrough"><s>S</s></button>
              <button type="button" class="note-tool-btn" data-cmd="code" title="Inline command or code" aria-label="Inline code" style="font-family:var(--mono);font-size:11px">&lt;/&gt;</button>
              <span class="note-tool-vsep" aria-hidden="true"></span>
              <div class="note-color-wrap">
                <button type="button" class="note-tool-btn" id="noteTopColorBtn" title="Text color" aria-label="Text color">
                  <span class="note-color-letter"><span>A</span><span class="note-color-bar" id="noteTopColorBar" style="background:var(--accent)"></span></span>
                </button>
                <button type="button" class="note-tool-btn" id="noteTopHlBtn" title="Highlight text" aria-label="Highlight text">
                  <span class="note-color-letter">
                    <svg class="ico-sm" style="width:13px;height:13px" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 20h9"/><path d="M16.5 3.5a2.121 2.121 0 0 1 3 3L7 19l-4 1 1-4L16.5 3.5z"/></svg>
                    <span class="note-color-bar" id="noteTopHlBar" style="background:rgba(250,204,21,.75)"></span>
                  </span>
                </button>
                <div class="note-color-pop" id="noteTopColorPop" hidden></div>
              </div>
              <button type="button" class="note-tool-btn" data-cmd="clear" title="Clear formatting" aria-label="Clear formatting" style="font-size:11px">Tx</button>
            </div>

            <div class="note-tool-group" aria-label="Alignment">
              <button type="button" class="note-tool-btn active" data-cmd="alignLeft" title="Align left" aria-label="Align left">
                <svg class="ico-sm" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><line x1="3" y1="6" x2="21" y2="6"/><line x1="3" y1="10" x2="15" y2="10"/><line x1="3" y1="14" x2="19" y2="14"/><line x1="3" y1="18" x2="13" y2="18"/></svg>
              </button>
              <button type="button" class="note-tool-btn" data-cmd="alignCenter" title="Align center" aria-label="Align center">
                <svg class="ico-sm" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><line x1="3" y1="6" x2="21" y2="6"/><line x1="6" y1="10" x2="18" y2="10"/><line x1="4" y1="14" x2="20" y2="14"/><line x1="7" y1="18" x2="17" y2="18"/></svg>
              </button>
              <button type="button" class="note-tool-btn" data-cmd="alignRight" title="Align right" aria-label="Align right">
                <svg class="ico-sm" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><line x1="3" y1="6" x2="21" y2="6"/><line x1="9" y1="10" x2="21" y2="10"/><line x1="5" y1="14" x2="21" y2="14"/><line x1="11" y1="18" x2="21" y2="18"/></svg>
              </button>
              <button type="button" class="note-tool-btn" data-cmd="alignJustify" title="Justify" aria-label="Justify">
                <svg class="ico-sm" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><line x1="3" y1="6" x2="21" y2="6"/><line x1="3" y1="10" x2="21" y2="10"/><line x1="3" y1="14" x2="21" y2="14"/><line x1="3" y1="18" x2="21" y2="18"/></svg>
              </button>
            </div>

            <div class="note-tool-group" aria-label="Lists and insert">
              <div class="note-split-wrap">
                <button type="button" class="note-tool-btn" id="noteUlBtn" aria-expanded="false" title="Bullet list styles" aria-label="Bullet list styles" style="gap:3px;padding:0 7px">
                  <svg class="ico-sm" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><line x1="9" y1="6" x2="20" y2="6"/><line x1="9" y1="12" x2="20" y2="12"/><line x1="9" y1="18" x2="20" y2="18"/><circle cx="4" cy="6" r="1" fill="currentColor"/><circle cx="4" cy="12" r="1" fill="currentColor"/><circle cx="4" cy="18" r="1" fill="currentColor"/></svg>
                  <span style="font-size:10px;opacity:.7;line-height:1" aria-hidden="true">▾</span>
                </button>
                <div class="note-list-pop" id="noteUlPop" role="menu" aria-label="Bullet library" hidden></div>
              </div>
              <div class="note-split-wrap">
                <button type="button" class="note-tool-btn" id="noteOlBtn" aria-expanded="false" title="Numbered list styles" aria-label="Numbered list styles" style="gap:3px;padding:0 7px">
                  <svg class="ico-sm" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><line x1="10" y1="6" x2="21" y2="6"/><line x1="10" y1="12" x2="21" y2="12"/><line x1="10" y1="18" x2="21" y2="18"/><path d="M4 6h1v4"/><path d="M4 10h2"/><path d="M6 18H4c0-1 2-2 2-3s-1-1.5-2-1"/></svg>
                  <span style="font-size:10px;opacity:.7;line-height:1" aria-hidden="true">▾</span>
                </button>
                <div class="note-list-pop" id="noteOlPop" role="menu" aria-label="Numbering library" hidden></div>
              </div>
              <button type="button" class="note-tool-btn" data-cmd="check" title="Checklist task" aria-label="Insert checklist item">
                <svg class="ico-sm" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="9 11 12 14 22 4"/><path d="M21 12v7a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h11"/></svg>
              </button>
              <span class="note-tool-vsep" aria-hidden="true"></span>
              <button type="button" class="note-tool-btn" id="noteLinkBtn" title="Insert link" aria-label="Insert link">
                <svg class="ico-sm" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10 13a5 5 0 0 0 7.54.54l3-3a5 5 0 0 0-7.07-7.07l-1.72 1.71"/><path d="M14 11a5 5 0 0 0-7.54-.54l-3 3a5 5 0 0 0 7.07 7.07l1.71-1.71"/></svg>
              </button>
              <button type="button" class="note-tool-btn" id="noteImgBtn" title="Insert screenshot or image" aria-label="Insert image">
                <svg class="ico-sm" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="2" ry="2"/><circle cx="8.5" cy="8.5" r="1.5"/><polyline points="21 15 16 10 5 21"/></svg>
              </button>
            </div>

            <div class="note-tool-group is-right" aria-label="AI tools">
              <div class="note-ai-wrap">
                <button type="button" class="note-tool-btn note-ai-btn" id="noteAiPromptBtn" aria-expanded="false" title="Run Gemini AI on your Study Notes">
                  <svg class="ico-sm" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3l1.9 4.6L18.5 9.5l-4.6 1.9L12 16l-1.9-4.6L5.5 9.5l4.6-1.9L12 3z"/><path d="M5 19l.9 2.1L8 22l-2.1.9L5 25l-.9-2.1L2 22l2.1-.9L5 19z" transform="translate(13 -3) scale(.65)"/></svg>
                  <span>AI Prompt</span>
                </button>
                <button type="button" class="note-tool-btn note-ai-key-btn" id="noteAiKeyBtn" title="Configure your Gemini API key (BYOK)" aria-label="Configure Gemini API key">
                  <svg class="ico-sm" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 2l-2 2m-7.61 7.61a5.5 5.5 0 1 1-7.778 7.778 5.5 5.5 0 0 1 7.777-7.777zm0 0L15.5 7.5m0 0l3 3L22 7l-3-3m-3.5 3.5L19 4"/></svg>
                  <span class="note-ai-key-dot" id="noteAiKeyDot" hidden></span>
                </button>
                <div class="note-ai-pop" id="noteAiPop" role="menu" aria-label="AI prompt options" hidden>
                  <button type="button" class="note-ai-item" data-note-ai="gaps" role="menuitem">
                    <strong>Check for Gaps</strong>
                    <span>Compare against lesson objectives &amp; insert missing points</span>
                  </button>
                  <button type="button" class="note-ai-item" data-note-ai="format" role="menuitem">
                    <strong>Clean &amp; Format Notes</strong>
                    <span>Preview cleaner headings &amp; bullets while keeping images</span>
                  </button>
                  <button type="button" class="note-ai-item" data-note-ai="quiz" role="menuitem">
                    <strong>Quiz Me on My Notes</strong>
                    <span>Generate 5 L1 interview questions with answers</span>
                  </button>
                </div>
              </div>
            </div>
            <input type="file" id="noteImgInput" accept="image/*" hidden>
          </div>

          <div class="note-inline-bar" id="noteLinkBar" hidden>
            <input type="url" id="noteLinkUrl" class="field" placeholder="Paste link (https://…)" aria-label="Link URL">
            <input type="text" id="noteLinkText" class="field" placeholder="Link label (optional)" aria-label="Link text">
            <button type="button" class="btn small primary" id="noteLinkInsertBtn">Add link</button>
            <button type="button" class="btn small" id="noteLinkCancelBtn">Cancel</button>
          </div>

          <div class="note-inline-bar" id="noteLinkInspect" hidden>
            <span class="small" style="font-weight:650">Selected link:</span>
            <a id="noteInspectAnchor" href="#" target="_blank" rel="noopener noreferrer" class="small" style="max-width:340px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap"></a>
            <div style="display:flex;gap:6px;margin-left:auto">
              <a id="noteInspectOpenBtn" href="#" target="_blank" rel="noopener noreferrer" class="btn small soft">Open ↗</a>
              <button type="button" class="btn small" id="noteInspectUnlinkBtn">Unlink</button>
            </div>
          </div>

          <div class="note-inline-bar note-offtopic-bar" id="noteOfftopicBar" hidden></div>

          <div class="note-editor" id="noteEditor" contenteditable="true" spellcheck="true" role="textbox" aria-multiline="true" aria-label="Topic ${t.day} rich study notes" data-placeholder="Write key takeaways, paste commands, drop or paste screenshots (Ctrl+V), add helpful links, or track study tasks…"></div>

          <div class="note-foot">
            <span>Tip: Select text for quick styling &amp; highlights, paste screenshots (<b>Ctrl+V</b>), or right-click underlined typos.</span>
            <span id="noteWordCount">0 words</span>
          </div>

          <div class="note-ai-backdrop" id="noteAiModal" role="dialog" aria-modal="true" aria-label="Study Notes AI Assistant" hidden>
            <section class="note-ai-panel" id="noteAiPanel" aria-live="polite"></section>
          </div>

          <div class="note-float-bar" id="noteFloatBar" role="toolbar" aria-label="Inline text formatting" hidden>
            <div class="note-float-row">
              <select id="noteFloatFormatSelect" class="note-tool-select" title="Text style" aria-label="Inline text style">
                <option value="p">Normal</option>
                <option value="h1">H1</option>
                <option value="h2">H2</option>
                <option value="h3">H3</option>
                <option value="h4">H4</option>
                <option value="h5">H5</option>
                <option value="h6">H6</option>
                <option value="blockquote">Quote</option>
                <option value="pre">Code</option>
              </select>
              <select id="noteFloatFontSelect" class="note-tool-select note-font-select" title="Font family" aria-label="Inline font family">
                ${fontOptsHtml}
              </select>
              <select id="noteFloatSizeSelect" class="note-tool-select note-size-select" title="Font size" aria-label="Inline font size">
                ${sizeOptsHtml}
              </select>
              <button type="button" class="note-tool-btn" data-cmd="bold" title="Bold (Ctrl+B)"><b>B</b></button>
              <button type="button" class="note-tool-btn" data-cmd="italic" title="Italic (Ctrl+I)"><i>I</i></button>
              <button type="button" class="note-tool-btn" data-cmd="underline" title="Underline (Ctrl+U)"><u>U</u></button>
              <button type="button" class="note-tool-btn" data-cmd="strike" title="Strikethrough"><s>S</s></button>
              <button type="button" class="note-tool-btn" data-cmd="code" title="Toggle inline command / code" style="font-family:var(--mono);font-size:11px">&lt;/&gt;</button>
              <button type="button" class="note-tool-btn" id="noteFloatColorBtn" title="Text color">
                <span class="note-color-letter"><span>A</span><span class="note-color-bar" style="background:var(--accent)"></span></span>
              </button>
              <button type="button" class="note-tool-btn" id="noteFloatHlBtn" title="Highlighter">
                <span class="note-color-letter">
                  <svg class="ico-sm" style="width:13px;height:13px" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 20h9"/><path d="M16.5 3.5a2.121 2.121 0 0 1 3 3L7 19l-4 1 1-4L16.5 3.5z"/></svg>
                  <span class="note-color-bar" style="background:rgba(250,204,21,.75)"></span>
                </span>
              </button>
              <button type="button" class="note-tool-btn" data-cmd="ul" title="Bullet list">
                <svg class="ico-sm" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><line x1="9" y1="6" x2="20" y2="6"/><line x1="9" y1="12" x2="20" y2="12"/><line x1="9" y1="18" x2="20" y2="18"/><circle cx="4" cy="6" r="1" fill="currentColor"/><circle cx="4" cy="12" r="1" fill="currentColor"/><circle cx="4" cy="18" r="1" fill="currentColor"/></svg>
              </button>
              <span class="note-tool-sep" aria-hidden="true"></span>
              <button type="button" class="note-tool-btn" id="noteFloatLinkBtn" title="Add clickable link">
                <svg class="ico-sm" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10 13a5 5 0 0 0 7.54.54l3-3a5 5 0 0 0-7.07-7.07l-1.72 1.71"/><path d="M14 11a5 5 0 0 0-7.54-.54l-3 3a5 5 0 0 0 7.07 7.07l1.71-1.71"/></svg>
              </button>
              <button type="button" class="note-tool-btn" data-cmd="clear" title="Clear formatting" style="font-size:11px">Tx</button>
            </div>
            <div class="note-swatch-row" id="noteFloatSwatchRow" hidden></div>
            <div class="note-float-link" id="noteFloatLinkRow" hidden>
              <input type="url" id="noteFloatLinkInput" class="field" placeholder="Paste link (https://…)" aria-label="Selection link URL">
              <button type="button" class="btn small accent" id="noteFloatLinkSaveBtn" style="min-height:30px;padding:4px 10px">Link</button>
            </div>
          </div>
        </div>`;

      const editorEl = $('#noteEditor');
      editorEl.innerHTML = initialHtml;
      let savedRange = null;
      let selectedImgEl = null;
      let inspectedLinkEl = null;
      let forceNewStep = false;

      if (!noteHistoryByTopic[t.id] || !Array.isArray(noteHistoryByTopic[t.id].stack) || !noteHistoryByTopic[t.id].stack.length) {
        noteHistoryByTopic[t.id] = { stack: [initialHtml], index: 0, lastPushAt: 0, lastInputAt: 0, lastKind: '' };
      } else {
        const entry = noteHistoryByTopic[t.id];
        entry.index = Math.min(Math.max(0, Number(entry.index) || 0), entry.stack.length - 1);
        if (entry.stack[entry.index] !== initialHtml) {
          entry.stack = entry.stack.slice(0, entry.index + 1);
          entry.stack.push(initialHtml);
          if (entry.stack.length > 40) entry.stack.shift();
          entry.index = entry.stack.length - 1;
        }
      }

      const syncHistoryButtons = () => {
        const entry = noteHistoryByTopic[t.id];
        const uBtn = $('#noteUndoBtn');
        const rBtn = $('#noteRedoBtn');
        if (uBtn) uBtn.disabled = !entry || entry.index <= 0;
        if (rBtn) rBtn.disabled = !entry || entry.index >= entry.stack.length - 1;
      };

      const readCleanEditorHtml = () => {
        editorEl.querySelectorAll('input[type="checkbox"]').forEach(cb => {
          if (cb.checked) cb.setAttribute('checked', 'checked');
          else cb.removeAttribute('checked');
          const taskRow = cb.closest('.note-task');
          if (taskRow) taskRow.classList.toggle('is-checked', cb.checked);
        });
        return sanitizeNoteHtml(editorEl.innerHTML);
      };

      const recordNoteSnapshot = (kind = 'action') => {
        const clean = readCleanEditorHtml();
        const entry = noteHistoryByTopic[t.id];
        if (!entry || clean === entry.stack[entry.index]) {
          syncHistoryButtons();
          return clean;
        }
        const now = Date.now();
        const canCoalesce =
          kind === 'type' &&
          !forceNewStep &&
          entry.lastKind === 'type' &&
          entry.index === entry.stack.length - 1 &&
          (now - (entry.lastInputAt || 0)) < 850 &&
          (now - (entry.lastPushAt || 0)) < 4000;

        if (canCoalesce) {
          entry.stack[entry.index] = clean;
        } else {
          entry.stack = entry.stack.slice(0, entry.index + 1);
          entry.stack.push(clean);
          if (entry.stack.length > 40) entry.stack.shift();
          entry.index = entry.stack.length - 1;
          entry.lastPushAt = now;
        }
        forceNewStep = false;
        entry.lastInputAt = now;
        entry.lastKind = kind;
        persistNoteHistory();
        syncHistoryButtons();
        return clean;
      };

      const refreshNoteMeta = () => {
        const text = editorEl.textContent.replace(/\u200B/g, '').trim();
        const imgCount = editorEl.querySelectorAll('img').length;
        const hasAny = text.length > 0 || imgCount > 0 || editorEl.querySelectorAll('input[type="checkbox"]').length > 0;
        editorEl.setAttribute('data-empty', hasAny ? 'false' : 'true');
        const words = text ? text.split(/\s+/).length : 0;
        const metaParts = [`${words} ${words === 1 ? 'word' : 'words'}`];
        if (imgCount) metaParts.push(`${imgCount} ${imgCount === 1 ? 'image' : 'images'}`);
        const wcEl = $('#noteWordCount');
        if (wcEl) wcEl.textContent = metaParts.join(' · ');
      };

      const titleInputEl = $('#noteTitleInput');
      if (titleInputEl) {
        titleInputEl.addEventListener('input', () => {
          const val = titleInputEl.value.trim();
          S.noteTitles = S.noteTitles || {};
          if (val && val !== defaultTitle) S.noteTitles[t.id] = titleInputEl.value.slice(0, 90);
          else delete S.noteTitles[t.id];
          save(true, true);
          clearTimeout(noteSaveTimer);
          flushPendingNotes = () => saveNotesNow('action', true);
          noteSaveTimer = setTimeout(() => saveNotesNow('action', true), 450);
          const noteTab = $('.tab[data-tab="notes"]');
          if (noteTab) noteTab.textContent = `Notes${(hasNoteContent(S.notes[t.id]) || Boolean(S.noteTitles[t.id])) ? ' •' : ''}`;
        });
        titleInputEl.addEventListener('keydown', e => {
          if (e.key === 'Enter') { e.preventDefault(); editorEl.focus(); }
        });
      }

      const saveNotesNow = (histKind = 'type', syncCloud = true) => {
        clearTimeout(noteSaveTimer);
        noteSaveTimer = null;
        flushPendingNotes = null;
        if (!editorEl) return;
        const clean = recordNoteSnapshot(histKind);
        if (hasNoteContent(clean)) S.notes[t.id] = clean;
        else delete S.notes[t.id];
        if (S.doubts && S.doubts[t.id]) delete S.doubts[t.id];
        save(true, !syncCloud);
        const noteTab = $('.tab[data-tab="notes"]');
        if (noteTab) noteTab.textContent = `Notes${(hasNoteContent(S.notes[t.id]) || Boolean(S.noteTitles?.[t.id])) ? ' •' : ''}`;
      };

      const queueNoteSave = (histKind = 'action') => {
        const clean = recordNoteSnapshot(histKind === 'type' ? 'type' : histKind);
        if (hasNoteContent(clean)) S.notes[t.id] = clean;
        else delete S.notes[t.id];
        if (S.doubts && S.doubts[t.id]) delete S.doubts[t.id];
        // Write to localStorage immediately so a sudden browser refresh never loses edits
        save(true, true);
        refreshNoteMeta();
        clearTimeout(noteSaveTimer);
        flushPendingNotes = () => saveNotesNow(histKind, true);
        noteSaveTimer = setTimeout(() => saveNotesNow(histKind, true), 450);
      };

      const applyHistoryStep = delta => {
        const entry = noteHistoryByTopic[t.id];
        if (!entry) return;
        const nextIdx = entry.index + delta;
        if (nextIdx < 0 || nextIdx >= entry.stack.length) return;
        clearTimeout(noteSaveTimer);
        noteSaveTimer = null;
        flushPendingNotes = null;
        entry.index = nextIdx;
        entry.lastKind = 'undo';
        forceNewStep = true;
        const restored = entry.stack[nextIdx] || '';
        editorEl.innerHTML = restored;
        selectedImgEl = null;
        inspectedLinkEl = null;
        $('#noteRemoveImgBtn').hidden = true;
        $('#noteLinkInspect').hidden = true;
        $('#noteLinkBar').hidden = true;
        refreshNoteMeta();
        syncHistoryButtons();
        persistNoteHistory();
        if (hasNoteContent(restored)) S.notes[t.id] = restored;
        else delete S.notes[t.id];
        save();
        const noteTab = $('.tab[data-tab="notes"]');
        if (noteTab) noteTab.textContent = `Notes${(hasNoteContent(S.notes[t.id]) || Boolean(S.noteTitles?.[t.id])) ? ' •' : ''}`;
        editorEl.focus();
        try {
          const range = document.createRange();
          range.selectNodeContents(editorEl);
          range.collapse(false);
          const sel = window.getSelection();
          sel.removeAllRanges();
          sel.addRange(range);
          savedRange = range.cloneRange();
        } catch {}
      };

      const saveSelection = () => {
        const sel = window.getSelection();
        if (sel && sel.rangeCount > 0 && editorEl.contains(sel.anchorNode)) {
          savedRange = sel.getRangeAt(0).cloneRange();
        }
      };

      const restoreSelection = () => {
        const prevY = window.scrollY;
        const prevX = window.scrollX;
        const sel = window.getSelection();
        const hasLiveInEditor = Boolean(sel && sel.rangeCount > 0 && editorEl.contains(sel.anchorNode));
        if (hasLiveInEditor) {
          savedRange = sel.getRangeAt(0).cloneRange();
        }
        try { editorEl.focus({ preventScroll: true }); }
        catch { editorEl.focus(); }
        if (!hasLiveInEditor && savedRange && editorEl.contains(savedRange.commonAncestorContainer)) {
          const s2 = window.getSelection();
          s2.removeAllRanges();
          s2.addRange(savedRange);
        }
        if (Math.abs(window.scrollY - prevY) > 2) window.scrollTo(prevX, prevY);
      };

      const insertNodeAtCursor = node => {
        restoreSelection();
        const sel = window.getSelection();
        let range = sel && sel.rangeCount ? sel.getRangeAt(0) : null;
        if (!range || !editorEl.contains(range.commonAncestorContainer)) {
          range = document.createRange();
          range.selectNodeContents(editorEl);
          range.collapse(false);
        }
        range.deleteContents();
        range.insertNode(node);
        range.setStartAfter(node);
        range.collapse(true);
        sel.removeAllRanges();
        sel.addRange(range);
        saveSelection();
      };

      const insertImageFile = async file => {
        try {
          const dataUrl = await compressImageToDataUrl(file);
          const img = document.createElement('img');
          img.src = dataUrl;
          img.alt = file.name ? file.name.slice(0, 80) : 'Study screenshot';
          img.draggable = false;
          const wrap = document.createElement('p');
          wrap.appendChild(img);
          insertNodeAtCursor(wrap);
          queueNoteSave();
          toast('Image added to notes.');
        } catch (err) {
          toast(err?.message || 'Could not insert image.');
        }
      };

      refreshNoteMeta();
      syncHistoryButtons();

      const clearSelectedImage = () => {
        editorEl.querySelectorAll('img.selected').forEach(x => x.classList.remove('selected'));
        selectedImgEl = null;
        if ($('#noteRemoveImgBtn')) $('#noteRemoveImgBtn').hidden = true;
      };

      const selectImageEl = img => {
        if (!img || !editorEl.contains(img)) { clearSelectedImage(); return; }
        editorEl.querySelectorAll('img.selected').forEach(x => x.classList.remove('selected'));
        selectedImgEl = img;
        selectedImgEl.draggable = false;
        selectedImgEl.classList.add('selected');
        if (typeof hideFloatBar === 'function') hideFloatBar();
        try { window.getSelection()?.removeAllRanges(); } catch {}
        try { editorEl.focus({ preventScroll: true }); } catch { editorEl.focus(); }
        if ($('#noteRemoveImgBtn')) $('#noteRemoveImgBtn').hidden = false;
        if (typeof syncFormatState === 'function') syncFormatState();
      };

      editorEl.addEventListener('dragstart', e => {
        if (e.target.closest('img')) e.preventDefault();
      });

      // Special containers where browsers trap the caret on Enter or clicks below the last block
      const SPECIAL_BLOCK_SEL = 'blockquote,pre,.note-offtopic-mark,table';
      const TRAILING_ESCAPE_SEL = 'blockquote,pre,.note-offtopic-mark,table,ul,ol,hr';

      const getTopLevelBlock = el => {
        if (!el || !editorEl.contains(el) || el === editorEl) return null;
        let cur = el;
        while (cur && cur.parentElement && cur.parentElement !== editorEl) cur = cur.parentElement;
        return (cur && cur.parentElement === editorEl && cur.nodeType === 1) ? cur : null;
      };

      const isEmptyPara = node => {
        if (!node || node.nodeType !== 1 || node.tagName !== 'P') return false;
        if (node.querySelector('img,input,table,hr,pre,blockquote')) return false;
        return !node.textContent.replace(/\u200B/g, '').trim();
      };

      const getLastMeaningfulChild = () => {
        let node = editorEl.lastChild;
        while (node) {
          if (node.nodeType === 3 && !node.textContent.replace(/\u200B/g, '').trim()) {
            node = node.previousSibling;
            continue;
          }
          return node;
        }
        return null;
      };

      const placeCaretStart = el => {
        const sel = window.getSelection();
        if (!sel || !el) return;
        const nr = document.createRange();
        nr.setStart(el, 0);
        nr.collapse(true);
        sel.removeAllRanges();
        sel.addRange(nr);
        saveSelection();
        syncFormatState();
      };

      const exitBlockToParagraph = (blockEl, { trimTrailingBlank = false, recordSave = true } = {}) => {
        const top = getTopLevelBlock(blockEl);
        if (!top) return false;
        if (trimTrailingBlank && top.tagName === 'BLOCKQUOTE') {
          const last = top.lastElementChild;
          if (last && (last.tagName === 'P' || last.tagName === 'DIV') && !last.querySelector('img,input') && !last.textContent.replace(/\u200B/g, '').trim()) {
            last.remove();
          }
          // If the entire quote block is empty (e.g. pressing Enter twice split out an empty quote), convert it to Normal <p>
          if (!top.querySelector('img,input') && !top.textContent.replace(/\u200B/g, '').trim()) {
            const p = document.createElement('p');
            p.innerHTML = '<br>';
            top.replaceWith(p);
            editorEl.focus();
            placeCaretStart(p);
            if (recordSave) queueNoteSave('action');
            return true;
          }
        } else if (trimTrailingBlank && top.tagName === 'PRE') {
          const raw = top.textContent || '';
          if (/\n$/.test(raw)) top.textContent = raw.replace(/\n$/, '');
        }
        let targetP = top.nextElementSibling;
        if (!isEmptyPara(targetP)) {
          targetP = document.createElement('p');
          targetP.innerHTML = '<br>';
          top.after(targetP);
        }
        editorEl.focus();
        placeCaretStart(targetP);
        if (recordSave) queueNoteSave('action');
        return true;
      };

      const ensureTrailingEscapePara = () => {
        const last = getLastMeaningfulChild();
        if (!last || last.nodeType !== 1) return;
        if (last.matches(TRAILING_ESCAPE_SEL) || (last.querySelector && last.querySelector('.note-offtopic-mark') && !isEmptyPara(last))) {
          const p = document.createElement('p');
          p.innerHTML = '<br>';
          editorEl.appendChild(p);
        }
      };

      editorEl.addEventListener('mousedown', e => {
        const img = e.target.closest('img');
        if (img && editorEl.contains(img)) {
          e.preventDefault();
          selectImageEl(img);
          return;
        }
        if (selectedImgEl) clearSelectedImage();

        // When clicking empty whitespace strictly below the last block, focus or create a normal paragraph outside it
        if (e.target === editorEl && e.button === 0) {
          const last = getLastMeaningfulChild();
          if (last && last.nodeType === 1) {
            const lastRect = last.getBoundingClientRect();
            const isSpecialLast = last.matches(SPECIAL_BLOCK_SEL) || last.matches('ul,ol,hr,h1,h2,h3,h4,h5,h6');
            if (e.clientY > lastRect.bottom) {
              e.preventDefault();
              if (isEmptyPara(last)) {
                editorEl.focus();
                placeCaretStart(last);
              } else if (isSpecialLast || !isEmptyPara(last)) {
                exitBlockToParagraph(last, { recordSave: false });
              }
            }
          }
        }
      });

      editorEl.addEventListener('keydown', e => {
        if (selectedImgEl && editorEl.contains(selectedImgEl) && (e.key === 'Backspace' || e.key === 'Delete')) {
          e.preventDefault();
          e.stopPropagation();
          removeSelectedImage();
          return;
        }
        if ((e.ctrlKey || e.metaKey) && e.altKey) {
          const digit = e.key;
          if (/^[0-6]$/.test(digit)) {
            e.preventDefault();
            applyBlockStyle(digit === '0' ? 'p' : `h${digit}`, false);
            return;
          }
        }
        if ((e.ctrlKey || e.metaKey) && !e.altKey) {
          const k = e.key.toLowerCase();
          if (k === 'z') {
            e.preventDefault();
            applyHistoryStep(e.shiftKey ? 1 : -1);
            return;
          }
          if (k === 'y') {
            e.preventDefault();
            applyHistoryStep(1);
            return;
          }
          // Ctrl/Cmd+Enter always exits the active special block into a fresh Normal paragraph below
          if (e.key === 'Enter') {
            const sel = window.getSelection();
            const aEl = sel?.anchorNode ? (sel.anchorNode.nodeType === 1 ? sel.anchorNode : sel.anchorNode.parentElement) : null;
            const special = aEl?.closest(`${SPECIAL_BLOCK_SEL},h1,h2,h3,h4,h5,h6`);
            if (special && editorEl.contains(special)) {
              e.preventDefault();
              forceNewStep = true;
              exitBlockToParagraph(special, { recordSave: true });
              return;
            }
          }
        } else if (e.key === 'Enter' && !e.shiftKey) {
          forceNewStep = true;
          const sel = window.getSelection();
          if (sel && sel.rangeCount && sel.isCollapsed) {
            const aEl = sel.anchorNode.nodeType === 1 ? sel.anchorNode : sel.anchorNode.parentElement;

            // Escape Quote, Code, or Off-topic blocks cleanly into a normal paragraph outside the block
            const curSpecial = aEl?.closest(SPECIAL_BLOCK_SEL);
            if (curSpecial && editorEl.contains(curSpecial) && curSpecial.tagName !== 'TABLE') {
              const tailRange = document.createRange();
              tailRange.selectNodeContents(curSpecial);
              tailRange.setStart(sel.anchorNode, sel.anchorOffset);
              const atEnd = !tailRange.toString().replace(/\u200B/g, '').trim();

              if (curSpecial.classList.contains('note-offtopic-mark') && atEnd) {
                e.preventDefault();
                exitBlockToParagraph(curSpecial, { recordSave: true });
                return;
              }
              if (curSpecial.tagName === 'BLOCKQUOTE') {
                const lineBlock = aEl.closest('p,div,li');
                const lineEmpty = (lineBlock && curSpecial.contains(lineBlock) && lineBlock !== curSpecial)
                  ? !lineBlock.textContent.replace(/\u200B/g, '').trim()
                  : !curSpecial.textContent.replace(/\u200B/g, '').trim();
                if (lineEmpty && atEnd) {
                  e.preventDefault();
                  exitBlockToParagraph(curSpecial, { trimTrailingBlank: true, recordSave: true });
                  return;
                }
              }
              if (curSpecial.tagName === 'PRE' && atEnd) {
                const headRange = document.createRange();
                headRange.selectNodeContents(curSpecial);
                headRange.setEnd(sel.anchorNode, sel.anchorOffset);
                const beforeTxt = headRange.toString().replace(/\u200B/g, '');
                if (/\n$/.test(beforeTxt) || !beforeTxt.trim()) {
                  e.preventDefault();
                  exitBlockToParagraph(curSpecial, { trimTrailingBlank: true, recordSave: true });
                  return;
                }
              }
            }

            // Match Microsoft Word behavior: pressing Enter at the end of a heading starts a Normal paragraph
            const curHeading = aEl?.closest('h1,h2,h3,h4,h5,h6');
            if (curHeading && editorEl.contains(curHeading)) {
              const tailRange = document.createRange();
              tailRange.selectNodeContents(curHeading);
              tailRange.setStart(sel.anchorNode, sel.anchorOffset);
              if (!tailRange.toString().replace(/\u200B/g, '').trim()) {
                e.preventDefault();
                exitBlockToParagraph(curHeading, { recordSave: true });
                return;
              }
            }
          }
        } else if (e.key === 'ArrowDown' && !e.shiftKey && !e.ctrlKey && !e.metaKey && !e.altKey) {
          // Allow ArrowDown at the end of the last block to step smoothly into a fresh normal line outside it
          const sel = window.getSelection();
          if (sel && sel.rangeCount && sel.isCollapsed) {
            const aEl = sel.anchorNode.nodeType === 1 ? sel.anchorNode : sel.anchorNode.parentElement;
            const curSpecial = aEl?.closest(SPECIAL_BLOCK_SEL);
            if (curSpecial && editorEl.contains(curSpecial)) {
              const top = getTopLevelBlock(curSpecial);
              const last = getLastMeaningfulChild();
              const tailRange = document.createRange();
              tailRange.selectNodeContents(curSpecial);
              tailRange.setStart(sel.anchorNode, sel.anchorOffset);
              const tailTxt = tailRange.toString().replace(/\u200B/g, '');
              if (top === last && !tailTxt.includes('\n') && !tailTxt.trim()) {
                e.preventDefault();
                exitBlockToParagraph(top, { recordSave: false });
                return;
              }
            }
          }
        } else if (e.key === 'Enter') {
          forceNewStep = true;
        }
      });
      editorEl.addEventListener('beforeinput', e => {
        if (selectedImgEl && editorEl.contains(selectedImgEl) && (e.inputType || '').startsWith('deleteContent')) {
          e.preventDefault();
          removeSelectedImage();
        }
      });
      editorEl.addEventListener('input', e => {
        const it = e.inputType || '';
        const kind = (it.startsWith('insertText') || it.startsWith('deleteContent')) ? 'type' : 'action';
        queueNoteSave(kind);
      });
      editorEl.addEventListener('keyup', saveSelection);
      editorEl.addEventListener('mouseup', saveSelection);
      editorEl.addEventListener('change', e => {
        if (e.target.matches('input[type="checkbox"]')) queueNoteSave('action');
      });

      editorEl.addEventListener('click', e => {
        const img = e.target.closest('img');
        if (img && editorEl.contains(img)) {
          selectImageEl(img);
        } else {
          clearSelectedImage();
        }

        const link = e.target.closest('a');
        if (link && editorEl.contains(link)) {
          e.preventDefault();
          inspectedLinkEl = link;
          const href = sanitizeNoteUrl(link.getAttribute('href'), false);
          if (e.ctrlKey || e.metaKey) {
            if (href) window.open(href, '_blank', 'noopener,noreferrer');
            return;
          }
          if (href) {
            $('#noteInspectAnchor').href = href;
            $('#noteInspectAnchor').textContent = href;
            $('#noteInspectOpenBtn').href = href;
            $('#noteLinkBar').hidden = true;
            $('#noteLinkInspect').hidden = false;
          }
        } else {
          inspectedLinkEl = null;
          $('#noteLinkInspect').hidden = true;
        }
      });

      editorEl.addEventListener('paste', async e => {
        const items = [...(e.clipboardData?.items || [])];
        const imgItem = items.find(it => it.type && it.type.startsWith('image/'));
        if (imgItem) {
          e.preventDefault();
          const file = imgItem.getAsFile();
          if (file) await insertImageFile(file);
          return;
        }
        // Keep a blank normal paragraph below pasted special blocks so clicking below never traps the cursor
        setTimeout(() => {
          ensureTrailingEscapePara();
          queueNoteSave('action');
        }, 0);
      });

      editorEl.addEventListener('dragover', e => {
        if ([...(e.dataTransfer?.types || [])].includes('Files')) {
          e.preventDefault();
          editorEl.classList.add('is-dragover');
        }
      });
      editorEl.addEventListener('dragleave', () => editorEl.classList.remove('is-dragover'));
      editorEl.addEventListener('drop', async e => {
        editorEl.classList.remove('is-dragover');
        const files = [...(e.dataTransfer?.files || [])].filter(f => f.type.startsWith('image/'));
        if (files.length) {
          e.preventDefault();
          for (const f of files.slice(0, 3)) await insertImageFile(f);
        }
      });

      const floatBar = $('#noteFloatBar');
      const floatLinkRow = $('#noteFloatLinkRow');
      const floatLinkInput = $('#noteFloatLinkInput');
      const floatSwatchRow = $('#noteFloatSwatchRow');
      const topColorPop = $('#noteTopColorPop');
      let topColorMode = '';
      let floatColorMode = '';

      const renderSwatchButtons = (host, kind, keepFloat) => {
        const isHl = kind === 'hl';
        let activeHex = isHl ? '#facc15' : '#e8683e';
        let activeAlpha = 0.42;
        let hsv = hexToHsv(activeHex);

        const toApplyVal = () => (isHl ? hexToRgbaColor(activeHex, activeAlpha) : activeHex);
        const closeHost = () => {
          host.hidden = true;
          if (keepFloat) floatColorMode = '';
          else topColorMode = '';
        };

        const renderFavoritesSection = () => {
          const favWrap = host.querySelector('[data-color-favs]');
          if (!favWrap) return;
          const favs = loadFavColors()[kind] || [];
          if (!favs.length) {
            favWrap.innerHTML = '<span class="small" style="font-size:11px">Save any custom shade below with ★ Favorite.</span>';
            return;
          }
          favWrap.innerHTML = favs.map((col, idx) => `
            <span class="note-fav-item">
              <button type="button" class="note-fav-chip" data-fav-val="${esc(col)}" title="Apply ${esc(col)}" style="background:${esc(col)}"></button>
              <button type="button" class="note-fav-del" data-fav-del="${idx}" title="Remove favorite" aria-label="Remove favorite color">×</button>
            </span>`).join('');
          favWrap.querySelectorAll('[data-fav-val]').forEach(btn => {
            btn.onmousedown = e => e.preventDefault();
            btn.onclick = () => {
              applyColorFormat(kind, btn.dataset.favVal, keepFloat);
              closeHost();
            };
          });
          favWrap.querySelectorAll('[data-fav-del]').forEach(delBtn => {
            delBtn.onmousedown = e => e.preventDefault();
            delBtn.onclick = e => {
              e.stopPropagation();
              const store = loadFavColors();
              const list = store[kind] || [];
              list.splice(Number(delBtn.dataset.favDel), 1);
              store[kind] = list;
              saveFavColors(store);
              renderFavoritesSection();
            };
          });
        };

        const themeColsHtml = WORD_THEME_COLUMNS.map(col => `
          <div class="note-shade-col">
            ${col.map(hex => {
              const applyVal = isHl ? hexToRgbaColor(hex, activeAlpha) : hex;
              return `<button type="button" class="note-shade-cell" data-swatch-val="${esc(applyVal)}" data-swatch-hex="${esc(hex)}" title="${esc(hex)}" style="background:${esc(isHl ? hexToRgbaColor(hex, 0.72) : hex)}"></button>`;
            }).join('')}
          </div>`).join('');

        const stdHtml = WORD_STD_COLORS.map(([hex, label]) => {
          const applyVal = isHl ? hexToRgbaColor(hex, activeAlpha) : hex;
          return `<button type="button" class="note-shade-cell" data-swatch-val="${esc(applyVal)}" data-swatch-hex="${esc(hex)}" title="${esc(label)} (${esc(hex)})" style="background:${esc(isHl ? hexToRgbaColor(hex, 0.72) : hex)}"></button>`;
        }).join('');

        host.innerHTML = `
          <div class="note-color-head">
            <span>${isHl ? 'Highlighter & Shades' : 'Text Color & Shades'}</span>
            <button type="button" class="btn small" data-swatch-val="" style="min-height:24px;padding:2px 8px;font-size:11px">${isHl ? 'No Highlight' : 'Automatic'}</button>
          </div>
          <div>
            <div class="note-color-sec-label"><span>Theme Colors &amp; Shades</span></div>
            <div class="note-shade-cols">${themeColsHtml}</div>
          </div>
          <div>
            <div class="note-color-sec-label"><span>Standard Colors</span></div>
            <div class="note-std-grid">${stdHtml}</div>
          </div>
          <div>
            <div class="note-color-sec-label"><span>My Favorite Colors</span></div>
            <div class="note-fav-row" data-color-favs></div>
          </div>
          <div class="note-custom-studio">
            <div class="note-color-sec-label" style="margin-bottom:0"><span>Create Personal Shade</span></div>
            <div class="note-sv-box" data-sv-box style="background:hsl(${Math.round(hsv.h)},100%,50%)">
              <div class="note-sv-white"></div>
              <div class="note-sv-black"></div>
              <div class="note-sv-thumb" data-sv-thumb style="left:${Math.round(hsv.s * 100)}%;top:${Math.round((1 - hsv.v) * 100)}%"></div>
            </div>
            <input type="range" class="note-hue-slider" data-hue-slider min="0" max="360" value="${Math.round(hsv.h)}" aria-label="Hue slider">
            ${isHl ? `
              <div class="note-alpha-row">
                <span>Tint</span>
                <input type="range" class="note-alpha-slider" data-alpha-slider min="20" max="75" value="${Math.round(activeAlpha * 100)}" aria-label="Highlight strength">
                <span data-alpha-val>${Math.round(activeAlpha * 100)}%</span>
              </div>` : ''}
            <div class="note-studio-controls">
              <span class="note-studio-preview" data-studio-preview style="background:${esc(toApplyVal())}"></span>
              <input type="text" class="note-hex-input" data-hex-input value="${esc(activeHex.toUpperCase())}" maxlength="7" aria-label="Hex color code" title="Enter hex color (#RRGGBB)">
              <button type="button" class="btn small soft" data-fav-save title="Save to My Favorite Colors" style="min-height:26px;padding:2px 8px;font-size:11px">★ Favorite</button>
              <button type="button" class="btn small accent" data-studio-apply style="min-height:26px;padding:2px 9px;font-size:11px;margin-left:auto">Apply</button>
            </div>
          </div>`;

        const svBox = host.querySelector('[data-sv-box]');
        const svThumb = host.querySelector('[data-sv-thumb]');
        const hueSlider = host.querySelector('[data-hue-slider]');
        const alphaSlider = host.querySelector('[data-alpha-slider]');
        const alphaLbl = host.querySelector('[data-alpha-val]');
        const previewEl = host.querySelector('[data-studio-preview]');
        const hexInput = host.querySelector('[data-hex-input]');

        const syncStudioUi = (updateHex = true) => {
          activeHex = hsvToHex(hsv.h, hsv.s, hsv.v);
          if (svBox) svBox.style.background = `hsl(${Math.round(hsv.h)},100%,50%)`;
          if (svThumb) {
            svThumb.style.left = `${Math.round(hsv.s * 100)}%`;
            svThumb.style.top = `${Math.round((1 - hsv.v) * 100)}%`;
          }
          if (previewEl) previewEl.style.background = toApplyVal();
          if (updateHex && hexInput && document.activeElement !== hexInput) {
            hexInput.value = activeHex.toUpperCase();
          }
        };

        const updateSvFromPointer = e => {
          if (!svBox) return;
          const r = svBox.getBoundingClientRect();
          if (!r.width || !r.height) return;
          hsv.s = Math.min(1, Math.max(0, (e.clientX - r.left) / r.width));
          hsv.v = 1 - Math.min(1, Math.max(0, (e.clientY - r.top) / r.height));
          syncStudioUi(true);
        };

        if (svBox) {
          svBox.addEventListener('pointerdown', e => {
            e.preventDefault();
            svBox.setPointerCapture?.(e.pointerId);
            updateSvFromPointer(e);
            const onMove = ev => updateSvFromPointer(ev);
            const onUp = () => {
              svBox.removeEventListener('pointermove', onMove);
              svBox.removeEventListener('pointerup', onUp);
              svBox.removeEventListener('pointercancel', onUp);
            };
            svBox.addEventListener('pointermove', onMove);
            svBox.addEventListener('pointerup', onUp);
            svBox.addEventListener('pointercancel', onUp);
          });
        }

        if (hueSlider) {
          hueSlider.addEventListener('input', () => {
            hsv.h = Number(hueSlider.value) || 0;
            syncStudioUi(true);
          });
        }

        if (alphaSlider) {
          alphaSlider.addEventListener('input', () => {
            activeAlpha = (Number(alphaSlider.value) || 42) / 100;
            if (alphaLbl) alphaLbl.textContent = `${Math.round(activeAlpha * 100)}%`;
            if (previewEl) previewEl.style.background = toApplyVal();
          });
        }

        if (hexInput) {
          hexInput.addEventListener('input', () => {
            let v = hexInput.value.trim();
            if (!v.startsWith('#')) v = '#' + v;
            if (/^#[0-9a-f]{6}$/i.test(v)) {
              activeHex = v.toLowerCase();
              hsv = hexToHsv(activeHex);
              if (hueSlider) hueSlider.value = Math.round(hsv.h);
              syncStudioUi(false);
            }
          });
          hexInput.addEventListener('keydown', e => {
            if (e.key === 'Enter') {
              e.preventDefault();
              applyColorFormat(kind, toApplyVal(), keepFloat);
              closeHost();
            }
          });
        }

        host.querySelectorAll('[data-swatch-val]').forEach(btn => {
          btn.onmousedown = e => e.preventDefault();
          btn.onclick = () => {
            const rawVal = btn.dataset.swatchVal;
            const hexAttr = btn.dataset.swatchHex;
            const valToUse = (isHl && hexAttr) ? hexToRgbaColor(hexAttr, activeAlpha) : rawVal;
            applyColorFormat(kind, valToUse, keepFloat);
            closeHost();
          };
        });

        host.querySelector('[data-fav-save]')?.addEventListener('mousedown', e => e.preventDefault());
        host.querySelector('[data-fav-save]')?.addEventListener('click', () => {
          const val = toApplyVal();
          const store = loadFavColors();
          const list = store[kind] || [];
          if (!list.includes(val)) {
            list.unshift(val);
            store[kind] = list.slice(0, 16);
            saveFavColors(store);
          }
          renderFavoritesSection();
          applyColorFormat(kind, val, keepFloat);
          toast('Saved to My Favorite Colors & applied.');
        });

        host.querySelector('[data-studio-apply]')?.addEventListener('mousedown', e => e.preventDefault());
        host.querySelector('[data-studio-apply]')?.addEventListener('click', () => {
          applyColorFormat(kind, toApplyVal(), keepFloat);
          closeHost();
        });

        renderFavoritesSection();
      };

      const applyColorFormat = (kind, colorVal, keepFloat = false) => {
        const prevY = window.scrollY;
        const prevX = window.scrollX;
        restoreSelection();
        const sel = window.getSelection();
        if (kind === 'fore') {
          try {
            try { document.execCommand('styleWithCSS', false, true); } catch {}
            if (!colorVal) {
              const anchorEl = sel?.anchorNode ? (sel.anchorNode.nodeType === 1 ? sel.anchorNode : sel.anchorNode.parentElement) : null;
              const colored = anchorEl?.closest('span[style*="color"],font[color]');
              if (colored && editorEl.contains(colored) && !sel.toString()) {
                colored.style.color = '';
              } else {
                document.execCommand('foreColor', false, 'inherit');
                editorEl.querySelectorAll('span[style*="color: inherit"],span[style*="color:inherit"]').forEach(sp => { sp.style.color = ''; });
              }
              if ($('#noteTopColorBar')) $('#noteTopColorBar').style.background = 'var(--accent)';
            } else {
              document.execCommand('foreColor', false, colorVal);
              if ($('#noteTopColorBar')) $('#noteTopColorBar').style.background = colorVal;
            }
          } finally {
            // NOTE: Always reset styleWithCSS back to false so execCommand('fontSize') produces predictable markup
            try { document.execCommand('styleWithCSS', false, false); } catch {}
          }
        } else {
          try {
            if (!colorVal) {
              const anchorEl = sel?.anchorNode ? (sel.anchorNode.nodeType === 1 ? sel.anchorNode : sel.anchorNode.parentElement) : null;
              const mk = anchorEl?.closest('mark,span[style*="background"]');
              if (mk && editorEl.contains(mk)) {
                mk.style.backgroundColor = '';
                if (mk.tagName === 'MARK' && !mk.getAttribute('style')) {
                  const frag = document.createDocumentFragment();
                  while (mk.firstChild) frag.appendChild(mk.firstChild);
                  mk.replaceWith(frag);
                }
              } else {
                try { document.execCommand('styleWithCSS', false, true); } catch {}
                document.execCommand('hiliteColor', false, 'transparent');
              }
              if ($('#noteTopHlBar')) $('#noteTopHlBar').style.background = 'rgba(250,204,21,.42)';
            } else {
              const range = sel && sel.rangeCount ? sel.getRangeAt(0) : null;
              const sameBlock = range && !range.collapsed &&
                range.startContainer.parentElement?.closest('p,h1,h2,h3,h4,li,blockquote') ===
                range.endContainer.parentElement?.closest('p,h1,h2,h3,h4,li,blockquote');
              if (sameBlock && editorEl.contains(range.commonAncestorContainer)) {
                const mk = document.createElement('mark');
                mk.style.backgroundColor = colorVal;
                mk.appendChild(range.extractContents());
                range.insertNode(mk);
                const nr = document.createRange();
                nr.selectNodeContents(mk);
                sel.removeAllRanges();
                sel.addRange(nr);
              } else {
                try { document.execCommand('styleWithCSS', false, true); } catch {}
                document.execCommand('hiliteColor', false, colorVal);
              }
              if ($('#noteTopHlBar')) $('#noteTopHlBar').style.background = colorVal;
            }
          } finally {
            try { document.execCommand('styleWithCSS', false, false); } catch {}
          }
        }
        saveSelection();
        if (Math.abs(window.scrollY - prevY) > 2) window.scrollTo(prevX, prevY);
        syncFormatState();
        if (keepFloat) requestAnimationFrame(positionFloatBar);
        queueNoteSave('action');
      };

      const HEADING_DEFAULT_SIZES = { h1: '28px', h2: '22px', h3: '18px', h4: '16px', h5: '14px', h6: '12px', p: '14px' };

      const applyBlockStyle = (tag, keepFloat = false) => {
        const prevY = window.scrollY;
        const prevX = window.scrollX;
        restoreSelection();
        const allowed = ['p', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'blockquote', 'pre'];
        const safeTag = allowed.includes(tag) ? tag : 'p';
        document.execCommand('formatBlock', false, safeTag);
        // Clear old inline font-size/font-family overrides inside the promoted heading so Word-style presets always show distinctly
        const sel = window.getSelection();
        const aEl = sel?.anchorNode ? (sel.anchorNode.nodeType === 1 ? sel.anchorNode : sel.anchorNode.parentElement) : null;
        const targetBlock = aEl?.closest('h1,h2,h3,h4,h5,h6,blockquote,pre,p');
        if (targetBlock && editorEl.contains(targetBlock) && /^H[1-6]$/.test(targetBlock.tagName)) {
          targetBlock.querySelectorAll('span[style*="font-size"], span[style*="font-family"]').forEach(sp => {
            sp.style.fontSize = '';
            sp.style.fontFamily = '';
            if (!sp.getAttribute('style') || !sp.getAttribute('style').trim()) {
              const frag = document.createDocumentFragment();
              while (sp.firstChild) frag.appendChild(sp.firstChild);
              sp.replaceWith(frag);
            }
          });
        }
        saveSelection();
        if (Math.abs(window.scrollY - prevY) > 2) window.scrollTo(prevX, prevY);
        syncFormatState();
        if (keepFloat) requestAnimationFrame(positionFloatBar);
        queueNoteSave('action');
      };

      const selectInsideSpans = (sel, spans) => {
        const list = (spans || []).filter(el => el && editorEl.contains(el));
        if (!sel || !list.length) return;
        const nr = document.createRange();
        nr.setStart(list[0], 0);
        nr.setEnd(list[list.length - 1], list[list.length - 1].childNodes.length);
        sel.removeAllRanges();
        sel.addRange(nr);
      };

      const applyFontFamily = (fontKey, keepFloat = false) => {
        const prevY = window.scrollY;
        const prevX = window.scrollX;
        restoreSelection();
        const entry = NOTE_FONT_FAMILIES.find(f => f.key === fontKey) || NOTE_FONT_FAMILIES[0];
        const sel = window.getSelection();
        const range = sel && sel.rangeCount ? sel.getRangeAt(0) : null;
        if (!entry || entry.key === 'default') {
          if (range && range.collapsed) {
            const anchorEl = sel.anchorNode.nodeType === 1 ? sel.anchorNode : sel.anchorNode.parentElement;
            const fontSpan = anchorEl?.closest('span[style*="font-family"]');
            if (fontSpan && editorEl.contains(fontSpan)) {
              if (!fontSpan.textContent.replace(/\u200B/g, '').trim()) {
                fontSpan.remove();
              } else {
                const nr = document.createRange();
                nr.setStartAfter(fontSpan);
                nr.collapse(true);
                sel.removeAllRanges();
                sel.addRange(nr);
              }
            }
          } else if (range) {
            document.execCommand('fontName', false, '__TIERONE_RESET_FONT__');
            const restored = [];
            editorEl.querySelectorAll('font[face="__TIERONE_RESET_FONT__"],span[style*="__TIERONE_RESET_FONT__"]').forEach(el => {
              const first = el.firstChild;
              const last = el.lastChild;
              const frag = document.createDocumentFragment();
              while (el.firstChild) frag.appendChild(el.firstChild);
              el.replaceWith(frag);
              if (first) restored.push(first);
              if (last && last !== first) restored.push(last);
            });
            editorEl.querySelectorAll('span[style*="font-family"]').forEach(sp => {
              if (sel.containsNode(sp, true)) sp.style.fontFamily = '';
            });
            if (restored.length && sel) {
              const nr = document.createRange();
              nr.setStartBefore(restored[0]);
              nr.setEndAfter(restored[restored.length - 1]);
              sel.removeAllRanges();
              sel.addRange(nr);
            }
          }
        } else if (range && range.collapsed) {
          const anchorEl = sel.anchorNode.nodeType === 1 ? sel.anchorNode : sel.anchorNode.parentElement;
          const existingZero = anchorEl?.closest('span[style*="font-family"]');
          if (existingZero && editorEl.contains(existingZero) && !existingZero.textContent.replace(/\u200B/g, '').trim()) {
            existingZero.style.fontFamily = entry.css;
          } else {
            const sp = document.createElement('span');
            sp.style.fontFamily = entry.css;
            const tn = document.createTextNode('\u200B');
            sp.appendChild(tn);
            range.insertNode(sp);
            const nr = document.createRange();
            nr.setStart(tn, 1);
            nr.collapse(true);
            sel.removeAllRanges();
            sel.addRange(nr);
          }
        } else {
          try { document.execCommand('styleWithCSS', false, false); } catch {}
          document.execCommand('fontName', false, '__TIERONE_FONT__');
          const created = [];
          editorEl.querySelectorAll('font[face="__TIERONE_FONT__"],span[style*="__TIERONE_FONT__"]').forEach(f => {
            const sp = document.createElement('span');
            sp.style.fontFamily = entry.css;
            while (f.firstChild) sp.appendChild(f.firstChild);
            sp.querySelectorAll('span[style*="font-family"]').forEach(inner => { inner.style.fontFamily = ''; });
            f.replaceWith(sp);
            created.push(sp);
          });
          selectInsideSpans(sel, created);
        }
        saveSelection();
        if (Math.abs(window.scrollY - prevY) > 2) window.scrollTo(prevX, prevY);
        syncFormatState();
        if (keepFloat) requestAnimationFrame(positionFloatBar);
        queueNoteSave('action');
      };

      const applyFontSize = (sizePx, keepFloat = false) => {
        const prevY = window.scrollY;
        const prevX = window.scrollX;
        restoreSelection();
        const cleanSize = sanitizeCssFontSize(sizePx);
        const sel = window.getSelection();
        const range = sel && sel.rangeCount ? sel.getRangeAt(0) : null;
        if (!range || !editorEl.contains(range.commonAncestorContainer)) return;

        // Converts browser fontSize=7 markers (<font size="7"> or CSS xxx-large spans) into clean pixel font-size spans
        const applySizeViaExec = targetSize => {
          try { document.execCommand('styleWithCSS', false, false); } catch {}
          document.execCommand('fontSize', false, '7');
          const created = [];
          const markers = editorEl.querySelectorAll('font[size="7"], span[style*="xxx-large"], span[style*="-webkit-xxx-large"]');
          markers.forEach(node => {
            if (node.tagName === 'FONT') {
              const sp = document.createElement('span');
              sp.style.fontSize = targetSize;
              while (node.firstChild) sp.appendChild(node.firstChild);
              sp.querySelectorAll('span[style*="font-size"]').forEach(inner => { inner.style.fontSize = ''; });
              node.replaceWith(sp);
              created.push(sp);
            } else {
              node.style.fontSize = targetSize;
              node.querySelectorAll('span[style*="font-size"]').forEach(inner => { inner.style.fontSize = ''; });
              created.push(node);
            }
          });
          editorEl.querySelectorAll('span').forEach(sp => {
            if (sp.hasAttribute('style') && !sp.getAttribute('style').trim()) {
              sp.removeAttribute('style');
            }
          });
          selectInsideSpans(sel, created);
        };

        if (!cleanSize || cleanSize === '14px') {
          if (range.collapsed) {
            const anchorEl = sel.anchorNode.nodeType === 1 ? sel.anchorNode : sel.anchorNode.parentElement;
            const sized = anchorEl?.closest('span[style*="font-size"]');
            if (sized && editorEl.contains(sized)) {
              if (!sized.textContent.replace(/\u200B/g, '').trim()) {
                sized.remove();
              } else {
                const nr = document.createRange();
                nr.setStartAfter(sized);
                nr.collapse(true);
                sel.removeAllRanges();
                sel.addRange(nr);
              }
            }
          } else {
            const anchorEl = sel.anchorNode.nodeType === 1 ? sel.anchorNode : sel.anchorNode.parentElement;
            const sized = anchorEl?.closest('span[style*="font-size"]');
            const coversEntireSpan = Boolean(sized && editorEl.contains(sized) && sel.toString() === sized.textContent);
            if (coversEntireSpan && !sized.parentElement?.closest('span[style*="font-size"]')) {
              sized.style.fontSize = '';
              if (!sized.getAttribute('style') || !sized.getAttribute('style').trim()) {
                const first = sized.firstChild;
                const last = sized.lastChild;
                const frag = document.createDocumentFragment();
                while (sized.firstChild) frag.appendChild(sized.firstChild);
                sized.replaceWith(frag);
                if (first && last) {
                  const nr = document.createRange();
                  nr.setStartBefore(first);
                  nr.setEndAfter(last);
                  sel.removeAllRanges();
                  sel.addRange(nr);
                }
              }
            } else {
              applySizeViaExec('14px');
            }
          }
        } else if (range.collapsed) {
          const anchorEl = sel.anchorNode.nodeType === 1 ? sel.anchorNode : sel.anchorNode.parentElement;
          const existingZero = anchorEl?.closest('span[style*="font-size"]');
          if (existingZero && editorEl.contains(existingZero) && !existingZero.textContent.replace(/\u200B/g, '').trim()) {
            existingZero.style.fontSize = cleanSize;
          } else {
            const sp = document.createElement('span');
            sp.style.fontSize = cleanSize;
            const tn = document.createTextNode('\u200B');
            sp.appendChild(tn);
            range.insertNode(sp);
            const nr = document.createRange();
            nr.setStart(tn, 1);
            nr.collapse(true);
            sel.removeAllRanges();
            sel.addRange(nr);
          }
        } else {
          applySizeViaExec(cleanSize);
        }
        saveSelection();
        if (Math.abs(window.scrollY - prevY) > 2) window.scrollTo(prevX, prevY);
        syncFormatState();
        if (keepFloat) requestAnimationFrame(positionFloatBar);
        queueNoteSave('action');
      };

      const syncFormatState = () => {
        const sel = window.getSelection();
        const inEditor = Boolean(sel && sel.rangeCount && editorEl.contains(sel.anchorNode));
        const anchorEl = inEditor ? (sel.anchorNode.nodeType === 1 ? sel.anchorNode : sel.anchorNode.parentElement) : null;
        const isBold = inEditor && (() => { try { return document.queryCommandState('bold'); } catch { return false; } })();
        const isItalic = inEditor && (() => { try { return document.queryCommandState('italic'); } catch { return false; } })();
        const isUnderline = inEditor && (() => { try { return document.queryCommandState('underline'); } catch { return false; } })();
        const isStrike = inEditor && (() => { try { return document.queryCommandState('strikeThrough'); } catch { return false; } })();
        const isCode = Boolean(anchorEl && anchorEl.closest('code'));
        const isUl = inEditor && (() => { try { return document.queryCommandState('insertUnorderedList'); } catch { return false; } })();
        const isOl = inEditor && (() => { try { return document.queryCommandState('insertOrderedList'); } catch { return false; } })();
        const alignBlock = selectedImgEl && editorEl.contains(selectedImgEl)
          ? selectedImgEl.closest('p,div')
          : anchorEl?.closest('p,div,h1,h2,h3,h4,li,blockquote');
        let activeAlign = (alignBlock && editorEl.contains(alignBlock)) ? sanitizeCssTextAlign(alignBlock.style?.textAlign || '') : '';
        if (!activeAlign && inEditor) {
          try {
            if (document.queryCommandState('justifyCenter')) activeAlign = 'center';
            else if (document.queryCommandState('justifyRight')) activeAlign = 'right';
            else if (document.queryCommandState('justifyFull')) activeAlign = 'justify';
          } catch {}
        }
        if (!activeAlign) activeAlign = 'left';
        const states = {
          bold: isBold, italic: isItalic, underline: isUnderline, strike: isStrike,
          code: isCode, ul: isUl, ol: isOl,
          alignLeft: activeAlign === 'left',
          alignCenter: activeAlign === 'center',
          alignRight: activeAlign === 'right',
          alignJustify: activeAlign === 'justify'
        };
        $$('#noteToolbar [data-cmd], #noteFloatBar [data-cmd]').forEach(b => {
          const cmd = b.dataset.cmd;
          if (cmd && cmd in states) b.classList.toggle('active', states[cmd]);
        });
        $('#noteUlBtn')?.classList.toggle('active', isUl);
        $('#noteOlBtn')?.classList.toggle('active', isOl);
        const blockEl = anchorEl?.closest('h1,h2,h3,h4,h5,h6,blockquote,pre,p');
        const blockTag = (blockEl && editorEl.contains(blockEl)) ? blockEl.tagName.toLowerCase() : 'p';
        const styleEntry = NOTE_BLOCK_STYLES.find(s => s.tag === blockTag) || NOTE_BLOCK_STYLES[0];
        const styleLbl = $('#noteStyleLabel');
        if (styleLbl) styleLbl.textContent = styleEntry.short;
        $$('#noteStylePop [data-block-style]').forEach(it => it.classList.toggle('active', it.dataset.blockStyle === styleEntry.tag));
        const floatFmt = $('#noteFloatFormatSelect');
        if (floatFmt && NOTE_BLOCK_STYLES.some(s => s.tag === blockTag)) floatFmt.value = blockTag;
        const fontEl = anchorEl?.closest('span[style*="font-family"]');
        const activeFont = (fontEl && editorEl.contains(fontEl)) ? (findNoteFontEntry(fontEl.style.fontFamily)?.key || 'default') : 'default';
        ['#noteFontSelect', '#noteFloatFontSelect'].forEach(selId => {
          const el = $(selId);
          if (el) el.value = activeFont;
        });
        const sizeEl = anchorEl?.closest('span[style*="font-size"]');
        const fallbackSize = HEADING_DEFAULT_SIZES[blockTag] || '14px';
        let activeSize = (sizeEl && editorEl.contains(sizeEl) && sizeEl.style.fontSize) ? sizeEl.style.fontSize : fallbackSize;
        if (activeSize === '14.5px') activeSize = '14px';
        ['#noteSizeSelect', '#noteFloatSizeSelect'].forEach(selId => {
          const el = $(selId);
          if (el) {
            const matched = [...el.options].some(o => o.value === activeSize);
            el.value = matched ? activeSize : '14px';
          }
        });
      };

      const hideFloatBar = () => {
        if (!floatBar) return;
        floatBar.hidden = true;
        if (floatLinkRow) floatLinkRow.hidden = true;
        if (floatSwatchRow) { floatSwatchRow.hidden = true; floatColorMode = ''; }
      };

      const positionFloatBar = () => {
        if (!floatBar) return;
        if (currentView !== 'curriculum' || currentLessonTab !== 'notes') { hideFloatBar(); return; }
        if (topColorPop && !topColorPop.hidden) { hideFloatBar(); return; }
        const uPop = $('#noteUlPop'), oPop = $('#noteOlPop'), sPop = $('#noteSharePop'), stPop = $('#noteStylePop');
        if ((uPop && !uPop.hidden) || (oPop && !oPop.hidden) || (sPop && !sPop.hidden) || (stPop && !stPop.hidden)) { hideFloatBar(); return; }
        if ((floatLinkRow && !floatLinkRow.hidden) || (floatSwatchRow && !floatSwatchRow.hidden)) return;
        if (floatBar.contains(document.activeElement)) return;
        const sel = window.getSelection();
        if (!sel || !sel.rangeCount || sel.isCollapsed) { hideFloatBar(); return; }
        if (!editorEl.contains(sel.anchorNode) || !editorEl.contains(sel.focusNode)) { hideFloatBar(); return; }
        if (!sel.toString().trim()) { hideFloatBar(); return; }

        const range = sel.getRangeAt(0);
        const rect = range.getBoundingClientRect();
        if (!rect || (rect.width === 0 && rect.height === 0)) { hideFloatBar(); return; }
        if (rect.bottom < 56 || rect.top > window.innerHeight - 10) { hideFloatBar(); return; }

        floatBar.hidden = false;
        const bw = floatBar.offsetWidth || 260;
        const bh = floatBar.offsetHeight || 40;
        let top = rect.top - bh - 8;
        if (top < 64) top = Math.min(window.innerHeight - bh - 10, rect.bottom + 8);
        const left = Math.min(Math.max(10, rect.left + (rect.width / 2) - (bw / 2)), window.innerWidth - bw - 10);
        floatBar.style.top = `${Math.round(top)}px`;
        floatBar.style.left = `${Math.round(left)}px`;
        syncFormatState();
      };

      const execNoteCmd = (cmd, keepFloatOpen = false) => {
        const prevY = window.scrollY;
        const prevX = window.scrollX;
        const alignImgTarget = (selectedImgEl && editorEl.contains(selectedImgEl) && cmd.startsWith('align'));
        if (!alignImgTarget) restoreSelection();
        if (cmd === 'bold') document.execCommand('bold');
        else if (cmd === 'italic') document.execCommand('italic');
        else if (cmd === 'underline') document.execCommand('underline');
        else if (cmd === 'strike') document.execCommand('strikeThrough');
        else if (cmd === 'ul') {
          document.execCommand('insertUnorderedList');
          const sel = window.getSelection();
          const aEl = sel?.anchorNode ? (sel.anchorNode.nodeType === 1 ? sel.anchorNode : sel.anchorNode.parentElement) : null;
          const ul = aEl?.closest('ul');
          if (ul && editorEl.contains(ul) && !ul.getAttribute('data-bullet')) {
            ul.setAttribute('data-bullet', noteLastBulletShape || 'disc');
          }
        } else if (cmd === 'ol') {
          document.execCommand('insertOrderedList');
          const sel = window.getSelection();
          const aEl = sel?.anchorNode ? (sel.anchorNode.nodeType === 1 ? sel.anchorNode : sel.anchorNode.parentElement) : null;
          const ol = aEl?.closest('ol');
          if (ol && editorEl.contains(ol) && !ol.getAttribute('data-num')) {
            const nStyle = NOTE_NUMBER_STYLES.find(n => n.key === noteLastNumberStyle) || NOTE_NUMBER_STYLES[0];
            ol.setAttribute('data-num', nStyle.key);
            ol.setAttribute('type', nStyle.type);
          }
        }
        else if (cmd === 'alignLeft' || cmd === 'alignCenter' || cmd === 'alignRight' || cmd === 'alignJustify') {
          const alignVal = cmd === 'alignCenter' ? 'center' : (cmd === 'alignRight' ? 'right' : (cmd === 'alignJustify' ? 'justify' : 'left'));
          if (selectedImgEl && editorEl.contains(selectedImgEl)) {
            let host = selectedImgEl.closest('p,div');
            if (!host || host === editorEl) {
              host = document.createElement('p');
              selectedImgEl.replaceWith(host);
              host.appendChild(selectedImgEl);
            }
            host.style.textAlign = alignVal === 'left' ? '' : alignVal;
            selectImageEl(selectedImgEl);
          } else {
            const execMap = { alignLeft: 'justifyLeft', alignCenter: 'justifyCenter', alignRight: 'justifyRight', alignJustify: 'justifyFull' };
            document.execCommand(execMap[cmd], false, null);
            const sel = window.getSelection();
            const anchorEl = sel?.anchorNode ? (sel.anchorNode.nodeType === 1 ? sel.anchorNode : sel.anchorNode.parentElement) : null;
            const blk = anchorEl?.closest('p,div,h1,h2,h3,h4,li,blockquote');
            if (blk && blk !== editorEl && editorEl.contains(blk)) {
              blk.style.textAlign = alignVal === 'left' ? '' : alignVal;
            }
          }
        }
        else if (cmd === 'code') {
          const sel = window.getSelection();
          const anchorEl = sel?.anchorNode ? (sel.anchorNode.nodeType === 1 ? sel.anchorNode : sel.anchorNode.parentElement) : null;
          const existingCode = anchorEl?.closest('code');
          if (existingCode && editorEl.contains(existingCode)) {
            const txt = document.createTextNode(existingCode.textContent);
            existingCode.replaceWith(txt);
            const r = document.createRange();
            r.selectNodeContents(txt);
            sel.removeAllRanges();
            sel.addRange(r);
          } else {
            const chosen = sel ? sel.toString() : '';
            const codeEl = document.createElement('code');
            codeEl.textContent = chosen || 'command';
            const range = sel && sel.rangeCount ? sel.getRangeAt(0) : null;
            if (range && editorEl.contains(range.commonAncestorContainer)) {
              range.deleteContents();
              range.insertNode(codeEl);
              const r = document.createRange();
              r.selectNodeContents(codeEl);
              sel.removeAllRanges();
              sel.addRange(r);
            } else {
              insertNodeAtCursor(codeEl);
            }
          }
        } else if (cmd === 'check') {
          const lbl = document.createElement('label');
          lbl.className = 'note-task';
          const cb = document.createElement('input');
          cb.type = 'checkbox';
          const sp = document.createElement('span');
          sp.textContent = 'To-do item';
          lbl.append(cb, document.createTextNode(' '), sp);
          insertNodeAtCursor(lbl);
        } else if (cmd === 'clear') {
          document.execCommand('removeFormat');
          const sel = window.getSelection();
          const anchorEl = sel?.anchorNode ? (sel.anchorNode.nodeType === 1 ? sel.anchorNode : sel.anchorNode.parentElement) : null;
          const existingCode = anchorEl?.closest('code');
          if (existingCode && editorEl.contains(existingCode)) {
            existingCode.replaceWith(document.createTextNode(existingCode.textContent));
          }
          const mk = anchorEl?.closest('mark');
          if (mk && editorEl.contains(mk)) {
            const frag = document.createDocumentFragment();
            while (mk.firstChild) frag.appendChild(mk.firstChild);
            mk.replaceWith(frag);
          }
          editorEl.querySelectorAll('span[style]').forEach(sp => {
            if (!sel || (sel.rangeCount && sel.containsNode(sp, true))) {
              sp.style.fontFamily = '';
              sp.style.fontSize = '';
              sp.style.color = '';
              sp.style.backgroundColor = '';
              if (!sp.getAttribute('style')) {
                const frag = document.createDocumentFragment();
                while (sp.firstChild) frag.appendChild(sp.firstChild);
                sp.replaceWith(frag);
              }
            }
          });
        }
        saveSelection();
        if (Math.abs(window.scrollY - prevY) > 2) window.scrollTo(prevX, prevY);
        syncFormatState();
        if (keepFloatOpen) requestAnimationFrame(positionFloatBar);
        queueNoteSave();
      };

      const noteAbort = new AbortController();
      cleanupNoteListeners = () => noteAbort.abort();
      document.addEventListener('selectionchange', () => {
        saveSelection();
        syncFormatState();
        positionFloatBar();
      }, { signal: noteAbort.signal });
      window.addEventListener('scroll', positionFloatBar, { passive: true, signal: noteAbort.signal });
      window.addEventListener('resize', positionFloatBar, { passive: true, signal: noteAbort.signal });
      document.addEventListener('mousedown', e => {
        if (!editorEl.contains(e.target) && !floatBar.contains(e.target)) hideFloatBar();
        if (selectedImgEl && !editorEl.contains(e.target) && e.target !== $('#noteRemoveImgBtn')) {
          clearSelectedImage();
        }
        if (topColorPop && !topColorPop.hidden && !e.target.closest('.note-color-wrap')) {
          topColorPop.hidden = true;
          topColorMode = '';
        }
        const aiPopEl = $('#noteAiPop');
        if (aiPopEl && !aiPopEl.hidden && !e.target.closest('.note-ai-wrap')) {
          aiPopEl.hidden = true;
          $('#noteAiPromptBtn')?.setAttribute('aria-expanded', 'false');
        }
        const sharePopEl = $('#noteSharePop');
        if (sharePopEl && !sharePopEl.hidden && !e.target.closest('.note-share-wrap')) {
          sharePopEl.hidden = true;
          $('#noteShareBtn')?.setAttribute('aria-expanded', 'false');
        }
        const ulPopEl = $('#noteUlPop');
        if (ulPopEl && !ulPopEl.hidden && !e.target.closest('.note-split-wrap')) {
          ulPopEl.hidden = true;
          $('#noteUlBtn')?.setAttribute('aria-expanded', 'false');
        }
        const olPopEl = $('#noteOlPop');
        if (olPopEl && !olPopEl.hidden && !e.target.closest('.note-split-wrap')) {
          olPopEl.hidden = true;
          $('#noteOlBtn')?.setAttribute('aria-expanded', 'false');
        }
        const stPopEl = $('#noteStylePop');
        if (stPopEl && !stPopEl.hidden && !e.target.closest('.note-style-wrap')) {
          stPopEl.hidden = true;
          $('#noteStyleBtn')?.setAttribute('aria-expanded', 'false');
        }
      }, { signal: noteAbort.signal });
      document.addEventListener('keydown', e => {
        if (selectedImgEl && editorEl.contains(selectedImgEl)) {
          const activeTag = document.activeElement?.tagName;
          if (activeTag !== 'INPUT' && activeTag !== 'TEXTAREA') {
            if (e.key === 'Backspace' || e.key === 'Delete') {
              e.preventDefault();
              e.stopPropagation();
              removeSelectedImage();
              return;
            }
            if (e.key === 'Enter') {
              e.preventDefault();
              e.stopPropagation();
              const hostP = selectedImgEl.closest('p') || selectedImgEl;
              const newP = document.createElement('p');
              newP.appendChild(document.createElement('br'));
              hostP.after(newP);
              clearSelectedImage();
              const r = document.createRange();
              r.setStart(newP, 0);
              r.collapse(true);
              const sel = window.getSelection();
              sel.removeAllRanges();
              sel.addRange(r);
              saveSelection();
              queueNoteSave('action');
              return;
            }
            if (e.key === 'ArrowDown' || e.key === 'ArrowRight') {
              e.preventDefault();
              const hostP = selectedImgEl.closest('p') || selectedImgEl;
              const nextP = hostP.nextElementSibling;
              clearSelectedImage();
              if (nextP && editorEl.contains(nextP)) {
                const r = document.createRange();
                r.selectNodeContents(nextP);
                r.collapse(true);
                const sel = window.getSelection();
                sel.removeAllRanges();
                sel.addRange(r);
                saveSelection();
              }
              return;
            }
            if (e.key === 'ArrowUp' || e.key === 'ArrowLeft') {
              e.preventDefault();
              const hostP = selectedImgEl.closest('p') || selectedImgEl;
              const prevP = hostP.previousElementSibling;
              clearSelectedImage();
              if (prevP && editorEl.contains(prevP)) {
                const r = document.createRange();
                r.selectNodeContents(prevP);
                r.collapse(false);
                const sel = window.getSelection();
                sel.removeAllRanges();
                sel.addRange(r);
                saveSelection();
              }
              return;
            }
          }
        }
        if (e.key === 'Escape') {
          if (noteAiModalEl && !noteAiModalEl.hidden) {
            closeNoteAiModal();
            return;
          }
          if (selectedImgEl) clearSelectedImage();
          const aiPopEl = $('#noteAiPop');
          if (aiPopEl && !aiPopEl.hidden) {
            aiPopEl.hidden = true;
            $('#noteAiPromptBtn')?.setAttribute('aria-expanded', 'false');
          }
          const sharePopEl = $('#noteSharePop');
          if (sharePopEl && !sharePopEl.hidden) {
            sharePopEl.hidden = true;
            $('#noteShareBtn')?.setAttribute('aria-expanded', 'false');
          }
          const ulPopEl = $('#noteUlPop');
          if (ulPopEl && !ulPopEl.hidden) {
            ulPopEl.hidden = true;
            $('#noteUlBtn')?.setAttribute('aria-expanded', 'false');
          }
          const olPopEl = $('#noteOlPop');
          if (olPopEl && !olPopEl.hidden) {
            olPopEl.hidden = true;
            $('#noteOlBtn')?.setAttribute('aria-expanded', 'false');
          }
          const stPopEl = $('#noteStylePop');
          if (stPopEl && !stPopEl.hidden) {
            stPopEl.hidden = true;
            $('#noteStyleBtn')?.setAttribute('aria-expanded', 'false');
          }
          if (floatBar && !floatBar.hidden) {
            hideFloatBar();
            restoreSelection();
          }
        }
      }, { capture: true, signal: noteAbort.signal });

      const noteAiModalEl = $('#noteAiModal');
      const noteAiPanelEl = $('#noteAiPanel');
      let activeAiAbort = null;
      let aiBusy = false;

      const closeNoteAiModal = () => {
        if (activeAiAbort) { try { activeAiAbort.abort(); } catch {} activeAiAbort = null; }
        if (noteAiModalEl) {
          noteAiModalEl.hidden = true;
          noteAiModalEl.classList.remove('open');
        }
        if (noteAiPanelEl) {
          noteAiPanelEl.classList.remove('is-wide');
          noteAiPanelEl.innerHTML = '';
        }
      };

      const openNoteAiModal = (wide = false) => {
        if (!noteAiModalEl || !noteAiPanelEl) return;
        hideFloatBar();
        noteAiPanelEl.classList.toggle('is-wide', Boolean(wide));
        noteAiModalEl.hidden = false;
        noteAiModalEl.classList.add('open');
      };

      noteAiModalEl?.addEventListener('click', e => {
        if (e.target === noteAiModalEl) closeNoteAiModal();
      });

      const syncAiButtonsState = busy => {
        aiBusy = busy;
        const btn = $('#noteAiPromptBtn');
        if (btn) btn.disabled = busy;
        $('#noteAiPop')?.querySelectorAll('[data-note-ai]').forEach(el => { el.disabled = busy; });
      };

      const syncNoteAiKeyDot = () => {
        const dot = $('#noteAiKeyDot');
        const svc = window.TierOneAiNotes;
        if (dot && svc) dot.hidden = !svc.getGeminiApiKey(aiCfg);
      };
      syncNoteAiKeyDot();

      const formatInlineSafe = raw => {
        const svc = window.TierOneAiNotes;
        if (svc && typeof svc.renderInlineMarkdown === 'function') {
          return svc.renderInlineMarkdown(raw, sanitizeNoteUrl);
        }
        return esc(raw);
      };

      const appendGapBulletToEditor = itemText => {
        const safeInline = formatInlineSafe(itemText);
        const li = document.createElement('li');
        li.innerHTML = safeInline;
        const lastEl = editorEl.lastElementChild;
        if (lastEl && lastEl.tagName === 'UL') {
          lastEl.appendChild(li);
        } else {
          const ul = document.createElement('ul');
          if (noteLastBulletShape) ul.setAttribute('data-bullet', noteLastBulletShape);
          ul.appendChild(li);
          editorEl.appendChild(ul);
        }
        forceNewStep = true;
        queueNoteSave('action');
      };

      const resolveGapBlock = (item, gapBlocks) => {
        const bid = Number(item?.targetBlockId);
        if (!Number.isInteger(bid) || bid < 0 || !Array.isArray(gapBlocks) || bid >= gapBlocks.length) return null;
        const b = gapBlocks[bid];
        if (!b || !b.el || !editorEl.contains(b.el)) return null;
        const placement = item?.placement === 'before' ? 'before' : 'after';
        return { block: b, placement };
      };

      const insertGapBulletSmart = (item, itemText, gapBlocks, anchorState, forceBottom = false) => {
        const resolved = !forceBottom ? resolveGapBlock(item, gapBlocks) : null;
        if (!resolved) {
          appendGapBulletToEditor(itemText);
          return 'bottom';
        }
        const { block, placement } = resolved;
        const targetEl = block.el;
        const safeInline = formatInlineSafe(itemText);
        const makeUlWithLi = () => {
          const ul = document.createElement('ul');
          if (noteLastBulletShape) ul.setAttribute('data-bullet', noteLastBulletShape);
          const li = document.createElement('li');
          li.innerHTML = safeInline;
          ul.appendChild(li);
          return { ul, li };
        };

        if (targetEl.nodeType === 1 && targetEl.tagName === 'LI') {
          const li = document.createElement('li');
          li.innerHTML = safeInline;
          if (placement === 'before') {
            targetEl.before(li);
          } else {
            const afterNode = anchorState.afterMap.get(targetEl) || targetEl;
            afterNode.after(li);
            anchorState.afterMap.set(targetEl, li);
          }
        } else if (placement === 'before') {
          const prevPlacedUl = anchorState.beforeUlMap.get(targetEl);
          if (prevPlacedUl && editorEl.contains(prevPlacedUl)) {
            const li = document.createElement('li');
            li.innerHTML = safeInline;
            prevPlacedUl.appendChild(li);
          } else {
            const { ul } = makeUlWithLi();
            if (targetEl.nodeType === 3) targetEl.parentNode.insertBefore(ul, targetEl);
            else targetEl.before(ul);
            anchorState.beforeUlMap.set(targetEl, ul);
          }
        } else {
          const prevLi = anchorState.afterMap.get(targetEl);
          if (prevLi && editorEl.contains(prevLi)) {
            const li = document.createElement('li');
            li.innerHTML = safeInline;
            prevLi.after(li);
            anchorState.afterMap.set(targetEl, li);
          } else if (targetEl.nodeType === 1 && /^H[1-4]$/.test(targetEl.tagName) && targetEl.nextElementSibling?.tagName === 'UL') {
            const nextUl = targetEl.nextElementSibling;
            const li = document.createElement('li');
            li.innerHTML = safeInline;
            nextUl.prepend(li);
            anchorState.afterMap.set(targetEl, li);
          } else {
            const { ul, li } = makeUlWithLi();
            if (targetEl.nodeType === 3) {
              targetEl.parentNode.insertBefore(ul, targetEl.nextSibling);
            } else {
              targetEl.after(ul);
            }
            anchorState.afterMap.set(targetEl, li);
          }
        }

        forceNewStep = true;
        queueNoteSave('action');
        return placement;
      };

      const renderNoteAiPanelError = (modeLabel, err, retryFn) => {
        if (!noteAiPanelEl) return;
        openNoteAiModal(false);
        noteAiPanelEl.innerHTML = `
          <div class="note-ai-panel-head">
            <div class="note-ai-panel-title"><span>${esc(modeLabel)}</span><span class="note-ai-model-pill">${esc(window.TierOneAiNotes?.getPreferredModelLabel?.() || 'gemini-4-hydrogen')}</span></div>
            <button type="button" class="auth-close-x" id="noteAiCloseBtn" style="position:static" aria-label="Close AI result">✕</button>
          </div>
          <div class="note-ai-panel-body">
            <div class="note-ai-error">
              <div>${esc(err?.message || 'Unable to get a response from Gemini API.')}</div>
            </div>
          </div>
          <div class="note-ai-panel-foot">
            <button type="button" class="btn small" id="noteAiDismissBtn">Close</button>
            <div style="display:flex;gap:8px;margin-left:auto">
              ${err?.canUpdateKey ? '<button type="button" class="btn small primary" id="noteAiUpdateKeyBtn">Update API Key</button>' : ''}
              <button type="button" class="btn small accent" id="noteAiRetryBtn">Retry</button>
            </div>
          </div>`;
        $('#noteAiCloseBtn').onclick = closeNoteAiModal;
        $('#noteAiDismissBtn').onclick = closeNoteAiModal;
        $('#noteAiRetryBtn').onclick = () => retryFn();
        $('#noteAiUpdateKeyBtn')?.addEventListener('click', () => {
          openNoteAiKeyModal({
            contextText: `Enter your Gemini API key to retry ${modeLabel}.`,
            submitLabel: 'Save & Retry',
            onSaved: () => { syncNoteAiKeyDot(); retryFn(); }
          });
        });
      };

      const formatTopicBadge = tp => {
        if (!tp) return '';
        return `Topic ${tp.day || tp.id}`;
      };

      const resolveSuggestedTopic = rawAlert => {
        if (!rawAlert || typeof rawAlert !== 'object') return null;
        const rawStr = String(rawAlert.suggestedTopicId ?? '').trim();
        let match = rawStr ? (topicById(rawStr) || topicById(rawStr.toUpperCase())) : null;
        if (!match && rawStr) {
          const digits = rawStr.match(/\d+/)?.[0];
          if (digits) {
            const num = Number(digits);
            const padded = `D${String(num).padStart(2, '0')}`;
            match = topicById(padded) || topics.find(tp => tp.day === num || topicScheduleDay(tp) === num) || null;
          }
        }
        if (!match && rawAlert.suggestedDay !== undefined) {
          const dNum = Number(rawAlert.suggestedDay);
          if (Number.isFinite(dNum)) match = topics.find(tp => tp.day === dNum || topicScheduleDay(tp) === dNum) || null;
        }
        if (!match || match.id === t.id) return null;
        return match;
      };

      const offtopicBarEl = $('#noteOfftopicBar');
      const clearOfftopicMarks = targetEls => {
        const nodes = targetEls
          ? targetEls.filter(Boolean)
          : [...editorEl.querySelectorAll('.note-offtopic-mark')];
        nodes.forEach(el => {
          el.classList?.remove('note-offtopic-mark');
          el.removeAttribute?.('data-offtopic-label');
        });
        if (!editorEl.querySelector('.note-offtopic-mark') && offtopicBarEl) {
          offtopicBarEl.hidden = true;
          offtopicBarEl.innerHTML = '';
        }
      };

      const resolveAlertBlockRefs = (alert, gapBlocks) => {
        const refs = [];
        const seen = new Set();
        const pushEl = el => {
          if (!el || !editorEl.contains(el)) return;
          if (el.nodeType === 3) {
            if (!el.textContent.trim()) return;
            const p = document.createElement('p');
            el.replaceWith(p);
            p.appendChild(el);
            el = p;
          }
          if (el.nodeType === 1 && !seen.has(el)) {
            seen.add(el);
            refs.push(el);
          }
        };
        if (alert?.scope === 'all' || !Array.isArray(alert?.blockIds) || !alert.blockIds.length) {
          (Array.isArray(gapBlocks) ? gapBlocks : []).forEach(b => pushEl(b?.el));
          if (!refs.length) [...editorEl.children].forEach(ch => pushEl(ch));
          return refs;
        }
        alert.blockIds.forEach(id => {
          const b = Array.isArray(gapBlocks) ? gapBlocks[Number(id)] : null;
          if (b?.el) pushEl(b.el);
        });
        return refs;
      };

      const renderOfftopicBar = primaryEntry => {
        if (!offtopicBarEl) return;
        const stillMarked = editorEl.querySelectorAll('.note-offtopic-mark').length;
        if (!stillMarked || !primaryEntry) {
          offtopicBarEl.hidden = true;
          offtopicBarEl.innerHTML = '';
          return;
        }
        const tp = primaryEntry.targetTopic;
        const badge = formatTopicBadge(tp);
        offtopicBarEl.hidden = false;
        offtopicBarEl.innerHTML = `
          <span class="small" style="font-weight:650">Marked off-topic section → <strong>${esc(badge)}: ${esc(tp.title)}</strong></span>
          <div style="display:flex;gap:6px;margin-left:auto;flex-wrap:wrap">
            <button type="button" class="btn small accent" id="noteBarMoveBtn">Move to ${esc(badge)}</button>
            <button type="button" class="btn small soft" id="noteBarOpenBtn">Open Topic</button>
            <button type="button" class="btn small" id="noteBarClearMarkBtn">Clear Marks</button>
          </div>`;
        $('#noteBarMoveBtn').onclick = () => {
          const res = transferNotesToTopic(tp, primaryEntry.blockRefs, primaryEntry.scope);
          if (res.ok) toast(`Moved notes to ${badge}! Undo restores here if needed.`);
        };
        $('#noteBarOpenBtn').onclick = () => openTopic(tp.id, 'notes');
        $('#noteBarClearMarkBtn').onclick = () => clearOfftopicMarks();
      };

      const applyOfftopicMarks = resolvedEntries => {
        clearOfftopicMarks();
        let primary = null;
        resolvedEntries.forEach(entry => {
          if (!entry?.targetTopic || !entry.blockRefs?.length) return;
          const badge = `Belongs in ${formatTopicBadge(entry.targetTopic)}`;
          let stamped = false;
          entry.blockRefs.forEach(el => {
            if (!editorEl.contains(el)) return;
            el.classList.add('note-offtopic-mark');
            if (!stamped) {
              el.setAttribute('data-offtopic-label', badge);
              stamped = true;
            }
          });
          if (!primary && stamped) primary = entry;
        });
        renderOfftopicBar(primary);
      };

      const transferNotesToTopic = (targetTopic, blockRefs, scope) => {
        if (!targetTopic || targetTopic.id === t.id) return { ok: false };
        clearOfftopicMarks(blockRefs);
        let movedHtml = '';

        if (scope === 'all' || !Array.isArray(blockRefs) || !blockRefs.length) {
          movedHtml = sanitizeNoteHtml(readCleanEditorHtml());
          if (!hasNoteContent(movedHtml)) return { ok: false };
          if (S.noteTitles?.[t.id] && !S.noteTitles?.[targetTopic.id]) {
            S.noteTitles = S.noteTitles || {};
            S.noteTitles[targetTopic.id] = S.noteTitles[t.id];
            delete S.noteTitles[t.id];
            const titleEl = $('#noteTitleInput');
            if (titleEl) titleEl.value = '';
          }
          editorEl.innerHTML = '';
        } else {
          const holder = document.createElement('div');
          let activeListClone = null;
          let activeListParent = null;
          blockRefs.forEach(el => {
            if (!el || !editorEl.contains(el)) return;
            const clone = el.cloneNode(true);
            clone.classList?.remove('note-offtopic-mark');
            clone.removeAttribute?.('data-offtopic-label');
            if (clone.tagName === 'LI' && el.parentElement && /^(UL|OL)$/.test(el.parentElement.tagName)) {
              if (!activeListClone || activeListParent !== el.parentElement) {
                activeListParent = el.parentElement;
                activeListClone = document.createElement(el.parentElement.tagName.toLowerCase());
                const db = el.parentElement.getAttribute('data-bullet');
                const dn = el.parentElement.getAttribute('data-num');
                if (db) activeListClone.setAttribute('data-bullet', db);
                if (dn) activeListClone.setAttribute('data-num', dn);
                holder.appendChild(activeListClone);
              }
              activeListClone.appendChild(clone);
            } else {
              activeListClone = null;
              activeListParent = null;
              holder.appendChild(clone);
            }
          });
          movedHtml = sanitizeNoteHtml(holder.innerHTML);
          if (!hasNoteContent(movedHtml)) return { ok: false };

          const parentsToPrune = new Set();
          blockRefs.forEach(el => {
            if (!el || !editorEl.contains(el)) return;
            if (el.parentElement && /^(UL|OL)$/.test(el.parentElement.tagName)) parentsToPrune.add(el.parentElement);
            el.remove();
          });
          parentsToPrune.forEach(listEl => {
            if (editorEl.contains(listEl) && !listEl.querySelector('li')) listEl.remove();
          });
        }

        const existingTarget = S.notes[targetTopic.id];
        if (hasNoteContent(existingTarget)) {
          S.notes[targetTopic.id] = sanitizeNoteHtml(`${existingTarget}<hr><p><em>Moved from ${esc(lessonTag)}:</em></p>${movedHtml}`);
        } else {
          S.notes[targetTopic.id] = movedHtml;
        }
        delete gapCacheByTopic[t.id];
        delete gapCacheByTopic[targetTopic.id];

        clearSelectedImage();
        hideFloatBar();
        refreshNoteMeta();
        forceNewStep = true;
        saveNotesNow('action', true);
        renderRail();
        if (offtopicBarEl && !editorEl.querySelector('.note-offtopic-mark')) {
          offtopicBarEl.hidden = true;
          offtopicBarEl.innerHTML = '';
        }
        return { ok: true, targetTopic };
      };

      const renderNoteAiGapsResult = (data, gapBlocks, retryFn) => {
        if (!noteAiPanelEl) return;
        const covered = Array.isArray(data?.coveredWell) ? data.coveredWell.filter(Boolean) : [];
        const missing = Array.isArray(data?.missingTopics) ? data.missingTopics.filter(Boolean) : [];
        const inaccuracies = Array.isArray(data?.inaccuracies) ? data.inaccuracies.filter(Boolean) : [];
        const rawOffTopics = Array.isArray(data?.offTopicAlerts) ? data.offTopicAlerts.filter(Boolean) : [];
        const resolvedOffTopics = rawOffTopics.map(alert => {
          const targetTopic = resolveSuggestedTopic(alert);
          if (!targetTopic) return null;
          const scope = alert.scope === 'all' ? 'all' : 'section';
          const blockRefs = resolveAlertBlockRefs({ ...alert, scope }, gapBlocks);
          if (!blockRefs.length && scope !== 'all') return null;
          return { ...alert, scope, targetTopic, blockRefs };
        }).filter(Boolean);

        if (resolvedOffTopics.length) {
          applyOfftopicMarks(resolvedOffTopics);
        } else {
          clearOfftopicMarks();
        }

        const anchorState = { afterMap: new Map(), beforeUlMap: new Map() };
        const hasAnySmartSpot = missing.some(m => Boolean(resolveGapBlock(m, gapBlocks)));
        const isDoneNow = missing.length === 0 && inaccuracies.length === 0 && resolvedOffTopics.length === 0;
        const totalObj = Number(data?.totalObjectives || (Array.isArray(t.focus) ? t.focus.length : 0) || (covered.length + missing.length));
        const coveredObj = Number(typeof data?.coveredCount === 'number' ? data.coveredCount : covered.length);
        const doneVerdict = String(data?.verdict || '').trim() || `All core L1 points for ${lessonTag} are covered cleanly—no extra fluff needed.`;

        // Cache exact result for this exact HTML snapshot so re-opening without editing never shows random/conflicting gaps
        gapCacheByTopic[t.id] = {
          htmlSnapshot: sanitizeNoteHtml(readCleanEditorHtml()),
          data: {
            ...data,
            coveredWell: covered,
            missingTopics: missing,
            inaccuracies,
            offTopicAlerts: rawOffTopics,
            coveredCount: coveredObj,
            totalObjectives: totalObj,
            isComplete: isDoneNow,
            verdict: doneVerdict
          }
        };

        openNoteAiModal(false);
        noteAiPanelEl.innerHTML = `
          <div class="note-ai-panel-head">
            <div class="note-ai-panel-title"><span>Gap Check · ${esc(lessonTag)}</span>${totalObj > 0 ? `<span class="note-ai-model-pill" id="noteAiGapRatio">${coveredObj} / ${totalObj} covered</span>` : ''}<span class="note-ai-model-pill">${esc(data?._model || window.TierOneAiNotes?.getPreferredModelLabel?.() || 'gemini-4-hydrogen')}</span></div>
            <div style="display:flex;align-items:center;gap:6px">
              <button type="button" class="btn small" id="noteAiRetryBtn">${isDoneNow ? 'Re-check' : 'Refresh'}</button>
              <button type="button" class="auth-close-x" id="noteAiCloseBtn" style="position:static" aria-label="Close AI result">✕</button>
            </div>
          </div>
          <div class="note-ai-panel-body">
            ${resolvedOffTopics.length ? `
              <div>
                <div class="note-ai-sec-label"><span>Wrong Topic Section Detected (${resolvedOffTopics.length})</span></div>
                <div class="note-ai-gap-list">
                  ${resolvedOffTopics.map((ot, idx) => {
                    const badge = formatTopicBadge(ot.targetTopic);
                    const moveLabel = ot.scope === 'all' ? `Move Entire Note → ${badge}` : `Move Section → ${badge}`;
                    return `
                      <div class="note-ai-offtopic-card" data-offtopic-card="${idx}">
                        <div class="note-ai-offtopic-head">
                          <div>
                            <strong>${ot.scope === 'all' ? 'This entire note belongs in another topic' : `Off-topic section${ot.excerpt ? `: "${esc(ot.excerpt)}"` : ''}`}</strong>
                            <div>${formatInlineSafe(ot.reason || `Marked in your editor in amber because it fits ${badge}: ${ot.targetTopic.title}.`)}</div>
                          </div>
                          <span class="note-ai-offtopic-target">Suggested → ${esc(badge)}: ${esc(ot.targetTopic.title)}</span>
                        </div>
                        <div class="note-ai-offtopic-actions">
                          <button type="button" class="btn small accent" data-offtopic-move="${idx}">${esc(moveLabel)}</button>
                          <button type="button" class="btn small soft" data-offtopic-open="${idx}">Open ${esc(badge)} ↗</button>
                          <button type="button" class="btn small" data-offtopic-keep="${idx}">Keep Here (Unmark)</button>
                        </div>
                      </div>`;
                  }).join('')}
                </div>
              </div>` : ''}
            ${isDoneNow ? `
              <div class="note-ai-done-card" id="noteAiDoneBanner">
                <span class="note-ai-done-ico" aria-hidden="true">✓</span>
                <div>
                  <h4>All Done — Notes Finalized!</h4>
                  <p>${formatInlineSafe(doneVerdict)}</p>
                </div>
              </div>` : ''}
            <div>
              <div class="note-ai-sec-label"><span>Already Covered Well</span></div>
              ${covered.length
                ? `<div class="note-ai-covered">${covered.map(c => `<span class="note-ai-covered-chip">✓ ${formatInlineSafe(c)}</span>`).join('')}</div>`
                : `<p class="small" style="margin:0">${resolvedOffTopics.length ? 'Move the marked off-topic note(s) first or add points matching this lesson.' : 'Keep writing key commands and checks—coverage highlights will appear here.'}</p>`}
            </div>
            ${missing.length ? `
              <div>
                <div class="note-ai-sec-label">
                  <span>Missing / Recommended to Add (${missing.length})</span>
                </div>
                <div class="note-ai-gap-list">${missing.map((m, idx) => {
                  const resolved = resolveGapBlock(m, gapBlocks);
                  const snippetRaw = resolved ? resolved.block.text.replace(/\[\[IMAGE_\d+\]\]/g, 'Image').slice(0, 42) : '';
                  const snippet = snippetRaw ? `${snippetRaw}${resolved.block.text.length > 42 ? '…' : ''}` : '';
                  const hintText = m.anchorHint ? String(m.anchorHint).trim() : (snippet ? `${resolved.placement === 'before' ? 'Before' : 'After'} "${snippet}"` : '');
                  const locLabel = resolved
                    ? `${resolved.placement === 'before' ? 'Before' : 'After'} · ${hintText}`
                    : 'At end of notes (new topic)';
                  const primaryLabel = resolved
                    ? (resolved.placement === 'before' ? 'Insert Before Topic' : 'Insert After Topic')
                    : 'Insert at Bottom';
                  return `
                    <div class="note-ai-gap-card">
                      <div class="note-ai-gap-copy">
                        <strong>${esc(m.title || `Topic ${idx + 1}`)}</strong>
                        <div>${formatInlineSafe(m.detail || m.insertText || '')}</div>
                        <span class="note-ai-loc-pill${resolved ? '' : ' is-end'}" title="${esc(snippet || locLabel)}">${esc(locLabel)}</span>
                      </div>
                      <div class="note-ai-gap-actions">
                        <button type="button" class="btn small soft" data-gap-insert="${idx}">${esc(primaryLabel)}</button>
                        ${resolved ? `<button type="button" class="link-btn" data-gap-bottom="${idx}" style="font-size:11px;color:var(--muted)">Or add at bottom</button>` : ''}
                      </div>
                    </div>`;
                }).join('')}</div>
              </div>` : ''}
            <div class="note-ai-done-card" id="noteAiFinalizedBanner" hidden>
              <span class="note-ai-done-ico" aria-hidden="true">✓</span>
              <div>
                <h4>All Done — Notes Finalized!</h4>
                <p>All identified gaps have been added into your notes. You are ready to move on!</p>
              </div>
            </div>
            ${inaccuracies.length ? `
              <div class="note-ai-warn-box">
                <strong style="display:block;margin-bottom:4px">Double-Check These Details</strong>
                <ul style="margin:0;padding-left:18px">${inaccuracies.map(x => `<li>${formatInlineSafe(x)}</li>`).join('')}</ul>
              </div>` : ''}
          </div>
          <div class="note-ai-panel-foot">
            <span class="small" id="noteAiGapFootHint">${isDoneNow ? 'No genuine gaps found—avoid adding extra fluff.' : (resolvedOffTopics.length ? 'Off-topic sections are marked in amber in your editor—move or keep them anytime.' : (hasAnySmartSpot ? 'AI matched each gap directly to its related section in your notes.' : 'Inserted points are added cleanly at the end of your note.'))}</span>
            <div style="display:flex;gap:8px;margin-left:auto">
              ${missing.length > 1 ? `<button type="button" class="btn small soft" id="noteAiInsertAllBtn">${hasAnySmartSpot ? 'Smart Insert All' : 'Insert All at Bottom'}</button>` : ''}
              <button type="button" class="btn small primary" id="noteAiDoneBtn">Done</button>
            </div>
          </div>`;

        const markFinalizedIfAllInserted = () => {
          if (!missing.length || resolvedOffTopics.some(ot => !ot.handled)) return;
          const remaining = [...noteAiPanelEl.querySelectorAll('[data-gap-insert]')].some(b => !b.disabled);
          if (!remaining && inaccuracies.length === 0) {
            const doneCovered = [...new Set([...covered, ...missing.map(m => m.title).filter(Boolean)])];
            const ratioTotal = Math.max(totalObj, doneCovered.length);
            const ratioEl = $('#noteAiGapRatio');
            if (ratioEl) ratioEl.textContent = `${ratioTotal} / ${ratioTotal} covered`;
            gapCacheByTopic[t.id] = {
              htmlSnapshot: sanitizeNoteHtml(readCleanEditorHtml()),
              data: {
                isComplete: true,
                coveredWell: doneCovered,
                missingTopics: [],
                inaccuracies: [],
                offTopicAlerts: [],
                coveredCount: ratioTotal,
                totalObjectives: ratioTotal,
                verdict: `All ${ratioTotal} core objectives for ${lessonTag} are covered and finalized!`
              }
            };
            const banner = $('#noteAiFinalizedBanner');
            if (banner) banner.hidden = false;
            const footHint = $('#noteAiGapFootHint');
            if (footHint) footHint.textContent = 'Notes finalized — no further gap check needed.';
            const allBtn = $('#noteAiInsertAllBtn');
            if (allBtn) allBtn.hidden = true;
          }
        };

        noteAiPanelEl.querySelectorAll('[data-offtopic-move]').forEach(btn => {
          btn.onclick = () => {
            const idx = Number(btn.dataset.offtopicMove);
            const ot = resolvedOffTopics[idx];
            if (!ot || ot.handled) return;
            const res = transferNotesToTopic(ot.targetTopic, ot.blockRefs, ot.scope);
            if (!res.ok) return;
            ot.handled = true;
            btn.disabled = true;
            const badge = formatTopicBadge(ot.targetTopic);
            btn.textContent = `Moved to ${badge} ✓`;
            const keepBtn = noteAiPanelEl.querySelector(`[data-offtopic-keep="${idx}"]`);
            if (keepBtn) keepBtn.hidden = true;
            toast(`Moved to ${badge}: ${ot.targetTopic.title}`);
          };
        });
        noteAiPanelEl.querySelectorAll('[data-offtopic-open]').forEach(btn => {
          btn.onclick = () => {
            const ot = resolvedOffTopics[Number(btn.dataset.offtopicOpen)];
            if (!ot?.targetTopic) return;
            closeNoteAiModal();
            openTopic(ot.targetTopic.id, 'notes');
          };
        });
        noteAiPanelEl.querySelectorAll('[data-offtopic-keep]').forEach(btn => {
          btn.onclick = () => {
            const idx = Number(btn.dataset.offtopicKeep);
            const ot = resolvedOffTopics[idx];
            if (!ot) return;
            ot.handled = true;
            clearOfftopicMarks(ot.blockRefs);
            const card = noteAiPanelEl.querySelector(`[data-offtopic-card="${idx}"]`);
            if (card) card.style.opacity = '.68';
            btn.disabled = true;
            btn.textContent = 'Kept Here';
            const moveBtn = noteAiPanelEl.querySelector(`[data-offtopic-move="${idx}"]`);
            if (moveBtn) moveBtn.disabled = true;
          };
        });

        $('#noteAiCloseBtn').onclick = closeNoteAiModal;
        $('#noteAiDoneBtn').onclick = closeNoteAiModal;
        $('#noteAiRetryBtn').onclick = () => retryFn(true);
        noteAiPanelEl.querySelectorAll('[data-gap-insert]').forEach(btn => {
          btn.onclick = () => {
            const idx = Number(btn.dataset.gapInsert);
            const item = missing[idx];
            if (!item || btn.disabled) return;
            const text = String(item.insertText || `${item.title || ''}${item.detail ? ` — ${item.detail}` : ''}`).trim();
            if (!text) return;
            const modePlaced = insertGapBulletSmart(item, text, gapBlocks, anchorState, false);
            btn.disabled = true;
            btn.textContent = 'Inserted ✓';
            const altBtn = noteAiPanelEl.querySelector(`[data-gap-bottom="${idx}"]`);
            if (altBtn) altBtn.hidden = true;
            markFinalizedIfAllInserted();
            toast(modePlaced === 'bottom' ? 'Added point at bottom of notes.' : `Inserted ${modePlaced} matching topic in your notes.`);
          };
        });
        noteAiPanelEl.querySelectorAll('[data-gap-bottom]').forEach(btn => {
          btn.onclick = () => {
            const idx = Number(btn.dataset.gapBottom);
            const item = missing[idx];
            const mainBtn = noteAiPanelEl.querySelector(`[data-gap-insert="${idx}"]`);
            if (!item || !mainBtn || mainBtn.disabled) return;
            const text = String(item.insertText || `${item.title || ''}${item.detail ? ` — ${item.detail}` : ''}`).trim();
            if (!text) return;
            insertGapBulletSmart(item, text, gapBlocks, anchorState, true);
            mainBtn.disabled = true;
            mainBtn.textContent = 'Inserted ✓';
            btn.hidden = true;
            markFinalizedIfAllInserted();
            toast('Added point at bottom of notes.');
          };
        });
        $('#noteAiInsertAllBtn')?.addEventListener('click', () => {
          let added = 0;
          noteAiPanelEl.querySelectorAll('[data-gap-insert]').forEach(btn => {
            if (btn.disabled) return;
            const idx = Number(btn.dataset.gapInsert);
            const item = missing[idx];
            const text = String(item?.insertText || `${item?.title || ''}${item?.detail ? ` — ${item.detail}` : ''}`).trim();
            if (!text) return;
            insertGapBulletSmart(item, text, gapBlocks, anchorState, false);
            btn.disabled = true;
            btn.textContent = 'Inserted ✓';
            const altBtn = noteAiPanelEl.querySelector(`[data-gap-bottom="${idx}"]`);
            if (altBtn) altBtn.hidden = true;
            added++;
          });
          markFinalizedIfAllInserted();
          if (added) toast(`Inserted ${added} bullet${added === 1 ? '' : 's'} into matching sections.`);
        });
      };

      const renderNoteAiFormatPreview = (data, beforeHtml, images, formatOpts, retryFn) => {
        if (typeof formatOpts === 'function') { retryFn = formatOpts; formatOpts = {}; }
        if (!noteAiPanelEl) return;
        const svc = window.TierOneAiNotes;
        const summary = String(data?.summary || '').trim();
        let rawMd = String(data?.formattedMarkdown || '').trim();
        if (summary && !/interview summary/i.test(rawMd)) {
          rawMd = `> **Interview Summary:** ${summary}\n\n${rawMd}`;
        }
        const rawHtml = svc.markdownToSafeNoteHtml(rawMd, sanitizeNoteUrl, formatOpts || {});
        const restored = svc.restoreImageTokensInHtml(rawHtml, images, sanitizeNoteHtml);
        const finalCleanHtml = sanitizeNoteHtml(restored.html);
        const beforeDisplay = beforeHtml || '<p class="small">Empty notes</p>';
        const audit = data?.audit || null;
        const chunksCount = Number(audit?.chunksProcessed || 1);
        const hasRisk = Boolean(audit?.hasDataLossRisk);
        const missingCmds = Array.isArray(audit?.missingCommands) ? audit.missingCommands : [];
        const missingUrls = Array.isArray(audit?.missingUrls) ? audit.missingUrls : [];
        const cm = data?.changesMade || null;
        const dupsCut = Array.isArray(cm?.duplicatesRemoved) ? cm.duplicatesRemoved.filter(Boolean) : [];
        const clutterCut = Array.isArray(cm?.clutterRemoved) ? cm.clutterRemoved.filter(Boolean) : [];
        const styleSummary = cm?.stylingApplied ? String(cm.stylingApplied).trim() : '';
        const reviewNote = cm?.editorialReviewNote ? String(cm.editorialReviewNote).trim() : '';
        const hasCleanupCard = Boolean(dupsCut.length || clutterCut.length || styleSummary || reviewNote);
        const formatWrongTopic = resolveSuggestedTopic(data?.wrongTopicSuggestion);

        openNoteAiModal(true);
        noteAiPanelEl.innerHTML = `
          <div class="note-ai-panel-head">
            <div class="note-ai-panel-title"><span>Clean &amp; Format Preview</span><span class="note-ai-model-pill">${esc(data?._model || window.TierOneAiNotes?.getPreferredModelLabel?.() || 'gemini-4-hydrogen')}</span></div>
            <div style="display:flex;align-items:center;gap:6px">
              <button type="button" class="btn small" id="noteAiRetryBtn">Regenerate</button>
              <button type="button" class="auth-close-x" id="noteAiCloseBtn" style="position:static" aria-label="Close AI preview">✕</button>
            </div>
          </div>
          <div class="note-ai-panel-body">
            ${formatWrongTopic ? `
              <div class="note-ai-offtopic-card">
                <div class="note-ai-offtopic-head">
                  <div>
                    <strong>Possible Wrong Topic Section${data.wrongTopicSuggestion?.excerpt ? ` (${esc(data.wrongTopicSuggestion.excerpt)})` : ''}</strong>
                    <div>${formatInlineSafe(data.wrongTopicSuggestion?.reason || `These notes look closer to ${formatTopicBadge(formatWrongTopic)}: ${formatWrongTopic.title}.`)}</div>
                  </div>
                  <span class="note-ai-offtopic-target">Suggested → ${esc(formatTopicBadge(formatWrongTopic))}: ${esc(formatWrongTopic.title)}</span>
                </div>
                <div class="note-ai-offtopic-actions">
                  ${data.wrongTopicSuggestion?.scope === 'all' ? `<button type="button" class="btn small accent" id="noteFmtMoveWrongBtn">Move Entire Note → ${esc(formatTopicBadge(formatWrongTopic))}</button>` : ''}
                  <button type="button" class="btn small soft" id="noteFmtOpenWrongBtn">Open ${esc(formatTopicBadge(formatWrongTopic))} ↗</button>
                </div>
              </div>` : ''}
            ${summary ? `<div class="note-ai-summary-banner"><strong>Interview Summary:</strong> ${formatInlineSafe(summary)}</div>` : ''}
            ${hasCleanupCard ? `
              <div class="note-ai-cleanup-card" id="noteAiCleanupCard">
                ${reviewNote ? `<div style="font-weight:600;color:var(--ink)">${formatInlineSafe(reviewNote)}</div>` : ''}
                ${dupsCut.length ? `<div class="note-ai-cleanup-row"><span class="note-ai-cleanup-tag is-dup">Merged ${dupsCut.length} duplicate${dupsCut.length === 1 ? '' : 's'}</span><span class="small">${dupsCut.map(esc).join(' · ')}</span></div>` : ''}
                ${clutterCut.length ? `<div class="note-ai-cleanup-row"><span class="note-ai-cleanup-tag">Cut ${clutterCut.length} clutter item${clutterCut.length === 1 ? '' : 's'}</span><span class="small">${clutterCut.map(esc).join(' · ')}</span></div>` : ''}
                ${styleSummary ? `<div class="note-ai-cleanup-row"><span class="note-ai-cleanup-tag is-style">Styling</span><span class="small">${esc(styleSummary)}</span></div>` : ''}
              </div>` : ''}
            ${audit ? (hasRisk ? `
              <div class="note-ai-warn-box">
                <strong>Safety Check (${esc(String(audit.retentionPct))}% core terms kept · ${audit.beforeWords} → ${audit.afterWords} words):</strong>
                ${missingCmds.length ? `<div>Commands missing from cleaned draft: ${missingCmds.map(c => `<code>${esc(c)}</code>`).join(', ')}</div>` : ''}
                ${missingUrls.length ? `<div>${missingUrls.length} link${missingUrls.length === 1 ? '' : 's'} omitted from cleaned draft.</div>` : ''}
                <div style="margin-top:4px">Compare Before vs After below or click <strong>Regenerate</strong> — your original note stays untouched unless you click Apply.</div>
              </div>` : `
              <div class="small" style="display:flex;align-items:center;gap:8px;flex-wrap:wrap">
                <span class="note-ai-covered-chip">✓ Commands, links &amp; core facts kept (${audit.beforeWords} → ${audit.afterWords} words)</span>
                ${chunksCount > 1 ? `<span class="pill">Processed in ${chunksCount} sections</span>` : ''}
              </div>`) : ''}
            ${images.length ? `
              <div class="small" style="display:flex;align-items:center;gap:8px;flex-wrap:wrap">
                <span class="note-ai-covered-chip">🖼 ${images.length} pasted image${images.length === 1 ? '' : 's'} preserved cleanly</span>
                ${restored.appendedMissing.length ? `<span>(${restored.appendedMissing.length} kept at bottom because AI omitted its marker)</span>` : ''}
              </div>` : ''}
            <div class="note-ai-diff-grid">
              <div class="note-ai-diff-col">
                <div class="note-ai-diff-col-head"><span>Before (Current Notes)</span></div>
                <div class="note-ai-preview-box" id="noteAiPreviewBefore"></div>
              </div>
              <div class="note-ai-diff-col">
                <div class="note-ai-diff-col-head"><span>After (Cleaned Preview)</span></div>
                <div class="note-ai-preview-box" id="noteAiPreviewAfter"></div>
              </div>
            </div>
          </div>
          <div class="note-ai-panel-foot">
            <span class="small">Review first—nothing changes until you click Apply.</span>
            <div style="display:flex;gap:8px;margin-left:auto">
              <button type="button" class="btn small" id="noteAiDiscardBtn">Discard</button>
              <button type="button" class="btn small accent" id="noteAiApplyBtn">Apply Changes</button>
            </div>
          </div>`;

        $('#noteAiPreviewBefore').innerHTML = beforeDisplay;
        $('#noteAiPreviewAfter').innerHTML = finalCleanHtml || beforeDisplay;

        $('#noteAiCloseBtn').onclick = closeNoteAiModal;
        $('#noteAiDiscardBtn').onclick = closeNoteAiModal;
        $('#noteAiRetryBtn').onclick = () => retryFn && retryFn();
        $('#noteFmtOpenWrongBtn')?.addEventListener('click', () => {
          if (!formatWrongTopic) return;
          closeNoteAiModal();
          openTopic(formatWrongTopic.id, 'notes');
        });
        $('#noteFmtMoveWrongBtn')?.addEventListener('click', () => {
          if (!formatWrongTopic) return;
          const res = transferNotesToTopic(formatWrongTopic, [], 'all');
          if (res.ok) {
            closeNoteAiModal();
            toast(`Moved note to ${formatTopicBadge(formatWrongTopic)}: ${formatWrongTopic.title}`);
          }
        });
        $('#noteAiApplyBtn').onclick = () => {
          editorEl.innerHTML = finalCleanHtml;
          clearSelectedImage();
          hideFloatBar();
          forceNewStep = true;
          queueNoteSave('action');
          closeNoteAiModal();
          toast('Formatted notes applied! Use Undo anytime to revert.');
        };
      };

      const renderNoteAiQuizResult = (data, retryFn) => {
        if (!noteAiPanelEl) return;
        const qs = Array.isArray(data?.questions) ? data.questions.slice(0, 5) : [];
        openNoteAiModal(false);
        noteAiPanelEl.innerHTML = `
          <div class="note-ai-panel-head">
            <div class="note-ai-panel-title"><span>Quiz Me on My Notes (${qs.length})</span><span class="note-ai-model-pill">${esc(data?._model || window.TierOneAiNotes?.getPreferredModelLabel?.() || 'gemini-4-hydrogen')}</span></div>
            <div style="display:flex;align-items:center;gap:6px">
              <button type="button" class="btn small" id="noteAiRetryBtn">New Questions</button>
              <button type="button" class="auth-close-x" id="noteAiCloseBtn" style="position:static" aria-label="Close AI quiz">✕</button>
            </div>
          </div>
          <div class="note-ai-panel-body">
            ${qs.length
              ? `<div class="note-ai-quiz-list">${qs.map((q, idx) => `
                  <div class="note-ai-quiz-card">
                    <div style="display:flex;align-items:center;justify-content:space-between;gap:8px;flex-wrap:wrap">
                      <span class="q-topic">Q${idx + 1}</span>
                      <span class="pill">${esc(q.type || 'L1 Interview')}</span>
                    </div>
                    <div class="note-ai-quiz-q">${formatInlineSafe(q.question || '')}</div>
                    <div>
                      <button type="button" class="btn small soft" data-note-quiz-toggle="${idx}" aria-expanded="false">Show Answer</button>
                    </div>
                    <div class="note-ai-quiz-ans" id="noteAiQuizAns${idx}" hidden>${formatInlineSafe(q.answer || '')}</div>
                  </div>`).join('')}</div>`
              : '<p class="small" style="margin:0">No questions returned. Click New Questions to try again.</p>'}
          </div>
          <div class="note-ai-panel-foot">
            <span class="small">Generated from your current Study Notes.</span>
            <button type="button" class="btn small primary" id="noteAiDoneBtn" style="margin-left:auto">Done</button>
          </div>`;

        $('#noteAiCloseBtn').onclick = closeNoteAiModal;
        $('#noteAiDoneBtn').onclick = closeNoteAiModal;
        $('#noteAiRetryBtn').onclick = () => retryFn();
        noteAiPanelEl.querySelectorAll('[data-note-quiz-toggle]').forEach(btn => {
          btn.onclick = () => {
            const ansEl = $(`#noteAiQuizAns${btn.dataset.noteQuizToggle}`);
            if (!ansEl) return;
            const opening = ansEl.hidden;
            ansEl.hidden = !opening;
            btn.setAttribute('aria-expanded', String(opening));
            btn.textContent = opening ? 'Hide Answer' : 'Show Answer';
          };
        });
      };

      const runNoteAiAction = async (mode, forceFresh = false) => {
        if (aiBusy) return;
        const svc = window.TierOneAiNotes;
        if (!svc) {
          toast('AI helper script failed to load. Hard refresh and try again.');
          return;
        }
        const plainText = editorEl.textContent.replace(/\u200B/g, '').trim();
        if (!plainText) {
          toast('Write some notes first before running AI review.');
          editorEl.focus({ preventScroll: true });
          return;
        }

        const beforeHtml = sanitizeNoteHtml(readCleanEditorHtml());
        if (mode === 'gaps' && !forceFresh && gapCacheByTopic[t.id]?.htmlSnapshot === beforeHtml) {
          const cached = gapCacheByTopic[t.id].data;
          const liveGapExtract = typeof svc.extractIndexedGapBlocks === 'function'
            ? svc.extractIndexedGapBlocks(editorEl, sanitizeNoteUrl)
            : { blocks: [] };
          renderNoteAiGapsResult(
            cached,
            liveGapExtract.blocks,
            fresh => runNoteAiAction('gaps', Boolean(fresh))
          );
          return;
        }

        const modeTitles = {
          gaps: 'Check for Gaps',
          format: 'Clean & Format Notes',
          quiz: 'Quiz Me on My Notes'
        };
        const modeLabel = modeTitles[mode] || 'Study Notes AI';
        const apiKey = svc.getGeminiApiKey(aiCfg);
        if (!apiKey) {
          openNoteAiKeyModal({
            contextText: `Add your Gemini API key to run "${modeLabel}" right inside TierOne.`,
            submitLabel: 'Save & Run',
            onSaved: () => {
              syncNoteAiKeyDot();
              runNoteAiAction(mode, forceFresh);
            }
          });
          return;
        }
        const gapExtract = mode === 'gaps' && typeof svc.extractIndexedGapBlocks === 'function'
          ? svc.extractIndexedGapBlocks(editorEl, sanitizeNoteUrl)
          : null;
        const stdExtract = !gapExtract ? svc.extractNotesWithImageTokens(editorEl, sanitizeNoteUrl) : null;
        const markdown = gapExtract ? gapExtract.indexedMarkdown : stdExtract.markdown;
        const images = gapExtract ? gapExtract.images : stdExtract.images;
        const gapBlocks = gapExtract ? gapExtract.blocks : [];
        const highlightColorMap = new Map(
          ((stdExtract && Array.isArray(stdExtract.highlights)) ? stdExtract.highlights : []).map(h => [h.text, h.bg])
        );
        const dominantBullet = editorEl.querySelector('ul[data-bullet]')?.getAttribute('data-bullet') || '';
        const dominantNum = editorEl.querySelector('ol[data-num]')?.getAttribute('data-num') || '';
        const formatRenderOpts = { highlightColorMap, defaultBullet: dominantBullet, defaultNum: dominantNum };
        const noteHeading = $('#noteTitleInput')?.value?.trim() || `Study Notes · ${lessonTag}`;
        const lessonCtx = {
          id: t.id,
          day: t.day,
          schedDay: t.day,
          module: topicModule(t.id).name,
          title: t.title,
          summary: t.intro || t.desc || '',
          focus: t.focus || [],
          focusGuides: t.focusGuides || []
        };
        const allTopicsCatalog = topics.map(tp => ({
          id: tp.id,
          day: tp.day,
          schedDay: tp.day,
          moduleIndex: topicModuleIndex(tp.id) + 1,
          title: tp.title
        }));

        if (activeAiAbort) { try { activeAiAbort.abort(); } catch {} }
        activeAiAbort = new AbortController();
        const localCtrl = activeAiAbort;
        const onLessonAbort = () => localCtrl.abort();
        noteAbort.signal.addEventListener('abort', onLessonAbort, { once: true });

        setLoadingState: {
          syncAiButtonsState(true);
          if (noteAiPanelEl) {
            const isLongFormat = mode === 'format' && markdown.length > 4500;
            const loadingMsgs = {
              gaps: `Checking your notes against Topic ${t.day} objectives…`,
              format: isLongFormat
                ? `Formatting long note cleanly in sections without dropping details${images.length ? ` (${images.length} image${images.length === 1 ? '' : 's'} preserved)` : ''}…`
                : (images.length
                  ? `Formatting notes cleanly (keeping ${images.length} pasted image${images.length === 1 ? '' : 's'} & highlights safe)…`
                  : 'Reorganizing notes cleanly into headings & bullets without dropping details…'),
              quiz: 'Generating 5 L1 Desktop Support questions from your notes…'
            };
            openNoteAiModal(mode === 'format');
            noteAiPanelEl.innerHTML = `
              <div class="note-ai-panel-head">
                <div class="note-ai-panel-title"><span>${esc(modeLabel)}</span><span class="note-ai-model-pill">${esc(svc.getPreferredModelLabel?.() || 'gemini-4-hydrogen')}</span></div>
                <button type="button" class="auth-close-x" id="noteAiCancelReqBtn" style="position:static" aria-label="Cancel AI request">✕</button>
              </div>
              <div class="note-ai-panel-body">
                <div class="note-ai-loading">
                  <span class="note-ai-spinner" aria-hidden="true"></span>
                  <span>${esc(loadingMsgs[mode] || 'Thinking…')}</span>
                </div>
              </div>`;
            $('#noteAiCancelReqBtn').onclick = closeNoteAiModal;
            break setLoadingState;
          }
        }

        try {
          const resp = await svc.callGeminiNotesApi({
            mode,
            lesson: lessonCtx,
            allTopics: allTopicsCatalog,
            noteHeading,
            markdown,
            imageCount: images.length,
            apiKey,
            signal: localCtrl.signal
          });
          if (noteAbort.signal.aborted || localCtrl.signal.aborted) return;

          const respData = (resp.data && typeof resp.data === 'object') ? { ...resp.data, _model: resp.model } : resp.data;
          if (mode === 'gaps') {
            renderNoteAiGapsResult(respData, gapBlocks, fresh => runNoteAiAction('gaps', Boolean(fresh)));
          } else if (mode === 'format') {
            renderNoteAiFormatPreview(respData, beforeHtml, images, formatRenderOpts, () => runNoteAiAction('format'));
          } else if (mode === 'quiz') {
            renderNoteAiQuizResult(respData, () => runNoteAiAction('quiz'));
          }
        } catch (err) {
          if (noteAbort.signal.aborted || err?.code === 'ABORTED') return;
          renderNoteAiPanelError(modeLabel, err, () => runNoteAiAction(mode));
        } finally {
          noteAbort.signal.removeEventListener('abort', onLessonAbort);
          if (activeAiAbort === localCtrl) activeAiAbort = null;
          syncAiButtonsState(false);
        }
      };

      const ulStyleBtn = $('#noteUlBtn');
      const ulPop = $('#noteUlPop');
      const olStyleBtn = $('#noteOlBtn');
      const olPop = $('#noteOlPop');

      const applyListShape = (listTag, shapeKey) => {
        const prevY = window.scrollY;
        const prevX = window.scrollX;
        restoreSelection();
        const sel = window.getSelection();
        const getAnchorEl = () => (sel?.anchorNode ? (sel.anchorNode.nodeType === 1 ? sel.anchorNode : sel.anchorNode.parentElement) : null);
        let curList = getAnchorEl()?.closest('ul,ol');

        if (shapeKey === 'none') {
          if (curList && editorEl.contains(curList)) {
            document.execCommand(curList.tagName === 'OL' ? 'insertOrderedList' : 'insertUnorderedList');
          }
        } else if (listTag === 'ul') {
          noteLastBulletShape = shapeKey;
          if (!curList || !editorEl.contains(curList) || curList.tagName !== 'UL') {
            document.execCommand('insertUnorderedList');
            curList = getAnchorEl()?.closest('ul');
          }
          const targetUls = [...editorEl.querySelectorAll('ul')].filter(u => sel && sel.rangeCount && sel.containsNode(u, true));
          if (curList && editorEl.contains(curList) && !targetUls.includes(curList)) targetUls.push(curList);
          targetUls.forEach(u => u.setAttribute('data-bullet', shapeKey));
        } else {
          const nObj = NOTE_NUMBER_STYLES.find(n => n.key === shapeKey) || NOTE_NUMBER_STYLES[0];
          noteLastNumberStyle = nObj.key;
          if (!curList || !editorEl.contains(curList) || curList.tagName !== 'OL') {
            document.execCommand('insertOrderedList');
            curList = getAnchorEl()?.closest('ol');
          }
          const targetOls = [...editorEl.querySelectorAll('ol')].filter(o => sel && sel.rangeCount && sel.containsNode(o, true));
          if (curList && editorEl.contains(curList) && !targetOls.includes(curList)) targetOls.push(curList);
          targetOls.forEach(o => {
            o.setAttribute('data-num', nObj.key);
            o.setAttribute('type', nObj.type);
          });
        }

        saveSelection();
        if (Math.abs(window.scrollY - prevY) > 2) window.scrollTo(prevX, prevY);
        syncFormatState();
        queueNoteSave('action');
      };

      const renderListPop = (popEl, listTag, closeFn) => {
        if (!popEl) return;
        const sel = window.getSelection();
        const anchorEl = sel?.anchorNode ? (sel.anchorNode.nodeType === 1 ? sel.anchorNode : sel.anchorNode.parentElement) : null;
        const curList = anchorEl?.closest(listTag);
        const isInList = Boolean(curList && editorEl.contains(curList));
        const activeKey = isInList
          ? (listTag === 'ul' ? (curList.getAttribute('data-bullet') || 'disc') : (curList.getAttribute('data-num') || 'decimal'))
          : '';

        if (listTag === 'ul') {
          popEl.innerHTML = `
            <div class="note-color-head">
              <span>Bullet Library</span>
              ${isInList ? '<button type="button" class="btn small" data-list-shape="none" style="min-height:24px;padding:2px 8px;font-size:11px">Turn off</button>' : '<span class="small" style="font-size:11px">Pick a style</span>'}
            </div>
            <div class="note-list-grid">
              ${NOTE_BULLET_STYLES.map(b => `
                <button type="button" class="note-list-tile${activeKey === b.key ? ' active' : ''}" data-list-shape="${esc(b.key)}" title="${esc(b.label)}" role="menuitem">
                  <span class="note-list-glyph">${esc(b.glyph)}</span>
                  <span class="note-list-lines" aria-hidden="true"><i></i><i></i></span>
                  <small>${esc(b.label)}</small>
                </button>`).join('')}
            </div>`;
        } else {
          popEl.innerHTML = `
            <div class="note-color-head">
              <span>Numbering Library</span>
              ${isInList ? '<button type="button" class="btn small" data-list-shape="none" style="min-height:24px;padding:2px 8px;font-size:11px">Turn off</button>' : '<span class="small" style="font-size:11px">Pick a style</span>'}
            </div>
            <div class="note-list-grid is-num">
              ${NOTE_NUMBER_STYLES.map(n => `
                <button type="button" class="note-list-tile${activeKey === n.key ? ' active' : ''}" data-list-shape="${esc(n.key)}" title="${esc(n.label)}" role="menuitem">
                  <span class="note-list-glyph" style="font-size:12.5px">${esc(n.glyph)}</span>
                  <span class="note-list-lines" aria-hidden="true"><i></i><i></i></span>
                  <small>${esc(n.label)}</small>
                </button>`).join('')}
            </div>`;
        }

        popEl.querySelectorAll('[data-list-shape]').forEach(tile => {
          tile.onmousedown = e => e.preventDefault();
          tile.onclick = () => {
            applyListShape(listTag, tile.dataset.listShape);
            closeFn();
          };
        });
      };

      const clampPopViewport = popEl => {
        popEl.style.left = '0';
        popEl.style.right = 'auto';
        const r = popEl.getBoundingClientRect();
        if (r.right > window.innerWidth - 12) {
          popEl.style.left = 'auto';
          popEl.style.right = '0';
          const r2 = popEl.getBoundingClientRect();
          if (r2.left < 12) popEl.style.right = `${Math.round(r2.left - 12)}px`;
        }
      };

      if (ulStyleBtn && ulPop) {
        ulStyleBtn.onmousedown = e => { e.preventDefault(); saveSelection(); };
        ulStyleBtn.onclick = e => {
          e.stopPropagation();
          hideFloatBar();
          if (olPop) { olPop.hidden = true; olStyleBtn?.setAttribute('aria-expanded', 'false'); }
          if (aiPop) { aiPop.hidden = true; aiBtn?.setAttribute('aria-expanded', 'false'); }
          if (topColorPop) { topColorPop.hidden = true; topColorMode = ''; }
          const opening = ulPop.hidden;
          if (opening) renderListPop(ulPop, 'ul', () => { ulPop.hidden = true; ulStyleBtn.setAttribute('aria-expanded', 'false'); });
          ulPop.hidden = !opening;
          ulStyleBtn.setAttribute('aria-expanded', String(opening));
          if (opening) clampPopViewport(ulPop);
        };
      }

      if (olStyleBtn && olPop) {
        olStyleBtn.onmousedown = e => { e.preventDefault(); saveSelection(); };
        olStyleBtn.onclick = e => {
          e.stopPropagation();
          hideFloatBar();
          if (ulPop) { ulPop.hidden = true; ulStyleBtn?.setAttribute('aria-expanded', 'false'); }
          if (aiPop) { aiPop.hidden = true; aiBtn?.setAttribute('aria-expanded', 'false'); }
          if (topColorPop) { topColorPop.hidden = true; topColorMode = ''; }
          const opening = olPop.hidden;
          if (opening) renderListPop(olPop, 'ol', () => { olPop.hidden = true; olStyleBtn.setAttribute('aria-expanded', 'false'); });
          olPop.hidden = !opening;
          olStyleBtn.setAttribute('aria-expanded', String(opening));
          if (opening) clampPopViewport(olPop);
        };
      }

      const shareBtn = $('#noteShareBtn');
      const sharePop = $('#noteSharePop');

      const toSafeFileSlug = raw => {
        const cleaned = String(raw || 'Study-Notes')
          .replace(/[^\w\s-]+/g, ' ')
          .trim()
          .replace(/\s+/g, '-')
          .slice(0, 64);
        return cleaned || `TierOne-Day-${schedDay}-Notes`;
      };

      const buildExportHtmlBody = (forWordDoc = false) => {
        const holder = document.createElement('div');
        holder.innerHTML = sanitizeNoteHtml(readCleanEditorHtml());
        holder.querySelectorAll('label.note-task').forEach(lbl => {
          const cb = lbl.querySelector('input[type="checkbox"]');
          const checked = Boolean(cb && cb.checked);
          if (cb) cb.remove();
          const markSpan = document.createElement('span');
          markSpan.textContent = checked ? '☑ ' : '☐ ';
          markSpan.style.fontWeight = '700';
          lbl.prepend(markSpan);
        });
        if (forWordDoc) {
          holder.querySelectorAll('ul[data-bullet]').forEach(ul => {
            const bKey = ul.getAttribute('data-bullet');
            if (['disc', 'circle', 'square'].includes(bKey)) {
              ul.style.listStyleType = bKey;
            } else {
              const bObj = NOTE_BULLET_STYLES.find(b => b.key === bKey);
              if (bObj) {
                const frag = document.createDocumentFragment();
                [...ul.children].forEach(li => {
                  const p = document.createElement('p');
                  p.style.margin = '0 0 4pt 18pt';
                  if (li.style.textAlign) p.style.textAlign = li.style.textAlign;
                  const sym = document.createElement('span');
                  sym.textContent = `${bObj.glyph}\u00A0\u00A0`;
                  p.appendChild(sym);
                  while (li.firstChild) p.appendChild(li.firstChild);
                  frag.appendChild(p);
                });
                ul.replaceWith(frag);
              }
            }
          });
          holder.querySelectorAll('ol[data-num]').forEach(ol => {
            const nKey = ol.getAttribute('data-num');
            if (nKey) ol.style.listStyleType = nKey;
          });
        }
        return holder.innerHTML.trim();
      };

      const downloadNoteBlob = (filename, mimeType, content) => {
        const blob = new Blob([content], { type: mimeType });
        const url = URL.createObjectURL(blob);
        const a = document.createElement('a');
        a.href = url;
        a.download = filename;
        document.body.appendChild(a);
        a.click();
        a.remove();
        setTimeout(() => URL.revokeObjectURL(url), 1000);
      };

      const exportNoteAction = async mode => {
        const textOnly = editorEl.textContent.replace(/\u200B/g, '').trim();
        const imgCount = editorEl.querySelectorAll('img').length;
        if (!textOnly && imgCount === 0) {
          toast('Write some notes first before exporting or sharing.');
          editorEl.focus({ preventScroll: true });
          return;
        }

        const noteHeading = $('#noteTitleInput')?.value?.trim() || `Study Notes · ${lessonTag}`;
        const slug = toSafeFileSlug(noteHeading);
        const dateStr = new Date().toLocaleDateString('en-IN', { day: 'numeric', month: 'short', year: 'numeric' });
        const exportHtml = buildExportHtmlBody(mode === 'doc');
        const extracted = window.TierOneAiNotes?.extractNotesWithImageTokens
          ? window.TierOneAiNotes.extractNotesWithImageTokens(editorEl, sanitizeNoteUrl)
          : { markdown: editorEl.innerText.trim(), images: [] };
        const mdBody = extracted.markdown || editorEl.innerText.trim();

        if (mode === 'doc') {
          const wordDoc = `<!DOCTYPE html>
<html xmlns:o="urn:schemas-microsoft-com:office:office" xmlns:w="urn:schemas-microsoft-com:office:word" xmlns="http://www.w3.org/TR/REC-html40">
<head>
<meta charset="utf-8">
<title>${esc(noteHeading)}</title>
<!--[if gte mso 9]><xml><w:WordDocument><w:View>Print</w:View><w:Zoom>100</w:Zoom></w:WordDocument></xml><![endif]-->
<style>
  body { font-family: Calibri, "Segoe UI", Arial, sans-serif; font-size: 11pt; line-height: 1.55; color: #141413; margin: 24pt; }
  .doc-meta { font-size: 9pt; color: #c84b24; font-weight: bold; text-transform: uppercase; letter-spacing: 0.5pt; margin-bottom: 4pt; }
  h1.doc-title { font-size: 20pt; margin: 0 0 4pt; color: #141413; }
  .doc-sub { font-size: 9.5pt; color: #57534e; margin: 0 0 14pt; padding-bottom: 10pt; border-bottom: 1.5pt solid #e5e2da; }
  h1 { font-size: 18pt; margin: 14pt 0 6pt; }
  h2 { font-size: 14pt; margin: 12pt 0 5pt; }
  h3 { font-size: 12pt; margin: 10pt 0 4pt; }
  p { margin: 0 0 7pt; }
  code { font-family: Consolas, monospace; font-size: 10pt; background: #f4f3ef; padding: 1pt 4pt; }
  pre { font-family: Consolas, monospace; font-size: 9.5pt; background: #f4f3ef; padding: 8pt; border: 1pt solid #e5e2da; white-space: pre-wrap; }
  blockquote { margin: 8pt 0; padding: 6pt 10pt; border-left: 3pt solid #c84b24; background: #faf9f6; color: #3d3c38; }
  img { max-width: 540px; height: auto; }
  a { color: #c84b24; text-decoration: underline; }
</style>
</head>
<body>
  <div class="doc-meta">TierOne · Day ${esc(schedDay)} · ${esc(t.phase)}</div>
  <h1 class="doc-title">${esc(noteHeading)}</h1>
  <div class="doc-sub">${esc(t.title)} · Exported ${esc(dateStr)}</div>
  ${exportHtml}
</body>
</html>`;
          downloadNoteBlob(`${slug}.doc`, 'application/msword;charset=utf-8', '\ufeff' + wordDoc);
          toast(`Exported Word document (${slug}.doc).`);
          return;
        }

        if (mode === 'md') {
          const fullMd = `# ${noteHeading}\n\n> TierOne · Day ${schedDay}: ${t.title} (${dateStr})\n\n${mdBody}\n`;
          downloadNoteBlob(`${slug}.md`, 'text/markdown;charset=utf-8', fullMd);
          toast(`Exported Markdown (${slug}.md).`);
          return;
        }

        if (mode === 'pdf') {
          const printSheet = $('#notePrintSheet');
          if (!printSheet) return;
          printSheet.innerHTML = `
            <div class="note-print-head">
              <div class="note-print-meta">TierOne · Day ${esc(schedDay)} · ${esc(t.phase)}</div>
              <h1 class="note-print-title">${esc(noteHeading)}</h1>
              <p class="note-print-sub">${esc(t.title)} · Exported ${esc(dateStr)}</p>
            </div>
            <div class="note-print-body">${exportHtml}</div>`;
          const prevDocTitle = document.title;
          document.title = slug;
          document.body.classList.add('is-printing-note');
          let cleanedPrint = false;
          const finishPrint = () => {
            if (cleanedPrint) return;
            cleanedPrint = true;
            document.body.classList.remove('is-printing-note');
            printSheet.innerHTML = '';
            document.title = prevDocTitle;
          };
          window.addEventListener('afterprint', finishPrint, { once: true });
          window.addEventListener('focus', () => setTimeout(finishPrint, 350), { once: true });
          requestAnimationFrame(() => window.print());
          return;
        }

        if (mode === 'copy') {
          const plainCopy = `${noteHeading}\n(${t.title})\n\n${mdBody}`;
          const richCopyHtml = `<h2>${esc(noteHeading)}</h2><p><em>${esc(t.title)}</em></p>${exportHtml}`;
          try {
            if (navigator.clipboard && window.ClipboardItem) {
              await navigator.clipboard.write([
                new ClipboardItem({
                  'text/html': new Blob([richCopyHtml], { type: 'text/html' }),
                  'text/plain': new Blob([plainCopy], { type: 'text/plain' })
                })
              ]);
              toast('Copied formatted notes! Paste into Word or Google Docs.');
              return;
            }
          } catch {}
          copyText(plainCopy, 'Notes copied to clipboard.');
          return;
        }

        if (mode === 'share') {
          const shareText = `${noteHeading}\n${t.title}\n\n${mdBody}\n\nPrepared with TierOne: https://tierone-prep.web.app/?tab=curriculum&day=${t.day}&sub=notes`;
          if (navigator.share) {
            try {
              await navigator.share({
                title: noteHeading,
                text: shareText,
                url: `https://tierone-prep.web.app/?tab=curriculum&day=${t.day}&sub=notes`
              });
              toast('Notes shared.');
              return;
            } catch (err) {
              if (err && err.name === 'AbortError') return;
            }
          }
          copyText(shareText, 'Share summary copied to clipboard!');
        }
      };

      if (shareBtn && sharePop) {
        shareBtn.onmousedown = e => e.preventDefault();
        shareBtn.onclick = e => {
          e.stopPropagation();
          hideFloatBar();
          if (aiPop) { aiPop.hidden = true; aiBtn?.setAttribute('aria-expanded', 'false'); }
          if (topColorPop) { topColorPop.hidden = true; topColorMode = ''; }
          const opening = sharePop.hidden;
          sharePop.hidden = !opening;
          shareBtn.setAttribute('aria-expanded', String(opening));
          if (opening) {
            const r = sharePop.getBoundingClientRect();
            if (r.left < 12) sharePop.style.right = `${Math.round(r.left - 12)}px`;
            else sharePop.style.right = '0';
          }
        };
        sharePop.querySelectorAll('[data-note-export]').forEach(item => {
          item.onmousedown = e => e.preventDefault();
          item.onclick = () => {
            sharePop.hidden = true;
            shareBtn.setAttribute('aria-expanded', 'false');
            exportNoteAction(item.dataset.noteExport);
          };
        });
      }

      const aiBtn = $('#noteAiPromptBtn');
      const aiPop = $('#noteAiPop');
      const aiKeyBtn = $('#noteAiKeyBtn');
      if (aiKeyBtn) {
        aiKeyBtn.onmousedown = e => e.preventDefault();
        aiKeyBtn.onclick = e => {
          e.stopPropagation();
          if (aiPop) aiPop.hidden = true;
          aiBtn?.setAttribute('aria-expanded', 'false');
          openNoteAiKeyModal({ onSaved: () => syncNoteAiKeyDot() });
        };
      }
      if (aiBtn && aiPop) {
        aiBtn.onmousedown = e => e.preventDefault();
        aiBtn.onclick = e => {
          e.stopPropagation();
          if (aiBusy) return;
          if (topColorPop) { topColorPop.hidden = true; topColorMode = ''; }
          const opening = aiPop.hidden;
          aiPop.style.left = '0';
          aiPop.style.right = 'auto';
          aiPop.hidden = !opening;
          aiBtn.setAttribute('aria-expanded', String(opening));
          if (opening) {
            const r = aiPop.getBoundingClientRect();
            if (r.right > window.innerWidth - 12) {
              aiPop.style.left = 'auto';
              aiPop.style.right = '0';
              const r2 = aiPop.getBoundingClientRect();
              if (r2.left < 12) {
                aiPop.style.right = `${Math.round(r2.left - 12)}px`;
              }
            }
          }
        };
        aiPop.querySelectorAll('[data-note-ai]').forEach(item => {
          item.onmousedown = e => e.preventDefault();
          item.onclick = () => {
            aiPop.hidden = true;
            aiBtn.setAttribute('aria-expanded', 'false');
            runNoteAiAction(item.dataset.noteAi);
          };
        });
      }

      const toggleTopColorPop = kind => {
        if (!topColorPop) return;
        if (!topColorPop.hidden && topColorMode === kind) {
          topColorPop.hidden = true;
          topColorMode = '';
          return;
        }
        topColorMode = kind;
        hideFloatBar();
        renderSwatchButtons(topColorPop, kind, false);
        topColorPop.style.left = '0';
        topColorPop.style.right = 'auto';
        topColorPop.style.maxHeight = '';
        topColorPop.hidden = false;
        const r = topColorPop.getBoundingClientRect();
        topColorPop.style.maxHeight = `${Math.max(220, window.innerHeight - Math.round(r.top) - 12)}px`;
        if (r.right > window.innerWidth - 12) {
          topColorPop.style.left = 'auto';
          topColorPop.style.right = '0';
          const r2 = topColorPop.getBoundingClientRect();
          if (r2.left < 12) topColorPop.style.right = `${Math.round(r2.left - 12)}px`;
        }
      };
      $('#noteTopColorBtn').onmousedown = e => { e.preventDefault(); saveSelection(); };
      $('#noteTopColorBtn').onclick = () => toggleTopColorPop('fore');
      $('#noteTopHlBtn').onmousedown = e => { e.preventDefault(); saveSelection(); };
      $('#noteTopHlBtn').onclick = () => toggleTopColorPop('hl');

      const toggleFloatSwatch = kind => {
        if (!floatSwatchRow) return;
        if (floatLinkRow) floatLinkRow.hidden = true;
        if (!floatSwatchRow.hidden && floatColorMode === kind) {
          floatSwatchRow.hidden = true;
          floatColorMode = '';
          return;
        }
        floatColorMode = kind;
        renderSwatchButtons(floatSwatchRow, kind, true);
        floatSwatchRow.hidden = false;
        requestAnimationFrame(() => {
          const rect = floatBar.getBoundingClientRect();
          if (rect.bottom > window.innerHeight - 10) {
            floatBar.style.top = `${Math.max(64, window.innerHeight - rect.height - 10)}px`;
          }
          if (rect.right > window.innerWidth - 10) {
            floatBar.style.left = `${Math.max(10, window.innerWidth - rect.width - 10)}px`;
          }
        });
      };
      $('#noteFloatColorBtn').onmousedown = e => { e.preventDefault(); saveSelection(); };
      $('#noteFloatColorBtn').onclick = () => toggleFloatSwatch('fore');
      $('#noteFloatHlBtn').onmousedown = e => { e.preventDefault(); saveSelection(); };
      $('#noteFloatHlBtn').onclick = () => toggleFloatSwatch('hl');

      $('#noteUndoBtn').onmousedown = e => e.preventDefault();
      $('#noteUndoBtn').onclick = () => applyHistoryStep(-1);
      $('#noteRedoBtn').onmousedown = e => e.preventDefault();
      $('#noteRedoBtn').onclick = () => applyHistoryStep(1);

      $$('#noteToolbar [data-cmd]').forEach(btn => {
        btn.onmousedown = e => e.preventDefault();
        btn.onclick = () => execNoteCmd(btn.dataset.cmd, false);
      });
      $$('#noteFloatBar [data-cmd]').forEach(btn => {
        btn.onmousedown = e => e.preventDefault();
        btn.onclick = () => execNoteCmd(btn.dataset.cmd, true);
      });
      const noteStyleBtn = $('#noteStyleBtn');
      const noteStylePop = $('#noteStylePop');
      if (noteStyleBtn && noteStylePop) {
        noteStyleBtn.onmousedown = e => { e.preventDefault(); saveSelection(); };
        noteStyleBtn.onclick = e => {
          e.stopPropagation();
          hideFloatBar();
          if (ulPop) { ulPop.hidden = true; ulStyleBtn?.setAttribute('aria-expanded', 'false'); }
          if (olPop) { olPop.hidden = true; olStyleBtn?.setAttribute('aria-expanded', 'false'); }
          if (aiPop) { aiPop.hidden = true; aiBtn?.setAttribute('aria-expanded', 'false'); }
          if (sharePop) { sharePop.hidden = true; shareBtn?.setAttribute('aria-expanded', 'false'); }
          if (topColorPop) { topColorPop.hidden = true; topColorMode = ''; }
          const opening = noteStylePop.hidden;
          noteStylePop.hidden = !opening;
          noteStyleBtn.setAttribute('aria-expanded', String(opening));
          if (opening) { syncFormatState(); clampPopViewport(noteStylePop); }
        };
        noteStylePop.querySelectorAll('[data-block-style]').forEach(item => {
          item.onmousedown = e => e.preventDefault();
          item.onclick = () => {
            const tag = item.dataset.blockStyle;
            noteStylePop.hidden = true;
            noteStyleBtn.setAttribute('aria-expanded', 'false');
            applyBlockStyle(tag, false);
          };
        });
      }
      $('#noteAllNotesBtn')?.addEventListener('click', openAllNotesModal);
      updateNotesHubBadges();
      if (pendingNoteHeadingScroll) {
        const want = pendingNoteHeadingScroll.toLowerCase();
        pendingNoteHeadingScroll = '';
        requestAnimationFrame(() => {
          const targetH = [...editorEl.querySelectorAll('h1,h2,h3,h4,h5,h6')]
            .find(h => h.textContent.replace(/\u200B/g, '').trim().toLowerCase() === want);
          if (targetH) {
            targetH.scrollIntoView({ behavior: 'smooth', block: 'center' });
            targetH.classList.add('note-heading-pulse');
            setTimeout(() => targetH.classList.remove('note-heading-pulse'), 1500);
          }
        });
      }

      $('#noteFontSelect').onmousedown = () => saveSelection();
      $('#noteFontSelect').onchange = e => applyFontFamily(e.target.value, false);
      $('#noteSizeSelect').onmousedown = () => saveSelection();
      $('#noteSizeSelect').onchange = e => applyFontSize(e.target.value, false);
      $('#noteFloatFormatSelect').onmousedown = () => saveSelection();
      $('#noteFloatFormatSelect').onchange = e => applyBlockStyle(e.target.value, true);
      $('#noteFloatFontSelect').onmousedown = () => saveSelection();
      $('#noteFloatFontSelect').onchange = e => applyFontFamily(e.target.value, true);
      $('#noteFloatSizeSelect').onmousedown = () => saveSelection();
      $('#noteFloatSizeSelect').onchange = e => applyFontSize(e.target.value, true);

      $('#noteFloatLinkBtn').onmousedown = e => { e.preventDefault(); saveSelection(); };
      $('#noteFloatLinkBtn').onclick = () => {
        if (!floatLinkRow) return;
        floatLinkRow.hidden = !floatLinkRow.hidden;
        if (!floatLinkRow.hidden) {
          floatLinkInput.value = '';
          requestAnimationFrame(() => {
            const rect = floatBar.getBoundingClientRect();
            if (rect.right > window.innerWidth - 10) {
              floatBar.style.left = `${Math.max(10, window.innerWidth - floatBar.offsetWidth - 10)}px`;
            }
            floatLinkInput.focus({ preventScroll: true });
          });
        }
      };
      const applyFloatLink = () => {
        const cleanHref = sanitizeNoteUrl(floatLinkInput.value, false);
        if (!cleanHref) { toast('Enter a valid https:// or http:// link.'); return; }
        const label = (savedRange ? savedRange.toString().trim() : '') || cleanHref;
        const a = document.createElement('a');
        a.href = cleanHref;
        a.target = '_blank';
        a.rel = 'noopener noreferrer';
        a.textContent = label;
        floatLinkRow.hidden = true;
        hideFloatBar();
        insertNodeAtCursor(a);
        insertNodeAtCursor(document.createTextNode(' '));
        queueNoteSave();
      };
      $('#noteFloatLinkSaveBtn').onmousedown = e => e.preventDefault();
      $('#noteFloatLinkSaveBtn').onclick = applyFloatLink;
      floatLinkInput.addEventListener('keydown', e => {
        if (e.key === 'Enter') { e.preventDefault(); applyFloatLink(); }
        else if (e.key === 'Escape') { e.preventDefault(); floatLinkRow.hidden = true; restoreSelection(); }
      });

      $('#noteLinkBtn').onmousedown = e => { e.preventDefault(); saveSelection(); };
      $('#noteLinkBtn').onclick = () => {
        const bar = $('#noteLinkBar');
        const opening = bar.hidden;
        $('#noteLinkInspect').hidden = true;
        bar.hidden = !opening;
        if (opening) {
          const selText = window.getSelection()?.toString().trim() || '';
          $('#noteLinkUrl').value = '';
          $('#noteLinkText').value = selText;
          $('#noteLinkUrl').focus();
        }
      };
      $('#noteLinkCancelBtn').onclick = () => {
        $('#noteLinkBar').hidden = true;
        restoreSelection();
      };
      const submitLink = () => {
        const cleanHref = sanitizeNoteUrl($('#noteLinkUrl').value, false);
        if (!cleanHref) { toast('Enter a valid https:// or http:// link.'); return; }
        const label = $('#noteLinkText').value.trim() || cleanHref;
        const a = document.createElement('a');
        a.href = cleanHref;
        a.target = '_blank';
        a.rel = 'noopener noreferrer';
        a.textContent = label;
        $('#noteLinkBar').hidden = true;
        insertNodeAtCursor(a);
        insertNodeAtCursor(document.createTextNode(' '));
        queueNoteSave();
      };
      $('#noteLinkInsertBtn').onclick = submitLink;
      ['noteLinkUrl', 'noteLinkText'].forEach(id => {
        $('#' + id).addEventListener('keydown', e => {
          if (e.key === 'Enter') { e.preventDefault(); submitLink(); }
          else if (e.key === 'Escape') { $('#noteLinkBar').hidden = true; restoreSelection(); }
        });
      });

      $('#noteInspectUnlinkBtn').onclick = () => {
        if (!inspectedLinkEl) return;
        const txt = document.createTextNode(inspectedLinkEl.textContent);
        inspectedLinkEl.replaceWith(txt);
        inspectedLinkEl = null;
        $('#noteLinkInspect').hidden = true;
        queueNoteSave();
      };

      $('#noteImgBtn').onmousedown = e => { e.preventDefault(); saveSelection(); };
      $('#noteImgBtn').onclick = () => $('#noteImgInput').click();
      $('#noteImgInput').onchange = async e => {
        const file = e.target.files?.[0];
        if (file) await insertImageFile(file);
        e.target.value = '';
      };

      const removeSelectedImage = () => {
        if (!selectedImgEl) return false;
        const p = selectedImgEl.closest('p');
        const prevSib = p?.previousElementSibling;
        const nextSib = p?.nextElementSibling;
        selectedImgEl.remove();
        if (p && !p.textContent.trim() && !p.querySelector('img')) p.remove();
        selectedImgEl = null;
        $('#noteRemoveImgBtn').hidden = true;
        forceNewStep = true;
        try {
          const r = document.createRange();
          const targetNode = (prevSib && editorEl.contains(prevSib)) ? prevSib : ((nextSib && editorEl.contains(nextSib)) ? nextSib : editorEl);
          r.selectNodeContents(targetNode);
          r.collapse(targetNode === prevSib || targetNode === editorEl ? false : true);
          const sel = window.getSelection();
          sel.removeAllRanges();
          sel.addRange(r);
          saveSelection();
        } catch {}
        queueNoteSave('action');
        return true;
      };
      $('#noteRemoveImgBtn').onclick = removeSelectedImage;

      $('#noteFocusBtn').onclick = () => {
        noteFocusMode = !noteFocusMode;
        const cw = $('.curriculum-wrap');
        if (cw) cw.classList.toggle('is-notes-expanded', noteFocusMode);
        $('#noteFocusBtn').textContent = noteFocusMode ? 'Show sidebar' : 'Expand ⤢';
      };
    }

    $$('#topicStatusSeg button').forEach(btn => {
      btn.onclick = () => {
        S.topicStatus[t.id] = btn.dataset.val;
        save();
        renderRail();
        renderLesson(t, currentLessonTab);
        toast(`${lessonTag} marked ${btn.textContent}`);
      };
    });
    $$('.tabs [data-tab]').forEach(btn => {
      btn.onclick = () => {
        renderLesson(t, btn.dataset.tab);
        syncUrlState(false);
      };
    });
    if (prevT) $('#prevDayBtn').onclick = () => openTopic(prevT.id);
    $('#completeNextBtn')?.addEventListener('click', () => {
      S.topicStatus[t.id] = 'completed';
      save();
      toast(`${lessonTag} completed!`);
      if (nextT) openTopic(nextT.id);
      else { renderRail(); renderLesson(t, currentLessonTab); }
    });
    $('#nextDayBtn')?.addEventListener('click', () => openTopic(nextT.id));
    $('#finishAllBtn')?.addEventListener('click', () => nav('interview'));
    if (currentView === 'curriculum') updateRouteSeoMeta();
  }

  /* Question Card */
  function renderQuestionCard(q, index, total, showTopic = true) {
    const rating = qStatus(q);
    const isScenario = q.level === 'Scenario';
    return `
      <article class="q-card is-${rating}" data-qid="${esc(q.id)}">
        <div class="q-top">
          <span class="q-topic">${showTopic ? `${esc(formatTopicCode(q.topicId))} · ${esc(q.topic)}` : `Question ${index} of ${total}`}</span>
          <span class="pill ${isScenario ? 'high' : ''}">${esc(q.level || q.type)}</span>
        </div>
        <h3>${esc(q.question)}</h3>
        <details class="answer-toggle" ${qBankExpanded ? 'open' : ''}>
          <summary>${qBankExpanded ? 'Hide suggested answer' : 'Show suggested answer'}</summary>
          <div class="answer-body">${formatRichText(q.answer)}</div>
        </details>
        <div class="q-foot">
          <span class="small">${esc(q.type)}</span>
          <div class="seg" data-q-seg="${esc(q.id)}">
            <button data-val="pending" class="${rating === 'pending' ? 'active' : ''}">Pending</button>
            <button data-val="doubt" class="${rating === 'doubt' ? 'active' : ''}">Doubt</button>
            <button data-val="completed" class="${rating === 'completed' ? 'active' : ''}">Mastered</button>
          </div>
        </div>
      </article>`;
  }

  function bindQuestionCardEvents(containerSel, onAfterChange) {
    $$(containerSel + ' [data-q-seg] button').forEach(btn => {
      btn.onclick = () => {
        const seg = btn.closest('[data-q-seg]');
        const qid = seg.dataset.qSeg;
        const val = btn.dataset.val;
        S.ratings[qid] = val;
        save();
        seg.querySelectorAll('button').forEach(b => b.classList.toggle('active', b.dataset.val === val));
        const card = seg.closest('.q-card');
        if (card) {
          card.classList.remove('is-pending', 'is-doubt', 'is-completed');
          card.classList.add(`is-${val}`);
        }
        if (onAfterChange) onAfterChange();
      };
    });
  }

  /* Interview Studio */
  function syncTopicDropdownForPhase() {
    const modVal = $('#qPhase').value;
    const prevTopic = $('#qTopic').value;
    const filteredTopics = modVal === '' ? topics : topics.filter(t => String(topicModuleIndex(t.id)) === modVal);
    $('#qTopic').innerHTML = '<option value="">All topics</option>' +
      filteredTopics.map(t => `<option value="${t.id}">Topic ${t.day} · ${esc(t.title)}</option>`).join('');
    if (filteredTopics.some(t => t.id === prevTopic)) $('#qTopic').value = prevTopic;
    else $('#qTopic').value = '';
  }

  function syncQStatusPills() {
    $$('#qStatsStrip [data-qstatus]').forEach(b => b.classList.toggle('active', b.dataset.qstatus === qStatusFilter));
  }

  function renderQuestions() {
    const term = $('#qSearch').value.trim().toLowerCase();
    const modVal = $('#qPhase').value;
    const topic = $('#qTopic').value;
    const hasFilters = Boolean(term || modVal !== '' || topic !== '' || qTypeFilter || qStatusFilter);
    $('#qResetFilters').hidden = !hasFilters;

    const list = questions.filter(q => {
      if (term && !(`${q.question} ${q.answer} ${q.topic} ${q.topicId}`).toLowerCase().includes(term)) return false;
      if (modVal !== '' && String(topicModuleIndex(q.topicId)) !== modVal) return false;
      if (topic && q.topicId !== topic) return false;
      if (qTypeFilter && q.type !== qTypeFilter) return false;
      if (qStatusFilter && qStatus(q) !== qStatusFilter) return false;
      return true;
    });

    const shown = list.slice(0, qPageLimit);
    $('#qResultCount').textContent = `Showing ${shown.length} of ${list.length} matching questions`;

    $('#questionList').innerHTML = shown.map((q, i) => renderQuestionCard(q, i + 1, list.length, true)).join('') ||
      '<div class="empty">No questions match these filters. Try clearing one filter.</div>';

    const pag = $('#qPagination');
    if (list.length > shown.length) {
      const rem = list.length - shown.length;
      pag.innerHTML = `
        <button class="btn" id="loadMoreQ">Show 25 more (${rem} left)</button>
        <button class="btn soft" id="showAllQ">Show all ${list.length}</button>`;
      $('#loadMoreQ').onclick = () => { qPageLimit += 25; renderQuestions(); };
      $('#showAllQ').onclick = () => { qPageLimit = list.length; renderQuestions(); };
    } else {
      pag.innerHTML = '';
    }

    bindQuestionCardEvents('#questionList');
    const expBtn = $('#qToggleAllBtn');
    if (expBtn) expBtn.textContent = qBankExpanded ? 'Collapse all' : 'Expand all';
  }

  function setInterviewMode(mode, pushUrl = true) {
    currentInterviewMode = mode;
    $$('#interviewModeSwitch button').forEach(b => b.classList.toggle('active', b.dataset.mode === mode));
    $('#bankPanel').hidden = mode !== 'bank';
    $('#quizPanel').hidden = mode !== 'quiz';
    $('#mockPanel').hidden = mode !== 'mock';
    if (mode === 'mock' && $('#mockTopicWrap')) $('#mockTopicWrap').hidden = $('#mockScope')?.value !== 'topic';
    if (mode === 'quiz' && !quizDeck.length) initQuiz();
    if (pushUrl && currentView === 'interview') syncUrlState(false);
    if (currentView === 'interview') updateRouteSeoMeta();
  }
  $$('#interviewModeSwitch button').forEach(btn => btn.onclick = () => setInterviewMode(btn.dataset.mode));
  $('#qToggleAllBtn').onclick = () => {
    qBankExpanded = !qBankExpanded;
    $$('#questionList details.answer-toggle').forEach(d => {
      d.open = qBankExpanded;
      syncAnswerSummary(d);
    });
    $('#qToggleAllBtn').textContent = qBankExpanded ? 'Collapse all' : 'Expand all';
  };

  $$('#qStatsStrip [data-qstatus]').forEach(btn => {
    btn.onclick = () => {
      qStatusFilter = btn.dataset.qstatus;
      qPageLimit = 25;
      syncQStatusPills();
      renderQuestions();
    };
  });
  $$('#qTypePills [data-qtype]').forEach(btn => {
    btn.onclick = () => {
      qTypeFilter = btn.dataset.qtype;
      qPageLimit = 25;
      $$('#qTypePills [data-qtype]').forEach(b => b.classList.toggle('active', b.dataset.qtype === qTypeFilter));
      renderQuestions();
    };
  });
  $('#qSearch').addEventListener('input', () => { qPageLimit = 25; renderQuestions(); });
  $('#qPhase').addEventListener('change', () => { syncTopicDropdownForPhase(); qPageLimit = 25; renderQuestions(); });
  $('#qTopic').addEventListener('change', () => { qPageLimit = 25; renderQuestions(); });
  $('#qResetFilters').onclick = () => {
    $('#qSearch').value = '';
    $('#qPhase').value = '';
    syncTopicDropdownForPhase();
    qTypeFilter = '';
    qStatusFilter = '';
    qPageLimit = 25;
    syncQStatusPills();
    $$('#qTypePills [data-qtype]').forEach(b => b.classList.toggle('active', b.dataset.qtype === ''));
    renderQuestions();
  };
  $('#qResetRatingsBtn').onclick = () => {
    openConfirmModal({
      title: 'Reset all questions to Pending?',
      body: 'This will set all Mastered and Doubt question ratings back to Pending. Your topics, labs, and notes will stay saved.',
      okLabel: 'Reset to Pending',
      okClass: 'danger',
      onConfirm: () => {
        S.ratings = {};
        qStatusFilter = 'pending';
        qPageLimit = 25;
        syncQStatusPills();
        save();
        renderQuestions();
        if (currentView === 'curriculum' || currentLessonTab === 'interview') {
          renderLesson(topicById(currentTopicId), currentLessonTab);
        }
        toast('All questions reset to Pending.');
      }
    });
  };

  /* AI Config UI */
  function syncAiLabels() {
    const hasLive = aiCfg.provider !== 'builtin' && Boolean(aiCfg.apiKey);
    const label = hasLive ? `AI Coach: ${aiCfg.provider === 'gemini' ? 'Gemini Live' : 'OpenAI Live'}` : 'AI Coach: Built-in';
    $('#toggleAiConfigBtn').textContent = `${label} ▾`;
    $('#mockAiBadge').textContent = hasLive ? `${aiCfg.provider === 'gemini' ? 'Gemini AI' : 'OpenAI AI'}` : 'Built-in Coach';
  }
  $('#toggleAiConfigBtn').onclick = () => {
    const box = $('#aiConfigBox');
    box.hidden = !box.hidden;
    $('#aiProvider').value = aiCfg.provider || 'builtin';
    $('#aiApiKey').value = aiCfg.apiKey || '';
  };
  $('#saveAiConfigBtn').onclick = () => {
    aiCfg = { provider: $('#aiProvider').value, apiKey: $('#aiApiKey').value.trim() };
    try { localStorage.setItem(AI_KEY, JSON.stringify(aiCfg)); } catch {}
    syncAiLabels();
    const dot = $('#noteAiKeyDot');
    if (dot && window.TierOneAiNotes) dot.hidden = !window.TierOneAiNotes.getGeminiApiKey(aiCfg);
    $('#aiConfigBox').hidden = true;
    toast(aiCfg.provider === 'builtin' || !aiCfg.apiKey ? 'Using built-in offline AI coach.' : 'Live AI key saved in browser.');
  };
  $('#clearAiConfigBtn').onclick = () => {
    aiCfg = { provider: 'builtin', apiKey: '' };
    $('#aiProvider').value = 'builtin';
    $('#aiApiKey').value = '';
    try { localStorage.removeItem(AI_KEY); } catch {}
    syncAiLabels();
    const dot = $('#noteAiKeyDot');
    if (dot && window.TierOneAiNotes) dot.hidden = !window.TierOneAiNotes.getGeminiApiKey(aiCfg);
    toast('AI key cleared.');
  };

  /* Voice Speech Recognition */
  const SpeechRec = window.SpeechRecognition || window.webkitSpeechRecognition;
  if (SpeechRec) {
    $('#mockMicBtn').hidden = false;
    $('#mockMicBtn').onclick = () => {
      if (isListening && speechRec) {
        speechRec.stop();
        return;
      }
      speechRec = new SpeechRec();
      speechRec.lang = 'en-IN';
      speechRec.interimResults = true;
      speechRec.continuous = true;
      const baseText = $('#mockUserAnswer').value.trim();
      speechRec.onstart = () => {
        isListening = true;
        $('#mockMicBtn').classList.add('mic-active');
        $('#mockMicLabel').textContent = 'Stop Mic';
      };
      speechRec.onresult = e => {
        let transcript = '';
        for (let i = 0; i < e.results.length; i++) transcript += e.results[i][0].transcript + ' ';
        $('#mockUserAnswer').value = (baseText ? baseText + ' ' : '') + transcript.trim();
      };
      speechRec.onerror = () => { isListening = false; resetMicBtn(); };
      speechRec.onend = () => { isListening = false; resetMicBtn(); };
      speechRec.start();
    };
  }
  function resetMicBtn() {
    const btn = $('#mockMicBtn');
    if (!btn) return;
    btn.classList.remove('mic-active');
    $('#mockMicLabel').textContent = 'Speak Answer';
  }

  /* Practical Offline L1 AI Evaluator + Optional Cloud AI Mentor */
  const STOP_WORDS = new Set([
    'the','and','for','that','this','with','from','your','have','will','what','when','where','which',
    'they','them','their','there','about','into','only','than','then','also','such','more','other',
    'some','could','should','would','before','after','first','using','user','users','device','system',
    'issue','problem','check','checks','make','need','needs','used','does','cannot','without','through',
    'company','organisation','approved','follow','process','procedure','record','collect','details',
    'personal','table','local','data','usually','often','different','between','example','common',
    'simple','basic','right','correct','must','always','never','every','many','several','various',
    'important','possible','helps','shows','handle','handles','work','working','works','looks','including',
    'exported','archived','associated','controlled','confirm','explain','ask','tell','give','keep','start'
  ]);
  const SYNONYMS = [
    ['ram', 'memory'],
    ['reboot', 'restart', 'power cycle'],
    ['nic', 'network adapter', 'network interface', 'wifi adapter', 'ethernet adapter'],
    ['aduc', 'dsa.msc', 'active directory users and computers'],
    ['owa', 'outlook on the web', 'webmail', 'browser'],
    ['cable', 'ethernet', 'patch cord', 'lan', 'wall port'],
    ['escalate', 'l2', 'network team', 'security team', 'identity team', 'admin', 'administrator'],
    ['dns', 'name resolution', 'nslookup'],
    ['dhcp', '169.254', 'apipa', 'lease'],
    ['spooler', 'print spooler', 'services.msc', 'spool'],
    ['safe mode', 'outlook.exe /safe', 'f4', 'f5'],
    ['credential manager', 'saved password', 'cached credential'],
    ['ipconfig', 'ip address', 'gateway']
  ];

  function normalizeCoachText(str) {
    return String(str || '').toLowerCase().replace(/[^\w\s/-]/g, ' ').replace(/\s+/g, ' ').trim();
  }
  function cleanKeywordPill(str) {
    return String(str || '').toLowerCase().replace(/[^\w\s/-]/g, '').replace(/^[-/]+|[-/]+$/g, '').trim();
  }
  function stripTrailingPunct(str) {
    return String(str || '').replace(/^[\s.,;:!?'"()]+|[\s.,;:!?'"()]+$/g, '').trim();
  }

  function textContainsTerm(haystack, term) {
    const h = normalizeCoachText(haystack);
    const t = cleanKeywordPill(term);
    if (!t) return false;
    if (h.includes(t)) return true;
    for (const group of SYNONYMS) {
      if (group.includes(t) && group.some(alt => h.includes(normalizeCoachText(alt)))) return true;
    }
    return false;
  }

  function evaluateAnswerOffline(q, userRaw) {
    const userRawLower = userRaw.toLowerCase();
    const user = normalizeCoachText(userRaw);
    const cmdHits = [];
    const cmdMisses = [];
    for (const cmd of KNOWN_CMDS) {
      const lc = cmd.toLowerCase();
      if (q.answer.toLowerCase().includes(lc)) {
        if (userRawLower.includes(lc) || userRawLower.includes(lc.split(' ')[0])) cmdHits.push(cmd);
        else cmdMisses.push(cmd);
      }
    }

    const uniqueKeywords = Array.isArray(q.keywords) && q.keywords.length
      ? [...new Set(q.keywords.map(cleanKeywordPill).filter(Boolean))].slice(0, 12)
      : [...new Set(
          q.answer.toLowerCase()
            .replace(/[^\w\s/-]/g, ' ')
            .split(/\s+/)
            .map(w => w.replace(/^[-/]+|[-/]+$/g, '').trim())
            .filter(w => w.length >= 4 && !STOP_WORDS.has(w) && !/^\d+$/.test(w))
        )].slice(0, 12);

    const hits = [];
    const misses = [];
    uniqueKeywords.forEach(kw => {
      if (textContainsTerm(user, kw)) hits.push(kw);
      else misses.push(kw);
    });

    const redFlags = [];
    if (/(ask|get|tell|share|collect).{0,20}(password|pin|otp|mfa code)/i.test(userRaw) && !/never|do not|don't/i.test(userRaw)) {
      redFlags.push('Security risk: Never ask a user for their password, PIN, or MFA code.');
    }
    if (/(disable|turn off|stop).{0,20}(firewall|defender|antivirus)/i.test(userRaw) && !/never|do not|don't/i.test(userRaw)) {
      redFlags.push('Security risk: Never disable Windows Defender or Firewall to test connectivity.');
    }
    if (/\bformat\b|\bdelete volume\b|\binitiali[sz]e\b/i.test(userRaw) && /raw|unallocated|partition|disk/i.test(q.question) && !/never|do not|don't/i.test(userRaw)) {
      redFlags.push('Data loss risk: Never format or initialise a disk containing user data.');
    }
    if (/delete.{0,15}(ost|pst)/i.test(userRaw) && !/never|do not|don't|backup/i.test(userRaw)) {
      redFlags.push('Data risk: Do not delete OST/PST files without backup & policy confirmation.');
    }

    const layerNotes = [];
    if (q.type === 'Troubleshooting') {
      const hasAskOrScope = /(ask|when|error|other|many|floor|scope|one user|everyone|verify)/i.test(user);
      const hasVerifyOrDoc = /(test|confirm|validate|document|ticket|note|escalat)/i.test(user);
      if (!hasAskOrScope) layerNotes.push('Start by clarifying scope (1 user vs. many) and exact error.');
      if (!hasVerifyOrDoc) layerNotes.push('Finish by validating the fix with the user, documenting, or escalating.');
    }

    const totalChecks = uniqueKeywords.length + cmdHits.length + cmdMisses.length;
    const matched = hits.length + cmdHits.length;
    let score = totalChecks ? Math.round((matched / totalChecks) * 100) : 50;
    if (userRaw.trim().split(/\s+/).length >= 18) score = Math.min(100, score + 10);
    if (redFlags.length) score = Math.max(15, score - 30);

    const verdict = redFlags.length
      ? 'Safety Flag — Revise'
      : score >= 70 ? 'Strong Answer' : score >= 45 ? 'Partial — Add Key Details' : 'Needs Revision';
    const tier = redFlags.length ? 'low' : score >= 70 ? 'good' : score >= 45 ? 'mid' : 'low';

    return {
      source: 'Built-in L1 Coach',
      score,
      tier,
      verdict,
      hits: [...new Set([...cmdHits, ...hits])].slice(0, 8),
      misses: [...new Set([...cmdMisses, ...misses])].slice(0, 7),
      redFlags,
      coaching: layerNotes.length
        ? layerNotes.join(' ')
        : (score >= 70 ? 'Solid coverage of core checks and L1 boundaries. Compare with the official answer for polish.' : 'Include the missing keywords/commands above and structure your steps from simplest check to escalation.')
    };
  }

  async function evaluateWithCloudAI(q, userRaw) {
    const sysPrompt =
      'You are a senior Indian corporate IT Infrastructure Lead interviewing an entry-level L1 Desktop Support Engineer. ' +
      'Evaluate the candidate answer against the question and reference answer. ' +
      'Return ONLY valid JSON with keys: score (0-100 integer), verdict (short string), strengths (array of up to 4 short strings), ' +
      'missed (array of up to 4 short strings), coaching (2 concise practical sentences), followUp (1 realistic interview follow-up question).';
    const userMsg = `Question: ${q.question}\nReference Answer: ${q.answer}\nCandidate Answer: ${userRaw}`;

    if (aiCfg.provider === 'gemini') {
      const svc = window.TierOneAiNotes;
      if (svc && typeof svc.callGeminiRaw === 'function') {
        const { model, rawText } = await svc.callGeminiRaw({
          systemPrompt: sysPrompt,
          userPrompt: userMsg,
          apiKey: aiCfg.apiKey,
          responseMimeType: 'application/json',
          maxOutputTokens: 2048
        });
        const cleaned = String(rawText || '').trim().replace(/^```(?:json)?\s*/i, '').replace(/\s*```$/, '').trim();
        const fb = cleaned.indexOf('{');
        const lb = cleaned.lastIndexOf('}');
        const jsonStr = (fb !== -1 && lb > fb) ? cleaned.slice(fb, lb + 1) : cleaned;
        return { source: `Gemini (${model})`, ...JSON.parse(jsonStr) };
      }
      const url = `https://generativelanguage.googleapis.com/v1beta/models/gemini-4-hydrogen:generateContent?key=${encodeURIComponent(aiCfg.apiKey)}`;
      const res = await fetch(url, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          systemInstruction: { parts: [{ text: sysPrompt }] },
          contents: [{ role: 'user', parts: [{ text: userMsg }] }],
          generationConfig: { responseMimeType: 'application/json' }
        })
      });
      if (!res.ok) throw new Error('Gemini API error ' + res.status);
      const data = await res.json();
      const raw = (data?.candidates?.[0]?.content?.parts || []).filter(p => !p.thought && typeof p.text === 'string').map(p => p.text).join('\n').trim();
      return { source: 'Gemini Live AI', ...JSON.parse(raw) };
    }

    if (aiCfg.provider === 'openai') {
      const res = await fetch('https://api.openai.com/v1/chat/completions', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json', 'Authorization': `Bearer ${aiCfg.apiKey}` },
        body: JSON.stringify({
          model: 'gpt-4o-mini',
          response_format: { type: 'json_object' },
          temperature: 0.3,
          messages: [{ role: 'system', content: sysPrompt }, { role: 'user', content: userMsg }]
        })
      });
      if (!res.ok) throw new Error('OpenAI API error ' + res.status);
      const data = await res.json();
      const raw = data?.choices?.[0]?.message?.content || '';
      return { source: 'OpenAI Live AI', ...JSON.parse(raw) };
    }
    throw new Error('No cloud provider');
  }

  function renderAiFeedback(fb, q) {
    const box = $('#mockAiFeedback');
    const score = Number(fb.score ?? 50);
    const tier = fb.tier || (score >= 70 ? 'good' : score >= 45 ? 'mid' : 'low');
    const hits = [...new Set((fb.hits || fb.strengths || []).map(stripTrailingPunct).filter(Boolean))];
    const misses = [...new Set((fb.misses || fb.missed || []).map(stripTrailingPunct).filter(Boolean))];
    const redFlags = fb.redFlags || [];
    const recStatus = (!redFlags.length && score >= 70) ? 'completed' : 'doubt';

    box.hidden = false;
    box.innerHTML = `
      <div class="ai-feedback-card">
        <div class="ai-feedback-head">
          <div style="display:flex;align-items:center;gap:8px;flex-wrap:wrap">
            <span class="ai-score-pill ${tier}">${score}% · ${esc(fb.verdict || 'Evaluated')}</span>
            <span class="small">${esc(fb.source || 'AI Coach')}</span>
          </div>
          <button type="button" class="btn small ${recStatus === 'completed' ? 'green' : 'amber'}" id="applyRecommendedRating">
            Mark ${recStatus === 'completed' ? 'Mastered' : 'Doubt'} &amp; Next →
          </button>
        </div>

        ${redFlags.length ? `<div class="ai-fb-section"><b>L1 Safety Alerts</b><div class="ai-chip-row">${redFlags.map(f => `<span class="ai-chip warn">${esc(f)}</span>`).join('')}</div></div>` : ''}
        ${hits.length ? `<div class="ai-fb-section"><b>Covered</b><div class="ai-chip-row">${hits.map(h => `<span class="ai-chip hit">${esc(h)}</span>`).join('')}</div></div>` : ''}
        ${misses.length ? `<div class="ai-fb-section"><b>Missing / Add Next Time</b><div class="ai-chip-row">${misses.map(m => `<span class="ai-chip miss">${esc(m)}</span>`).join('')}</div></div>` : ''}
        ${fb.coaching ? `<div class="ai-fb-section"><b>Coach Feedback</b><div style="color:var(--ink2)">${esc(fb.coaching)}</div></div>` : ''}
        ${fb.followUp ? `<div class="ai-fb-section"><b>Follow-Up Cross-Question</b><div style="color:var(--ink2);font-style:italic">${esc(fb.followUp)}</div></div>` : ''}
      </div>`;

    $('#applyRecommendedRating').onclick = () => {
      captureCurrentMockAnswer(q);
      S.ratings[q.id] = recStatus;
      mockSessionRatings[q.id] = recStatus;
      save();
      if (mockIndex < mockSet.length - 1) { mockIndex++; renderMockQuestion(); }
      else finishMock();
    };
  }

  /* Mock Simulator */
  function setMockStepper(stage) {
    const order = ['setup', 'active', 'summary'];
    const idx = order.indexOf(stage);
    $('#mockStepper').classList.toggle('is-wide', stage === 'active');
    $$('#mockStepper .mock-step').forEach((el, i) => {
      el.classList.toggle('active', i === idx);
      el.classList.toggle('done', i < idx);
    });
  }
  function stopMockTimer() {
    clearInterval(mockTimerId);
    mockTimerId = null;
  }
  function startMockTimer() {
    stopMockTimer();
    mockSeconds = 0;
    mockTimerPaused = false;
    mockQuestionStartMs = Date.now();
    updateTimerDisplay();
    mockTimerId = setInterval(() => {
      if (!mockTimerPaused) {
        mockSeconds++;
        updateTimerDisplay();
      }
    }, 1000);
  }
  function updateTimerDisplay() {
    const mins = String(Math.floor(mockSeconds / 60)).padStart(2, '0');
    const secs = String(mockSeconds % 60).padStart(2, '0');
    $('#mockTimerText').textContent = `${mins}:${secs}`;
    $('#mockTimerToggle').textContent = mockTimerPaused ? 'Resume' : 'Pause';
    const pill = $('#mockTimerPill');
    pill.classList.toggle('warn', mockSeconds >= 45 && mockSeconds < 60);
    pill.classList.toggle('over', mockSeconds >= 60);
  }
  $('#mockTimerToggle').onclick = () => { mockTimerPaused = !mockTimerPaused; updateTimerDisplay(); };

  function startMock(topicId = '') {
    let pool = [];
    const scope = $('#mockScope').value;
    const count = topicId ? 10 : Number($('#mockCount').value || 10);

    if (topicId) {
      pool = qForTopic(topicId);
    } else if (scope === 'topic') {
      const pickedId = $('#mockTopicSelect')?.value || getNextActiveTopic()?.id || 'D01';
      pool = qForTopic(pickedId);
    } else if (scope === 'plan') {
      const planSet = new Set(getPlanTopics().map(t => t.id));
      pool = questions.filter(q => planSet.has(q.topicId) && qStatus(q) !== 'completed');
      if (pool.length < count) pool = questions.filter(q => planSet.has(q.topicId));
      if (!pool.length) pool = questions.filter(q => qStatus(q) !== 'completed');
    } else if (scope === 'doubt') {
      pool = questions.filter(q => qStatus(q) === 'doubt');
      if (!pool.length) {
        toast('Your Doubt queue is empty — using Smart Mix.');
        pool = questions.filter(q => qStatus(q) !== 'completed');
      }
    } else if (scope === 'hr') {
      pool = questions.filter(q => q.type === 'HR / General' || q.topicId === 'D44');
    } else {
      const unmastered = questions.filter(q => qStatus(q) !== 'completed');
      pool = unmastered.length >= count ? unmastered : [...questions];
    }

    const copy = [...pool];
    mockSet = [];
    while (copy.length && mockSet.length < count) {
      const idx = Math.floor(Math.random() * copy.length);
      mockSet.push(copy.splice(idx, 1)[0]);
    }
    if (!mockSet.length) return;

    mockIndex = 0;
    mockSessionRatings = {};
    mockSessionDetails = {};
    syncAiLabels();
    setMockStepper('active');
    $('#mockSetupCard').hidden = true;
    $('#mockSummaryCard').hidden = true;
    $('#mockActiveCard').hidden = false;
    renderMockQuestion();
  }

  function captureCurrentMockAnswer(q) {
    if (!q) return;
    const prev = mockSessionDetails[q.id] || {};
    const ansEl = $('#mockUserAnswer');
    const ans = ansEl ? ansEl.value.trim() : (prev.userAnswer || '');
    let evalRes = prev.evalResult || null;
    if (ans && (!evalRes || prev.userAnswer !== ans)) {
      evalRes = evaluateAnswerOffline(q, ans);
    }
    const wallElapsed = mockQuestionStartMs ? Math.max(1, Math.round((Date.now() - mockQuestionStartMs) / 1000)) : 0;
    const stepSecs = mockSeconds > 0 ? mockSeconds : (ans ? wallElapsed : 0);
    mockSessionDetails[q.id] = {
      userAnswer: ans,
      evalResult: evalRes,
      seconds: (prev.seconds || 0) + stepSecs
    };
  }

  function renderMockQuestion() {
    if (isListening && speechRec) try { speechRec.stop(); } catch {}
    const q = mockSet[mockIndex];
    const saved = mockSessionDetails[q.id] || {};
    const pct = Math.round(((mockIndex + 1) / mockSet.length) * 100);
    $('#mockTopicLabel').textContent = `${formatTopicCode(q.topicId)} · ${q.type}`;
    $('#mockProgressText').textContent = `Question ${mockIndex + 1} of ${mockSet.length} · ${q.topic}`;
    $('#mockProgressBar').style.width = `${pct}%`;
    $('#mockQText').textContent = q.question;
    $('#mockAText').innerHTML = formatRichText(q.answer);
    $('#mockAnswerBox').open = false;
    syncAnswerSummary($('#mockAnswerBox'));
    $('#mockUserAnswer').value = saved.userAnswer || '';
    if (saved.evalResult) {
      renderAiFeedback(saved.evalResult, q);
    } else {
      $('#mockAiFeedback').hidden = true;
      $('#mockAiFeedback').innerHTML = '';
    }

    const currentRating = mockSessionRatings[q.id] || qStatus(q);
    $$('#mockRateSeg button').forEach(b => b.classList.toggle('active', b.dataset.val === currentRating));
    $$('#mockRateSeg button').forEach(b => {
      b.onclick = () => {
        const val = b.dataset.val;
        S.ratings[q.id] = val;
        mockSessionRatings[q.id] = val;
        save();
        $$('#mockRateSeg button').forEach(x => x.classList.toggle('active', x.dataset.val === val));
      };
    });

    $('#mockEvalBtn').onclick = async () => {
      const ans = $('#mockUserAnswer').value.trim();
      if (ans.length < 4) { toast('Write or speak a short answer first.'); $('#mockUserAnswer').focus(); return; }
      let fb;
      if (aiCfg.provider !== 'builtin' && aiCfg.apiKey) {
        $('#mockEvalBtn').disabled = true;
        $('#mockEvalBtn').textContent = 'Evaluating…';
        try {
          fb = await evaluateWithCloudAI(q, ans);
        } catch {
          toast('Cloud AI unreachable — using built-in L1 Coach.');
          fb = evaluateAnswerOffline(q, ans);
        } finally {
          $('#mockEvalBtn').disabled = false;
          $('#mockEvalBtn').textContent = 'Evaluate My Answer';
        }
      } else {
        fb = evaluateAnswerOffline(q, ans);
      }
      mockSessionDetails[q.id] = {
        userAnswer: ans,
        evalResult: fb,
        seconds: Math.max((mockSessionDetails[q.id]?.seconds || 0), mockSeconds)
      };
      renderAiFeedback(fb, q);
      $('#mockAnswerBox').open = true;
    };

    $('#mockClearAnsBtn').onclick = () => {
      if (isListening && speechRec) try { speechRec.stop(); } catch {}
      $('#mockUserAnswer').value = '';
      delete mockSessionDetails[q.id];
      $('#mockAiFeedback').hidden = true;
      $('#mockAiFeedback').innerHTML = '';
      $('#mockAnswerBox').open = false;
    syncAnswerSummary($('#mockAnswerBox'));
      $('#mockUserAnswer').focus();
    };

    $('#mockPrevBtn').disabled = mockIndex === 0;
    $('#mockNextBtn').textContent = mockIndex === mockSet.length - 1 ? 'Finish Mock ✓' : 'Next →';
    startMockTimer();
  }

  $('#mockUserAnswer').addEventListener('keydown', e => {
    if ((e.ctrlKey || e.metaKey) && e.key === 'Enter') {
      e.preventDefault();
      $('#mockEvalBtn').click();
    }
  });

  function buildMockMentorReport() {
    let mastered = 0, doubt = 0, unrated = 0;
    let totalSecs = 0, evalCount = 0, evalScoreSum = 0;
    const typeBuckets = {};
    const weakTopics = new Map();
    const allHits = [];
    const allMisses = [];
    const allSafetyFlags = [];
    let skippedCount = 0;

    mockSet.forEach(q => {
      const r = mockSessionRatings[q.id] || qStatus(q);
      const det = mockSessionDetails[q.id] || {};
      const ev = det.evalResult;
      totalSecs += det.seconds || 0;
      if (!det.userAnswer) skippedCount++;

      if (r === 'completed') mastered++;
      else if (r === 'doubt') doubt++;
      else unrated++;

      typeBuckets[q.type] = typeBuckets[q.type] || { total: 0, strong: 0, weak: 0, neutral: 0 };
      typeBuckets[q.type].total++;

      if (ev) {
        evalCount++;
        evalScoreSum += Number(ev.score || 0);
        (ev.hits || ev.strengths || []).forEach(h => allHits.push(h));
        (ev.misses || ev.missed || []).forEach(m => allMisses.push(m));
        (ev.redFlags || []).forEach(f => allSafetyFlags.push(f));
      }

      let outcome = 'neutral';
      const hasRed = Boolean(ev && ev.redFlags && ev.redFlags.length);
      if (hasRed || r === 'doubt') {
        outcome = 'weak';
      } else if (r === 'completed') {
        outcome = 'strong';
      } else if (ev) {
        outcome = ev.score >= 70 ? 'strong' : (ev.score < 55 ? 'weak' : 'neutral');
      }

      if (outcome === 'strong') {
        typeBuckets[q.type].strong++;
      } else if (outcome === 'weak') {
        typeBuckets[q.type].weak++;
        weakTopics.set(q.topicId, (weakTopics.get(q.topicId) || 0) + 1);
      } else {
        typeBuckets[q.type].neutral++;
      }
    });

    const avgSec = mockSet.length ? Math.round(totalSecs / mockSet.length) : 0;
    const masteryPct = Math.round((mastered / Math.max(1, mockSet.length)) * 100);
    const avgEval = evalCount ? Math.round(evalScoreSum / evalCount) : null;
    const readinessLabel = allSafetyFlags.length
      ? 'Revise L1 Safety Boundaries First'
      : (masteryPct >= 70 && doubt === 0 && (avgEval === null || avgEval >= 65))
        ? 'Interview-Ready Pace — Strong Session'
        : (masteryPct >= 40 || (avgEval !== null && avgEval >= 50))
          ? 'Solid Foundation — Tighten Weak Areas'
          : 'Early Practice — Focus on Core Workflows';

    const strengths = [];
    Object.entries(typeBuckets).forEach(([type, b]) => {
      if (b.strong > 0 && b.strong >= b.weak) {
        strengths.push(`${type}: ${b.strong} of ${b.total} Mastered`);
      }
    });
    const topHits = [...new Set(allHits)].slice(0, 6);
    if (topHits.length) strengths.push(`Demonstrated concepts/commands: ${topHits.join(', ')}`);
    if (avgSec > 0 && avgSec <= 60 && skippedCount < mockSet.length) {
      strengths.push(`Good pacing (${avgSec}s average per question, within the 60s target)`);
    }
    if (!strengths.length) {
      strengths.push('No Mastered items yet — mark strong answers Mastered or type your response before revealing the solution.');
    }

    const weaknesses = [];
    if (allSafetyFlags.length) {
      [...new Set(allSafetyFlags)].forEach(f => weaknesses.push(f));
    }
    Object.entries(typeBuckets).forEach(([type, b]) => {
      if (b.weak > 0) weaknesses.push(`${type}: ${b.weak} of ${b.total} marked Doubt or flagged`);
    });
    const topMisses = [...new Set(allMisses)].slice(0, 6);
    if (topMisses.length) weaknesses.push(`Missed key terms/commands: ${topMisses.join(', ')}`);
    if (avgSec > 60) weaknesses.push(`Pacing is slow (${avgSec}s avg/question) — aim for crisp 45–60s answers.`);
    if (skippedCount === mockSet.length) weaknesses.push('No written or spoken answers were entered — practise active recall before revealing answers.');
    if (!weaknesses.length) weaknesses.push('No gaps flagged in this round. Try High-Focus or Doubt-only drills next.');

    const focusTopicIds = [...weakTopics.entries()]
      .sort((a, b) => b[1] - a[1])
      .slice(0, 3)
      .map(([id]) => id);
    if (!focusTopicIds.length && unrated > 0) {
      mockSet.filter(q => (mockSessionRatings[q.id] || qStatus(q)) !== 'completed').slice(0, 2).forEach(q => {
        if (!focusTopicIds.includes(q.topicId)) focusTopicIds.push(q.topicId);
      });
    }

    let mentorTip = 'Structure every L1 answer in 4 steps: 1) Ask scope & exact error, 2) Check simplest physical/OS layer first, 3) State safe command/action & validate with user, 4) Document & escalate cleanly.';
    if (typeBuckets['Troubleshooting'] && typeBuckets['Troubleshooting'].weak > 0) {
      mentorTip = 'On troubleshooting scenarios, interviewers reject random guessing. Walk bottom-up: Physical/Cable → Local OS/Service → IP/DNS/Identity → Ticket & Escalation.';
    } else if (allMisses.some(m => KNOWN_CMDS.some(c => c.toLowerCase().includes(m.toLowerCase())))) {
      mentorTip = 'Indian L1 panels look for exact tool names (ipconfig /all, outlook.exe /safe, services.msc, dsa.msc, sfc /scannow). Mention the exact tool alongside the concept.';
    }

    return {
      mastered, doubt, unrated, avgSec, evalCount, avgEval, masteryPct,
      readinessLabel, strengths, weaknesses, focusTopicIds, mentorTip
    };
  }

  function renderMentorReportUI(rep) {
    const evalPart = rep.avgEval !== null ? ` · Answer quality (${rep.evalCount}/${mockSet.length} graded): ${rep.avgEval}%` : '';
    const timePart = rep.avgSec > 0 ? ` · Avg time: ${rep.avgSec}s/question` : '';
    $('#mockMentorVerdict').textContent = `${rep.readinessLabel} · ${rep.mastered}/${mockSet.length} Mastered (${rep.masteryPct}%)${evalPart}${timePart}`;
    $('#mockSummaryStats').innerHTML = `
      <div class="mock-stat-box"><strong style="color:var(--green)">${rep.mastered}</strong><span class="small">Mastered</span></div>
      <div class="mock-stat-box"><strong style="color:var(--amber)">${rep.doubt}</strong><span class="small">Marked Doubt</span></div>
      <div class="mock-stat-box"><strong>${rep.unrated}</strong><span class="small">Pending</span></div>`;

    const focusButtons = rep.focusTopicIds.map(id => {
      const t = topicById(id);
      if (!t) return '';
      return `<button type="button" class="btn small soft" data-mentor-topic="${esc(t.id)}">Topic ${t.day} · ${esc(t.title)} →</button>`;
    }).join('');

    $('#mockMentorReport').innerHTML = `
      <div class="ai-feedback-card" style="margin-top:4px">
        <div class="ai-fb-section" style="margin-top:0">
          <b style="color:var(--green)">Your Strengths</b>
          <ul style="margin:4px 0 0;padding-left:18px;font-size:12.5px;color:var(--ink2)">
            ${rep.strengths.map(s => `<li style="margin:3px 0">${esc(s)}</li>`).join('')}
          </ul>
        </div>
        <div class="ai-fb-section">
          <b style="color:var(--amber)">Weaknesses &amp; Blind Spots</b>
          <ul style="margin:4px 0 0;padding-left:18px;font-size:12.5px;color:var(--ink2)">
            ${rep.weaknesses.map(w => `<li style="margin:3px 0">${esc(w)}</li>`).join('')}
          </ul>
        </div>
        <div class="ai-fb-section">
          <b style="color:var(--accent)">Mentor Action Plan &amp; Focus Areas</b>
          <div style="color:var(--ink2);font-size:12.5px;margin-top:3px">${esc(rep.mentorTip)}</div>
          ${focusButtons ? `<div style="display:flex;flex-wrap:wrap;gap:7px;margin-top:9px">${focusButtons}</div>` : ''}
        </div>
        <div id="cloudMentorSummarySlot"></div>
      </div>`;

    $('#mockSessionReviewWrap').innerHTML = `
      <details class="answer-toggle" style="background:var(--surface2);border:1px solid var(--line);border-radius:9px;padding:10px 12px">
        <summary style="color:var(--ink);font-size:12.5px">Review Question-by-Question Breakdown (${mockSet.length})</summary>
        <div style="display:grid;gap:8px;margin-top:10px">
          ${mockSet.map((q, i) => {
            const r = mockSessionRatings[q.id] || qStatus(q);
            const det = mockSessionDetails[q.id] || {};
            const badge = r === 'completed' ? 'done' : r === 'doubt' ? 'high' : '';
            const label = r === 'completed' ? 'Mastered' : r === 'doubt' ? 'Doubt' : 'Pending';
            return `
              <div style="background:var(--surface);border:1px solid var(--line);border-radius:8px;padding:10px">
                <div style="display:flex;justify-content:space-between;gap:8px;align-items:center;margin-bottom:4px">
                  <span class="small" style="font-weight:700">Q${i + 1} · ${esc(formatTopicCode(q.topicId))}</span>
                  <span class="pill ${badge}">${label}${det.evalResult ? ` · ${det.evalResult.score}%` : ''}</span>
                </div>
                <div style="font-size:13px;font-weight:650;margin-bottom:4px">${esc(q.question)}</div>
                <div class="small"><b>Your answer:</b> ${det.userAnswer ? esc(det.userAnswer) : '<i>Not typed</i>'}</div>
                <div class="small" style="margin-top:3px"><b>Suggested:</b> ${formatRichText(q.answer)}</div>
              </div>`;
          }).join('')}
        </div>
      </details>`;

    $$('#mockMentorReport [data-mentor-topic]').forEach(btn => {
      btn.onclick = () => openTopic(btn.dataset.mentorTopic, 'learn');
    });
  }

  async function requestCloudMentorSummary(rep) {
    if (aiCfg.provider === 'builtin' || !aiCfg.apiKey) return;
    const slot = $('#cloudMentorSummarySlot');
    if (!slot) return;
    slot.innerHTML = '<div class="ai-fb-section"><b>Live AI Mentor Note</b><div class="small">Generating personalized mentor debrief…</div></div>';

    const digest = mockSet.map((q, i) => {
      const r = mockSessionRatings[q.id] || qStatus(q);
      const ans = mockSessionDetails[q.id]?.userAnswer || '(not typed)';
      return `${i + 1}. [${q.topicId} | ${q.type} | status:${r}] Q: ${q.question}\nCandidate: ${ans.slice(0, 220)}`;
    }).join('\n\n');

    const prompt =
      'You are a senior Indian corporate IT Infrastructure Lead mentoring a fresher after a mock L1 Desktop Support interview. ' +
      'Give a concise, honest mentor debrief in plain text with 3 short bulleted sections: Top Strength, Biggest Gap to Fix, and Next 24-Hour Focus Plan.\n\n' +
      digest;

    try {
      let text = '';
      if (aiCfg.provider === 'gemini') {
        const svc = window.TierOneAiNotes;
        if (svc && typeof svc.callGeminiRaw === 'function') {
          const { rawText } = await svc.callGeminiRaw({
            systemPrompt: 'You are a senior Indian corporate IT Infrastructure Lead mentoring a fresher after a mock L1 Desktop Support interview.',
            userPrompt: prompt,
            apiKey: aiCfg.apiKey,
            maxOutputTokens: 1536
          });
          text = rawText;
        } else {
          const url = `https://generativelanguage.googleapis.com/v1beta/models/gemini-4-hydrogen:generateContent?key=${encodeURIComponent(aiCfg.apiKey)}`;
          const res = await fetch(url, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ contents: [{ role: 'user', parts: [{ text: prompt }] }] })
          });
          if (!res.ok) throw new Error('Gemini error');
          const data = await res.json();
          text = (data?.candidates?.[0]?.content?.parts || []).filter(p => !p.thought && typeof p.text === 'string').map(p => p.text).join('\n').trim();
        }
      } else if (aiCfg.provider === 'openai') {
        const res = await fetch('https://api.openai.com/v1/chat/completions', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json', 'Authorization': `Bearer ${aiCfg.apiKey}` },
          body: JSON.stringify({ model: 'gpt-4o-mini', temperature: 0.4, messages: [{ role: 'user', content: prompt }] })
        });
        if (!res.ok) throw new Error('OpenAI error');
        const data = await res.json();
        text = data?.choices?.[0]?.message?.content || '';
      }
      if (text && $('#cloudMentorSummarySlot')) {
        $('#cloudMentorSummarySlot').innerHTML = `<div class="ai-fb-section"><b>Live AI Mentor Debrief</b><div style="white-space:pre-line;color:var(--ink2);font-size:12.5px">${esc(text)}</div></div>`;
      } else if ($('#cloudMentorSummarySlot')) {
        $('#cloudMentorSummarySlot').innerHTML = '';
      }
    } catch {
      if ($('#cloudMentorSummarySlot')) $('#cloudMentorSummarySlot').innerHTML = '';
    }
  }

  function finishMock() {
    stopMockTimer();
    if (isListening && speechRec) try { speechRec.stop(); } catch {}
    setMockStepper('summary');
    $('#mockActiveCard').hidden = true;
    $('#mockSummaryCard').hidden = false;
    const rep = buildMockMentorReport();
    renderMentorReportUI(rep);
    const anyDoubts = questions.some(q => qStatus(q) === 'doubt');
    $('#mockDrillDoubtsBtn').hidden = !anyDoubts;
    requestCloudMentorSummary(rep);
  }

  $('#launchMockBtn').onclick = () => startMock();
  $('#mockPrevBtn').onclick = () => {
    captureCurrentMockAnswer(mockSet[mockIndex]);
    if (mockIndex > 0) { mockIndex--; renderMockQuestion(); }
  };
  $('#mockNextBtn').onclick = () => {
    captureCurrentMockAnswer(mockSet[mockIndex]);
    if (mockIndex < mockSet.length - 1) { mockIndex++; renderMockQuestion(); }
    else finishMock();
  };
  $('#mockEndEarly').onclick = () => {
    stopMockTimer();
    if (isListening && speechRec) try { speechRec.stop(); } catch {}
    setMockStepper('setup');
    $('#mockActiveCard').hidden = true;
    $('#mockSetupCard').hidden = false;
  };
  $('#mockRestartBtn').onclick = () => {
    setMockStepper('setup');
    $('#mockSummaryCard').hidden = true;
    $('#mockSetupCard').hidden = false;
  };
  $('#mockDrillDoubtsBtn').onclick = () => {
    qStatusFilter = 'doubt';
    syncQStatusPills();
    setInterviewMode('bank');
    renderQuestions();
  };
  $('#mockBackToBankBtn').onclick = () => {
    setInterviewMode('bank');
    renderQuestions();
  };

  /* Rapid Quiz & Live Ticket Triage (30 Practical L1 Drills) */
  const RAPID_QUIZ = [
    { cat: 'Live Ticket', q: 'Ticket: 40 employees on Floor 3 suddenly lose wired & Wi-Fi internet while Floor 2 is working normally. Which priority and first action fit L1 ITSM?', opts: ['Log as P4 Low and reinstall NIC drivers on Floor 3 laptops', 'Log as P1/P2 High/Major Incident, link affected users, and escalate with switch/floor scope to Network L2', 'Ask each employee to reboot 3 times and close the ticket', 'Reset everyone’s AD passwords first'], ans: 1, why: 'Multi-user outage on a single floor points to a shared access switch, uplink, or floor DHCP scope — not 40 broken laptops. Log high priority with scope and escalate quickly.' },
    { cat: 'Live Ticket', q: 'Walk-up: Employee returns from 45 days of leave and sees "The trust relationship between this workstation and the primary domain failed". Safest L1 fix?', opts: ['Delete the user profile folder in C:\\Users to force a fresh login', 'Format and reimage Windows immediately', 'Sign in with local admin, verify DNS/time sync, and repair secure channel or rejoin the domain', 'Give the user the Domain Admin password to log in locally'], ans: 2, why: 'The machine account password fell out of sync with AD. Use local admin to verify network/DNS/time and run Test-ComputerSecureChannel -Repair or rejoin the domain without deleting user files.' },
    { cat: 'Live Ticket', q: 'Walk-up: Laptop shows IPv4 address 169.254.48.12 after running ipconfig /all. What does this indicate?', opts: ['Static IP conflict with the file server', 'APIPA — Windows could not reach a DHCP server to lease an IP', 'DNS root hints are blocked on port 443', 'Successful VPN split-tunnel connection'], ans: 1, why: '169.254.x.x is APIPA (Automatic Private IP Addressing), meaning DHCP discovery failed. Check cable/SSID, adapter state in ncpa.cpl, VLAN port, and try ipconfig /release & ipconfig /renew.' },
    { cat: 'Live Ticket', q: 'Ticket: User reset their corporate password this morning, and now desktop Outlook repeatedly prompts for credentials while Teams works. What should L1 check first?', opts: ['Delete the user mailbox in Microsoft 365', 'Open Credential Manager (control /name Microsoft.CredentialManager), clear stale Office/AD tokens, and test OWA', 'Disable MFA on the user’s account', 'Reinstall Windows 11'], ans: 1, why: 'Stale cached tokens in Windows Credential Manager commonly trigger password loops after a password change. Check OWA first, then clear cached credentials before rebuilding Mail profiles.' },
    { cat: 'Live Ticket', q: 'Walk-up: Print jobs on one workstation stay stuck on "Printing" / "Deleting" even after cancelling. Which sequence clears it safely?', opts: ['Delete C:\\Windows\\System32\\drivers', 'Open services.msc or run net stop spooler, clear C:\\Windows\\System32\\spool\\PRINTERS, then run net start spooler', 'Unplug the office floor switch', 'Run sfc /scannow and restart'], ans: 1, why: 'Stopping the Print Spooler releases file locks on stuck .SPL/.SHD files inside C:\\Windows\\System32\\spool\\PRINTERS so restarting Spooler restores clean printing.' },
    { cat: 'Live Ticket', q: 'Walk-up: After a BIOS/TPM update, a laptop boots into a blue BitLocker Recovery Key screen. What must L1 do?', opts: ['Verify employee identity per IT policy and retrieve the 48-digit recovery key from AD/Entra ID/Intune', 'Disable Secure Boot permanently in BIOS so BitLocker clears itself', 'Ask the user for their personal Gmail password', 'Replace the NVMe SSD immediately'], ans: 0, why: 'TPM PCR validation changes after BIOS updates trigger BitLocker recovery. Verify identity first, then provide the stored recovery key from Entra ID, Intune, or AD.' },
    { cat: 'Live Ticket', q: 'Walk-up: Laptop takes 8 minutes to open apps and Task Manager shows Disk 100% and C: drive has 400 MB free. First safe triage?', opts: ['Run format C: /fs:ntfs', 'Free space cleanly (Recycle Bin, Downloads, Temp/Windows Update cache), check perfmon /rel and pending restarts', 'Remove 1 RAM stick to test memory', 'Disable Windows Defender real-time protection permanently'], ans: 1, why: 'Nearly full SSD/HDD prevents normal paging and Windows Update cleanup, spiking Disk 100%. Clear safe user/temp clutter and check pending restarts first.' },
    { cat: 'Live Ticket', q: 'Ticket: Remote user connects to corporate VPN: public websites load fine, but internal intranet apps (by hostname) fail to open. What is the most likely L1 check?', opts: ['Monitor brightness and HDMI cable', 'Check VPN DNS suffix and internal DNS resolution via ipconfig /all and nslookup', 'Run net stop spooler', 'Check printer toner levels'], ans: 1, why: 'When external sites work over VPN but internal hostnames fail, corporate DNS routing or split-DNS suffix resolution is usually missing or failing — check with ipconfig /all and nslookup.' },
    { cat: 'Live Ticket', q: 'Ticket: Employee got a new phone and cannot approve Microsoft 365 MFA prompts to log in. What is the compliant L1 action?', opts: ['Ask the user to share their old SIM OTP over WhatsApp', 'Turn off MFA organization-wide', 'Verify identity via approved HR/manager protocol and initiate an Entra ID MFA method reset or Temporary Access Pass request', 'Share a colleague’s M365 login temporarily'], ans: 2, why: 'Never bypass or share credentials. Verify the employee through official verification channels, then reset MFA registration or escalate to IAM/Entra admin.' },
    { cat: 'Live Ticket', q: 'Walk-up: Employee plugs a personal USB flash drive into a company laptop and gets "Access is denied". What should L1 check before raising a change request?', opts: ['Disable BitLocker and Defender', 'Check if removable storage is intentionally blocked by company GPO/Intune DLP policy and guide approved file-transfer workflow', 'Format the USB drive on your own personal phone', 'Grant the user Domain Admin rights'], ans: 1, why: 'Most enterprises block unapproved USB storage via GPO or Intune DLP to stop data exfiltration. Confirm policy first before requesting an approved business exception.' },

    { cat: 'Commands', q: 'Which Run / CLI command shows your IPv4 address, subnet mask, default gateway, DNS servers, DHCP lease times, and MAC address in one view?', opts: ['ipconfig', 'ipconfig /all', 'ping 127.0.0.1', 'winver'], ans: 1, why: 'Basic ipconfig omits DNS servers, DHCP server/lease, and MAC address — ipconfig /all displays complete adapter configuration.' },
    { cat: 'Commands', q: 'Which command checks which Group Policy Objects (GPOs) and AD security groups are currently applied to the signed-in user and computer?', opts: ['gpresult /r', 'msinfo32', 'netstat', 'appwiz.cpl'], ans: 0, why: 'gpresult /r prints the Resultant Set of Policy (RSoP) for user and computer GPOs plus active security group memberships.' },
    { cat: 'Commands', q: 'Which command launches Microsoft Outlook with all COM add-ins disabled to isolate whether a plugin is causing crashes?', opts: ['outlook.exe /safe', 'outlook.exe /flushdns', 'services.msc', 'dsa.msc'], ans: 0, why: 'outlook.exe /safe starts Outlook in Safe Mode without extensions/add-ins, quickly isolating crash causes.' },
    { cat: 'Commands', q: 'Which tool displays the hardware model, BIOS/UEFI mode, Secure Boot state, and installed RAM in Windows?', opts: ['msinfo32', 'diskmgmt.msc', 'ncpa.cpl', 'net use'], ans: 0, why: 'msinfo32 (System Information) reports OEM model, BIOS mode (UEFI vs Legacy), Secure Boot state, and physical memory.' },
    { cat: 'Commands', q: 'Which command checks BitLocker encryption percentage, protection status, and key protectors from an elevated prompt?', opts: ['manage-bde -status', 'sfc /scannow', 'tracert', 'arp -a'], ans: 0, why: 'manage-bde -status reports BitLocker drive lock state, conversion status, and TPM/Recovery Password protectors.' },
    { cat: 'Commands', q: 'Which Microsoft Management Console snap-in opens Active Directory Users and Computers (ADUC) for checking lockouts and OUs?', opts: ['dsa.msc', 'devmgmt.msc', 'eventvwr.msc', 'services.msc'], ans: 0, why: 'dsa.msc launches ADUC directly when RSAT is installed on an admin workstation.' },
    { cat: 'Commands', q: 'Which built-in Windows tool shows a clean day-by-day timeline of app crashes, BSODs, and Windows Update installs?', opts: ['perfmon /rel', 'ncpa.cpl', 'ipconfig /flushdns', 'sysdm.cpl'], ans: 0, why: 'perfmon /rel opens Reliability Monitor, giving L1 engineers a quick historical crash/change graph.' },
    { cat: 'Commands', q: 'In PowerShell, which command tests whether a laptop can reach a specific server TCP port (for example port 443)?', opts: ['Test-NetConnection host -Port 443', 'Get-Process -Port 443', 'Export-Csv 443', 'Get-ComputerInfo'], ans: 0, why: 'Test-NetConnection host -Port 443 verifies both DNS resolution and TCP three-way handshake reachability.' },
    { cat: 'Commands', q: 'Before editing an approved Windows Registry key inside regedit, what must an L1 engineer always do first?', opts: ['Delete HKLM completely', 'Right-click the key and Export a .reg backup file', 'Restart into BIOS', 'Format drive C:'], ans: 1, why: 'Exporting a .reg backup lets you restore the original setting in seconds if an approved registry change causes trouble.' },

    { cat: 'Ports & Network', q: 'Which port and protocol handles DNS domain-name-to-IP resolution?', opts: ['Port 53 (TCP/UDP)', 'Port 3389 (TCP/UDP)', 'Port 22 (TCP)', 'Port 445 (TCP)'], ans: 0, why: 'DNS primarily uses UDP port 53 for queries and TCP port 53 for larger payloads/zone transfers.' },
    { cat: 'Ports & Network', q: 'In simple workplace networking, what does a standard /24 subnet mask (255.255.255.0) tell Windows?', opts: ['It limits Wi-Fi speed to 24 Mbps', 'Up to 254 devices share the same local network; other traffic goes to the Default Gateway', 'Only 24 users can log into Active Directory', 'It blocks DNS port 53'], ans: 1, why: '255.255.255.0 (/24) marks which nearby devices are on your local floor/LAN versus outside traffic that needs the router.' },
    { cat: 'Ports & Network', q: 'Which UDP ports are used by DHCP during IP address assignment (DORA)?', opts: ['67 and 68 (UDP)', '80 and 443 (TCP)', '25 and 587 (TCP)', '389 and 636 (TCP)'], ans: 0, why: 'DHCP servers listen on UDP 67 and clients receive/send on UDP 68.' },
    { cat: 'Ports & Network', q: 'A user cannot reach a Windows shared folder (\\\\fileserver\\finance). Which TCP port does SMB file sharing use?', opts: ['Port 445 (TCP)', 'Port 53 (UDP)', 'Port 123 (UDP)', 'Port 22 (TCP)'], ans: 0, why: 'Modern Windows SMB file and printer sharing operates over TCP port 445.' },
    { cat: 'Ports & Network', q: 'Which port does Windows Remote Desktop Protocol (RDP) use by default?', opts: ['3389 (TCP/UDP)', '443 (TCP)', '123 (UDP)', '587 (TCP)'], ans: 0, why: 'RDP defaults to port 3389.' },
    { cat: 'Ports & Network', q: 'Active Directory directory queries use LDAP / LDAPS over which default ports?', opts: ['389 (LDAP) and 636 (LDAPS)', '67 and 68', '25 and 110', '80 and 8080'], ans: 0, why: 'Standard LDAP uses port 389 and encrypted LDAP over TLS/SSL (LDAPS) uses port 636.' },
    { cat: 'Ports & Network', q: 'When ping 127.0.0.1 succeeds on a laptop with no Wi-Fi or Ethernet cable plugged in, what does that prove?', opts: ['The router and internet ISP are online', 'The local OS TCP/IP network stack is working properly', 'DNS is resolving external domains', 'The user has a valid DHCP lease'], ans: 1, why: '127.0.0.1 is the local loopback address. Success confirms the OS TCP/IP stack is intact, narrowing faults outward to NIC/cable/router.' },

    { cat: 'L1 Safety & ITSM', q: 'A user walks up and offers to tell you their Windows password and OTP so you can test their laptop while they go for lunch. Best L1 response?', opts: ['Write it on a sticky note and throw it away after testing', 'Politely decline — never collect user passwords or MFA codes; ask the user to type it or use approved reset/remote workflows', 'Ask them to message it on Teams instead of saying it aloud', 'Log in with your personal admin account and leave it unlocked'], ans: 1, why: 'Collecting user passwords or MFA OTPs violates corporate security policy and audit traceability.' },
    { cat: 'L1 Safety & ITSM', q: 'In ITSM, what is the difference between an Incident and a Service Request?', opts: ['Incidents cost money while Service Requests are free', 'An Incident is an unplanned interruption/degradation; a Service Request is a standard approved fulfilment (new laptop, mouse, access)', 'Incidents are only for servers; Service Requests are only for laptops', 'There is no difference — log everything as P1 Incident'], ans: 1, why: 'Incidents restore broken normal service (Outlook crashing, no Wi-Fi). Service Requests fulfill standard catalog items with approvals.' },
    { cat: 'L1 Safety & ITSM', q: 'Which combination makes a ticket ready to escalate cleanly from L1 to L2?', opts: ['"User PC broken, please check" assigned to L2 immediately', 'Symptom scope, asset/user ID, L1 checks & command outputs already run, and exact blocker requiring L2 rights', 'Closing the ticket without telling the user', 'Assigning it to every team in a round-robin'], ans: 1, why: 'L2 expects complete triage evidence (ipconfig /all, Event IDs, scope, what changed) before taking over.' },
    { cat: 'L1 Safety & ITSM', q: 'During employee offboarding, what is the safest L1 workflow when receiving the returned laptop?', opts: ['Delete the user’s Microsoft 365 mailbox directly from Outlook', 'Verify asset tag, charger/accessories, confirm HR offboarding ticket, log serial condition, and follow IT retention/wipe SOP', 'Hand the un-wiped laptop directly to a new joiner the same hour', 'Disable BitLocker and turn off Windows Defender'], ans: 1, why: 'Never skip asset logging or wipe before confirming HR/IT hold rules — data retention and inventory accuracy matter.' },
    { cat: 'L1 Safety & ITSM', q: 'An employee clicked a suspicious invoice attachment and saw a quick PowerShell flash. What is the FIRST safe containment action?', opts: ['Run disk cleanup and restart to hide the warning', 'Disconnect/isolate the laptop from Wi-Fi/Ethernet (without powering off/wiping logs) and alert Security/SOC immediately', 'Forward the suspicious attachment to your own email to test it', 'Ignore it unless a ransom note appears'], ans: 1, why: 'Network isolation stops lateral spread while keeping volatile forensic evidence intact for Security/EDR.' },
    { cat: 'L1 Safety & ITSM', q: 'Which detail in Event Viewer helps isolate an unexpected crash or sudden power loss on Windows?', opts: ['Event ID 41 (Kernel-Power) timestamps in System logs', 'Desktop wallpaper resolution', 'Browser bookmark count', 'Keyboard repeat delay'], ans: 0, why: 'Event ID 41 in System logs flags unexpected shutdowns/reboots, helping narrow PSU, battery, thermal, or driver/BSOD crashes.' }
  ];

  let quizCatFilter = '';
  let quizDeck = [];
  let quizIdx = 0;
  let quizPicks = {};

  function buildQuizDeck(shuffle = false) {
    const base = quizCatFilter ? RAPID_QUIZ.filter(x => x.cat === quizCatFilter) : [...RAPID_QUIZ];
    quizDeck = shuffle ? [...base].sort(() => Math.random() - 0.5) : base;
    quizIdx = 0;
    quizPicks = {};
  }
  function initQuiz(shuffle = false) {
    buildQuizDeck(shuffle);
    renderQuiz();
  }
  function updateQuizScoreUI() {
    const answered = Object.keys(quizPicks).length;
    const right = Object.entries(quizPicks).filter(([i, opt]) => quizDeck[Number(i)]?.ans === opt).length;
    $('#quizScorePill').textContent = `Score: ${right} / ${answered || quizDeck.length}`;
  }
  function renderQuiz() {
    updateQuizScoreUI();
    const body = $('#quizBody');
    if (!quizDeck.length) {
      body.innerHTML = '<div class="empty">No quiz items in this category.</div>';
      return;
    }
    if (quizIdx >= quizDeck.length) {
      const right = quizDeck.filter((item, i) => quizPicks[i] === item.ans).length;
      const pct = Math.round((right / quizDeck.length) * 100);
      const missed = quizDeck.map((item, i) => ({ item, i })).filter(({ item, i }) => quizPicks[i] !== item.ans);
      body.innerHTML = `
        <div class="eyebrow">Quiz Complete</div>
        <h2 style="margin:6px 0 4px;font-size:22px">${right} / ${quizDeck.length} Correct (${pct}%)</h2>
        <p class="small" style="margin:0 0 14px">${pct >= 80 ? 'Strong L1 triage instincts — ready for timed AI Mock practice.' : 'Review the explanations on missed scenarios and retry those items.'}</p>
        ${missed.length ? `
          <div style="display:grid;gap:8px;margin-bottom:14px">
            ${missed.map(({ item }) => `
              <div style="background:var(--surface2);border:1px solid var(--line);border-radius:8px;padding:10px 12px">
                <div class="small" style="font-weight:700;color:var(--amber)">${esc(item.cat)}</div>
                <div style="font-size:13px;font-weight:650;margin:3px 0">${formatRichText(item.q)}</div>
                <div class="small" style="color:var(--green)"><b>Correct:</b> ${formatRichText(item.opts[item.ans])}</div>
                <div class="small" style="margin-top:2px">${formatRichText(item.why)}</div>
              </div>`).join('')}
          </div>` : ''}
        <div style="display:flex;gap:8px;flex-wrap:wrap">
          <button type="button" class="btn primary" id="quizPlayAgainBtn">Restart Round</button>
          ${missed.length ? `<button type="button" class="btn amber" id="quizRetryMissedBtn">Retry ${missed.length} Missed</button>` : ''}
        </div>`;
      $('#quizPlayAgainBtn').onclick = () => initQuiz(false);
      $('#quizRetryMissedBtn')?.addEventListener('click', () => {
        quizDeck = missed.map(m => m.item);
        quizIdx = 0;
        quizPicks = {};
        renderQuiz();
      });
      return;
    }

    const cur = quizDeck[quizIdx];
    const picked = quizPicks[quizIdx];
    const hasPicked = typeof picked === 'number';
    const pct = Math.round(((quizIdx + 1) / quizDeck.length) * 100);
    const keys = ['A', 'B', 'C', 'D'];
    body.innerHTML = `
      <div style="display:flex;justify-content:space-between;align-items:center;gap:8px;margin-bottom:8px">
        <span class="pill ${cur.cat === 'Live Ticket' ? 'high' : 'brand'}">${esc(cur.cat)}</span>
        <span class="small" style="font-family:var(--mono)">${quizIdx + 1} / ${quizDeck.length}</span>
      </div>
      <div class="progress" style="height:5px;margin-bottom:14px"><span style="width:${pct}%"></span></div>
      <div class="mock-question-text" style="margin-top:0">${formatRichText(cur.q)}</div>
      <div class="quiz-opts">
        ${cur.opts.map((opt, idx) => {
          let cls = '';
          if (hasPicked) {
            if (idx === cur.ans) cls = 'correct';
            else if (idx === picked) cls = 'wrong';
          }
          return `<button type="button" class="quiz-opt ${cls}" data-qopt="${idx}" ${hasPicked ? 'disabled' : ''}>
            <span class="quiz-key">${keys[idx]}</span>
            <span>${formatRichText(opt)}</span>
          </button>`;
        }).join('')}
      </div>
      ${hasPicked ? `<div class="quiz-exp"><b style="color:${picked === cur.ans ? 'var(--green)' : 'var(--red)'}">${picked === cur.ans ? 'Correct ✓' : 'Not quite —'}</b> ${formatRichText(cur.why)}</div>` : ''}
      <div class="q-foot">
        <button type="button" class="btn small" id="quizPrevQ" ${quizIdx === 0 ? 'disabled' : ''}>← Prev</button>
        <button type="button" class="btn primary small" id="quizNextQ">${quizIdx === quizDeck.length - 1 ? 'Finish Quiz ✓' : (hasPicked ? 'Next →' : 'Skip →')}</button>
      </div>`;

    $$('#quizBody [data-qopt]').forEach(b => {
      b.onclick = () => {
        quizPicks[quizIdx] = Number(b.dataset.qopt);
        renderQuiz();
      };
    });
    $('#quizPrevQ').onclick = () => { if (quizIdx > 0) { quizIdx--; renderQuiz(); } };
    $('#quizNextQ').onclick = () => { quizIdx++; renderQuiz(); };
  }

  $$('#quizCatPills [data-qcat]').forEach(btn => {
    btn.onclick = () => {
      quizCatFilter = btn.dataset.qcat;
      $$('#quizCatPills [data-qcat]').forEach(b => b.classList.toggle('active', b.dataset.qcat === quizCatFilter));
      initQuiz(false);
    };
  });
  $('#quizShuffleBtn').onclick = () => initQuiz(true);
  $('#quizResetBtn').onclick = () => initQuiz(false);

  /* Career & Cheat Sheet */
  const SCREENING_QUESTIONS = [
    'Will I support the organisation’s own internal employees (rather than external BPO customers)?',
    'Is this direct company payroll or vendor/client-site placement, and who do I report to?',
    'What percentage of the day is desk-side / walk-up support vs. phone or chat queue?',
    'Is the work at one fixed office/campus, or does it require travelling between client sites?',
    'What are the shift timings, weekend rotation, or on-call expectations?'
  ];
  const CMD_CHEAT = [
    ['winver', 'Check exact Windows edition, version, and OS build'],
    ['msinfo32', 'View hardware model, CPU, RAM, BIOS mode, Secure Boot'],
    ['devmgmt.msc', 'Open Device Manager (check drivers & error codes)'],
    ['services.msc', 'Manage Windows services (e.g. Print Spooler, Windows Time)'],
    ['ncpa.cpl', 'Open Network Connections directly (enable/disable NIC)'],
    ['appwiz.cpl', 'Open Programs & Features (uninstall or repair Office/apps)'],
    ['dsa.msc', 'Open Active Directory Users and Computers (ADUC)'],
    ['eventvwr.msc', 'Review Application and System error timestamps (Event ID 41)'],
    ['perfmon /rel', 'Open Reliability Monitor crash/update timeline'],
    ['outlook.exe /safe', 'Start Outlook without add-ins to isolate crashes'],
    ['ipconfig /all', 'View IP, subnet mask, gateway, DNS, DHCP, and MAC'],
    ['ipconfig /flushdns', 'Clear local Windows DNS resolver cache'],
    ['ipconfig /registerdns', 'Refresh DHCP lease and re-register DNS hostname'],
    ['nslookup domain.com', 'Test DNS server and name-to-IP resolution'],
    ['net stop spooler', 'Stop Print Spooler before clearing stuck print files'],
    ['sfc /scannow', 'Verify and repair protected Windows system files'],
    ['regedit', 'Open Registry Editor (export .reg backup before approved edits)'],
    ['gpresult /r', 'Read applied Group Policy summary (domain PCs)'],
    ['manage-bde -status', 'Check BitLocker encryption state safely'],
    ['Get-ComputerInfo', 'PowerShell hardware and OS summary'],
    ['Test-NetConnection host -Port 443', 'PowerShell TCP port reachability test']
  ];
  const PLAYBOOKS = [
    ['1. No Internet / "Connected, No Internet"', 'Check cable/Wi-Fi & Airplane mode → Verify adapter in ncpa.cpl → Run ipconfig /all (if 169.254.x.x APIPA, run ipconfig /release & /renew) → Ping gateway, then 8.8.8.8 → Run nslookup + ipconfig /flushdns → Check VPN/proxy and whether nearby users are affected.'],
    ['2. Outlook Crashing / Stuck Disconnected', 'Test Outlook on the Web (OWA) to isolate client vs service → Run outlook.exe /safe to check faulty COM add-ins → Hold Ctrl + right-click Outlook tray icon → Connection Status → Check Credential Manager for stale passwords → Repair Office (appwiz.cpl) or create new Mail profile.'],
    ['3. Printer Offline / Stuck Print Job', 'Check printer power, paper, and display errors → Ping printer IP & verify user is on office LAN → Check if whole floor is affected → For local stuck job: services.msc / net stop spooler → clear C:\\Windows\\System32\\spool\\PRINTERS → net start spooler → Test page.'],
    ['4. Domain Login / Account Locked / Trust Failed', 'Verify employee identity first (never ask for password/MFA code) → Check Caps Lock/keyboard layout & network/VPN → Check ADUC (dsa.msc) for Locked/Disabled/Expired → If "Trust relationship failed", verify DNS & time sync (5-min Kerberos limit), then rejoin domain with approval.'],
    ['5. Slow Laptop / High CPU, RAM, or Disk', 'Ask when it started & recent updates → Open Task Manager (Ctrl+Shift+Esc) → Sort by CPU, Memory, Disk → Check C: drive free space & pending Windows Update restart → Review Startup impact → Inspect Reliability Monitor (perfmon /rel) & Event Viewer before ending tasks.'],
    ['6. No Display / Laptop Not Booting', 'Check power outlet, charger LED, dock, and monitor input source → Disconnect docks/USBs and test external display (Win+P) → Note fans, diagnostic LEDs/beeps (POST) → For OS boot loop: Shift+Restart → Troubleshoot → Advanced options → Startup Settings → Safe Mode (F4).']
  ];
  const TICKET_NOTE_TEMPLATE = `Issue / Impact: [e.g., User unable to access internal ERP over VPN; 1 user impacted]
User / Asset: [Name / Emp ID] · [Hostname / Asset Tag] · [OS Build via winver]
Checks & Commands Run:
- Verified physical/Wi-Fi link & adapter status (ncpa.cpl)
- Ran ipconfig /all -> IP: [x.x.x.x], DNS: [x.x.x.x], Gateway: [x.x.x.x]
- Tested nslookup / Test-NetConnection -> [Exact result / Event ID]
Escalation Reason / Next Action: [Specific L2/Network action requested]`;
  const PORT_CHEAT = [
    ['53', 'TCP/UDP', 'DNS — Domain name resolution'],
    ['67 / 68', 'UDP', 'DHCP — Automatic IP assignment (DORA)'],
    ['80', 'TCP', 'HTTP — Unencrypted web traffic'],
    ['123', 'UDP', 'NTP — Time sync (Kerberos 5-min skew check)'],
    ['443', 'TCP', 'HTTPS — Encrypted web / Microsoft 365'],
    ['22', 'TCP', 'SSH — Encrypted remote CLI'],
    ['25 / 587', 'TCP', 'SMTP — Outgoing email delivery'],
    ['389 / 636', 'TCP/UDP', 'LDAP / LDAPS — Active Directory queries'],
    ['445', 'TCP', 'SMB — Shared folders & network printers'],
    ['3389', 'TCP/UDP', 'RDP — Windows Remote Desktop']
  ];

  function setCareerTab(ctab, pushUrl = true) {
    const valid = ['intro', 'playbooks', 'commands'].includes(ctab) ? ctab : 'intro';
    currentCareerTab = valid;
    $$('#careerModeSwitch button').forEach(b => {
      const active = b.dataset.ctab === valid;
      b.classList.toggle('active', active);
      b.setAttribute('aria-selected', String(active));
    });
    const introP = $('#careerPanelIntro');
    const playP = $('#careerPanelPlaybooks');
    const cmdP = $('#careerPanelCommands');
    if (introP) introP.hidden = valid !== 'intro';
    if (playP) playP.hidden = valid !== 'playbooks';
    if (cmdP) cmdP.hidden = valid !== 'commands';
    if (pushUrl && currentView === 'career') syncUrlState(false);
  }
  $$('#careerModeSwitch button').forEach(btn => btn.onclick = () => setCareerTab(btn.dataset.ctab));

  function renderCareer() {
    $('#introNotes').value = S.intro || '';
    updateIntroMeta();

    $('#roleChecklist').innerHTML = SCREENING_QUESTIONS.map((q, i) => `
      <label class="check-row">
        <input type="checkbox" data-role-check="${i}" ${S.roleChecks[i] ? 'checked' : ''}>
        <span>${esc(q)}</span>
      </label>`).join('');
    $$('[data-role-check]').forEach(cb => {
      cb.onchange = () => { S.roleChecks[cb.dataset.roleCheck] = cb.checked; save(); };
    });

    $('#playbookList').innerHTML = PLAYBOOKS.map(([title, steps]) => `
      <details class="answer-toggle" style="background:var(--surface2);border:1px solid var(--line);border-radius:8px;padding:10px 12px">
        <summary style="color:var(--ink);font-size:13px">${esc(title)}</summary>
        <div class="answer-body" style="background:var(--surface);margin-top:8px">${formatRichText(steps)}</div>
      </details>`).join('');
    $('#ticketTplPreview').textContent = TICKET_NOTE_TEMPLATE;
    $('#copyTicketTplBtn').onclick = () => copyText(TICKET_NOTE_TEMPLATE);

    $('#cmdCheatTable').innerHTML = `
      <thead><tr><th>Command</th><th>Purpose</th><th></th></tr></thead>
      <tbody>${CMD_CHEAT.map(([c, d]) => `
        <tr>
          <td><code>${esc(c)}</code></td>
          <td class="small">${esc(d)}</td>
          <td><button class="btn small" data-copy="${esc(c)}">Copy</button></td>
        </tr>`).join('')}
      </tbody>`;

    $('#portCheatTable').innerHTML = `
      <thead><tr><th>Port</th><th>Proto</th><th>Service</th></tr></thead>
      <tbody>${PORT_CHEAT.map(([p, pr, s]) => `
        <tr><td><b>${esc(p)}</b></td><td class="small">${esc(pr)}</td><td class="small">${esc(s)}</td></tr>`).join('')}
      </tbody>`;

    $$('#cmdCheatTable [data-copy]').forEach(b => b.onclick = () => copyText(b.dataset.copy));

    const seenUrls = new Set();
    const resCards = [];
    Object.entries(resources).forEach(([pIdx, list]) => {
      list.forEach(([name, url]) => {
        const normUrl = url.trim().toLowerCase().replace(/\/+$/, '');
        if (seenUrls.has(normUrl)) return;
        seenUrls.add(normUrl);
        resCards.push(`
          <div class="resource-item">
            <div><b>${esc(name)}</b><small>${esc(phases[Number(pIdx)].title.replace(/^Phase \d+ — /, ''))}</small></div>
            <a class="btn small" href="${esc(url)}" target="_blank" rel="noopener">Open ↗</a>
          </div>`);
      });
    });
    $('#resourceList').innerHTML = resCards.join('');
  }

  function updateIntroMeta() {
    const text = $('#introNotes').value.trim();
    const words = text ? text.split(/\s+/).length : 0;
    const secs = Math.round((words / 130) * 60);
    $('#introWordCount').textContent = `${words} words · ~${secs} sec speaking time`;
  }

  let introTimer = null;
  $('#introNotes').addEventListener('input', () => {
    updateIntroMeta();
    S.intro = $('#introNotes').value;
    save(true, true);
    clearTimeout(introTimer);
    introTimer = setTimeout(() => save(), 450);
  });

  $('#loadIntroTemplate').onclick = () => {
    const applyTemplate = () => {
      $('#introNotes').value =
        "Hello, my name is [Your Name]. I completed my [Degree/Diploma] and I am preparing for an in-house, on-site L1 Desktop Support role. " +
        "Through structured hands-on practice on Windows, I have learned hardware diagnostics, Task Manager and Event Viewer checks, networking commands like ipconfig, ping, and nslookup, printer queue troubleshooting, Active Directory and Microsoft 365 basics, and clear ticket documentation. " +
        "I enjoy helping employees solve daily technical issues at their desk calmly and documenting my checks clearly before escalating when needed.";
      S.intro = $('#introNotes').value;
      save();
      updateIntroMeta();
      toast('Template loaded.');
    };
    if ($('#introNotes').value.trim()) {
      openConfirmModal({
        title: 'Replace current introduction?',
        body: 'This will replace the text currently in your 60-second introduction box with the fresher starter template.',
        okLabel: 'Replace text',
        okClass: 'primary',
        onConfirm: applyTemplate
      });
    } else {
      applyTemplate();
    }
  };
  $('#copyIntroBtn').onclick = () => copyText($('#introNotes').value);

  /* Global Search (Ctrl+K) */
  function renderSearchResults(query) {
    const dd = $('#searchDropdown');
    const q = query.trim().toLowerCase();
    if (!q) { dd.classList.remove('open'); dd.innerHTML = ''; return; }

    const matchedTopics = topics.filter(t => (`topic ${t.day} day ${t.day} module ${topicModuleIndex(t.id) + 1} ${t.title} ${t.desc} ${topicModule(t.id).name}`).toLowerCase().includes(q)).slice(0, 4);
    const matchedNotes = topics
      .map(extractNoteIndexEntry)
      .filter(Boolean)
      .filter(en => (`${formatTopicCode(en.topic.id)} ${en.noteTitle} ${en.plain}`).toLowerCase().includes(q))
      .slice(0, 4);
    const matchedCmds = CMD_CHEAT.filter(([c, d]) => (c + ' ' + d).toLowerCase().includes(q)).slice(0, 3);
    const matchedQs = questions.filter(x => (x.question + ' ' + x.topic).toLowerCase().includes(q)).slice(0, 4);

    if (!matchedTopics.length && !matchedNotes.length && !matchedCmds.length && !matchedQs.length) {
      dd.innerHTML = '<div class="empty" style="padding:16px">No matching topics, notes, commands, or questions.</div>';
      dd.classList.add('open');
      return;
    }

    let html = '';
    if (matchedNotes.length) {
      html += '<div class="search-group-label">Your Study Notes</div>';
      html += matchedNotes.map(en => `
        <button class="search-item" data-jump-note="${en.topic.id}">
          <b>${esc(formatTopicCode(en.topic.id))} · ${esc(en.noteTitle)}</b>
          <small>${makeHighlightedSnippet(en.plain || en.topic.title, q)}</small>
        </button>`).join('');
    }
    if (matchedTopics.length) {
      html += '<div class="search-group-label">Topics</div>';
      html += matchedTopics.map(t => `
        <button class="search-item" data-jump-topic="${t.id}">
          <b>Topic ${t.day} · ${esc(t.title)}</b>
          <small>${esc(topicModule(t.id).name)}</small>
        </button>`).join('');
    }
    if (matchedCmds.length) {
      html += '<div class="search-group-label">Commands</div>';
      html += matchedCmds.map(([c, d]) => `
        <button class="search-item" data-jump-cmd="${esc(c)}">
          <b><code>${esc(c)}</code></b>
          <small>${esc(d)}</small>
        </button>`).join('');
    }
    if (matchedQs.length) {
      html += '<div class="search-group-label">Interview Questions</div>';
      html += matchedQs.map(x => `
        <button class="search-item" data-jump-q="${esc(x.question.slice(0, 45))}">
          <b>${esc(x.question)}</b>
          <small>${esc(formatTopicCode(x.topicId))} · ${esc(x.type)}</small>
        </button>`).join('');
    }

    dd.innerHTML = html;
    dd.classList.add('open');

    $$('[data-jump-note]').forEach(b => b.onclick = () => {
      dd.classList.remove('open');
      $('#searchWrap').classList.remove('expanded');
      openTopic(b.dataset.jumpNote, 'notes');
    });
    $$('[data-jump-topic]').forEach(b => b.onclick = () => {
      dd.classList.remove('open');
      $('#searchWrap').classList.remove('expanded');
      openTopic(b.dataset.jumpTopic);
    });
    $$('[data-jump-cmd]').forEach(b => b.onclick = () => {
      dd.classList.remove('open');
      $('#searchWrap').classList.remove('expanded');
      copyText(b.dataset.jumpCmd);
      setCareerTab('commands', false);
      nav('career');
    });
    $$('[data-jump-q]').forEach(b => b.onclick = () => {
      dd.classList.remove('open');
      $('#searchWrap').classList.remove('expanded');
      setInterviewMode('bank', false);
      $('#qPhase').value = '';
      syncTopicDropdownForPhase();
      qTypeFilter = '';
      qStatusFilter = '';
      syncQStatusPills();
      $$('#qTypePills [data-qtype]').forEach(x => x.classList.toggle('active', x.dataset.qtype === ''));
      $('#qSearch').value = query.trim();
      qPageLimit = 25;
      nav('interview');
    });
  }

  $('#searchCompactBtn').onclick = e => {
    e.stopPropagation();
    $('#searchWrap').classList.add('expanded');
    $('#globalSearch').focus();
    $('#globalSearch').select();
  };
  $('#globalSearch').addEventListener('input', e => renderSearchResults(e.target.value));
  $('#globalSearch').addEventListener('focus', e => { if (e.target.value.trim()) renderSearchResults(e.target.value); });
  document.addEventListener('click', e => {
    if (!$('#searchWrap').contains(e.target) && !e.target.closest('#searchCompactBtn')) {
      $('#searchDropdown').classList.remove('open');
      $('#searchWrap').classList.remove('expanded');
    }
  });
  document.addEventListener('keydown', e => {
    if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === 'k') {
      e.preventDefault();
      if (window.innerWidth <= 1150) $('#searchWrap').classList.add('expanded');
      $('#globalSearch').focus();
      $('#globalSearch').select();
    } else if (e.key === 'Escape') {
      closeConfirmModal();
      closeFocusModal();
      closeAllNotesModal();
      closeAuthModal();
      closeAccountPopover();
      closePlanPopover();
      $('#searchDropdown').classList.remove('open');
      $('#searchWrap').classList.remove('expanded');
      $('#globalSearch').blur();
    }
  });

  /* Rail Filters */
  $('#railPhase').addEventListener('change', renderRail);
  $('#railSearch').addEventListener('input', renderRail);
  $$('#railStatusPills [data-rail-status]').forEach(b => {
    b.onclick = () => {
      railStatusFilter = b.dataset.railStatus;
      $$('#railStatusPills [data-rail-status]').forEach(x => x.classList.toggle('active', x.dataset.railStatus === railStatusFilter));
      renderRail();
    };
  });
  $('#railResetBtn').onclick = () => {
    $('#railPhase').value = '';
    $('#railSearch').value = '';
    railStatusFilter = '';
    $$('#railStatusPills [data-rail-status]').forEach(x => x.classList.toggle('active', x.dataset.railStatus === ''));
    renderRail();
  };

  /* In-App Confirmation Modal */
  let confirmHandler = null;
  function openConfirmModal({ title, body, okLabel = 'Confirm', okClass = 'danger', extraLabel = '', onConfirm }) {
    lastFocusBeforeModal = document.activeElement;
    $('#confirmTitle').textContent = title;
    $('#confirmBody').textContent = body;
    const okBtn = $('#confirmOkBtn');
    okBtn.textContent = okLabel;
    okBtn.className = `btn ${okClass}`;
    const extraWrap = $('#confirmExtraWrap');
    const extraCheck = $('#confirmExtraCheck');
    extraCheck.checked = false;
    if (extraLabel) {
      $('#confirmExtraLabel').textContent = extraLabel;
      extraWrap.hidden = false;
    } else {
      extraWrap.hidden = true;
    }
    confirmHandler = () => onConfirm(extraCheck.checked);
    $('#confirmModal').classList.add('open');
    $('#confirmCancelBtn').focus();
  }
  /* Notes Gemini BYOK Key Modal */
  let noteAiKeyCallback = null;
  let noteAiKeyFocusReturn = null;
  function openNoteAiKeyModal(opts = {}) {
    const svc = window.TierOneAiNotes;
    noteAiKeyFocusReturn = document.activeElement;
    noteAiKeyCallback = typeof opts.onSaved === 'function' ? opts.onSaved : null;
    const ctxEl = $('#noteAiKeyContextNote');
    if (ctxEl) {
      if (opts.contextText) {
        ctxEl.textContent = opts.contextText;
        ctxEl.hidden = false;
      } else {
        ctxEl.textContent = '';
        ctxEl.hidden = true;
      }
    }
    const inputEl = $('#noteAiKeyInput');
    const visBtn = $('#noteAiKeyVisBtn');
    const existing = svc ? svc.getGeminiApiKey(aiCfg) : '';
    const hasOwn = svc ? svc.hasDedicatedNotesKey() : false;
    inputEl.value = existing;
    inputEl.type = 'password';
    if (visBtn) visBtn.textContent = 'Show';
    const modelSel = $('#noteAiModelSelect');
    if (modelSel && svc?.getModelPreference) modelSel.value = svc.getModelPreference();
    $('#noteAiKeyClearBtn').hidden = !hasOwn;
    $('#noteAiKeySaveBtn').textContent = opts.submitLabel || 'Save Key';
    $('#noteAiKeyModal').classList.add('open');
    setTimeout(() => inputEl.focus(), 20);
  }
  function closeNoteAiKeyModal() {
    const modal = $('#noteAiKeyModal');
    if (!modal || !modal.classList.contains('open')) return;
    modal.classList.remove('open');
    noteAiKeyCallback = null;
    if (noteAiKeyFocusReturn && typeof noteAiKeyFocusReturn.focus === 'function') noteAiKeyFocusReturn.focus();
  }
  $('#noteAiKeyCloseX')?.addEventListener('click', closeNoteAiKeyModal);
  $('#noteAiKeyCancelBtn')?.addEventListener('click', closeNoteAiKeyModal);
  $('#noteAiKeyModal')?.addEventListener('click', e => { if (e.target === $('#noteAiKeyModal')) closeNoteAiKeyModal(); });
  $('#noteAiKeyVisBtn')?.addEventListener('click', () => {
    const inp = $('#noteAiKeyInput');
    if (!inp) return;
    const showing = inp.type === 'text';
    inp.type = showing ? 'password' : 'text';
    $('#noteAiKeyVisBtn').textContent = showing ? 'Show' : 'Hide';
  });
  $('#noteAiKeyInput')?.addEventListener('keydown', e => {
    if (e.key === 'Enter') { e.preventDefault(); $('#noteAiKeySaveBtn')?.click(); }
    if (e.key === 'Escape') { e.preventDefault(); closeNoteAiKeyModal(); }
  });
  $('#noteAiKeyClearBtn')?.addEventListener('click', () => {
    window.TierOneAiNotes?.clearGeminiApiKey();
    const dot = $('#noteAiKeyDot');
    if (dot && window.TierOneAiNotes) dot.hidden = !window.TierOneAiNotes.getGeminiApiKey(aiCfg);
    $('#noteAiKeyInput').value = window.TierOneAiNotes?.getGeminiApiKey(aiCfg) || '';
    $('#noteAiKeyClearBtn').hidden = true;
    toast('Notes Gemini API key cleared.');
  });
  $('#noteAiKeySaveBtn')?.addEventListener('click', () => {
    const val = ($('#noteAiKeyInput')?.value || '').trim();
    if (!val) {
      toast('Paste a valid Gemini API key first.');
      $('#noteAiKeyInput')?.focus();
      return;
    }
    window.TierOneAiNotes?.saveGeminiApiKey(val);
    const modelSel = $('#noteAiModelSelect');
    if (modelSel && window.TierOneAiNotes?.saveModelPreference) {
      window.TierOneAiNotes.saveModelPreference(modelSel.value);
    }
    const dot = $('#noteAiKeyDot');
    if (dot) dot.hidden = false;
    const cb = noteAiKeyCallback;
    closeNoteAiKeyModal();
    toast('Gemini API key saved in browser.');
    if (cb) cb();
  });

  function closeConfirmModal() {
    if (!$('#confirmModal').classList.contains('open')) return;
    $('#confirmModal').classList.remove('open');
    confirmHandler = null;
    if (lastFocusBeforeModal && typeof lastFocusBeforeModal.focus === 'function') lastFocusBeforeModal.focus();
  }
  $('#confirmCancelBtn').onclick = closeConfirmModal;
  $('#confirmModal').onclick = e => { if (e.target === $('#confirmModal')) closeConfirmModal(); };
  $('#confirmOkBtn').onclick = () => {
    const fn = confirmHandler;
    closeConfirmModal();
    if (fn) fn();
  };

  /* Backup Export / Import / Reset */
  function exportBackup() {
    closeAccountPopover();
    const payload = {
      format: 'TierOne L1 Desktop Support Prep backup',
      version: 5,
      exportedAt: new Date().toISOString(),
      state: S
    };
    const blob = new Blob([JSON.stringify(payload, null, 2)], { type: 'application/json' });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = `tierone-backup-${new Date().toISOString().slice(0, 10)}.json`;
    a.click();
    URL.revokeObjectURL(url);
    toast('Backup exported.');
  }
  $('#exportBtn').onclick = exportBackup;
  $('#importBtn').onclick = () => { closeAccountPopover(); $('#importFile').click(); };
  $('#importFile').onchange = e => {
    const f = e.target.files[0];
    if (!f) return;
    const reader = new FileReader();
    reader.onload = () => {
      try {
        const parsed = JSON.parse(reader.result);
        const incoming = parsed.state || parsed;
        if (!incoming || typeof incoming !== 'object') throw new Error('Invalid');
        S = { ...S, ...incoming };
        sanitizeState();
        save();
        renderPhaseCards();
        renderRail();
        renderLesson(topicById(currentTopicId), currentLessonTab);
        renderQuestions();
        renderCareer();
        toast('Backup restored successfully!');
      } catch {
        toast('Invalid file — please select a TierOne JSON backup.');
      }
    };
    reader.readAsText(f);
    e.target.value = '';
  };

  function performFullReset(clearAiKey) {
    clearTimeout(noteSaveTimer);
    clearTimeout(introTimer);
    clearTimeout(cloudSyncTimer);
    cloudSyncPending = false;
    flushPendingNotes = null;
    if (cleanupNoteListeners) { cleanupNoteListeners(); cleanupNoteListeners = null; }
    stopMockTimer();
    if (isListening && speechRec) try { speechRec.stop(); } catch {}

    S = { topicStatus: {}, checks: {}, notes: {}, noteTitles: {}, doubts: {}, ratings: {}, labs: {}, intro: '', roleChecks: {}, topicStatusManualVersion: 2 };
    noteHistoryByTopic = {};
    gapCacheByTopic = {};
    try {
      localStorage.removeItem(STORAGE_KEY);
      localStorage.removeItem('l1-roadmap-ultimate-v1');
      sessionStorage.removeItem(STORAGE_KEY);
      sessionStorage.removeItem(NOTE_HIST_KEY);
      if (clearAiKey) {
        localStorage.removeItem(AI_KEY);
        localStorage.removeItem(FAV_COLORS_KEY);
        window.TierOneAiNotes?.clearGeminiApiKey();
        aiCfg = { provider: 'builtin', apiKey: '' };
      }
    } catch {}
    hasStoredData = false;
    if (cloudSession?.uid) clearCloudProgress();

    currentTopicId = 'D01';
    currentLessonTab = 'learn';
    $('#globalSearch').value = '';
    $('#searchDropdown').classList.remove('open');
    $('#searchDropdown').innerHTML = '';

    $('#railPhase').value = '';
    $('#railSearch').value = '';
    railStatusFilter = '';
    $$('#railStatusPills [data-rail-status]').forEach(x => x.classList.toggle('active', x.dataset.railStatus === ''));

    $('#qSearch').value = '';
    $('#qPhase').value = '';
    syncTopicDropdownForPhase();
    qTypeFilter = '';
    qStatusFilter = '';
    qPageLimit = 25;
    qBankExpanded = false;
    syncQStatusPills();
    $$('#qTypePills [data-qtype]').forEach(x => x.classList.toggle('active', x.dataset.qtype === ''));
    quizCatFilter = '';
    $$('#quizCatPills [data-qcat]').forEach(b => b.classList.toggle('active', b.dataset.qcat === ''));
    initQuiz(false);

    mockSet = [];
    mockIndex = 0;
    mockSessionRatings = {};
    mockSessionDetails = {};
    setMockStepper('setup');
    $('#mockActiveCard').hidden = true;
    $('#mockSummaryCard').hidden = true;
    $('#mockSetupCard').hidden = false;
    $('#mockUserAnswer').value = '';
    $('#mockAiFeedback').hidden = true;
    $('#mockAiFeedback').innerHTML = '';
    $('#mockMentorReport').innerHTML = '';
    $('#mockSessionReviewWrap').innerHTML = '';
    $('#aiConfigBox').hidden = true;

    syncAiLabels();
    updateGlobalStats();
    updateSaveLabel();
    renderPhaseCards();
    renderRail();
    renderLesson(topicById('D01'), 'learn');
    renderQuestions();
    renderCareer();
    nav(currentView);
    toast('All progress reset to fresh state.');
  }

  $('#resetBtn').onclick = () => {
    closeAccountPopover();
    const hasAiKey = Boolean(aiCfg.apiKey || window.TierOneAiNotes?.hasDedicatedNotesKey());
    openConfirmModal({
      title: 'Reset all study progress?',
      body: 'This will clear all topic statuses, lab checkboxes, question ratings, notes, and your self-introduction. Export a backup first if you want to keep a copy.',
      okLabel: 'Yes, reset everything',
      okClass: 'danger',
      extraLabel: hasAiKey ? 'Also clear saved Cloud AI API key' : '',
      onConfirm: performFullReset
    });
  };

  /* Init Selectors */
  function initSelectors() {
    const moduleOpts = '<option value="">All Modules</option>' +
      MODULES.map((m, i) => `<option value="${i}">${esc(m.name)}</option>`).join('');
    $('#railPhase').innerHTML = moduleOpts;
    $('#qPhase').innerHTML = moduleOpts;
    if ($('#allNotesModule')) $('#allNotesModule').innerHTML = moduleOpts;
    updateNotesHubBadges();
    syncTopicDropdownForPhase();
    const mockScopeEl = $('#mockScope');
    const mockTopicWrap = $('#mockTopicWrap');
    if (mockScopeEl && mockTopicWrap) {
      const syncMockTopicVisibility = () => { mockTopicWrap.hidden = mockScopeEl.value !== 'topic'; };
      mockScopeEl.addEventListener('change', syncMockTopicVisibility);
      syncMockTopicVisibility();
    }
  }

  /* Firebase Authentication & Cloud Firestore Cross-Device Sync */
  let authMode = 'signin';

  function isCloudConfigured() {
    return Boolean(FIREBASE_CONFIG.projectId && FIREBASE_CONFIG.apiKey);
  }
  function saveCloudSession(sess) {
    cloudSession = sess;
    try {
      if (sess) localStorage.setItem(CLOUD_SESS_KEY, JSON.stringify(sess));
      else localStorage.removeItem(CLOUD_SESS_KEY);
    } catch {}
    syncAccountUI();
  }
  function syncAccountUI() {
    const lbl = $('#accountBtnLabel');
    const dot = $('#cloudDot');
    const openAuthBtn = $('#openAuthModalBtn');
    const popSignOut = $('#popSignOutBtn');
    if (cloudSession && cloudSession.email) {
      lbl.textContent = cloudSession.email;
      dot.classList.add('online');
      if (openAuthBtn) openAuthBtn.textContent = 'Cloud Account & Sync…';
      if (popSignOut) popSignOut.hidden = false;
    } else {
      lbl.textContent = 'Sign In / Sync';
      dot.classList.remove('online');
      if (openAuthBtn) openAuthBtn.textContent = 'Sign In / Cloud Sync…';
      if (popSignOut) popSignOut.hidden = true;
    }
    updateSaveLabel();
  }
  function renderAuthModalState() {
    const signedIn = Boolean(cloudSession && cloudSession.uid && cloudSession.idToken);
    $('#authFormSection').hidden = signedIn;
    $('#authSignedInSection').hidden = !signedIn;
    if (signedIn) {
      const email = cloudSession.email || '';
      $('#authTitle').textContent = 'Cloud Account';
      $('#authSubtitle').textContent = 'Your progress syncs automatically across devices.';
      $('#authUserEmail').textContent = email;
      $('#authAvatar').textContent = (email.trim()[0] || 'U').toUpperCase();
    } else {
      $('#authTitle').textContent = authMode === 'signin' ? 'Welcome back' : 'Create your account';
      $('#authSubtitle').textContent = authMode === 'signin'
        ? 'Sign in to load your saved progress and notes.'
        : 'Free cross-device sync for your L1 study plan.';
    }
  }
  function closeAuthModal() {
    if (!$('#authModal').classList.contains('open')) return;
    $('#authModal').classList.remove('open');
    if (lastFocusBeforeModal && typeof lastFocusBeforeModal.focus === 'function') lastFocusBeforeModal.focus();
  }
  function openAuthModal() {
    closeAccountPopover();
    lastFocusBeforeModal = document.activeElement;
    $('#authStatusMsg').textContent = '';
    renderAuthModalState();
    $('#authModal').classList.add('open');
    if ($('#authFormSection').hidden) $('#authCloseBtn').focus();
    else $('#authEmail').focus();
  }
  $('#openAuthModalBtn').onclick = openAuthModal;
  $('#popSignOutBtn').onclick = () => {
    closeAccountPopover();
    try { if (window.firebase?.apps?.length) window.firebase.auth().signOut().catch(() => {}); } catch {}
    saveCloudSession(null);
    renderAuthModalState();
    toast('Signed out.');
  };
  $('#authCloseBtn').onclick = closeAuthModal;
  $('#authModal').onclick = e => { if (e.target === $('#authModal')) closeAuthModal(); };
  $('#authPwToggle').onclick = () => {
    const pw = $('#authPassword');
    const show = pw.type === 'password';
    pw.type = show ? 'text' : 'password';
    $('#authPwToggle').setAttribute('aria-label', show ? 'Hide password' : 'Show password');
  };

  $$('#authModeTabs button').forEach(b => {
    b.onclick = () => {
      authMode = b.dataset.authmode;
      $$('#authModeTabs button').forEach(x => x.classList.toggle('active', x.dataset.authmode === authMode));
      $('#authSubmitBtn').textContent = authMode === 'signin' ? 'Sign In to TierOne' : 'Create Free Account';
      $('#authPassword').setAttribute('autocomplete', authMode === 'signin' ? 'current-password' : 'new-password');
      $('#authStatusMsg').textContent = '';
      renderAuthModalState();
    };
  });

  function formatFirebaseError(rawMsg) {
    const code = String(rawMsg || '').split(':')[0].trim();
    const map = {
      EMAIL_EXISTS: 'An account with this email already exists. Try Sign In instead.',
      INVALID_LOGIN_CREDENTIALS: 'Incorrect email or password.',
      INVALID_PASSWORD: 'Incorrect email or password.',
      EMAIL_NOT_FOUND: 'No account found with this email.',
      INVALID_EMAIL: 'Please enter a valid email address.',
      WEAK_PASSWORD: 'Password must be at least 6 characters.',
      TOO_MANY_ATTEMPTS_TRY_LATER: 'Too many attempts. Please wait a minute and try again.',
      USER_DISABLED: 'This account has been disabled.'
    };
    return map[code] || rawMsg || 'Request failed.';
  }

  async function fbAuthFetch(endpoint, payload) {
    const res = await fetch(`https://identitytoolkit.googleapis.com/v1/${endpoint}?key=${encodeURIComponent(FIREBASE_CONFIG.apiKey)}`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(payload)
    });
    const json = await res.json().catch(() => ({}));
    if (!res.ok) {
      throw new Error(formatFirebaseError(json?.error?.message || `HTTP ${res.status}`));
    }
    return json;
  }

  function firestoreDocUrl() {
    return `https://firestore.googleapis.com/v1/projects/${encodeURIComponent(FIREBASE_CONFIG.projectId)}/databases/(default)/documents/academy_progress/${encodeURIComponent(cloudSession.uid)}`;
  }

  async function refreshCloudTokenIfNeeded(force = false) {
    if (!cloudSession?.refreshToken) return false;
    if (!force && cloudSession.idToken && cloudSession.expiresAt && Date.now() < cloudSession.expiresAt - 60000) {
      return true;
    }
    try {
      const res = await fetch(`https://securetoken.googleapis.com/v1/token?key=${encodeURIComponent(FIREBASE_CONFIG.apiKey)}`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
        body: `grant_type=refresh_token&refresh_token=${encodeURIComponent(cloudSession.refreshToken)}`
      });
      const data = await res.json().catch(() => ({}));
      if (!res.ok || !data.id_token) throw new Error('Token refresh failed');
      const ttl = (Number(data.expires_in) || 3600) * 1000;
      saveCloudSession({
        uid: data.user_id || cloudSession.uid,
        email: cloudSession.email,
        idToken: data.id_token,
        refreshToken: data.refresh_token || cloudSession.refreshToken,
        expiresAt: Date.now() + ttl
      });
      return true;
    } catch {
      saveCloudSession(null);
      return false;
    }
  }

  async function firestoreRequest(method, bodyObj = null, retried = false, keepalive = false) {
    const ok = await refreshCloudTokenIfNeeded(false);
    if (!ok || !cloudSession?.idToken) throw new Error('Session expired. Please sign in again.');
    const bodyStr = bodyObj ? JSON.stringify(bodyObj) : undefined;
    const canKeepalive = Boolean(keepalive && (!bodyStr || bodyStr.length < 60000));
    const res = await fetch(firestoreDocUrl(), {
      method,
      keepalive: canKeepalive,
      headers: {
        'Authorization': `Bearer ${cloudSession.idToken}`,
        'Content-Type': 'application/json'
      },
      body: bodyStr
    });
    if (res.status === 401 && !retried) {
      const refreshed = await refreshCloudTokenIfNeeded(true);
      if (refreshed) return firestoreRequest(method, bodyObj, true, keepalive);
    }
    const json = await res.json().catch(() => ({}));
    return { status: res.status, ok: res.ok, json };
  }

  async function clearCloudProgress() {
    try {
      if (cloudSession?.uid && cloudSession?.refreshToken) {
        await firestoreRequest('DELETE');
      }
    } catch {}
  }

  async function pushToCloud(quiet = true, keepalive = false) {
    if (!isCloudConfigured() || !cloudSession?.uid) return;
    cloudSyncPending = false;
    clearTimeout(cloudSyncTimer);
    cloudSyncTimer = null;
    try {
      const stampMs = Number(S.updatedAt) || Date.now();
      S.updatedAt = stampMs;
      const { ok, status, json } = await firestoreRequest('PATCH', {
        fields: {
          stateJson: { stringValue: JSON.stringify(S) },
          updatedAt: { stringValue: new Date(stampMs).toISOString() },
          email: { stringValue: cloudSession.email || '' }
        }
      }, false, keepalive);
      if (!ok) throw new Error(json?.error?.message || `HTTP ${status}`);
      const stamp = new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' });
      const el = $('#authLastSync');
      if (el) el.textContent = `Last synced at ${stamp}`;
      if (!quiet) toast('Synced to cloud ✓');
    } catch (err) {
      if (!quiet) toast('Cloud sync failed: ' + err.message);
    }
  }

  async function pullFromCloud(quiet = true) {
    if (!isCloudConfigured() || !cloudSession?.uid) return;
    try {
      const { ok, status, json } = await firestoreRequest('GET');
      if (status === 404) {
        if (hasStoredData) await pushToCloud(quiet);
        else {
          const el = $('#authLastSync');
          if (el) el.textContent = 'Connected (no cloud backup yet)';
        }
        return;
      }
      if (!ok) throw new Error(json?.error?.message || `HTTP ${status}`);
      const rawState = json?.fields?.stateJson?.stringValue;
      const updatedAt = json?.fields?.updatedAt?.stringValue;
      if (rawState) {
        const cloudState = JSON.parse(rawState);
        const cloudTs = Number(cloudState.updatedAt) || Date.parse(updatedAt || '') || 0;
        const localTs = Number(S.updatedAt) || 0;
        const applyCloud = () => {
          S = { ...S, ...cloudState };
          sanitizeState();
          try { localStorage.setItem(STORAGE_KEY, JSON.stringify(S)); hasStoredData = true; } catch {}
          updateGlobalStats();
          updateSaveLabel();
          renderPhaseCards();
          renderRail();
          renderLesson(topicById(currentTopicId), currentLessonTab);
          renderQuestions();
          renderCareer();
          const el = $('#authLastSync');
          if (el) el.textContent = `Loaded cloud snapshot (${updatedAt ? new Date(updatedAt).toLocaleString() : 'just now'})`;
          if (!quiet) toast('Cloud progress loaded!');
        };
        if (quiet && hasStoredData && localTs >= cloudTs) {
          // Never overwrite newer local edits with an older cloud snapshot on reload;
          // instead preserve local notes and push them up to cloud.
          if (localTs > cloudTs) await pushToCloud(true);
          return;
        }
        if (hasStoredData && !quiet) {
          openConfirmModal({
            title: 'Replace this device with cloud progress?',
            body: `Cloud snapshot from ${updatedAt ? new Date(updatedAt).toLocaleString() : 'your account'} will overwrite local changes on this browser.`,
            okLabel: 'Load Cloud Data',
            okClass: 'primary',
            onConfirm: applyCloud
          });
        } else {
          applyCloud();
        }
      } else if (hasStoredData) {
        await pushToCloud(quiet);
      }
    } catch (err) {
      if (!quiet) toast('Could not load cloud data: ' + err.message);
    }
  }

  function scheduleCloudPush() {
    if (!isCloudConfigured() || !cloudSession?.uid) return;
    cloudSyncPending = true;
    clearTimeout(cloudSyncTimer);
    cloudSyncTimer = setTimeout(() => pushToCloud(true), 800);
  }

  const flushBeforeExit = () => {
    if (flushPendingNotes) flushPendingNotes();
    if (cloudSyncPending && isCloudConfigured() && cloudSession?.idToken) {
      pushToCloud(true, true);
    }
  };
  window.addEventListener('pagehide', flushBeforeExit);
  window.addEventListener('beforeunload', flushBeforeExit);
  document.addEventListener('visibilitychange', () => {
    if (document.visibilityState === 'hidden') flushBeforeExit();
  });

  async function submitAuthForm() {
    const email = $('#authEmail').value.trim();
    const password = $('#authPassword').value;
    const msgEl = $('#authStatusMsg');
    if (!email || password.length < 6) {
      msgEl.textContent = 'Enter a valid email and password (6+ characters).';
      msgEl.style.color = 'var(--red)';
      return;
    }
    $('#authSubmitBtn').disabled = true;
    msgEl.textContent = authMode === 'signin' ? 'Signing in…' : 'Creating account…';
    msgEl.style.color = 'var(--muted)';
    try {
      const endpoint = authMode === 'signup' ? 'accounts:signUp' : 'accounts:signInWithPassword';
      const res = await fbAuthFetch(endpoint, { email, password, returnSecureToken: true });
      const ttl = (Number(res.expiresIn) || 3600) * 1000;
      saveCloudSession({
        uid: res.localId,
        email: res.email || email,
        idToken: res.idToken,
        refreshToken: res.refreshToken,
        expiresAt: Date.now() + ttl
      });
      renderAuthModalState();
      if (authMode === 'signup') {
        if (hasStoredData) await pushToCloud(false);
        else {
          const el = $('#authLastSync');
          if (el) el.textContent = 'Account created · Auto-sync ready';
          toast('Account created & signed in ✓');
        }
      } else {
        await pullFromCloud(false);
      }
    } catch (err) {
      msgEl.textContent = err.message || 'Authentication failed.';
      msgEl.style.color = 'var(--red)';
    } finally {
      $('#authSubmitBtn').disabled = false;
    }
  }

  $('#authForm').onsubmit = e => { e.preventDefault(); submitAuthForm(); };
  $('#authResetPwBtn').onclick = async () => {
    const email = $('#authEmail').value.trim();
    const msgEl = $('#authStatusMsg');
    if (!email) {
      msgEl.textContent = 'Enter your email address first, then click Forgot password.';
      msgEl.style.color = 'var(--red)';
      return;
    }
    msgEl.textContent = 'Sending password reset email…';
    msgEl.style.color = 'var(--muted)';
    try {
      await fbAuthFetch('accounts:sendOobCode', { requestType: 'PASSWORD_RESET', email });
      msgEl.textContent = 'Password reset link sent to your email (check Inbox/Spam).';
      msgEl.style.color = 'var(--green)';
    } catch (err) {
      msgEl.textContent = err.message || 'Could not send reset email.';
      msgEl.style.color = 'var(--red)';
    }
  };

  let fbSdkPromise = null;
  function loadScriptOnce(src) {
    return new Promise((resolve, reject) => {
      const existing = document.querySelector(`script[src="${src}"]`);
      if (existing) { resolve(); return; }
      const s = document.createElement('script');
      s.src = src;
      s.async = true;
      s.onload = () => resolve();
      s.onerror = () => reject(new Error('Could not load Firebase Auth SDK. Check internet connection.'));
      document.head.appendChild(s);
    });
  }
  async function loadFirebaseAuthSdk() {
    if (!fbSdkPromise) {
      fbSdkPromise = (async () => {
        await loadScriptOnce('https://www.gstatic.com/firebasejs/10.14.1/firebase-app-compat.js');
        await loadScriptOnce('https://www.gstatic.com/firebasejs/10.14.1/firebase-auth-compat.js');
        if (!window.firebase.apps.length) {
          window.firebase.initializeApp(FIREBASE_CONFIG);
        }
        return window.firebase.auth();
      })().catch(err => { fbSdkPromise = null; throw err; });
    }
    return fbSdkPromise;
  }

  async function signInWithOAuth(kind) {
    const msgEl = $('#authStatusMsg');
    const gBtn = $('#googleAuthBtn');
    const ghBtn = $('#githubAuthBtn');
    gBtn.disabled = true;
    ghBtn.disabled = true;
    msgEl.textContent = `Connecting to ${kind === 'google' ? 'Google' : 'GitHub'}…`;
    msgEl.style.color = 'var(--muted)';
    try {
      const fbAuth = await loadFirebaseAuthSdk();
      const provider = kind === 'google'
        ? new window.firebase.auth.GoogleAuthProvider()
        : new window.firebase.auth.GithubAuthProvider();
      if (kind === 'google') provider.setCustomParameters({ prompt: 'select_account' });
      else provider.addScope('user:email');

      const cred = await fbAuth.signInWithPopup(provider);
      const user = cred.user;
      if (!user) throw new Error('No user profile returned.');
      const idToken = await user.getIdToken();
      saveCloudSession({
        uid: user.uid,
        email: user.email || user.displayName || `${kind} user`,
        idToken,
        refreshToken: user.refreshToken,
        expiresAt: Date.now() + 3300 * 1000
      });
      renderAuthModalState();
      await pullFromCloud(false);
    } catch (err) {
      const code = err?.code || '';
      if (code === 'auth/popup-closed-by-user' || code === 'auth/cancelled-popup-request') {
        msgEl.textContent = 'Sign-in popup closed. Click again whenever ready.';
      } else if (code === 'auth/popup-blocked') {
        msgEl.textContent = 'Popup was blocked by your browser. Allow popups for this site and try again.';
      } else if (code === 'auth/operation-not-allowed') {
        msgEl.textContent = kind === 'github'
          ? 'GitHub OAuth needs a GitHub Client ID & Secret enabled in Firebase Console → Authentication → Sign-in method.'
          : 'Google Sign-In is not enabled in Firebase Console yet.';
      } else if (code === 'auth/account-exists-with-different-credential') {
        msgEl.textContent = 'An account already exists with this email using another sign-in method.';
      } else {
        msgEl.textContent = err?.message || 'OAuth sign-in failed.';
      }
      msgEl.style.color = 'var(--red)';
    } finally {
      gBtn.disabled = false;
      ghBtn.disabled = false;
    }
  }

  $('#googleAuthBtn').onclick = () => signInWithOAuth('google');
  $('#githubAuthBtn').onclick = () => signInWithOAuth('github');

  $('#syncNowBtn').onclick = () => pushToCloud(false);
  $('#pullCloudBtn').onclick = () => pullFromCloud(false);
  $('#signOutBtn').onclick = () => {
    try { if (window.firebase?.apps?.length) window.firebase.auth().signOut().catch(() => {}); } catch {}
    saveCloudSession(null);
    renderAuthModalState();
    toast('Signed out.');
  };

  loadState();
  initSelectors();
  syncAiLabels();
  syncAccountUI();
  updateGlobalStats();
  updateSaveLabel();
  renderPhaseCards();
  renderRail();
  renderQuestions();
  renderCareer();
  if (window.location.search) {
    applyUrlParams(true);
  } else {
    renderLesson(topicById(currentTopicId), currentLessonTab);
    setCareerTab(currentCareerTab, false);
  }
  if (isCloudConfigured() && cloudSession?.refreshToken) {
    refreshCloudTokenIfNeeded(false).then(ok => {
      syncAccountUI();
      if (ok) pullFromCloud(true);
    });
  }
})();
</script>
</body>
</html>
"""

import html as html_lib
from datetime import date

SITE_URL = "https://tierone-prep.web.app"
TODAY_ISO = date.today().isoformat()

SEO_CMDS = [
    ("winver", "Check exact Windows edition, version, and OS build"),
    ("msinfo32", "View hardware model, CPU, RAM, BIOS mode, Secure Boot"),
    ("devmgmt.msc", "Open Device Manager (check drivers & error codes)"),
    ("services.msc", "Manage Windows services (e.g. Print Spooler, Windows Time)"),
    ("ncpa.cpl", "Open Network Connections directly (enable/disable NIC)"),
    ("appwiz.cpl", "Open Programs & Features (uninstall or repair Office/apps)"),
    ("dsa.msc", "Open Active Directory Users and Computers (ADUC)"),
    ("eventvwr.msc", "Review Application and System error timestamps (Event ID 41)"),
    ("perfmon /rel", "Open Reliability Monitor crash/update timeline"),
    ("outlook.exe /safe", "Start Outlook without add-ins to isolate crashes"),
    ("ipconfig /all", "View IP, subnet mask, gateway, DNS, DHCP, and MAC"),
    ("ipconfig /flushdns", "Clear local Windows DNS resolver cache"),
    ("ipconfig /registerdns", "Refresh DHCP lease and re-register DNS hostname"),
    ("nslookup domain.com", "Test DNS server and name-to-IP resolution"),
    ("net stop spooler", "Stop Print Spooler before clearing stuck print files"),
    ("sfc /scannow", "Verify and repair protected Windows system files"),
    ("regedit", "Open Registry Editor (export .reg backup before approved edits)"),
    ("gpresult /r", "Read applied Group Policy summary (domain PCs)"),
    ("manage-bde -status", "Check BitLocker encryption state safely"),
    ("Get-ComputerInfo", "PowerShell hardware and OS summary"),
    ("Test-NetConnection host -Port 443", "PowerShell TCP port reachability test"),
]

SEO_PORTS = [
    ("53", "TCP/UDP", "DNS — Domain name resolution"),
    ("67 / 68", "UDP", "DHCP — Automatic IP assignment (DORA)"),
    ("80", "TCP", "HTTP — Unencrypted web traffic"),
    ("123", "UDP", "NTP — Time sync (Kerberos 5-min skew check)"),
    ("443", "TCP", "HTTPS — Encrypted web / Microsoft 365"),
    ("22", "TCP", "SSH — Encrypted remote CLI"),
    ("25 / 587", "TCP", "SMTP — Outgoing email delivery"),
    ("389 / 636", "TCP/UDP", "LDAP / LDAPS — Active Directory queries"),
    ("445", "TCP", "SMB — Shared folders & network printers"),
    ("3389", "TCP/UDP", "RDP — Windows Remote Desktop"),
]

SEO_PLAYBOOKS = [
    ("1. No Internet / \"Connected, No Internet\"", "Check cable/Wi-Fi & Airplane mode -> Verify adapter in ncpa.cpl -> Run ipconfig /all (if 169.254.x.x APIPA, run ipconfig /release & /renew) -> Ping gateway, then 8.8.8.8 -> Run nslookup + ipconfig /flushdns -> Check VPN/proxy and whether nearby users are affected."),
    ("2. Outlook Crashing / Stuck Disconnected", "Test Outlook on the Web (OWA) to isolate client vs service -> Run outlook.exe /safe to check faulty COM add-ins -> Hold Ctrl + right-click Outlook tray icon -> Connection Status -> Check Credential Manager for stale passwords -> Repair Office (appwiz.cpl) or create new Mail profile."),
    ("3. Printer Offline / Stuck Print Job", "Check printer power, paper, and display errors -> Ping printer IP & verify user is on office LAN -> Check if whole floor is affected -> For local stuck job: services.msc / net stop spooler -> clear C:\\Windows\\System32\\spool\\PRINTERS -> net start spooler -> Test page."),
    ("4. Domain Login / Account Locked / Trust Failed", "Verify employee identity first (never ask for password/MFA code) -> Check Caps Lock/keyboard layout & network/VPN -> Check ADUC (dsa.msc) for Locked/Disabled/Expired -> If 'Trust relationship failed', verify DNS & time sync (5-min Kerberos limit), then rejoin domain with approval."),
    ("5. Slow Laptop / High CPU, RAM, or Disk", "Ask when it started & recent updates -> Open Task Manager (Ctrl+Shift+Esc) -> Sort by CPU, Memory, Disk -> Check C: drive free space & pending Windows Update restart -> Review Startup impact -> Inspect Reliability Monitor (perfmon /rel) & Event Viewer before ending tasks."),
    ("6. No Display / Laptop Not Booting", "Check power outlet, charger LED, dock, and monitor input source -> Disconnect docks/USBs and test external display (Win+P) -> Note fans, diagnostic LEDs/beeps (POST) -> For OS boot loop: Shift+Restart -> Troubleshoot -> Advanced options -> Startup Settings -> Safe Mode (F4)."),
]

def build_root_ld_json(d):
    qs = d.get("questions", [])
    faq_picks = [q for q in qs if str(q.get("id", "")).startswith("ONSITE_")][:6]
    extra_picks = [q for q in qs if q.get("topicId") in ("D01", "D14", "D23", "D34") and q not in faq_picks][:4]
    faqs = faq_picks + extra_picks
    graph = [
        {
            "@type": "WebSite",
            "@id": f"{SITE_URL}/#website",
            "name": "TierOne",
            "url": f"{SITE_URL}/",
            "description": "Free L1 Desktop Support Engineer preparation platform with 45 structured topics, 90 safe hands-on labs, 427 real interview Q&As, and an AI Mock Interview Coach.",
            "potentialAction": {
                "@type": "SearchAction",
                "target": f"{SITE_URL}/?tab=mock&q={{search_term_string}}",
                "query-input": "required name=search_term_string",
            },
        },
        {
            "@type": "Course",
            "@id": f"{SITE_URL}/#course",
            "name": "L1 Desktop Support Engineer Complete Preparation Course",
            "description": "Free flexible-pace L1 IT Desktop Support training covering Computer Hardware, Windows 11/10 Support, TCP/IP Networking, Active Directory, Microsoft 365, Entra ID, Intune, ITIL Ticketing, and Onsite Desk-Side Troubleshooting.",
            "provider": {"@type": "Organization", "name": "TierOne", "url": f"{SITE_URL}/"},
            "isAccessibleForFree": True,
            "educationalLevel": "Beginner to Entry-Level L1 IT Support",
            "inLanguage": "en",
            "hasCourseInstance": {"@type": "CourseInstance", "courseMode": "online", "courseWorkload": "P45D"},
        },
        {
            "@type": "WebApplication",
            "name": "TierOne L1 Desktop Support Prep",
            "url": f"{SITE_URL}/",
            "applicationCategory": "EducationalApplication",
            "operatingSystem": "Web",
            "isAccessibleForFree": True,
        },
        {
            "@type": "FAQPage",
            "mainEntity": [
                {
                    "@type": "Question",
                    "name": q.get("question", ""),
                    "acceptedAnswer": {"@type": "Answer", "text": q.get("answer", "")},
                }
                for q in faqs
            ],
        },
    ]
    return json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, separators=(",", ":"))

def seo_page_shell(title, desc, canonical, keywords, active_slug, body_html, ld_obj):
    nav_items = [
        ("/", "Interactive App"),
        ("/l1-desktop-support-course-roadmap.html", "45-Topic Syllabus"),
        ("/l1-desktop-support-interview-questions.html", "427 Interview Q&As"),
        ("/desktop-support-commands-ports-cheatsheet.html", "Commands & Ports"),
    ]
    nav_html = "".join(
        f'<a href="{href}" class="nav-link{" active" if href == active_slug else ""}">{label}</a>'
        for href, label in nav_items
    )
    ld_str = json.dumps(ld_obj, ensure_ascii=False, separators=(",", ":"))
    favicon = "data:image/svg+xml,%3Csvg%20xmlns='http://www.w3.org/2000/svg'%20viewBox='0%200%2036%2036'%3E%3Crect%20width='36'%20height='36'%20rx='9.5'%20fill='%23e8683e'/%3E%3Cpath%20d='M10.5%2014.3L18%208.9L25.5%2014.3M10.5%2020.3L18%2014.9L25.5%2020.3M10.5%2026.3L18%2020.9L25.5%2026.3'%20fill='none'%20stroke='%23ffffff'%20stroke-width='3.2'%20stroke-linecap='round'%20stroke-linejoin='round'/%3E%3C/svg%3E"
    return f"""<!doctype html>
<html lang="en" data-theme="dark">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="theme-color" content="#111110">
<title>{html_lib.escape(title)}</title>
<meta name="description" content="{html_lib.escape(desc)}">
<meta name="keywords" content="{html_lib.escape(keywords)}">
<meta name="robots" content="index, follow, max-snippet:-1, max-image-preview:large">
<link rel="canonical" href="{SITE_URL}{canonical}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="TierOne">
<meta property="og:title" content="{html_lib.escape(title)}">
<meta property="og:description" content="{html_lib.escape(desc)}">
<meta property="og:url" content="{SITE_URL}{canonical}">
<meta property="og:image" content="{SITE_URL}/assets/og-banner.jpg">
<link rel="icon" type="image/svg+xml" href="{favicon}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Comic+Neue:wght@400;700&family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500;600&family=Lora:ital,wght@0,400;0,600;0,700;1,400&family=Merriweather:ital,wght@0,400;0,700;1,400&family=Outfit:wght@500;600;700;800&family=Work+Sans:wght@400;500;600;700&display=swap" rel="stylesheet">
<script type="application/ld+json">{ld_str}</script>
<style>
:root{{--bg:#111110;--surface:#191917;--surface2:#21211e;--ink:#f4f3ee;--ink2:#d6d3cb;--muted:#9e9b93;--line:#2b2b27;--accent:#e8683e;--accent-soft:rgba(232,104,62,.14);--font:"Work Sans",system-ui,sans-serif;--heading:"Outfit",system-ui,sans-serif;--mono:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace}}
*{{box-sizing:border-box}}
body{{margin:0;background:var(--bg);color:var(--ink);font:15px/1.6 var(--font)}}
a{{color:var(--accent)}}
.topbar{{position:sticky;top:0;z-index:20;background:rgba(17,17,16,.92);backdrop-filter:blur(10px);border-bottom:1px solid var(--line)}}
.topbar-in{{max-width:1120px;margin:0 auto;padding:0 20px;min-height:60px;display:flex;align-items:center;justify-content:space-between;gap:14px;flex-wrap:wrap}}
.brand{{display:inline-flex;align-items:center;gap:10px;text-decoration:none;color:var(--ink);font:800 18px/1 var(--heading)}}
.brand svg{{width:30px;height:30px;color:var(--accent)}}
.nav{{display:flex;align-items:center;gap:6px;flex-wrap:wrap}}
.nav-link{{text-decoration:none;color:var(--muted);padding:7px 11px;border-radius:8px;font-size:13px;font-weight:600}}
.nav-link:hover,.nav-link.active{{color:var(--ink);background:var(--surface2)}}
.nav-link.active{{color:var(--accent)}}
.wrap{{max-width:1120px;margin:0 auto;padding:28px 20px 56px}}
.hero{{background:var(--surface);border:1px solid var(--line);border-top:2px solid var(--accent);border-radius:14px;padding:24px;margin-bottom:24px}}
.eyebrow{{font:700 11px/1.2 var(--mono);color:var(--accent);text-transform:uppercase;letter-spacing:.07em}}
h1{{font:700 clamp(24px,3.2vw,34px)/1.2 var(--heading);margin:8px 0 10px;letter-spacing:-.02em}}
h2{{font:700 20px/1.3 var(--heading);margin:26px 0 12px}}
h3{{font:650 16px/1.35 var(--heading);margin:0 0 6px}}
.cta-row{{display:flex;gap:10px;flex-wrap:wrap;margin-top:16px}}
.btn{{display:inline-flex;align-items:center;gap:6px;padding:10px 16px;border-radius:9px;text-decoration:none;font-weight:650;font-size:13.5px;border:1px solid var(--line);background:var(--surface2);color:var(--ink)}}
.btn.accent{{background:var(--accent);border-color:var(--accent);color:#fff}}
.grid{{display:grid;gap:14px}}
.card{{background:var(--surface);border:1px solid var(--line);border-radius:12px;padding:18px}}
.meta{{font-size:12px;color:var(--muted);margin-bottom:8px}}
.pill{{display:inline-block;padding:2px 8px;border-radius:999px;font-size:11.5px;font-weight:600;background:var(--accent-soft);color:var(--accent);margin-right:6px}}
ul{{margin:8px 0 0;padding-left:18px;color:var(--ink2)}}
details{{margin-top:10px;background:var(--surface2);border:1px solid var(--line);border-radius:8px;padding:10px 12px}}
summary{{cursor:pointer;font-weight:650;color:var(--ink)}}
table{{width:100%;border-collapse:collapse;font-size:13.5px}}
th,td{{text-align:left;padding:10px 12px;border-bottom:1px solid var(--line)}}
th{{color:var(--muted);font-size:12px;text-transform:uppercase;letter-spacing:.04em}}
code,pre{{font-family:var(--mono);font-size:12.5px;background:var(--surface2);border:1px solid var(--line);border-radius:6px;padding:2px 6px}}
pre{{padding:12px;overflow-x:auto;white-space:pre-wrap}}
footer{{max-width:1120px;margin:0 auto;padding:18px 20px 32px;border-top:1px solid var(--line);color:var(--muted);font-size:12.5px;display:flex;justify-content:space-between;gap:12px;flex-wrap:wrap}}
</style>
</head>
<body>
<header class="topbar">
  <div class="topbar-in">
    <a class="brand" href="/"><svg viewBox="0 0 36 36" fill="none"><rect width="36" height="36" rx="9.5" fill="currentColor"/><path d="M10.5 14.3L18 8.9L25.5 14.3M10.5 20.3L18 14.9L25.5 20.3M10.5 26.3L18 20.9L25.5 26.3" stroke="#fff" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"/></svg><span>TierOne</span></a>
    <nav class="nav" aria-label="Primary pages">{nav_html}</nav>
  </div>
</header>
<main class="wrap">{body_html}</main>
<footer>
  <span>TierOne — Free L1 Desktop Support Engineer Prep ({len(data['topics'])} Topics · {len(data['questions'])} Q&amp;As)</span>
  <span>Updated {TODAY_ISO} · <a href="/">Open Interactive App →</a></span>
</footer>
</body>
</html>"""

SEO_MODULES = [
    ("Module 1: Hardware & Mobile Foundations", ["D01", "D02", "D03", "D04"]),
    ("Module 2: Windows OS & System Administration", ["D05", "D06", "D07", "D08", "D09", "D10", "D11", "D12", "D19", "D36"]),
    ("Module 3: Networking, Printers & Remote Tools", ["D13", "D14", "D15", "D16", "D17", "D18", "D20", "D21", "D33"]),
    ("Module 4: Active Directory, Identity & M365", ["D22", "D23", "D24", "D25", "D26", "D27", "D28", "D29"]),
    ("Module 5: Service Desk, Security & Endpoint Management", ["D30", "D31", "D32", "D34", "D35", "D37", "D38"]),
    ("Module 6: Real-World Scenarios, Ops & Interviews", ["D39", "D40", "D41", "D42", "D43", "D44", "D45"]),
]

def seo_module_for_topic(tid: str) -> str:
    for m_name, tids in SEO_MODULES:
        if tid in tids:
            return m_name
    return SEO_MODULES[0][0]

def write_seo_assets(pub_dir: Path, d: dict):
    topics_list = d.get("topics", [])
    qs_list = d.get("questions", [])
    e = html_lib.escape

    # 1. 45-Topic Syllabus & Roadmap Page (grouped into 6 self-paced modules)
    topics_by_id = {t["id"]: t for t in topics_list}
    mod_sections = []
    for m_name, tids in SEO_MODULES:
        cards_html = []
        for tid in tids:
            t = topics_by_id.get(tid)
            if not t:
                continue
            focus_li = "".join(f"<li>{e(x)}</li>" for x in t.get("focus", []))
            lab_li = "".join(f"<li>{e(x)}</li>" for x in t.get("labs", []))
            cards_html.append(
                f'<article class="card" id="{e(t["id"])}">'
                f'<div class="meta"><span class="pill">Topic {t["day"]}</span>{e(m_name)} · {e(t.get("learnTime",""))} · {t.get("questionCount",0)} Q&amp;As</div>'
                f'<h3>{e(t["title"])}</h3>'
                f'<p style="margin:0 0 8px;color:var(--ink2)">{e(t.get("desc",""))}</p>'
                f'<strong>Key Concepts:</strong><ul>{focus_li}</ul>'
                f'<details><summary>Hands-on Practise Labs ({len(t.get("labs", []))})</summary><ul>{lab_li}</ul></details>'
                f'<div style="margin-top:12px"><a class="btn" href="/?tab=curriculum&amp;topic={t["day"]}">Open Topic {t["day"]} in TierOne App →</a></div>'
                f'</article>'
            )
        mod_sections.append(f'<section><h2>{e(m_name)} ({len(cards_html)} Topics)</h2><div class="grid">{"".join(cards_html)}</div></section>')

    roadmap_body = (
        '<section class="hero">'
        '<div class="eyebrow">Self-Paced · 6 Modules · 45 Core Topics</div>'
        '<h1>L1 Desktop Support Engineer Course Syllabus &amp; 6-Module Roadmap</h1>'
        '<p>Structured, self-paced training designed for freshers and aspiring L1 Desktop Support Engineers in corporate IT environments. Covers PC Hardware, Windows OS Administration, TCP/IP Networking &amp; Printers, Active Directory &amp; Microsoft 365, ITIL Service Desk &amp; Security, and Real-World Office Scenarios.</p>'
        '<div class="cta-row"><a class="btn accent" href="/?tab=curriculum&amp;topic=1">Start Learning Free →</a><a class="btn" href="/l1-desktop-support-interview-questions.html">Read 427 Interview Q&amp;As</a></div>'
        '</section>'
        + "".join(mod_sections)
    )
    roadmap_ld = {
        "@context": "https://schema.org",
        "@type": "Course",
        "name": "TierOne L1 Desktop Support Engineer Syllabus (6 Modules, 45 Topics)",
        "description": "Free self-paced 6-module, 45-topic L1 Desktop Support Engineering roadmap covering hardware, Windows OS administration, networking, Active Directory, Microsoft 365, Intune & desk-side support.",
        "provider": {"@type": "Organization", "name": "TierOne", "url": f"{SITE_URL}/"},
        "isAccessibleForFree": True,
        "hasCourseInstance": {"@type": "CourseInstance", "courseMode": "online"},
    }
    (pub_dir / "l1-desktop-support-course-roadmap.html").write_text(
        seo_page_shell(
            "L1 Desktop Support Engineer Syllabus & 6-Module Roadmap — TierOne",
            "Free self-paced 6-module, 45-topic L1 Desktop Support Engineer course syllabus covering hardware, Windows OS administration, DHCP/DNS, Active Directory, Outlook, Intune & ITIL ticketing.",
            "/l1-desktop-support-course-roadmap.html",
            "L1 desktop support syllabus, desktop support course free, IT helpdesk roadmap, entry level desktop support engineer training India",
            "/l1-desktop-support-course-roadmap.html",
            roadmap_body,
            roadmap_ld,
        ),
        encoding="utf-8",
    )

    # 2. 427 Interview Questions & Answers Page
    q_blocks = []
    for i, q in enumerate(qs_list, 1):
        raw_tid = str(q.get("topicId", ""))
        t_code = f"T{raw_tid[1:]}" if raw_tid.startswith("D") and raw_tid[1:].isdigit() else raw_tid
        q_blocks.append(
            f'<article class="card">'
            f'<div class="meta"><span class="pill">{e(q.get("type","Technical"))}</span>{e(t_code)} · {e(q.get("topic",""))}</div>'
            f'<h3>Q{i}. {e(q.get("question",""))}</h3>'
            f'<details open><summary>Suggested L1 Answer</summary><p style="margin:8px 0 0;color:var(--ink2)">{e(q.get("answer",""))}</p></details>'
            f'</article>'
        )
    qa_body = (
        '<section class="hero">'
        '<div class="eyebrow">427 Curated Questions · Technical, Troubleshooting &amp; HR</div>'
        '<h1>L1 Desktop Support Engineer Interview Questions &amp; Answers (2026)</h1>'
        '<p>Real-world technical, troubleshooting, and in-house workplace scenario questions asked in entry-level L1 Desktop Support Engineer interviews — including APIPA 169.254.x.x, Outlook OST vs PST, Active Directory lockouts, BitLocker recovery, printer spooler resets, and escalation etiquette.</p>'
        '<div class="cta-row"><a class="btn accent" href="/?tab=mock&amp;mode=mock">Practise With AI Mock Coach →</a><a class="btn" href="/?tab=mock">Filter Interactive Question Bank</a></div>'
        '</section>'
        '<div class="grid">' + "".join(q_blocks) + '</div>'
    )
    faq_ld = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": q.get("question", ""), "acceptedAnswer": {"@type": "Answer", "text": q.get("answer", "")}}
            for q in qs_list[:30]
        ],
    }
    (pub_dir / "l1-desktop-support-interview-questions.html").write_text(
        seo_page_shell(
            "427 L1 Desktop Support Engineer Interview Questions & Answers — TierOne",
            "Complete 2026 bank of 427 L1 Desktop Support Engineer interview questions and concise answers covering Windows 11, networking, AD, Outlook, BitLocker & onsite HR scenarios.",
            "/l1-desktop-support-interview-questions.html",
            "L1 desktop support interview questions and answers, desktop support engineer interview questions India, IT helpdesk L1 troubleshooting questions",
            "/l1-desktop-support-interview-questions.html",
            qa_body,
            faq_ld,
        ),
        encoding="utf-8",
    )

    # 3. Windows Commands, Common Ports & Walk-Up Playbooks Page
    cmd_rows = "".join(f"<tr><td><code>{e(c)}</code></td><td>{e(d_txt)}</td></tr>" for c, d_txt in SEO_CMDS)
    port_rows = "".join(f"<tr><td><b>{e(p)}</b></td><td>{e(pr)}</td><td>{e(s)}</td></tr>" for p, pr, s in SEO_PORTS)
    pb_cards = "".join(
        f'<article class="card"><h3>{e(t_txt)}</h3><p style="margin:6px 0 0;color:var(--ink2)">{e(steps)}</p></article>'
        for t_txt, steps in SEO_PLAYBOOKS
    )
    cheat_body = (
        '<section class="hero">'
        '<div class="eyebrow">Quick Desk-Side Reference</div>'
        '<h1>Desktop Support Windows Commands, Common Ports &amp; Troubleshooting Playbooks</h1>'
        '<p>Essential Windows Run (Win+R) tools, PowerShell checks, enterprise TCP/UDP ports, and step-by-step walk-up playbooks every L1 Desktop Support Engineer uses on the office floor.</p>'
        '<div class="cta-row"><a class="btn accent" href="/?tab=playbooks&amp;sub=commands">Open Interactive Cheat Sheet →</a><a class="btn" href="/?tab=playbooks&amp;sub=playbooks">View Escalation Template</a></div>'
        '</section>'
        '<h2>21 Essential Windows CLI &amp; Run Commands</h2>'
        '<div class="card"><table><thead><tr><th>Command</th><th>Purpose</th></tr></thead><tbody>' + cmd_rows + '</tbody></table></div>'
        '<h2>Common Enterprise Service Ports</h2>'
        '<div class="card"><table><thead><tr><th>Port</th><th>Protocol</th><th>Service</th></tr></thead><tbody>' + port_rows + '</tbody></table></div>'
        '<h2>6 Onsite Desk-Side Troubleshooting Playbooks</h2>'
        '<div class="grid">' + pb_cards + '</div>'
    )
    cheat_ld = {
        "@context": "https://schema.org",
        "@type": "TechArticle",
        "headline": "Desktop Support Engineer Windows Commands, Ports & Troubleshooting Playbooks",
        "description": "Quick reference of 21 Windows CLI/Run commands, 10 enterprise ports, and 6 onsite desktop support playbooks.",
        "author": {"@type": "Organization", "name": "TierOne"},
        "dateModified": TODAY_ISO,
    }
    (pub_dir / "desktop-support-commands-ports-cheatsheet.html").write_text(
        seo_page_shell(
            "Desktop Support Windows Commands, Ports & Desk-Side Playbooks — TierOne",
            "Quick cheat sheet of 21 essential Windows Run/CLI commands, common service ports (53, 67/68, 389, 445, 3389), and 6 onsite L1 troubleshooting playbooks.",
            "/desktop-support-commands-ports-cheatsheet.html",
            "desktop support commands cheat sheet, Windows Run commands IT support, common port numbers L1 support, desktop troubleshooting steps",
            "/desktop-support-commands-ports-cheatsheet.html",
            cheat_body,
            cheat_ld,
        ),
        encoding="utf-8",
    )

    # 4. Sitemap & Robots.txt
    urls = [
        ("/", "1.0", "weekly"),
        ("/l1-desktop-support-interview-questions.html", "0.95", "weekly"),
        ("/l1-desktop-support-course-roadmap.html", "0.90", "weekly"),
        ("/desktop-support-commands-ports-cheatsheet.html", "0.85", "monthly"),
        ("/?tab=curriculum", "0.80", "weekly"),
        ("/?tab=mock", "0.85", "weekly"),
        ("/?tab=playbooks", "0.80", "weekly"),
    ]
    url_xml = "".join(
        f"  <url>\n    <loc>{e(SITE_URL + path)}</loc>\n    <lastmod>{TODAY_ISO}</lastmod>\n    <changefreq>{freq}</changefreq>\n    <priority>{prio}</priority>\n  </url>\n"
        for path, prio, freq in urls
    )
    (pub_dir / "sitemap.xml").write_text(
        f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{url_xml}</urlset>\n',
        encoding="utf-8",
    )
    (pub_dir / "robots.txt").write_text(
        f"User-agent: *\nAllow: /\n\nSitemap: {SITE_URL}/sitemap.xml\n",
        encoding="utf-8",
    )

seo_ld_json = build_root_ld_json(data)
final_html = html.replace("__ACADEMY_DATA__", data_json).replace("__SEO_LD_JSON__", seo_ld_json)
out_path.write_text(final_html, encoding="utf-8")
site_out_path.write_text(final_html, encoding="utf-8")
public_out_path.parent.mkdir(parents=True, exist_ok=True)
public_out_path.write_text(final_html, encoding="utf-8")
ai_service_src = root / "services" / "aiNotes.js"
if ai_service_src.exists():
    for dst_dir in (site_out_path.parent / "services", public_out_path.parent / "services"):
        dst_dir.mkdir(parents=True, exist_ok=True)
        (dst_dir / "aiNotes.js").write_text(ai_service_src.read_text(encoding="utf-8"), encoding="utf-8")
write_seo_assets(public_out_path.parent, data)
print("Wrote:", out_path, "size:", out_path.stat().st_size)
print("Wrote:", site_out_path, "size:", site_out_path.stat().st_size)
print("Wrote:", public_out_path, "size:", public_out_path.stat().st_size)
print("Wrote SEO pages & sitemap.xml in:", public_out_path.parent)
