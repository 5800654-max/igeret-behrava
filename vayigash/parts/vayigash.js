/* Vayigash: short letter + cards that open sheets ("לגשת מקרוב") */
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
  if(row){ row.textContent=""; ["🤝","📋","🧭","📸","📣","💬"].forEach(function(m,i){ var s=document.createElement("span"); s.textContent=m; s.style.animationDelay=(i*.15)+"s"; row.appendChild(s); }); }
  // Didan Notzach feedback
  var ds=document.getElementById("dd-send");
  if(ds) ds.addEventListener("click",function(){
    var r=document.querySelector('input[name="dd-r"]:checked'), u=document.getElementById("dd-ui").value.trim(), n=document.getElementById("dd-next").value.trim(), st=document.getElementById("dd-status");
    if(!r&&!u&&!n){ st.textContent="בחרו איך היה, או כתבו כמה מילים."; return; }
    if(window.__track) window.__track("משוב דידן נצח","איך היה: "+(r?r.value:"-")+" | ממשק: "+(u||"-")+" | תחום נוסף: "+(n||"-"));
    this.textContent="נשלח ✓"; this.disabled=true; st.textContent="תודה! המשוב שלכם יעזור לנו לבנות את הבא.";
  });
})();
(function(){var t=document.getElementById("p-gift");if(!t)return;t.addEventListener("input",function(){t.style.height="auto";t.style.height=Math.min(t.scrollHeight+2,440)+"px";});})();
