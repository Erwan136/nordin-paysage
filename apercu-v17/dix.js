(function(){
var S=document.getElementById('ch'),X=[].slice.call(document.querySelectorAll('.x')),R=document.getElementById('realisations');
function va(n,bouge){n=(n+9)%10+1;X.forEach(function(e,i){e.classList.toggle('vu',i===n-1)});S.value=n;document.body.classList.toggle('avec-avis',n===5);
history.replaceState(null,'','#'+n);if(bouge)window.scrollTo({top:R.getBoundingClientRect().top+scrollY-(innerWidth<600?46:64),behavior:'instant'})}
var d=parseInt(location.hash.slice(1),10);va(d>0&&d<11?d:1,true);
S.onchange=function(){va(+S.value,true)};
document.getElementById('av').onclick=function(){va(+S.value-1,true)};
document.getElementById('ap').onclick=function(){va(+S.value+1,true)};
addEventListener('hashchange',function(){var d=parseInt(location.hash.slice(1),10);if(d>0&&d<11)va(d,true)});
addEventListener('load',function(){if(scrollY>50||/^#\d+$/.test(location.hash))va(+S.value,true)});
})();
