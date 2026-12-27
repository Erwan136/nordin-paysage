(function(){
var B=document.body,q=function(s){return document.querySelector(s)},S=q('#ch'),T=[q('.une'),q('.s-real'),q('.s-avis'),q('.s-devis')],n=1,k=0,O=['Accueil → Réalisations','Réalisations → Avis','Avis → Devis'];
function hx(e,s){var r=e.querySelector(s).getBoundingClientRect();return Math.round(r.top+r.height/2-e.getBoundingClientRect().top)}
function regle(){T.forEach(function(e){e.style.top='';e.style.removeProperty('--x')});
if(n===5){T[1].style.setProperty('--x',hx(T[1],'.quatre img')+'px');T[2].style.setProperty('--x',hx(T[2],'.trois img')+'px');T[3].style.setProperty('--x',(innerWidth<1000?q('#f-devis').getBoundingClientRect().top-T[3].getBoundingClientRect().top+90:Math.round(T[3].offsetHeight*.5))+'px')}
if(n===7){var h=q('header').offsetHeight;T.slice(0,3).forEach(function(e){e.style.top=Math.min(innerWidth<600?46:h,innerHeight-66-e.offsetHeight)+'px'})}}
function voir(){var y;if(n===7){y=q('main').getBoundingClientRect().top+scrollY;for(var i=0;i<=k;i++)y+=T[i].offsetHeight}else y=T[k+1].getBoundingClientRect().top+scrollY;
scrollTo({top:y-innerHeight*.48,behavior:'instant'});fond()}
function fond(){if(n!==8)return;var c=0;T.forEach(function(e,i){if(e.getBoundingClientRect().top<innerHeight*.52)c=i});B.classList.toggle('jour',c===1||c===3)}
function va(m,p){n=(m+9)%10+1;S.value=n;B.className='accueil t'+n;q('#ou').textContent=(k+1)+'/3 '+O[k];regle();history.replaceState(null,'','#'+n);if(p)voir()}
S.onchange=function(){va(+S.value,1)};q('#av').onclick=function(){va(n-1,1)};q('#ap').onclick=function(){va(n+1,1)};
q('#ou').onclick=function(){k=(k+1)%3;va(n,1)};
addEventListener('scroll',fond,{passive:true});var L=innerWidth;addEventListener('resize',function(){if(innerWidth!==L){L=innerWidth;regle()}});
var d=parseInt(location.hash.slice(1),10);va(d>0&&d<11?d:1,1);addEventListener('load',function(){va(n,1)});
})();
