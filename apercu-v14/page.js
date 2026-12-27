(function(){
var $=function(s){return document.querySelector(s)},all=function(s){return [].slice.call(document.querySelectorAll(s))};
var auto='';all('a[data-t]').forEach(function(a){a.addEventListener('click',function(){var m=$('#msg');if(!m.value.trim()||m.value===auto)m.value=auto=a.dataset.t+'. '})});
var regles={nom:function(v){return v.trim().length<2?'Indiquez votre nom.':''},tl:function(v){return /^(0\d{9}|\+33\d{9})$/.test(v.replace(/[\s.\-()]/g,''))?'':'Indiquez un numéro à 10 chiffres.'}};
function dire(id){var i=$('#'+id),t=regles[id](i.value);i.setAttribute('aria-invalid',!!t);$('#e-'+id).textContent=t;return t?i:null}
['nom','tl'].forEach(function(id){$('#'+id).addEventListener('input',function(){if(this.getAttribute('aria-invalid')==='true'&&!regles[id](this.value))dire(id);$('#ok').textContent=''})});
$('#devis').addEventListener('submit',function(e){e.preventDefault();var a=dire('nom'),b=dire('tl'),p=a||b;$('#ok').textContent=p?'':'Maquette : rien n’est envoyé pour l’instant. Sur le site final, la demande vous arrivera directement.';if(p)p.focus()});
function reprend(){[].forEach.call(document.images,function(i){if(i.complete&&!i.naturalWidth){var s=i.srcset;i.removeAttribute('srcset');i.src=i.src.split('?')[0]+'?r='+Date.now();if(s)i.srcset=s}})}
addEventListener('online',reprend);addEventListener('pageshow',function(e){if(e.persisted)reprend()});
})();
