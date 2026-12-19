'use strict';
const form=document.querySelector('#profile-form');
const template=JSON.parse(document.querySelector('#profile-template').textContent);
const demo=JSON.parse(document.querySelector('#demo-template').textContent);
const preview=document.querySelector('#preview');
const status=document.querySelector('#profile-status');
const download=document.querySelector('#download-profile');
function populate(p){
  const values=GAOSProfile.profileValues(p);
  Object.entries(values).forEach(([key,val])=>{const el=form.elements.namedItem(key);if(el)el.value=val??'';});
  refresh();
}
function refresh(){
  try{
    const p=GAOSProfile.buildProfile(template,Object.fromEntries(new FormData(form)));
    preview.value=JSON.stringify(p,null,2)+'\n';
    status.textContent='Profile ready to download. Validate it with GAOS after importing.';
    status.classList.remove('error');
    download.disabled=false;
    return p;
  }catch(e){
    preview.value='';
    status.textContent=e.message;
    status.classList.add('error');
    download.disabled=true;
    return null;
  }
}
form.addEventListener('input',refresh);
form.addEventListener('submit',e=>{
  e.preventDefault();
  if(!form.reportValidity())return;
  const p=refresh();
  if(!p)return;
  const href=URL.createObjectURL(new Blob([JSON.stringify(p,null,2)+'\n'],{type:'application/json'}));
  const a=document.createElement('a'); a.href=href;a.download='gaos-profile.json';document.body.append(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(href),1000);
  status.textContent='Download requested. Check your browser downloads, then import the file using the instructions below.';
});
document.querySelector('#load-demo').addEventListener('click',()=>populate(demo));
document.querySelector('#reset-profile').addEventListener('click',()=>populate(template));
populate(template);
