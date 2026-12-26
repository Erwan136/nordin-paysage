(function(){
var $=function(s){return document.querySelector(s)},all=function(s){return [].slice.call(document.querySelectorAll(s))};
var D=all('.liste details');D.forEach(function(d){d.firstElementChild.addEventListener('click',function(e){e.preventDefault();var s=this,y=s.getBoundingClientRect().top,o=d.open;D.forEach(function(x){x.open=false});d.open=!o;window.scrollBy({top:s.getBoundingClientRect().top-y,behavior:'instant'})})});
var regles={nom:function(v){return v.trim().length<2?'Indiquez votre nom.':''},tl:function(v){return /^(0\d{9}|\+33\d{9})$/.test(v.replace(/[\s.\-()]/g,''))?'':'Indiquez un numéro à 10 chiffres.'}};
function dire(id){var i=$('#'+id),t=regles[id](i.value);i.setAttribute('aria-invalid',!!t);$('#e-'+id).textContent=t;return t?i:null}
['nom','tl'].forEach(function(id){$('#'+id).addEventListener('input',function(){if(this.getAttribute('aria-invalid')==='true'&&!regles[id](this.value))dire(id);$('#ok').textContent=''})});
$('#devis').addEventListener('submit',function(e){e.preventDefault();var a=dire('nom'),b=dire('tl'),p=a||b;$('#ok').textContent=p?'':'Maquette : rien n’est envoyé pour l’instant. Sur le site final, la demande vous arrivera directement.';if(p)p.focus()});
})();
