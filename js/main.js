(function(){
  var body = document.body;
  // 모바일 메뉴
  var mb = document.querySelector('.menu-btn');
  if (mb) mb.addEventListener('click', function(){ body.classList.toggle('menu-open'); });
  document.querySelectorAll('.hd nav a').forEach(function(a){
    a.addEventListener('click', function(){ body.classList.remove('menu-open'); });
  });

  // 맨 위로 버튼
  var top = document.querySelector('.totop');
  if (top) {
    top.addEventListener('click', function(){ window.scrollTo({top:0, behavior:'smooth'}); });
    window.addEventListener('scroll', function(){ top.classList.toggle('show', window.scrollY > 500); }, {passive:true});
  }

  // 지금 보고 있는 메뉴에 밑줄
  var links = [].slice.call(document.querySelectorAll('.hd nav a[data-sec]'));
  var secs = links.map(function(a){ return document.getElementById(a.dataset.sec); }).filter(Boolean);
  if (secs.length) {
    var mark = function(){
      var y = window.scrollY + window.innerHeight * 0.35, cur = null;
      secs.forEach(function(s){ if (s.offsetTop <= y) cur = s.id; });
      links.forEach(function(a){ a.classList.toggle('on', a.dataset.sec === cur); });
    };
    window.addEventListener('scroll', mark, {passive:true}); mark();
  }

  // 첫 화면 영상: 휴대폰은 작은 파일
  var v = document.querySelector('.hero video');
  if (v) {
    var src = window.innerWidth < 768 ? v.dataset.mobile : v.dataset.pc;
    v.src = src; v.muted = true; v.play && v.play().catch(function(){});
  }
})();

// 주소에 #메뉴가 붙어 들어오면, 사진이 다 자리 잡은 뒤 그 위치로 다시 이동
window.addEventListener('load', function(){
  if (location.hash) {
    var t = document.getElementById(location.hash.slice(1));
    if (t) setTimeout(function(){ t.scrollIntoView({behavior:'instant'}); }, 50);
  }
});

// 스크롤하면 글·사진이 아래에서 위로 나타나는 효과
(function(){
  var sel = ['.block img','.block .txt','.band .in','.phead>*','.about-body .pung','.about-body .label','.about-body h2','.about-body p','.mission','.certs .top','.cert',
    '.howto .label','.howto h2','.step','.stat','.bagimg','.spec-img','.spec-txt','.tcard','.tech .more','.rides img',
    '.pair img','.info .head','.faq .head','.itable','.info .foot','.news figure','.faq .qa','.faq .manual','.ft .top','.ft .slogan'].join(',');
  var els = [].slice.call(document.querySelectorAll(sel));
  if (!('IntersectionObserver' in window)) return;
  var io = new IntersectionObserver(function(es){
    es.forEach(function(e){ if (e.isIntersecting){ e.target.classList.add('in'); io.unobserve(e.target); } });
  }, {rootMargin:'0px 0px -8% 0px'});
  els.forEach(function(el){
    // 이미 화면 안에 있는 것은 바로 보이게
    var r = el.getBoundingClientRect();
    el.classList.add('rv');
    if (r.top < window.innerHeight * 0.92 && r.bottom > 0) { requestAnimationFrame(function(){ el.classList.add('in'); }); }
    else io.observe(el);
  });
  // 같은 줄에 있는 것들은 살짝 시차를 두고
  ['.steps','.cert-list','.tech-list','.rides','.stats','.pair .wrap','.news'].forEach(function(g){
    document.querySelectorAll(g).forEach(function(box){
      [].slice.call(box.children).forEach(function(c,i){ c.style.transitionDelay = (i*0.12)+'s'; });
    });
  });
})();

// 인증·수상 넘기기 버튼
(function(){
  var list = document.querySelector('.cert-list'); if (!list) return;
  var step = function(){ var c = list.querySelector('.cert'); return c ? c.offsetWidth + 20 : 300; };
  var pv = document.querySelector('.cs-prev'), nx = document.querySelector('.cs-next');
  if (pv) pv.addEventListener('click', function(){ list.scrollBy({left:-step(), behavior:'smooth'}); });
  if (nx) nx.addEventListener('click', function(){ list.scrollBy({left: step(), behavior:'smooth'}); });
})();
