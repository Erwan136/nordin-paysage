(function(){
var $=function(s){return document.querySelector(s)};
var f=$('#devis');
if(f){
var P={jardins:'Un jardin à créer ou à refaire. ',terrasses:'Une terrasse ou un arrosage à installer. ',haies:'Un jardin ou des haies à entretenir. ',arbres:'Un arbre à tailler ou à abattre. '},pour=(location.search.match(/[?&]pour=(\w+)/)||[])[1];
if(P.hasOwnProperty(pour)&&!$('#msg').value)$('#msg').value=P[pour];
var regles={nom:function(v){return v.trim().length<2?'Indiquez votre nom.':''},tl:function(v){return /^(0\d{9}|\+33\d{9})$/.test(v.replace(/[\s.\-()]/g,''))?'':'Indiquez un numéro à 10 chiffres.'}};
function dire(id){var i=$('#'+id),t=regles[id](i.value);i.setAttribute('aria-invalid',!!t);i.setAttribute('aria-describedby','e-'+id);$('#e-'+id).textContent=t;return t?i:null}
['nom','tl'].forEach(function(id){$('#'+id).addEventListener('input',function(){if(this.getAttribute('aria-invalid')==='true'&&!regles[id](this.value))dire(id);$('#ok').textContent=''})});
f.addEventListener('submit',function(e){e.preventDefault();var a=dire('nom'),b=dire('tl'),p=a||b;$('#ok').textContent=p?'':'Maquette : rien n’est envoyé pour l’instant. Sur le site final, la demande vous arrivera directement.';if(p)p.focus()});
}
// photos redemandées après une coupure réseau
function reprend(){[].forEach.call(document.images,function(i){if(i.complete&&!i.naturalWidth){var s=i.srcset;i.removeAttribute('srcset');i.src=i.src.split('?')[0]+'?r='+Date.now();if(s)i.srcset=s}})}
addEventListener('online',reprend);addEventListener('pageshow',function(e){if(e.persisted)reprend()});
})();
