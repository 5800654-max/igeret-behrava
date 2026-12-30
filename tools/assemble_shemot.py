"""Assembles shemot/source.html from the shared design (CSS + logo) and shemot/body.html (top.html + scripts.js + shemot.js)."""
import os, sys, urllib.parse
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
css = open(os.path.join(ROOT, "tools", "design.css"), encoding="utf8").read()
logo = open(os.path.join(ROOT, "tools", "logo.datauri"), encoding="utf8").read().strip()
P = os.path.join(ROOT, "shemot", "parts")
body = (open(os.path.join(P, "top.html"), encoding="utf8").read() + "\n<script>\n" +
        open(os.path.join(P, "scripts.js"), encoding="utf8").read() + "\n" +
        open(os.path.join(P, "shemot.js"), encoding="utf8").read() + "\n" +
        open(os.path.join(ROOT, "tools", "wa-smart.js"), encoding="utf8").read() + "\n</script>\n")
open(os.path.join(ROOT, "shemot", "body.html"), "w", encoding="utf8").write(body)
extra = """
.jump{position:sticky;top:0;z-index:30;display:flex;gap:6px;overflow-x:auto;scrollbar-width:none;padding:8px 10px;margin:0 -4px;background:color-mix(in srgb,var(--bg) 88%,transparent);backdrop-filter:blur(8px);-webkit-backdrop-filter:blur(8px);border-bottom:1px solid var(--line)}
.jump::-webkit-scrollbar{display:none}
.jump a{flex:none;white-space:nowrap;text-decoration:none;font-weight:700;font-size:.9rem;color:var(--ink);background:var(--surface);border:1px solid var(--line);border-radius:999px;padding:6px 12px}
.jump a.on{background:var(--brand);border-color:var(--brand);color:var(--btn-ink)}
.jump a:focus-visible{outline:2px solid var(--orange);outline-offset:2px}
[id="shemot"],.panel[id],#od{scroll-margin-top:60px}
.jump .jump-all{flex:none;white-space:nowrap;font:inherit;font-weight:700;font-size:.9rem;color:var(--ink);background:var(--surface);border:1px dashed var(--muted);border-radius:999px;padding:6px 12px;cursor:pointer}
.jump .jump-all:focus-visible{outline:2px solid var(--orange);outline-offset:2px}
.fold-body{display:contents}
.al-q{margin:0;padding:8px 14px;border-inline-start:4px solid var(--gold);background:var(--gold-soft);border-radius:8px;font-weight:700;color:var(--ink)}
.al-img{position:relative;border-radius:14px;overflow:hidden;max-width:460px;margin-inline:auto;width:100%}
.al-img img{display:block;width:100%;height:auto}
.al-hot{position:absolute;left:37%;width:26%;top:93.2%;height:5.6%;border-radius:999px}
.al-hot:hover{box-shadow:0 0 0 3px rgba(255,255,255,.6)}
.al-hot:focus-visible{outline:3px solid var(--orange);outline-offset:2px}
.al-go{display:flex;flex-wrap:wrap;gap:10px;align-items:center}
.al-buy{font-weight:700;color:var(--ink);text-decoration:none;border:1px solid var(--line);background:var(--surface);border-radius:12px;padding:12px 20px}
.al-buy:focus-visible,.al-go .cta:focus-visible{outline:2px solid var(--orange);outline-offset:2px}
.al-note{margin:0;font-size:.9rem;color:var(--muted)}
.panel.folded .fold-body{display:none}
.fold-tease{margin:0;color:var(--muted);font-size:1rem}
.panel:not(.folded) .fold-tease{display:none}
.fold-btn{justify-self:start;align-self:start;font:inherit;font-weight:700;font-size:.95rem;border:1px solid var(--line);background:var(--surface);color:var(--ink);border-radius:999px;padding:7px 16px;cursor:pointer}
.fold-btn:focus-visible{outline:2px solid var(--orange);outline-offset:2px}
.panel.folded{cursor:pointer}
.dl-tap{margin-inline-start:auto;font-size:.8rem;font-weight:700;color:var(--muted);white-space:nowrap}
details[open]>summary .dl-tap{display:none}
.ys-gal{display:grid;grid-template-columns:1fr 1fr;gap:10px}
.ys-gal figure{margin:0;display:grid;gap:4px}
.ys-gal figure:nth-child(-n+2){grid-column:1/-1}
.ys-gal img{width:100%;height:auto;border-radius:12px;display:block}
.ys-gal figcaption{font-size:.88rem;font-weight:700;color:var(--muted);text-align:center}
input{font:inherit;font-size:16px;color:var(--ink);background:var(--bg);border:1px solid var(--line);border-radius:10px;padding:10px 12px;width:100%;box-sizing:border-box}
.sendnow,.cta{display:inline-block;font:inherit;font-weight:700;border:none;border-radius:12px;padding:11px 22px;background:var(--orange);color:#2a1d63;cursor:pointer;text-decoration:none}
.cta{font-size:1.15rem;padding:14px 30px}
.sendnow:disabled{opacity:.7;cursor:default}
.poll{margin-top:6px;gap:10px}
.okline{display:flex;gap:8px;align-items:center;font-size:.95rem}
.okline input{width:auto}
.more{margin:0}
.ws{display:grid;gap:10px;grid-template-columns:repeat(auto-fit,minmax(200px,1fr))}
.w{border-radius:12px;padding:12px 14px;display:grid;gap:4px}
.w.s{background:var(--teal-soft)}
.w.c{background:var(--gold-soft)}
.w .k{font-weight:800;font-size:.85rem;color:var(--teal)}
.w.c .k{color:var(--orange)}
.w b{font-family:var(--display);font-size:1.08rem}
.w p{margin:0;font-size:.95rem;color:var(--muted)}
.body .cal{flex-wrap:wrap;overflow:visible}
.body .cal .day{flex:1 1 130px}
.wall{margin-top:8px;border-top:1px dashed var(--line);padding-top:6px}
.wl{margin:0;font-weight:700;font-size:.9rem;color:var(--teal)}
.wb{margin:4px 0;font-size:.95rem}
.rtime{margin:4px 0 0;background:rgba(255,255,255,.14);border-radius:999px;padding:6px 14px;font-size:.92rem;color:#fff;display:inline-block}
.bridge{text-align:center;color:var(--brand);font-weight:700;margin:6px auto 0;max-width:34em;line-height:1.5}
.bridge .st{display:block;font-size:.78rem;color:var(--orange);font-weight:800;margin-bottom:2px}
.climb{position:fixed;top:0;right:0;left:0;height:4px;z-index:50}
.climb span{display:block;height:100%;width:0;background:linear-gradient(90deg,#ff8f4f,#4eabbc)}
.thanks{background:linear-gradient(150deg,#594e93,#2a1d63);color:#fff;border-radius:14px;padding:14px 16px;margin-bottom:10px;text-align:center}
.thanks p{margin:4px 0}
.tk-h{font-family:var(--display);font-weight:900;font-size:1.25rem;color:#ff8f4f}
.ladder{position:fixed;left:10px;bottom:16px;z-index:60;width:30px;padding:6px 5px;display:flex;flex-direction:column;gap:5px;border-left:3px solid #b8aef0;border-right:3px solid #b8aef0;border-radius:4px;background:rgba(255,255,255,.75);backdrop-filter:blur(4px)}
.ladder i{display:block;height:5px;border-radius:3px;background:#d9d5ec;transition:background .4s}
.ladder i.on{background:linear-gradient(90deg,#ff8f4f,#f07a32)}
.cheer{position:fixed;left:48px;bottom:22px;z-index:60;background:#2a1d63;color:#fff;font-weight:700;padding:8px 14px;border-radius:12px;font-size:.92rem;opacity:0;transform:translateY(8px);transition:opacity .3s,transform .3s;pointer-events:none;max-width:70vw}
.cheer.show{opacity:1;transform:none}
.bridge{transition:color .4s}
.bridge.on{color:var(--orange)}
.bridge.on .st{color:var(--teal)}
.gated{display:none!important}
.next{display:block;margin:8px auto 0;font:inherit;font-weight:800;font-size:1.05rem;border:none;border-radius:14px;padding:12px 22px;background:linear-gradient(90deg,#ff8f4f,#f07a32);color:#2a1d63;cursor:pointer;box-shadow:0 6px 18px rgba(240,122,50,.3)}
.next small{display:block;font-weight:600;font-size:.88rem;margin-top:2px}
.bridge .bt{display:none}
.bridge .back{display:none;margin:0 auto 6px;font:inherit;font-size:.82rem;border:none;background:none;color:var(--muted);cursor:pointer;text-decoration:underline}
.bridge.head .next{display:none}
.bridge.head .bt{display:block;font-family:var(--display);font-size:1.05rem}
.bridge.head .back{display:block}
.bridge.free .next,.bridge.free .back{display:none}
.bridge.free .bt{display:block}
.showall{display:block;text-align:center;color:#d9d1f2;font-size:.85rem;margin-top:6px}
@keyframes enterIn{from{opacity:0;transform:translateY(26px) scale(.98)}to{opacity:1;transform:none}}
@keyframes riseIn{from{opacity:0;transform:translateY(14px)}to{opacity:1;transform:none}}
.enter{animation:enterIn .6s cubic-bezier(.2,.8,.2,1) both}
.rise{animation:riseIn .55s ease both}
.bridge.head.enter .bt{animation:riseIn .5s ease both}
@media (prefers-reduced-motion: reduce){.enter,.rise{animation:none}}
.lbtn{position:fixed;left:12px;bottom:14px;z-index:60;display:flex;align-items:center;gap:6px;font:inherit;font-weight:800;border:none;border-radius:999px;padding:8px 14px 8px 12px;background:#2a1d63;color:#fff;box-shadow:0 6px 18px rgba(42,29,99,.35);cursor:pointer}
.lbtn .lic{font-size:1.2rem}
.lbtn.top{background:linear-gradient(90deg,#ff8f4f,#f07a32);color:#2a1d63}
.lpanel{position:fixed;inset:0;z-index:70;background:rgba(18,15,34,.55);display:flex;align-items:center;justify-content:center;padding:14px;opacity:0;transition:opacity .25s}
.lpanel.show{opacity:1}
.lcard{position:relative;width:min(360px,100%);max-height:92vh;background:linear-gradient(180deg,#1d1747 0%,#3d2f7a 55%,#594e93 100%);border-radius:22px;padding:16px 16px 12px;color:#fff;text-align:center;overflow:hidden;box-shadow:0 20px 50px rgba(0,0,0,.4)}
.lclose{position:absolute;top:8px;left:10px;background:none;border:none;color:#d9d1f2;font-size:1.1rem;cursor:pointer}
.lhead{font-weight:700;font-size:.95rem;color:#d9d1f2;margin:4px 0 6px}
.sky{position:relative;font-family:var(--display);font-weight:900;color:#ffe08a;font-size:1.05rem;padding:8px 0 6px;text-shadow:0 0 14px rgba(255,224,138,.8)}
.star{position:absolute;color:#ffe08a;animation:tw 2.4s ease-in-out infinite}
.star.s1{right:22%;top:2px;font-size:.8rem}.star.s2{left:20%;top:10px;font-size:1rem;animation-delay:.8s}.star.s3{right:40%;top:22px;font-size:.6rem;animation-delay:1.5s}
@keyframes tw{0%,100%{opacity:.3}50%{opacity:1}}
.lbox{position:relative;margin:0 auto;width:78%;display:flex;flex-direction:column;gap:9px;padding:6px 0}
.rail{position:absolute;top:-6px;bottom:-6px;width:8px;border-radius:4px;background:linear-gradient(180deg,#e9c27b,#b9861f)}
.rail.r1{right:0}.rail.r2{left:0}
.rung{position:relative;z-index:1;display:flex;align-items:center;gap:8px;margin:0 4px;font:inherit;color:#2a1d63;background:linear-gradient(180deg,#f3d9a4,#d9ad5d);border:none;border-radius:6px;padding:6px 10px;cursor:pointer;text-align:right;box-shadow:0 2px 0 #9a6f1c;transition:transform .2s,background .3s}
.rung:hover{transform:translateY(-1px)}
.rung .rn{font-weight:900;width:1.4em;text-align:center}
.rung .rl{font-weight:700;font-size:.92rem}
.rung.seen{background:linear-gradient(180deg,#ffb27c,#f07a32)}
.rung.cur{background:linear-gradient(180deg,#fff,#ffe08a);box-shadow:0 0 0 3px #ffe08a,0 0 18px rgba(255,224,138,.9)}
.orb{position:absolute;left:-30px;z-index:2;width:24px;height:24px;border-radius:50%;background:radial-gradient(circle,#fff 0,#ffe08a 45%,rgba(255,224,138,0) 72%);box-shadow:0 0 18px 6px rgba(255,224,138,.7);pointer-events:none}
.ground{display:block;width:100%;margin-top:12px;padding:8px 0 4px;border:none;border-top:3px solid #4eabbc;background:linear-gradient(180deg,rgba(78,171,188,.25),rgba(78,171,188,0));font:inherit;font-weight:800;color:#a6e3ec;font-size:.95rem;cursor:pointer}
.ground.cur{color:#fff;text-shadow:0 0 10px #ffe08a}
.lmsg{margin:8px 0 2px;font-weight:700;color:#ffb27c;min-height:1.3em}
@media (prefers-reduced-motion: reduce){.star{animation:none}}
.rope{position:fixed;left:2px;top:50%;transform:translateY(-50%);z-index:60;width:40px;height:min(64vh,470px);opacity:.28;transition:opacity .45s,filter .45s;filter:saturate(.6)}
.rope.ready,.rope.lit,.rope:hover,.rope:focus-within{opacity:1;filter:none}
.rope svg{width:100%;height:100%;overflow:visible}
.rope .rp{fill:none;stroke:#8a6420;stroke-width:3.2;stroke-linecap:round}
.rope .rp2{fill:none;stroke:#e6c27a;stroke-width:1.4;stroke-dasharray:3 4;stroke-linecap:round}
.rope .wood{fill:#c99a4a;stroke:#7a5518;stroke-width:1}
.rope .knot{fill:#8a6420}
.rope .rr{cursor:pointer}
.rope g:focus{outline:none}
.rope g:focus-visible .wood{stroke:#f07a32;stroke-width:2}
.rope .rr.seen .wood{fill:#f0a465}
.rope .rr.cur .wood{fill:#ffe08a;stroke:#f07a32}
.rope .rgr{cursor:pointer;stroke:#4eabbc;stroke-width:2.2;stroke-linecap:round}
.rope .rgr.cur{stroke:#2f8fa1}
.rope .rsky path{fill:#d9c48a}
.rope .rsky.cur path{fill:#ffcf4a}
.rope .rorb circle{fill:#ffe08a}
.rope .rorb .core{fill:#fff}
.rpill{position:fixed;left:46px;z-index:61;background:#2a1d63;color:#fff;font-weight:700;font-size:.85rem;padding:6px 12px;border-radius:12px;opacity:0;transform:translateX(-6px);transition:opacity .3s,transform .3s;pointer-events:none;max-width:62vw;box-shadow:0 6px 16px rgba(42,29,99,.3)}
.rpill.show{opacity:1;transform:none}
.bgl{position:fixed;inset:0;z-index:0;pointer-events:none;display:flex;justify-content:center}
.bgl svg{height:100vh;width:min(46vw,300px);overflow:visible}
.wrap{position:relative;z-index:1}
.bl-lad{opacity:.11;animation:breathe 7s ease-in-out infinite;transition:opacity .6s}
.bgl.dark .bl-lad{opacity:.5;animation:none}
@keyframes breathe{0%,100%{opacity:.06}50%{opacity:.12}}
.bl-rail{stroke:#3d2f7a;stroke-width:5;stroke-linecap:round;fill:none}
.bl-rung{stroke:#3d2f7a;stroke-width:4.5;stroke-linecap:round}
.bl-rung.seen{stroke:#f07a32}
.bl-rung.on{stroke:#f07a32;stroke-width:6}
.bl-here ellipse{fill:#ffb27c;opacity:.35;transition:opacity .6s}
.bgl.dark .bl-here ellipse{opacity:.8}
.bl-sky{fill:#ffe08a;opacity:.25}
.bl-ground{stroke:#4eabbc;stroke-width:4;fill:none;opacity:.25}
.bl-angel{opacity:.4;animation-timing-function:linear;animation-iteration-count:infinite}
.bl-angel .b{fill:#ffd36e}
.bl-angel .w{fill:#fff3cf}
.bl-angel.up{animation-name:angelUp}
.bl-angel.down{animation-name:angelDown}
@keyframes angelUp{0%{transform:translateY(980px);opacity:0}10%{opacity:.45}90%{opacity:.45}100%{transform:translateY(60px);opacity:0}}
@keyframes angelDown{0%{transform:translateY(60px);opacity:0}10%{opacity:.4}90%{opacity:.4}100%{transform:translateY(980px);opacity:0}}
.leaving{transition:opacity .6s ease,filter .6s ease,transform .6s ease;opacity:0!important;filter:blur(2px);transform:translateY(-10px)}
@media (prefers-reduced-motion: reduce){.bl-lad,.bl-angel{animation:none}.bl-angel{display:none}}
/* Frosted panel: text sits on a calm surface, the ladder shows through as a soft shadow */
:root{--glass:rgba(246,245,251,.86);--glass-thin:rgba(246,245,251,.55)}
@media (prefers-color-scheme: dark){:root:not([data-theme="light"]){--glass:rgba(18,15,34,.84);--glass-thin:rgba(18,15,34,.5)}}
:root[data-theme="dark"]{--glass:rgba(18,15,34,.84);--glass-thin:rgba(18,15,34,.5)}
.wrap{background:var(--glass);-webkit-backdrop-filter:blur(7px) saturate(1.1);backdrop-filter:blur(7px) saturate(1.1);border-radius:26px;padding-inline:clamp(10px,3vw,22px);margin-top:10px!important;margin-bottom:24px!important;box-shadow:0 10px 40px rgba(42,29,99,.10),inset 0 0 0 1px rgba(255,255,255,.35);transition:background .6s}
.bgl.dark ~ .wrap{background:var(--glass-thin)}
@supports not ((backdrop-filter:blur(2px)) or (-webkit-backdrop-filter:blur(2px))){.wrap{background:var(--bg)}}
.mini-fold{margin-top:6px;border:1px dashed var(--line);border-radius:12px;padding:8px 12px;display:grid;gap:8px}
.mini-fold summary{cursor:pointer;font-weight:700;color:var(--brand);list-style:none}
.mini-fold summary::-webkit-details-marker{display:none}
.kit{display:grid;gap:8px;border-top:1px dashed var(--line);padding-top:10px;margin-top:4px}
.kitrow{display:flex;gap:8px;flex-wrap:wrap;align-items:center}
.kt{font-weight:700;min-width:9em}
.glinks{display:flex;flex-wrap:wrap;gap:6px 14px;font-size:.9rem}
.glinks a{color:var(--brand);font-weight:600}
.kn{font-size:.85rem;margin:0}
.bg-road{fill:none;stroke:#4eabbc;stroke-width:3;stroke-dasharray:2 10;stroke-linecap:round;opacity:.35}
.bgl svg{animation:breathe 7s ease-in-out infinite}
.bgl.dark svg,.bgl.all svg{animation:none;opacity:.55}
.bg-gift .bg-box{fill:#594e93}
.bg-gift .bg-rib,.bg-gift .bg-bow{fill:#ff8f4f}
.bg-gift .bg-halo{fill:#ffb27c;opacity:0;transition:opacity .6s}
.bg-gift.cur .bg-halo{opacity:.55}
.bg-gift .bg-lid{transition:transform .9s cubic-bezier(.3,1.4,.5,1);transform-box:fill-box;transform-origin:left bottom}
.bg-gift.open .bg-lid{transform:translate(-8px,-16px) rotate(-24deg)}
.bg-gift.open .bg-box{fill:#7a6cc4}
.bg-gift .bg-spark circle{fill:#ffe08a;opacity:0;transition:opacity .6s .4s}
.bg-gift.open .bg-spark circle{opacity:.9}
.gifts-row{display:flex;justify-content:center;gap:6px;font-size:1.5rem;margin:6px 0}
.gmini{display:inline-block;opacity:.35;transform:scale(.8)}
.gifts-row.go .gmini{animation:gpop .5s ease both}
@keyframes gpop{0%{opacity:.35;transform:scale(.8)}60%{opacity:1;transform:scale(1.25) translateY(-4px)}100%{opacity:1;transform:scale(1)}}
@media (prefers-reduced-motion: reduce){.bgl svg,.gifts-row.go .gmini{animation:none}.gmini{opacity:1}}
.wabtn{display:inline-flex;align-items:center;justify-content:center;gap:8px;font:inherit;font-weight:800;font-size:1rem;line-height:1.2;border:none;border-radius:14px;padding:11px 20px;background:linear-gradient(180deg,#2fdc72,#1fb95a);color:#fff!important;text-decoration:none;box-shadow:0 6px 16px rgba(31,185,90,.32);cursor:pointer;transition:transform .15s,box-shadow .15s}
.wabtn:hover{transform:translateY(-1px);box-shadow:0 8px 20px rgba(31,185,90,.4)}
.wabtn::before{content:"";width:20px;height:20px;flex:none;background:no-repeat center/contain url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='white' stroke-width='2' stroke-linejoin='round'%3E%3Cpath d='M12 2.5a9.5 9.5 0 0 0-8.2 14.3L2.5 21.5l4.9-1.3A9.5 9.5 0 1 0 12 2.5z'/%3E%3Cpath d='M8.6 8.2c.3-.6.6-.7 1-.7h.5c.2 0 .4.1.5.4l.8 1.8c.1.2 0 .5-.1.6l-.6.7c.6 1.2 1.6 2.2 2.8 2.8l.7-.6c.2-.2.4-.2.6-.1l1.8.8c.3.1.4.3.4.5v.5c0 .4-.1.7-.7 1-.9.5-2.4.3-4.3-1.1-1.8-1.3-3-3-3.3-4.2-.2-.8-.1-1.4 0-1.7z' fill='white' stroke='none'/%3E%3C/svg%3E")}
.cpbtn{width:auto!important;display:inline-flex;align-items:center;gap:6px;font:inherit;font-weight:700;font-size:.95rem;border:1.5px solid var(--brand);border-radius:14px;padding:9px 16px;background:transparent;color:var(--brand);cursor:pointer}
.cpbtn::before{content:"⧉";font-size:1rem}
.panel.riddle .cpbtn{color:#fff;border-color:rgba(255,255,255,.6)}
.kitrow{gap:10px}
.kitrow .kt{flex:1 1 100%}
.light .formrow,.light div[style*="flex-wrap"]{flex-direction:row}
.light .formrow>*{flex:1 1 180px}
.light div[role=radiogroup] label{display:inline-flex;align-items:center;gap:5px;white-space:nowrap}
/* ---- Surprise folds: peek, count, "גם אתה כאן", a candle for each one opened ---- */
details.surprise{position:relative;border:none;padding:0;border-radius:16px;background:linear-gradient(#fff,#fff) padding-box,linear-gradient(120deg,#ffcf6b,#ff8f4f,#b48cff,#4eabbc,#ffcf6b) border-box;border:2px solid transparent;background-size:100% 100%,300% 300%;animation:sp-border 6s linear infinite;box-shadow:0 4px 18px rgba(255,143,79,.18);overflow:hidden}
@keyframes sp-border{0%{background-position:0 0,0% 50%}100%{background-position:0 0,300% 50%}}
details.surprise>summary{list-style:none;cursor:pointer;display:grid;grid-template-columns:1fr auto;gap:4px 12px;align-items:center;padding:12px 14px;position:relative}
details.surprise>summary::-webkit-details-marker{display:none}
details.surprise .sp-t{font-weight:800;color:var(--brand);font-size:1.02rem;display:flex;gap:8px;align-items:center;flex-wrap:wrap}
details.surprise .sp-n{font-size:.74rem;font-weight:800;color:#7a3d00;background:linear-gradient(135deg,#ffe7a8,#ffc76a);border-radius:999px;padding:2px 9px}
details.surprise .sp-me{font-size:.74rem;font-weight:800;color:#fff;background:linear-gradient(135deg,#ff8f4f,#e0457b);border-radius:999px;padding:2px 10px;box-shadow:0 0 0 0 rgba(224,69,123,.6);animation:sp-pulse 1.8s ease-out infinite}
@keyframes sp-pulse{0%{box-shadow:0 0 0 0 rgba(224,69,123,.55)}100%{box-shadow:0 0 0 10px rgba(224,69,123,0)}}
details.surprise .sp-peek{grid-column:1/2;color:var(--muted);font-size:.9rem;font-weight:400;white-space:nowrap;overflow:hidden;-webkit-mask-image:linear-gradient(to left,#000 55%,transparent);mask-image:linear-gradient(to left,#000 55%,transparent)}
details.surprise .sp-go{grid-row:1/3;grid-column:2;align-self:center;font-weight:800;font-size:.88rem;color:#2a1d63;background:linear-gradient(135deg,#ffd77a,#ff8f4f);border-radius:999px;padding:8px 14px;white-space:nowrap;position:relative;overflow:hidden;box-shadow:0 3px 10px rgba(255,143,79,.35)}
details.surprise .sp-go::after{content:"";position:absolute;inset:0;background:linear-gradient(110deg,transparent 30%,rgba(255,255,255,.75) 50%,transparent 70%);transform:translateX(120%);animation:sp-shine 2.6s ease-in-out infinite}
@keyframes sp-shine{0%,55%{transform:translateX(120%)}100%{transform:translateX(-120%)}}
details.surprise>summary::before,details.surprise>summary::after{content:"✦";position:absolute;color:#ffc24d;font-size:.8rem;opacity:0;animation:sp-twinkle 3s ease-in-out infinite;pointer-events:none}
details.surprise>summary::before{top:6px;left:38%}
details.surprise>summary::after{bottom:6px;left:12%;animation-delay:1.4s;font-size:.65rem}
@keyframes sp-twinkle{0%,100%{opacity:0;transform:scale(.6)}50%{opacity:1;transform:scale(1.15)}}
details.surprise[open]{animation:none;background:linear-gradient(#fffdf7,#fffdf7) padding-box,linear-gradient(120deg,#ffcf6b,#ff8f4f) border-box;box-shadow:0 4px 18px rgba(255,180,80,.22)}
details.surprise[open]>summary .sp-peek{display:none}
details.surprise[open]>summary .sp-go{background:linear-gradient(135deg,#fff3d6,#ffe1b8);box-shadow:none}
details.surprise[open]>summary .sp-go::after{display:none}
details.surprise>*:not(summary){margin:0 14px 10px}
details.surprise[open]>*:not(summary){animation:sp-in .45s ease both}
@keyframes sp-in{from{opacity:0;transform:translateY(6px)}to{opacity:1;transform:none}}
.sp-burst{position:absolute;pointer-events:none;font-size:1rem;animation:sp-fly .9s ease-out forwards;z-index:3}
@keyframes sp-fly{0%{opacity:1;transform:translate(0,0) scale(.6)}100%{opacity:0;transform:translate(var(--dx),var(--dy)) scale(1.2)}}
.sp-toast{position:fixed;left:50%;bottom:18px;transform:translate(-50%,30px);opacity:0;background:linear-gradient(135deg,#3d2f7a,#2a1d63);color:#fff;font-weight:700;border-radius:999px;padding:10px 18px;box-shadow:0 8px 24px rgba(42,29,99,.35);z-index:60;transition:all .35s ease;display:flex;gap:8px;align-items:center;font-size:.95rem;max-width:92vw}
.sp-toast.on{transform:translate(-50%,0);opacity:1}
.sp-toast .cs{letter-spacing:2px}.sp-toast span{white-space:nowrap}
@media (prefers-reduced-motion:reduce){details.surprise,details.surprise .sp-go::after,details.surprise .sp-me,details.surprise>summary::before,details.surprise>summary::after{animation:none}}
@media (prefers-color-scheme: dark){:root:not([data-theme="light"]){
  #nichum{background:#221d38 !important;border-right-color:#8f88b0 !important}
  details.surprise{background:linear-gradient(#1f1a36,#1f1a36) padding-box,linear-gradient(120deg,#ffcf6b,#ff8f4f,#b48cff,#4eabbc,#ffcf6b) border-box;background-size:100% 100%,300% 300%}
  details.surprise[open]{background:linear-gradient(#262040,#262040) padding-box,linear-gradient(120deg,#ffcf6b,#ff8f4f) border-box}
  details.surprise .sp-t{color:#e6defc}
  details.surprise[open]>summary .sp-go{background:linear-gradient(135deg,#4a3d1c,#5a4220);color:#ffe9b8}
  .res-box{background:#1f1a36}
  #alergia .eyebrow{color:#ff8a9a !important}
}}
.res .new{color:#2a1d63 !important;background:linear-gradient(135deg,#ffd77a,#ff8f4f) !important}
.heard{gap:8px;margin-top:16px;border-right:4px solid var(--orange)}
.res-box{margin-top:18px;border:1px solid var(--line);border-radius:16px;padding:14px;display:grid;gap:14px;background:#faf9fd}
.res{display:grid;grid-template-columns:120px 1fr;gap:14px;align-items:start}
.res img{width:120px;height:120px;object-fit:cover;border-radius:12px;display:block;box-shadow:0 1px 6px rgba(0,0,0,.12)}
.res div{display:flex;flex-direction:column;gap:6px;min-width:0}
.res h3{margin:0;font-size:1.05rem}
.res p{margin:0;font-size:.95rem;line-height:1.55}
.res .new{display:inline-block;font-size:.72rem;background:var(--orange);color:#fff;border-radius:999px;padding:1px 8px;vertical-align:middle}
.res-go{align-self:flex-start;font-weight:700;font-size:.92rem;color:var(--brand);border:1.5px solid var(--brand);border-radius:999px;padding:5px 14px;text-decoration:none}
@media (max-width:480px){.res{grid-template-columns:84px 1fr}.res img{width:84px;height:84px}}
#album strong,#album b,#rishum>p strong{color:#ffe08a}
.cpbtn[href]::before{content:none}
.mn-stalk{fill:none;stroke:#b9861f;stroke-width:3;stroke-linecap:round}
.mn-grain{fill:#d9ad5d}
.mn-cup{fill:#b9861f}
.mn-fl{opacity:0;transition:opacity .7s;transform-box:fill-box;transform-origin:50% 100%}
.mn-st.on .mn-fl{opacity:1;animation:flick 1.6s ease-in-out infinite}
.mn-st.now .mn-glow{opacity:.95}
.mn-glow{fill:#ffcf4a;opacity:.55}
.mn-flame{fill:url(#mflame)}
.mn-st.on .mn-stalk{stroke:#e0a73a}
.mn-tie .mn-band{fill:#f07a32;opacity:.25;transition:opacity .8s}
.mn-tie .mn-ends{stroke:#f07a32;stroke-width:3;opacity:.25;fill:none;transition:opacity .8s}
.mn-tie.on .mn-band,.mn-tie.on .mn-ends{opacity:1}
@keyframes flick{0%,100%{transform:scale(1,1)}40%{transform:scale(.94,1.06)}70%{transform:scale(1.05,.96)}}
.bridge .st::before{content:"🌾 "}
.gr-wall{fill:rgba(255,255,255,.05);stroke:rgba(255,215,140,.35);stroke-width:1.5;transition:stroke .6s}
.gr-roof{fill:none;stroke:rgba(255,215,140,.35);stroke-width:2}
.gr-fill{transition:height 1.1s ease,y 1.1s ease}
.gr-bin.on .gr-wall{stroke:rgba(255,200,100,.8)}
.gr-bin.now .gr-wall{stroke:#ffcf6b;stroke-width:2.5}
.gr-light{opacity:0;transition:opacity 1.2s}
.gr-light.on{opacity:1}
@media (prefers-reduced-motion: reduce){.mn-st.on .mn-fl{animation:none}}
.cl-i{display:flex;gap:10px;align-items:flex-start;cursor:pointer;line-height:1.55}
.cl-i input{width:20px;height:20px;flex:0 0 20px;margin-top:3px;accent-color:var(--orange)}
.light .cl-i{flex-direction:row}
.cl-add{display:flex;gap:8px;flex-wrap:wrap}
.light .cl-add{flex-direction:row}
.cl-add input{flex:1 1 200px;min-width:0}
.cl-x{margin-inline-start:auto;background:none;border:0;color:var(--muted);font-size:1rem;cursor:pointer;padding:0 4px}
.cl-btn{font:inherit;font-weight:700;border:1.5px solid var(--orange);color:var(--orange);background:transparent;border-radius:12px;padding:8px 14px;cursor:pointer}
.dk{display:grid;grid-template-columns:7.5em minmax(0,1fr);gap:12px;align-items:start;border-top:1px solid var(--line);padding-top:10px}
.light .dk{display:grid}
.dk-d{font-family:var(--display);font-weight:800;font-size:1.1rem;line-height:1.2;display:flex;flex-direction:column}
.dk-d small{font-weight:500;font-size:.8rem;color:var(--muted)}
.dk p{margin:0}
.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,210px),1fr));gap:10px}
.light .cards{display:grid}
.card-o{font:inherit;text-align:right;display:flex;flex-direction:column;gap:4px;padding:14px 16px;border-radius:16px;border:1.5px solid var(--line);background:var(--surface);color:var(--ink);cursor:pointer;transition:transform .15s,border-color .15s,box-shadow .15s;min-height:96px}
.card-o:hover,.card-o:focus-visible{transform:translateY(-2px);border-color:var(--orange);box-shadow:0 6px 18px rgba(61,47,122,.12)}
.card-o .ci{font-size:1.5rem}
.card-o b{font-family:var(--display);font-size:1.05rem}
.card-o span:last-child{font-size:.88rem;color:var(--muted)}
.card-o.seen{border-color:var(--teal)}
.card-o.seen b::after{content:" ✓";color:var(--teal)}
.sheet-bg{position:fixed;inset:0;background:rgba(18,15,34,.5);opacity:0;transition:opacity .25s;z-index:60}
.sheet-bg.on{opacity:1}
.sheet{position:fixed;left:0;right:0;bottom:0;max-height:88vh;overflow-y:auto;background:var(--bg);color:var(--ink);border-radius:22px 22px 0 0;padding:18px max(16px,4vw) calc(24px + env(safe-area-inset-bottom,0px));z-index:61;transform:translateY(100%);transition:transform .26s ease;box-shadow:0 -10px 30px rgba(0,0,0,.25);max-width:760px;margin:0 auto}
.sheet.on{transform:none}
.sheet>.panel,.sheet>.sh-in{margin-top:6px}
.sh-in{display:grid;gap:12px}
.sh-x{position:sticky;top:0;float:left;font:inherit;font-size:1.1rem;width:40px;height:40px;border-radius:50%;border:1px solid var(--line);background:var(--surface);color:var(--ink);cursor:pointer;z-index:2}
html.sheet-on{overflow:hidden}
.mz{border-right:3px solid var(--teal);padding:4px 12px;line-height:1.6}
.mz .cpbtn{margin-top:6px;display:inline-block}
@media (prefers-reduced-motion: reduce){.sheet,.sheet-bg,.card-o{transition:none}}
.dk-d,.cl-btn{color:#b4501a}
.cl-btn{border-color:#b4501a}
@media (prefers-color-scheme: dark){:root:not([data-theme="light"]) .dk-d,:root:not([data-theme="light"]) .cl-btn{color:var(--orange);border-color:var(--orange)}}
:root[data-theme="dark"] .dk-d,:root[data-theme="dark"] .cl-btn{color:var(--orange);border-color:var(--orange)}
.card-o .ci,.card-o span{background:none !important;border:0 !important;padding:0 !important;box-shadow:none !important;min-height:0 !important;display:block}
.card-o .ci{font-size:1.6rem;line-height:1}
@media (max-width:600px){.cards{grid-template-columns:repeat(2,minmax(0,1fr))}.card-o{padding:12px;min-height:0}.card-o b{font-size:.98rem}.dk{grid-template-columns:5.2em minmax(0,1fr);gap:10px}.dk-d{font-size:1rem}}
.dl{gap:12px}
.dl-h{margin:0;font-size:1.35em}
.dl-how{margin:0;color:var(--muted);font-size:.92em}
.dl-story{border-inline-start:4px solid var(--teal);padding-inline-start:14px}
.dl-story p{margin:.4em 0}
.dl-opts{border:0;margin:0;padding:0;display:grid;gap:8px}
.dl-opts legend{margin-bottom:8px}
.dl-o{display:flex;gap:10px;align-items:flex-start;padding:10px 12px;border:1.5px solid var(--line);border-radius:12px;cursor:pointer;background:var(--surface)}
.dl-o:has(input:checked){border-color:var(--brand);box-shadow:0 0 0 2px color-mix(in srgb,var(--brand) 25%,transparent)}
.dl-o input,.dl-me input{width:auto;flex:none;margin-top:.3em;accent-color:var(--brand)}
.dl-o span{display:block;background:none;border:0;padding:0;color:var(--ink)}
.dl-o b{display:inline-block;margin-inline-end:6px;color:var(--brand)}
.dl-yn{grid-template-columns:1fr 1fr}
.dl-yn .dl-o{align-items:center;justify-content:center}
.dl-yn .dl-o b{font-size:1.2em;margin:0}
.dl-me{display:flex;gap:8px;align-items:center;font-size:.9em;color:var(--muted)}
.dd{gap:12px;border:2px solid var(--brand)}
.dd-h{margin:0;font-size:1.5em}
.dd-grid{display:grid;grid-template-columns:minmax(0,220px) 1fr;gap:16px;align-items:start}
.dd-grid img{width:100%;height:auto;border-radius:12px;display:block}
.dd-grid p{margin:0 0 .6em}
.dd-todo-h{font-weight:700;margin-top:.4em}
.dd-todo{margin:0;padding-inline-start:1.3em}
.dd-todo li{margin:.2em 0}
@media (max-width:600px){.dd-grid{grid-template-columns:1fr}.dd-grid img{max-width:300px;margin:0 auto}}
.dd-campus{border-top:1px solid var(--line);padding-top:12px}
.dd-campus p{margin:0 0 .5em}
.dd-c-h{font-weight:700;font-size:1.08em}
.dd-more summary{cursor:pointer;color:var(--brand);font-weight:700}
.dd-more img{width:100%;height:auto;border-radius:10px;margin-top:8px;display:block}
.dd-btn{display:inline-block;padding:9px 18px;border-radius:999px;background:var(--brand);color:#fff !important;text-decoration:none;font-weight:700}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]) .dd-btn{color:var(--bg) !important}}
:root[data-theme="dark"] .dd-btn{color:var(--bg) !important}
.dk-hot{background:color-mix(in srgb,var(--orange) 10%,transparent);border-radius:12px;padding:8px}
.dk-hot p{margin:0 0 .45em}
.ys{gap:10px;border:2px solid var(--teal)}
.ys p{margin:0}
.ys-h{margin:0;font-size:1.45em}
.ys-go{font-weight:700;font-size:1.08em;color:var(--brand)}
.ys-know{background:color-mix(in srgb,var(--teal) 9%,transparent);border-radius:12px;padding:10px 14px}
.ys-k-h{font-weight:700;margin-bottom:4px !important}
.ys-know ul{margin:0;padding-inline-start:1.2em;display:grid;gap:4px}
.ys-rk{border-top:1px solid var(--line);padding-top:10px;display:grid;gap:8px}
.dd-fb{display:grid;gap:8px;background:color-mix(in srgb,var(--brand) 7%,transparent);border-radius:12px;padding:12px}
.dd-fb .dd-todo-h{margin:0}
.dd-rate{border:0;margin:0;padding:0;display:flex;flex-wrap:wrap;gap:8px}
.dd-rate label{display:flex;align-items:center;gap:6px;padding:6px 12px;border:1.5px solid var(--line);border-radius:999px;cursor:pointer;background:var(--surface)}
.dd-rate label:has(input:checked){border-color:var(--brand)}
.dd-rate input{width:auto;margin:0;accent-color:var(--brand)}
.dd-rate span{background:none;border:0;padding:0;color:var(--ink)}
.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}
.ys-ops{list-style:none;margin:0;padding:0;display:flex;flex-wrap:wrap;gap:8px}
.ys-ops li{padding:6px 12px;border-radius:999px;border:1.5px solid var(--teal);background:var(--surface)}
#p-gift{min-height:170px;line-height:1.6}@media(min-width:700px){#p-gift{min-height:220px}}
.kn-box{border-top:1px solid var(--line);padding-top:10px;display:grid;gap:8px}.kn-box select{font:inherit;font-size:16px;min-height:44px;border-radius:10px;border:1px solid var(--line);background:var(--surface);color:var(--ink);padding:0 10px;width:100%}.kn-acts{display:flex;flex-wrap:wrap;gap:8px}.kn-acts a{min-height:44px;display:inline-flex;align-items:center;justify-content:center}.kn-off{opacity:.45;cursor:not-allowed}
.mf{background:linear-gradient(150deg,#594e93,#2a1d63);border:none;color:#fff;gap:10px}
.mf-eye{margin:0;font-weight:800;color:#ffcf6b;font-size:.95rem}
.mf-h{margin:0;font-family:var(--display);font-weight:900;font-size:1.7rem;color:#fff}
.mf-where{margin:0;font-size:1.08rem;color:#fff}
.mf-where strong,.mf strong{color:#fff}
.mf-train{background:rgba(255,255,255,.1);border:1px solid rgba(255,255,255,.25);border-radius:14px;padding:10px 14px}
.mf-train p{margin:0;color:#f1edff}.mf-train .mf-th{font-weight:800;color:#ffcf6b;margin-bottom:4px}
.mf-train strong{color:#fff}
.mf-form{background:var(--surface);color:var(--ink);border-radius:14px;padding:12px 14px;display:grid;gap:10px}
.mf-way{border:0;margin:0;padding:0;display:flex;flex-wrap:wrap;gap:8px}
.mf-way legend{margin-bottom:6px}
.mf-way label{display:flex;align-items:center;gap:6px;padding:8px 14px;min-height:44px;box-sizing:border-box;border:1.5px solid var(--line);border-radius:999px;cursor:pointer;background:var(--surface);color:var(--ink)}
.mf-way label:has(input:checked){border-color:var(--brand);box-shadow:0 0 0 2px var(--brand) inset}
.mf-way input{width:auto;margin:0;accent-color:var(--brand)}
.mf-row{display:grid;grid-template-columns:1fr 1fr;gap:10px;align-items:end}
@media(max-width:420px){.mf-row{grid-template-columns:1fr}}
.mf-row select{font:inherit;font-size:16px;min-height:44px;border-radius:10px;border:1px solid var(--line);background:var(--bg);color:var(--ink);padding:0 10px;width:100%}
.mf-row input{min-height:44px}
.mf-ids{display:grid;grid-template-columns:1fr 1fr;gap:10px}
@media(max-width:420px){.mf-ids{grid-template-columns:1fr}}
.mf-ids input{min-height:44px;font-size:16px;text-align:left}
.mf-ids:empty{display:none}
.mf-note{margin:0;font-size:.88rem;color:var(--muted)}
.mf-ok{display:flex;align-items:flex-start;gap:8px;cursor:pointer;line-height:1.5}
.mf-ok input{width:22px;height:22px;margin:2px 0 0;flex:none;accent-color:var(--brand)}
.mf .mf-form strong{color:var(--ink)}
#mazal .light .place{color:#8a5a00}
@media(prefers-color-scheme:dark){:root:not([data-theme="light"]) #mazal .light .place{color:var(--gold)}}
:root[data-theme="dark"] #mazal .light .place{color:var(--gold)}
.mf-must{margin:0;background:rgba(255,255,255,.14);border-radius:10px;padding:8px 12px}
.mf-tm{margin-top:6px!important}
.hg{gap:10px}.hg-h{margin:0}.hg-v{width:100%;max-width:320px;height:auto;aspect-ratio:9/16;border-radius:14px;background:#000;display:block;margin:0 auto}
.hg-acts{display:flex;flex-wrap:wrap;gap:8px}.hg-acts a{min-height:44px;display:inline-flex;align-items:center;justify-content:center}
.tt,.nl{gap:10px}.tt-h{margin:0}.tt-l{margin:0;padding-inline-start:22px;display:grid;gap:3px}
.tt-cta{border-top:1px solid var(--line);padding-top:10px;display:grid;gap:8px}.tt-cta p{margin:0}
.nl-img{width:100%;height:auto;border-radius:14px;display:block}
.ak-mine{display:grid;gap:8px;padding-bottom:12px;border-bottom:1px solid var(--line)}
.ak-names{display:grid;grid-template-columns:repeat(auto-fill,minmax(128px,1fr));gap:6px}
.ak-n{font:inherit;font-size:.92rem;text-align:start;display:grid;gap:0;padding:8px 10px;min-height:44px;border-radius:12px;border:1.5px solid var(--line);background:var(--surface);color:var(--ink);cursor:pointer}
.ak-sep{grid-column:1/-1;margin:8px 0 0;font-weight:800;color:var(--brand)}.ak-n b{font-weight:700}.ak-n i{font-style:normal;font-size:.82rem;font-weight:700;color:#c2185b}.ak-n i:empty{display:none}.ak-n span{font-size:.85rem;color:var(--muted)}
.ak-n.on{border-color:var(--brand);box-shadow:0 0 0 2px var(--brand) inset}
.ak-show{grid-column:1/-1;display:grid;gap:6px;padding:12px 14px;border-radius:14px;border:2px solid #ffcf6b;background:var(--surface)}
.ak-show h3{margin:0}
.ak-like{justify-self:start;font:inherit;font-weight:700;min-height:44px;padding:8px 16px;border-radius:999px;border:1.5px solid #e0457b;background:var(--surface);color:var(--ink);cursor:pointer}
.ak-like[aria-pressed="true"]{background:#e0457b;color:#fff}
.ak{gap:8px;border:2px solid #ffcf6b;background:linear-gradient(160deg,#fff8e6,var(--surface) 60%)}.ak-h{margin:0;color:var(--brand)}.ak-c{margin:0;font-weight:700;color:#8a5a00}.ak-t{margin:0;font-size:1.08rem;line-height:1.75}
@media(prefers-color-scheme:dark){:root:not([data-theme="light"]) .ak{background:linear-gradient(160deg,#2b2440,var(--surface) 60%)}:root:not([data-theme="light"]) .ak-c{color:#ffcf6b}}
.dl-recap p{margin:0}.dl-recap p+p{margin-top:10px}.dl-recap[open] summary{margin-bottom:6px}.dl-recap summary{cursor:pointer;font-weight:800;color:var(--brand);min-height:32px;display:flex;align-items:center;gap:6px}.dl-recap:not([open]){padding-block:6px}
.ask-all{gap:8px;border-right:4px solid var(--teal)}
.ba{display:grid;gap:4px}
.ba-h{margin:8px 0 0;font-weight:800;color:var(--brand)}
.ba ul{margin:0;padding-inline-start:22px;display:grid;gap:3px}
.ba-done{margin:10px 0 0;padding:8px 12px;border-radius:10px;border:1.5px solid var(--teal);background:var(--surface)}
.dl-opts:not(.dl-yn) .dl-o span{display:block}
.dl-opts:not(.dl-yn) .dl-o b{display:inline;margin:0}
.dl-recap{display:grid;gap:8px;padding:10px 14px;border-radius:10px;background:var(--bg);border-inline-start:3px solid var(--teal)}
.pending{background:#fff2b3;color:#5a4500;border:2px dashed #b9861f;border-radius:10px;padding:8px 12px;font-weight:700}
"""
body = body.replace("__LOGO__", logo)
out = ('<link rel="preconnect" href="https://fonts.googleapis.com">\n'
       '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Rubik:wght@400;500;700;800;900&display=swap">\n'
       "<style>" + css + extra + "</style>\n" + body)
open(os.path.join(ROOT, "shemot", "source.html"), "w", encoding="utf8").write(out)
print("ok", len(out))
