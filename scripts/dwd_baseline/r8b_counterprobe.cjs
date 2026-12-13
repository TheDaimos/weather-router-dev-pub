"use strict";
// Christian Köhler – R8b investigation only. Real unchanged exporter, synthetic I/O.
const fs=require("node:fs"),vm=require("node:vm"),path=require("node:path"),assert=require("node:assert/strict");
const root=path.resolve(__dirname,"../..");
class Lab {}
const source=path.join(root,"custom_components/weather_router/frontend/weather-router-lab-routing-diagnostics.js");
vm.runInNewContext(fs.readFileSync(source,"utf8"),{customElements:{get:()=>Lab},console:{info(){}}},{filename:source});

async function observe({capability,discovery=[],prior,manual}){
  const app=new Lab(),trace={schema:"weather_router.routing_diagnostic.v1",meta:{trace_id:"synthetic-r8b"},
    request:{capability},decision:{status:"ready"},candidates:[]};
  if(prior!==undefined)trace.test={capabilityUiNumber:prior,synthetic_metadata_preserved:true};
  const original=JSON.stringify(trace),state={trace,manual:{capability:manual||capability},capabilities:discovery.map(id=>({id}))};
  app._rdState=()=>state;app._hass={};app.shadowRoot={getElementById:()=>null};app._rdSetExportStatus=()=>{};
  let captured=null,calls=0;
  app._wrGitExportSnapshot=async (snapshot,hooks)=>{captured=snapshot;calls++;hooks.onSuccess({path:"synthetic/r8b.json"});return {path:"synthetic/r8b.json"};};
  const displayed=app._rdCapabilityEntries().find(row=>row.id===capability);
  await app._rdGitExport();
  assert.equal(JSON.stringify(trace),original);
  if(captured)assert.equal(captured.meta.trace_id,"synthetic-r8b");
  return {capability,discovery,prior:prior??null,displayed:displayed?.uiNumber??null,
    unregistered:displayed?.unregistered??false,calls,field_present:captured?Object.hasOwn(captured.test,"capabilityUiNumber"):false,
    archived:captured?.test?.capabilityUiNumber??null,raw_trace_unchanged:true,
    other_test_metadata_preserved:captured?.test?.synthetic_metadata_preserved??null};
}
(async()=>{
  const known="weather.radar.precipitation",unknown="weather.synthetic.unregistered";
  const normal=await observe({capability:known,discovery:[known]});
  const number=normal.archived;assert.match(number,/^\d{3}$/);
  const cases=[normal,
    await observe({capability:unknown}),
    await observe({capability:unknown,discovery:[unknown]}),
    await observe({capability:unknown,prior:number}),
    await observe({capability:unknown,prior:"NEU"}),
    await observe({capability:unknown,discovery:[unknown],prior:number}),
    await observe({capability:known,prior:"NEU"}),
    await observe({capability:known,manual:unknown})];
  assert.equal(cases[1].field_present,false);
  assert.equal(cases[2].archived,"NEU");
  assert.equal(cases[3].archived,number,"Observed unchanged runtime retains an old test field when no display entry exists");
  assert.equal(cases[4].archived,"NEU");
  assert.equal(cases[5].archived,"NEU");
  assert.equal(cases[6].archived,number);
  assert.equal(cases[7].calls,0);
  process.stdout.write(JSON.stringify({creator:"Christian Köhler",synthetic:true,real_export:false,
    runtime_repair_performed:false,cases},null,2)+"\n");
})().catch(err=>{console.error(err);process.exitCode=1;});
