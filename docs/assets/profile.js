(function(root){
  'use strict';
  const clean = x => String(x ?? '').trim();
  const list = x => clean(x).split(',').map(s=>s.trim()).filter(Boolean);
  function number(value,name,integer=false){
    if(clean(value)==='')return null;
    const n=Number(value);
    if(!Number.isFinite(n)||n<0||(integer&&!Number.isSafeInteger(n)))throw new Error(name+' must be a nonnegative '+(integer?'whole number':'number')+'.');
    return n;
  }
  function overlap(a,b,name){
    const excluded=new Set(b.map(s=>s.toLowerCase()));
    if(a.some(s=>excluded.has(s.toLowerCase())))throw new Error('A '+name+' cannot be both prioritized and excluded.');
  }
  function buildProfile(template,values){
    const p=JSON.parse(JSON.stringify(template));
    const get=k=>values[k]??'';
    for(const key of ['business_name','business_type','timezone']){
      p[key]=clean(get(key));
      if(!p[key])throw new Error(key.replaceAll('_',' ')+' is required.');
    }
    p.currency=clean(get('currency')).toUpperCase();
    if(!/^[A-Z]{3}$/.test(p.currency))throw new Error('Currency must be a three-letter uppercase code.');
    for(const k of ['languages','services'])p[k]=list(get(k));
    for(const k of ['priority_geographies','priority_industries','excluded_industries','excluded_geographies','target_customer_types'])p.markets[k]=list(get(k));
    overlap(p.markets.priority_geographies,p.markets.excluded_geographies,'geography');
    overlap(p.markets.priority_industries,p.markets.excluded_industries,'sector');
    for(const k of Object.keys(p.targets))p.targets[k]=number(get(k),k.replaceAll('_',' '),k==='monthly_new_clients');
    for(const k of Object.keys(p.commercial))p.commercial[k]=number(get(k),k.replaceAll('_',' '));
    for(const [a,b] of [['preferred_project_value_min','preferred_project_value_max'],['preferred_monthly_retainer_min','preferred_monthly_retainer_max']]){
      if(p.commercial[a]!==null&&p.commercial[b]!==null&&p.commercial[a]>p.commercial[b])throw new Error('A preferred price range must have a minimum no greater than its maximum.');
    }
    for(const k of ['max_qualified_leads_per_run','max_outreach_drafts_per_run'])p.operations[k]=number(get(k),k.replaceAll('_',' '),true);
    p.operations.capacity_notes=clean(get('capacity_notes'));
    return p;
  }
  function profileValues(p){
    const values={business_name:p.business_name,business_type:p.business_type,timezone:p.timezone,currency:p.currency,languages:p.languages.join(', '),services:p.services.join(', ')};
    for(const [k,v] of Object.entries(p.markets))values[k]=v.join(', ');
    Object.assign(values,p.targets,p.commercial,{max_qualified_leads_per_run:p.operations.max_qualified_leads_per_run,max_outreach_drafts_per_run:p.operations.max_outreach_drafts_per_run,capacity_notes:p.operations.capacity_notes});
    return values;
  }
  const api={buildProfile,profileValues};
  if(typeof module==='object'&&module.exports)module.exports=api;
  else root.GAOSProfile=api;
})(typeof window==='undefined'?globalThis:window);
