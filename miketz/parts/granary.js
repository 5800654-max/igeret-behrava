/* In the background: Joseph's storehouses. Each "continue" fills one more granary with grain:
   a dream turned into a plan, step by step. At the end every granary is full and the eighth
   light of Chanukah ("זאת חנוכה") shines above them. */
(function(){
  var host=document.getElementById("bgl"); if(!host) return;
  var NS="http://www.w3.org/2000/svg", N=6;
  function el(n,a,p){ var e=document.createElementNS(NS,n); for(var k in a) e.setAttribute(k,a[k]); (p||svg).appendChild(e); return e; }
  var svg=document.createElementNS(NS,"svg"); svg.setAttribute("viewBox","0 0 300 420"); svg.setAttribute("preserveAspectRatio","xMidYMid meet");
  var defs=el("defs",{});
  var g=el("linearGradient",{id:"grain",x1:"0",y1:"1",x2:"0",y2:"0"},defs);
  el("stop",{offset:"0%","stop-color":"#e0a83a"},g); el("stop",{offset:"100%","stop-color":"#ffd77a"},g);
  var f=el("filter",{id:"gglow",x:"-100%",y:"-100%",width:"300%",height:"300%"},defs); el("feGaussianBlur",{stdDeviation:"5"},f);
  var bins=[], X=[35,81,127,173,219,265];
  X.forEach(function(x,i){
    var gg=el("g",{"class":"gr-bin"});
    var w=36, top=250, h=110;
    el("path",{d:"M"+(x-w/2)+" "+top+" Q"+x+" "+(top-26)+" "+(x+w/2)+" "+top,"class":"gr-roof"},gg);
    el("rect",{x:String(x-w/2),y:String(top),width:String(w),height:String(h),rx:"4","class":"gr-wall"},gg);
    var clip=el("clipPath",{id:"gc"+i},defs); el("rect",{x:String(x-w/2+3),y:String(top+3),width:String(w-6),height:String(h-6),rx:"3"},clip);
    var fill=el("rect",{x:String(x-w/2+3),y:String(top+h-3),width:String(w-6),height:"0",fill:"url(#grain)","clip-path":"url(#gc"+i+")","class":"gr-fill"},gg);
    bins.push({g:gg,fill:fill,top:top+3,h:h-6,y0:top+h-3});
  });
  // the eighth light, above everything
  var lt=el("g",{"class":"gr-light"});
  el("ellipse",{cx:"150",cy:"120",rx:"34",ry:"42",fill:"#ffcf6b",filter:"url(#gglow)",opacity:".8"},lt);
  el("path",{d:"M150 92 C 162 112, 160 132, 150 138 C 140 132, 138 112, 150 92 Z",fill:"#fff2c4"},lt);
  el("rect",{x:"144",y:"138",width:"12",height:"40",rx:"3",fill:"#efe7ff"},lt);
  host.appendChild(svg);
  var cur=-1, top=false;
  function place(){
    bins.forEach(function(b,k){
      var full=top||k<=cur, now=!top&&k===cur;
      var hh=full?b.h:0; b.fill.setAttribute("height",String(hh)); b.fill.setAttribute("y",String(b.y0-hh));
      b.g.classList.toggle("on",full); b.g.classList.toggle("now",now);
    });
    lt.classList.toggle("on",top);
  }
  addEventListener("igclimb",function(e){ host.classList.add("dark"); cur=e.detail.to; top=false; place(); setTimeout(function(){ host.classList.remove("dark"); },1500); });
  addEventListener("igstep",function(e){ if(cur!==e.detail.n){ cur=e.detail.n; top=false; place(); } });
  addEventListener("igtop",function(){ host.classList.add("dark","all"); top=true; place(); setTimeout(function(){ host.classList.remove("dark"); },2400); });
  place();
  var row=document.getElementById("gifts-row");
  if(row){
    for(var j=0;j<8;j++){ var s=document.createElement("span"); s.className="gmini"; s.style.animationDelay=(j*160)+"ms"; s.textContent="🕯️"; row.appendChild(s); }
    addEventListener("igtop",function(){ row.classList.add("go"); });
  }
})();
