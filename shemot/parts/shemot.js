/* Shemot: short letter + cards that open sheets ("כי טוב הוא") */
(function(){
  var bg=document.getElementById("sheet-bg"), open=null, last=null;
  var T=function(w,d){ if(window.__track) window.__track(w,d||""); };
  function show(id,btn){
    var s=document.getElementById(id); if(!s) return;
    if(open) hide(true);
    last=btn||null; open=s;
    bg.hidden=false; s.hidden=false;
    document.documentElement.classList.add("sheet-on");
    requestAnimationFrame(function(){ bg.classList.add("on"); s.classList.add("on"); });
    s.scrollTop=0;
    var x=s.querySelector(".sh-x"); if(x) x.focus({preventScroll:true});
    var t=btn?btn.querySelector("b").textContent:id;
    T("פתח כרטיס", t);
    if(btn) btn.classList.add("seen");
  }
  function hide(quick){
    if(!open) return; var s=open; open=null;
    s.classList.remove("on"); bg.classList.remove("on");
    document.documentElement.classList.remove("sheet-on");
    var done=function(){ s.hidden=true; if(!open) bg.hidden=true; };
    if(quick) done(); else setTimeout(done,260);
    if(last&&!quick) last.focus({preventScroll:true});
  }
  document.querySelectorAll(".card-o").forEach(function(b){
    b.addEventListener("click",function(){ show(b.getAttribute("data-sheet"),b); });
  });
  document.querySelectorAll(".sheet .sh-x").forEach(function(x){ x.addEventListener("click",function(){ hide(); }); });
  bg.addEventListener("click",function(){ hide(); });
  addEventListener("keydown",function(e){ if(e.key==="Escape") hide(); });
  // the react buttons link to #more: keep the sheet open, no jump
  document.querySelectorAll('#react a[href="#more"]').forEach(function(a){ a.addEventListener("click",function(e){ e.preventDefault(); }); });
  var row=document.getElementById("gifts-row");
  if(row){ row.textContent=""; ["👶","✨","🧭","✈️","📺","💬"].forEach(function(m,i){ var s=document.createElement("span"); s.textContent=m; s.style.animationDelay=(i*.15)+"s"; row.appendChild(s); }); }
})();
(function(){var t=document.getElementById("p-gift");if(!t)return;t.addEventListener("input",function(){t.style.height="auto";t.style.height=Math.min(t.scrollHeight+2,440)+"px";});})();
(function(){document.querySelectorAll("video").forEach(function(v){var once=false;v.addEventListener("play",function(){if(once)return;once=true;if(window.__track)window.__track("צפה בסרטון",v.dataset.v||(v.closest("section")||{}).id||"");});});})();

(function(){
  var nav=document.getElementById("jump"); if(!nav) return;
  var links=[].slice.call(nav.querySelectorAll("a"));
  links.forEach(function(a){ a.addEventListener("click",function(e){
    var t=document.getElementById(a.getAttribute("href").slice(1)); if(!t) return;
    e.preventDefault(); t.scrollIntoView({behavior:matchMedia("(prefers-reduced-motion: reduce)").matches?"auto":"smooth",block:"start"});
    if(window.__track) window.__track("קפץ לנושא",a.textContent.replace(/^\S+\s/,""));
  });});
  if(!("IntersectionObserver" in window)) return;
  var cur=null;
  var io=new IntersectionObserver(function(es){ es.forEach(function(en){ if(en.isIntersecting){ cur=en.target.id;
    links.forEach(function(a){ var on=a.getAttribute("href")==="#"+cur; a.classList.toggle("on",on); if(on){ a.setAttribute("aria-current","true"); var l=a.offsetLeft-nav.clientWidth/2+a.offsetWidth/2; nav.scrollTo({left:l,behavior:"auto"}); } else a.removeAttribute("aria-current"); });
  }});},{rootMargin:"-45% 0px -50% 0px"});
  links.forEach(function(a){ var t=document.getElementById(a.getAttribute("href").slice(1)); if(t) io.observe(t); });
})();
