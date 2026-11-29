/* In the background: a sheaf of eight stalks that is also a menorah.
   Each "continue" lights one more candle (mosif v'holech) and binds one more stalk;
   at the end all eight burn and the sheaf is tied: "kamah alumati v'gam nitzavah". */
(function(){
  var host=document.getElementById("bgl"); if(!host) return;
  var N=8, NS="http://www.w3.org/2000/svg";
  function el(n,a,p){ var e=document.createElementNS(NS,n); for(var k in a) e.setAttribute(k,a[k]); (p||svg).appendChild(e); return e; }
  var svg=document.createElementNS(NS,"svg"); svg.setAttribute("viewBox","0 0 300 420"); svg.setAttribute("preserveAspectRatio","xMidYMid meet");
  var defs=el("defs",{});
  var f=el("filter",{id:"mglow",x:"-150%",y:"-150%",width:"400%",height:"400%"},defs); el("feGaussianBlur",{stdDeviation:"5"},f);
  var g=el("radialGradient",{id:"mflame",cx:"50%",cy:"65%",r:"60%"},defs);
  el("stop",{offset:"0%","stop-color":"#fff6cf"},g); el("stop",{offset:"55%","stop-color":"#ffc94a"},g); el("stop",{offset:"100%","stop-color":"#f07a32"},g);
  // tops of the eight stalks (right to left, the order a reader in Hebrew meets them), the shamash in the middle
  var X=[270,240,210,180,120,90,60,30], TOP=[150,140,132,126,126,132,140,150];
  var stalks=[], flames=[];
  function stalk(x,top,cls){
    var bx=150+(x-150)*0.08;
    var gg=el("g",{"class":"mn-st "+(cls||"")});
    el("path",{d:"M"+bx+" 360 C "+bx+" 300, "+x+" "+(top+90)+", "+x+" "+(top+8),"class":"mn-stalk"},gg);
    for(var k=0;k<3;k++){ var y=top+18+k*13;
      el("ellipse",{cx:String(x-5),cy:String(y),rx:"3.2",ry:"7",transform:"rotate(-22 "+(x-5)+" "+y+")","class":"mn-grain"},gg);
      el("ellipse",{cx:String(x+5),cy:String(y),rx:"3.2",ry:"7",transform:"rotate(22 "+(x+5)+" "+y+")","class":"mn-grain"},gg); }
    el("rect",{x:String(x-6),y:String(top),width:"12",height:"7",rx:"2","class":"mn-cup"},gg);
    var fl=el("g",{"class":"mn-fl"},gg);
    el("ellipse",{cx:String(x),cy:String(top-12),rx:"16",ry:"20","class":"mn-glow",filter:"url(#mglow)"},fl);
    el("path",{d:"M"+x+" "+(top-28)+" C "+(x+8)+" "+(top-14)+", "+(x+6)+" "+(top-2)+", "+x+" "+(top-1)+" C "+(x-6)+" "+(top-2)+", "+(x-8)+" "+(top-14)+", "+x+" "+(top-28)+" Z","class":"mn-flame"},fl);
    return {g:gg,fl:fl};
  }
  X.forEach(function(x,i){ var s=stalk(x,TOP[i]); stalks.push(s.g); flames.push(s.g); });
  var sh=stalk(150,92,"shamash on");          // the shamash: always lit, standing above the others
  // the binding of the sheaf, at the waist
  var tie=el("g",{"class":"mn-tie"});
  el("path",{d:"M128 318 Q150 308 172 318 Q150 330 128 318 Z","class":"mn-band"},tie);
  el("path",{d:"M150 318 l-14 22 M150 318 l14 22","class":"mn-ends"},tie);
  host.appendChild(svg);
  var cur=-1, top=false;
  function place(){
    stalks.forEach(function(s,k){ s.classList.toggle("on", top || k<=cur); s.classList.toggle("now", !top && k===cur); });
    tie.classList.toggle("on", top);
  }
  addEventListener("igclimb",function(e){ host.classList.add("dark"); cur=e.detail.to; top=false; place(); setTimeout(function(){ host.classList.remove("dark"); },1500); });
  addEventListener("igstep",function(e){ if(cur!==e.detail.n){ cur=e.detail.n; top=false; place(); } });
  addEventListener("igtop",function(){ host.classList.add("dark","all"); top=true; place(); setTimeout(function(){ host.classList.remove("dark"); },2400); });
  place();
  // the finale: eight small candles lighting one after another
  var row=document.getElementById("gifts-row");
  if(row){
    for(var j=0;j<N;j++){ var s=document.createElement("span"); s.className="gmini"; s.style.animationDelay=(j*180)+"ms"; s.textContent="🕯️"; row.appendChild(s); }
    addEventListener("igtop",function(){ row.classList.add("go"); });
  }
})();
