const test=require('node:test');
const assert=require('node:assert/strict');
const fs=require('node:fs');
const path=require('node:path');
const {buildProfile,profileValues}=require('../docs/assets/profile.js');
const html=fs.readFileSync(path.join(__dirname,'../docs/index.html'),'utf8');
const template=JSON.parse(html.match(/id="profile-template">([^<]*)<\/script>/)[1]);
const demo=JSON.parse(html.match(/id="demo-template">([^<]*)<\/script>/)[1]);
test('embedded profiles match canonical examples',()=>{
  assert.deepEqual(template,JSON.parse(fs.readFileSync(path.join(__dirname,'../config/profile.example.json'),'utf8')));
  assert.deepEqual(demo,JSON.parse(fs.readFileSync(path.join(__dirname,'../examples/demo-profile.json'),'utf8')));
});
test('default and demo profiles round trip',()=>{
  assert.deepEqual(buildProfile(template,profileValues(template)),template);
  assert.deepEqual(buildProfile(template,profileValues(demo)),demo);
});
test('custom geography and currency preserves other preferences',()=>{
 const p=buildProfile(template,{...profileValues(demo),priority_geographies:'Singapore, Malaysia',currency:'sgd'});
 assert.deepEqual(p.markets.priority_geographies,['Singapore','Malaysia']);
 assert.equal(p.currency,'SGD');assert.equal(p.targets.monthly_revenue,demo.targets.monthly_revenue);
 assert.notEqual(demo.currency,p.currency);
});
test('invalid values are rejected',()=>{
  for(const patch of [{currency:'US'},{monthly_new_clients:'1.5'},{monthly_revenue:'-1'},{priority_geographies:'India',excluded_geographies:'india'},{preferred_project_value_min:'99',preferred_project_value_max:'2'}]){
    assert.throws(()=>buildProfile(template,{...profileValues(demo),...patch}));
  }
});
