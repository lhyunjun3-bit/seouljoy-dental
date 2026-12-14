// 스크롤하면 나타나는 효과 + 모바일 메뉴
(function () {
  var items = document.querySelectorAll('.reveal');
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); }
      });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.01 });
    items.forEach(function (el) { io.observe(el); });
  } else {
    items.forEach(function (el) { el.classList.add('in'); });
  }

  var hd = document.querySelector('.hd');
  var btn = document.querySelector('.hd__menu');
  btn.addEventListener('click', function () {
    var open = hd.classList.toggle('open');
    btn.setAttribute('aria-expanded', open);
    btn.setAttribute('aria-label', open ? '메뉴 닫기' : '메뉴 열기');
  });

  function onScroll() { hd.classList.toggle('scrolled', window.scrollY > 10); }
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();

  var links = document.querySelectorAll('.hd__nav a');
  links.forEach(function (a) {
    a.addEventListener('click', function () {
      hd.classList.remove('open');
      btn.setAttribute('aria-expanded', 'false');
    });
  });

})();
