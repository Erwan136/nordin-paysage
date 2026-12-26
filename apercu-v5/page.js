(function(){
var $=function(s){return document.querySelector(s)},all=function(s){return [].slice.call(document.querySelectorAll(s))};
var barre=$('.barre'),acc=$('.accueil'),ct=$('#contact'),att=false;
function suivre(){att=false;var v=acc.getBoundingClientRect().bottom<80&&ct.getBoundingClientRect().top>innerHeight*.8;
 barre.classList.toggle('on',v);barre.setAttribute('aria-hidden',!v);all('.barre a').forEach(function(a){a.tabIndex=v?0:-1})}
function plan(){if(!att){att=true;requestAnimationFrame(suivre)}}
addEventListener('scroll',plan,{passive:true});addEventListener('resize',plan);suivre();
all('.cmp input').forEach(function(i){i.addEventListener('input',function(){i.parentNode.style.setProperty('--p',i.value+'%')})});
all('a[data-t]').forEach(function(a){a.addEventListener('click',function(){all('input[name=t]').forEach(function(i){if(i.value===a.dataset.t)i.checked=true})})});
var regles={nom:function(v){return v.trim().length<2?'Indiquez votre nom.':''},tl:function(v){return /^(0\d{9}|\+33\d{9})$/.test(v.replace(/[\s.\-()]/g,''))?'':'Indiquez un numéro à 10 chiffres.'}};
function dire(id){var i=$('#'+id),t=regles[id](i.value);i.setAttribute('aria-invalid',!!t);$('#e-'+id).textContent=t;return t?i:null}
['nom','tl'].forEach(function(id){$('#'+id).addEventListener('input',function(){if(this.getAttribute('aria-invalid')==='true'&&!regles[id](this.value))dire(id);$('#ok').textContent=''})});
$('#devis').addEventListener('submit',function(e){e.preventDefault();var a=dire('nom'),b=dire('tl'),p=a||b;$('#ok').textContent=p?'':'Maquette : rien n’est envoyé pour l’instant. Sur le site final, la demande vous arrivera directement.';if(p)p.focus()});
})();
