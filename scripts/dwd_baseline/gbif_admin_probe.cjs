/* Christian Köhler – actual admin renderer/event/save path, synthetic DOM/HA. */
const fs=require('node:fs');
const vm=require('node:vm');
const assert=require('node:assert/strict');
const path=require('node:path');
class Lab {}
vm.runInNewContext(fs.readFileSync(path.join(__dirname,'../../custom_components/weather_router/frontend/weather-router-lab-routing.js'),'utf8'),{
  customElements:{get:()=>Lab},localStorage:{getItem:()=>null,setItem:()=>{}},console,
});
(async()=>{
  const app=new Lab();let control;const calls=[];
  let settings={router_enabled:true,domains:[{id:'biological_hazards',name:'Biologie',enabled:true}],providers:[],gbif_domain_consent:false};
  const host={querySelector:s=>s==='#router-gbif-consent'?control:null,querySelectorAll:()=>[],
    set innerHTML(value){this.html=value;control={checked:value.includes('id="router-gbif-consent" type="checkbox"\n            checked'),listeners:{},addEventListener(name,fn){this.listeners[name]=fn;}};},
  };
  app.shadowRoot={getElementById:()=>host,querySelector:()=>null};
  app._escape=String;app._routingSettings=settings;app._ensureProviderCatalog=async()=>{};
  app._hass={callWS:async message=>{calls.push(JSON.parse(JSON.stringify(message)));settings={...settings,gbif_domain_consent:message.gbif_domain_consent};return settings;}};
  app._routingRender();
  assert.match(host.html,/auch bei bestehenden Installationen/);
  assert.match(host.html,/Ausschalten widerruft/);
  assert.equal(control.checked,false);
  for(const consent of [true,false]){
    control.checked=consent;control.listeners.change();
    await new Promise(resolve=>setImmediate(resolve));
    assert.equal(calls.at(-1).type,'weather_router/routing_settings_update');
    assert.deepEqual(Object.keys(calls.at(-1)).sort(),['gbif_domain_consent','type']);
    assert.equal(calls.at(-1).gbif_domain_consent,consent);
    assert.equal(app._routingSettings.gbif_domain_consent,consent);
    assert.equal(control.checked,consent);
  }
  const saved=JSON.parse(JSON.stringify(settings));
  const restarted=new Lab();restarted._routingSettings=saved;
  assert.equal(restarted._routingSettingsState().gbif_domain_consent,false);
  console.log('PASS actual admin render, grant, save, revoke, rerender and restart fixture; no real HA/browser');
})().catch(err=>{console.error(err);process.exitCode=1;});
