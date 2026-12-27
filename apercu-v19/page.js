(function(){
var $=function(s){return document.querySelector(s)};
var f=$('#f-devis');
if(f){
var m=$('#msg'),pour=document.body.dataset.pour;if(pour&&!m.value)m.value=pour;
var regles={nom:function(v){return v.trim().length<2?'Indiquez votre nom.':''},tl:function(v){return /^(0\d{9}|\+33\d{9})$/.test(v.replace(/[\s.\-()]/g,''))?'':'Indiquez un numéro à 10 chiffres.'}};
function dire(id){var i=$('#'+id),t=regles[id](i.value);i.setAttribute('aria-invalid',!!t);i.setAttribute('aria-describedby','e-'+id);$('#e-'+id).textContent=t;return t?i:null}
['nom','tl'].forEach(function(id){$('#'+id).addEventListener('input',function(){if(this.getAttribute('aria-invalid')==='true'&&!regles[id](this.value))dire(id);$('#ok').textContent=''})});
f.addEventListener('submit',function(e){e.preventDefault();var a=dire('nom'),b=dire('tl'),p=a||b;$('#ok').textContent=p?'':'Maquette : rien n’est envoyé pour l’instant. Sur le site final, la demande vous arrivera directement.';if(p)p.focus()});
}
// avant/après : glisser n'importe où sur la photo, ou flèches du clavier
[].forEach.call(document.querySelectorAll('.aa'),function(a){
var i=a.querySelector('input'),x0=null,y0,bouge;
function maj(v){i.value=Math.max(0,Math.min(100,v));a.style.setProperty('--p',i.value+'%');i.setAttribute('aria-valuetext',i.value+' % de la photo avant')}
function va(e){var r=a.getBoundingClientRect();maj((e.clientX-r.left)/r.width*100)}
i.addEventListener('input',function(){maj(i.value)});
a.addEventListener('pointerdown',function(e){x0=e.clientX;y0=e.clientY;bouge=false;if(e.pointerType==='mouse'){e.preventDefault();bouge=true;va(e);a.setPointerCapture(e.pointerId)}});
a.addEventListener('pointermove',function(e){if(x0===null)return;if(!bouge&&Math.abs(e.clientX-x0)>6&&Math.abs(e.clientX-x0)>Math.abs(e.clientY-y0)){bouge=true;a.setPointerCapture(e.pointerId)}if(bouge)va(e)});
a.addEventListener('pointerup',function(e){if(x0!==null&&!bouge)va(e);x0=null});
a.addEventListener('pointercancel',function(){x0=null});
});
// photos redemandées après une coupure réseau
function reprend(){[].forEach.call(document.images,function(i){if(i.complete&&!i.naturalWidth){var s=i.srcset;i.removeAttribute('srcset');i.src=i.src.split('?')[0]+'?r='+Date.now();if(s)i.srcset=s}})}
addEventListener('online',reprend);addEventListener('pageshow',function(e){if(e.persisted)reprend()});
})();
