// Project filter on the home page
document.querySelectorAll('.chip').forEach(c=>c.addEventListener('click',()=>{
  document.querySelectorAll('.chip').forEach(x=>x.classList.toggle('on',x===c));
  const f=c.dataset.f;document.querySelectorAll('.grid .card').forEach(k=>k.hidden=!(f==='all'||k.dataset.cat===f));
}));
// Lightbox for images
(()=>{const lb=document.querySelector('.lb');if(!lb)return;const im=lb.querySelector('img');let list=[],i=0;
 const show=n=>{i=(n+list.length)%list.length;im.src=list[i].href;lb.hidden=false;document.body.style.overflow='hidden'};
 const close=()=>{lb.hidden=true;document.body.style.overflow=''};
 document.querySelectorAll('a[data-lb]').forEach(a=>a.addEventListener('click',ev=>{ev.preventDefault();
   list=[...a.closest('.gallery2,.strip').querySelectorAll('a[data-lb]')];show(list.indexOf(a));}));
 lb.querySelector('.lb-x').onclick=close;lb.querySelector('.lb-p').onclick=()=>show(i-1);lb.querySelector('.lb-n').onclick=()=>show(i+1);
 lb.addEventListener('click',ev=>{if(ev.target===lb)close()});
 document.addEventListener('keydown',ev=>{if(lb.hidden)return;if(ev.key==='Escape')close();if(ev.key==='ArrowLeft')show(i-1);if(ev.key==='ArrowRight')show(i+1)});
})();
