const menu=document.querySelector('.menu-toggle'),nav=document.querySelector('#navigation');
menu?.addEventListener('click',()=>{const open=menu.getAttribute('aria-expanded')==='true';menu.setAttribute('aria-expanded',String(!open));nav.classList.toggle('open',!open)});
document.addEventListener('keydown',e=>{if(e.key==='Escape'&&nav?.classList.contains('open')){nav.classList.remove('open');menu.setAttribute('aria-expanded','false');menu.focus()}});
const form=document.querySelector('#contact-form');if(form){form.querySelector('[type=submit]').disabled=false;const selected=new URLSearchParams(location.search).get('service');if(selected&&form.elements.service.querySelector(`option[value="${CSS.escape(selected)}"]`))form.elements.service.value=selected;form.addEventListener('submit',e=>{e.preventDefault();form.querySelector('.form-status').textContent='Your message has not been sent. This form is not connected to a delivery service yet.'})}

// Keep the fixed header legible while scrolling.
const header=document.querySelector('.header');
const updateHeader=()=>header?.classList.toggle('is-scrolled',window.scrollY>12);
window.addEventListener('scroll',updateHeader,{passive:true});updateHeader();

// Open the selected service for links from Home, bookmarks, and browser history.
function revealLinkedService() {
  const target = document.getElementById(location.hash.slice(1));
  if (target?.matches('.catalog-items details')) {
    target.open = true;
  }
}
window.addEventListener('hashchange', revealLinkedService);
revealLinkedService();

// Toggle the Services submenu from either the label or the single chevron.
document.querySelectorAll('.nav-dropdown').forEach(dropdown => {
  const controls = dropdown.querySelectorAll('.nav-dropdown-toggle');
  const setOpen = open => {
    dropdown.dataset.open = String(open);
    controls.forEach(control => control.setAttribute('aria-expanded', String(open)));
  };
  controls.forEach(control => {
    control.addEventListener('click', () => {
      setOpen(dropdown.dataset.open !== 'true');
    });
  });
  dropdown.addEventListener('keydown', event => {
    if (event.key === 'Escape' && dropdown.dataset.open === 'true') {
      delete dropdown.dataset.open;
      controls.forEach(control => control.setAttribute('aria-expanded', 'false'));
      controls[0]?.focus();
    }
  });
});
