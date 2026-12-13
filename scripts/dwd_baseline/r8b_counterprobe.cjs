"use strict";
// Christian Köhler – authorized R8b exporter verification with synthetic I/O.
const fs=require("node:fs"),vm=require("node:vm"),path=require("node:path"),assert=require("node:assert/strict");
const root=path.resolve(__dirname,"../..");
class Lab {}
const source=path.join(root,"custom_components/weather_router/frontend/weather-router-lab-routing-diagnostics.js");
vm.runInNewContext(fs.readFileSync(source,"utf8"),{customElements:{get:()=>Lab},console:{info(){}}},{filename:source});

async function observe({capability,discovery=[],prior,manual,registryOverride}){
  const app=new Lab(),trace={schema:"weather_router.routing_diagnostic.v1",meta:{trace_id:"synthetic-r8b"},
    request:{capability},decision:{status:"ready"},candidates:[]};
  if(prior!==undefined)trace.test={capabilityUiNumber:prior,synthetic_metadata_preserved:true};
  const original=JSON.stringify(trace),state={trace,manual:{capability:manual||capability},capabilities:discovery.map(id=>({id}))};
  app._rdState=()=>state;app._hass={};app.shadowRoot={getElementById:()=>null};app._rdSetExportStatus=()=>{};
  if(registryOverride)app._rdCapabilityEntries=()=>[{id:capability,...registryOverride}];
  let captured=null,calls=0;
  app._wrGitExportSnapshot=async (snapshot,hooks)=>{captured=snapshot;calls++;hooks.onSuccess({path:"synthetic/r8b.json"});return {path:"synthetic/r8b.json"};};
  const displayed=app._rdCapabilityEntries().find(row=>row.id===capability);
  await app._rdGitExport();
  assert.equal(JSON.stringify(trace),original);
  if(captured)assert.equal(captured.meta.trace_id,"synthetic-r8b");
  if(captured && trace.test)assert.notEqual(captured.test,trace.test,"Export metadata must be a new object");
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
  for(const index of [1,2,3,4,5])assert.equal(cases[index].field_present,false,"Unknown capabilities must not inherit or invent UI numbers");
  assert.equal(cases[6].archived,number);
  assert.equal(cases[7].calls,0);
  const extra=[];
  for(const discovery of [[known,"weather.satellite.visible"],["weather.satellite.visible",known],[]]){
    const row=await observe({capability:known,discovery,prior:"NEU"});assert.equal(row.archived,number);extra.push(row);
  }
  for(const uiNumber of ["000","NEU","12","1234",123,null,""]){
    const row=await observe({capability:known,prior:number,registryOverride:{uiNumber,unregistered:false}});
    assert.equal(row.field_present,false);extra.push(row);
  }
  const unregistered=await observe({capability:unknown,prior:number,registryOverride:{uiNumber:number,unregistered:true}});
  assert.equal(unregistered.field_present,false);extra.push(unregistered);
  // Use one live instance across trace changes; copied snapshots retain identity.
  const app=new Lab(),state={manual:{capability:known},capabilities:[{id:known}],trace:null};
  app._rdState=()=>state;app._hass={};app.shadowRoot={getElementById:()=>null};app._rdSetExportStatus=()=>{};
  const archived=[];app._wrGitExportSnapshot=async(s,h)=>{archived.push(s);h.onSuccess({path:"synthetic/sequence.json"});return {path:"synthetic/sequence.json"};};
  for(const [id,cap] of [["first",known],["second",unknown],["third",known]]){
    state.manual.capability=cap;state.trace={schema:"weather_router.routing_diagnostic.v1",meta:{trace_id:id},request:{capability:cap},test:{capabilityUiNumber:number,synthetic_metadata_preserved:true}};
    const raw=JSON.stringify(state.trace);await app._rdGitExport();assert.equal(JSON.stringify(state.trace),raw);
    assert.equal(archived.at(-1).meta.trace_id,id);
  }
  assert.equal(archived[0].test.capabilityUiNumber,number);assert.equal(Object.hasOwn(archived[1].test,"capabilityUiNumber"),false);assert.equal(archived[2].test.capabilityUiNumber,number);
  assert.ok(archived.every(s=>s.test.synthetic_metadata_preserved===true));
  const pendingApp=new Lab(),first={meta:{trace_id:"inflight-first"},request:{capability:known},test:{capabilityUiNumber:"NEU"}},
    pendingState={trace:first,manual:{capability:known},capabilities:[{id:known}]};
  pendingApp._rdState=()=>pendingState;pendingApp._hass={};pendingApp.shadowRoot={getElementById:()=>null};pendingApp._rdSetExportStatus=()=>{};
  let release,copied;pendingApp._wrGitExportSnapshot=async s=>{copied=s;await new Promise(resolve=>{release=resolve;});return {path:"synthetic/inflight.json"};};
  const rawFirst=JSON.stringify(first),pending=pendingApp._rdGitExport();
  pendingState.trace={meta:{trace_id:"inflight-second"},request:{capability:unknown}};pendingState.manual.capability=unknown;
  release();await pending;assert.equal(copied.meta.trace_id,"inflight-first");assert.equal(JSON.stringify(first),rawFirst);
  assert.equal(pendingState.trace.meta.trace_id,"inflight-second");
  process.stdout.write(JSON.stringify({creator:"Christian Köhler",synthetic:true,real_export:false,
    runtime_repair_performed:true,cases,extra_cases:extra,inflight_snapshot_trace:copied.meta.trace_id,
    trace_sequence:archived.map(s=>({trace:s.meta.trace_id,number:s.test.capabilityUiNumber??null}))},null,2)+"\n");
})().catch(err=>{console.error(err);process.exitCode=1;});
