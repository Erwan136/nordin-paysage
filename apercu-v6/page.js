const $=i=>document.getElementById(i);
document.querySelectorAll('[data-t]').forEach(a=>a.addEventListener('click',()=>{$('tr').value=a.dataset.t}));
const ctl={nom:v=>v.trim().length>1?'':'Indiquez votre nom.',tl:v=>/^(\+33|0)[1-9]\d{8}$/.test(v.replace(/[\s.\-()]/g,'').replace(/^0033/,'+33').replace(/^\+330/,'+33'))?'':'Ce numéro semble incomplet.'};
const voir=i=>{const m=ctl[i]($(i).value);$('e-'+i).textContent=m;$(i).setAttribute('aria-invalid',!!m);return !m};
for(const i in ctl){$(i).addEventListener('blur',()=>$(i).value&&voir(i));$(i).addEventListener('input',()=>$('e-'+i).textContent&&voir(i))}
$('devis').addEventListener('submit',e=>{e.preventDefault();const faux=Object.keys(ctl).filter(i=>!voir(i));$('ok').textContent=faux.length?'':'Maquette : rien n’est envoyé. Sur le vrai site, votre demande arrivera chez Nordin Paysage.';if(faux[0])$(faux[0]).focus()});
