"use strict";
// Christian Köhler – S2-06 investigation, synthetic I/O; no repair/real export.
const fs = require("node:fs"), vm = require("node:vm"), path = require("node:path");
const assert = require("node:assert/strict");
const root = path.resolve(__dirname, "../..");
class Lab {}
const modulePath = path.join(root, "custom_components/weather_router/frontend/weather-router-lab-routing-diagnostics.js");
vm.runInNewContext(fs.readFileSync(modulePath, "utf8"), {
  customElements: { get: () => Lab }, console: {info(){}},
}, {filename:modulePath});

async function probe(capability, capabilities, mismatch=false) {
  const app = new Lab();
  const trace = {schema:"weather_router.routing_diagnostic.v1", meta:{trace_id:"synthetic-stage2"},
    request:{capability}, candidates:[], decision:{status:"ready"}};
  const original = JSON.stringify(trace);
  const state = {trace, manual:{capability:mismatch?"weather.satellite.visible":capability}, capabilities};
  let captured = null, calls=0;
  const statuses=[];
  app._rdState=()=>state;
  app._rdSetExportStatus=(...args)=>statuses.push(args[0]);
  app.shadowRoot={getElementById:()=>null};
  app._hass={};
  app._wrGitExportSnapshot=async (snapshot, hooks)=>{
    calls++; captured=snapshot;
    hooks.onSuccess({path:"synthetic/trace.json"});
    return {path:"synthetic/trace.json"};
  };
  const displayed=app._rdCapabilityEntries().find(row=>row.id===capability);
  await app._rdGitExport();
  assert.equal(JSON.stringify(trace),original,"Original trace must remain unchanged");
  if(mismatch) assert.equal(calls,0,"Mismatching selection must not export");
  else assert.equal(captured.meta.trace_id,"synthetic-stage2");
  return {capability,displayed:displayed?.uiNumber??null,unregistered:displayed?.unregistered??false,
    exported:captured?.test?.capabilityUiNumber??null,calls,statuses,trace_unchanged:true};
}
(async()=>{
  const radar="weather.radar.precipitation", visible="weather.satellite.visible";
  const cases=[];
  cases.push(await probe(radar,[{id:visible},{id:radar}]));
  cases.push(await probe(radar,[{id:radar},{id:visible}]));
  cases.push(await probe(radar,[]));
  cases.push(await probe("weather.unknown.test",[{id:"weather.unknown.test"}]));
  cases.push(await probe("weather.unknown.test",[]));
  cases.push(await probe(radar,[{id:radar}],true));
  assert.equal(cases[0].displayed,cases[0].exported);
  assert.equal(cases[0].displayed,cases[1].displayed);
  assert.equal(cases[0].displayed,cases[2].displayed);
  const app=new Lab(), header=[];
  const state={manual:{contractVersion:1},trace:{meta:{trace_id:"current"}},
    gitExportedTraceId:"current",gitExportResult:{path:"synthetic/trace.json"}};
  const button={classList:{toggle:(name,on)=>{button.highlighted=on;}}};
  app._rdState=()=>state;app._rdCurrentManualSnapshot=()=>null;app._rdManualExportKey=()=>null;
  app.shadowRoot={getElementById:id=>id==="wr-rd-head-git"?button:null};
  for(const trace of ["current","different"]){
    state.trace.meta.trace_id=trace;app._rdUpdateHeaderActions();
    header.push({trace,label:button.textContent,highlighted:button.highlighted});
  }
  assert.equal(header[0].highlighted,true);assert.equal(header[1].highlighted,false);
  process.stdout.write(JSON.stringify({creator:"Christian Köhler",synthetic:true,
    real_git_export:false,repair_authorized:false,cases,header},null,2)+"\n");
})().catch(err=>{console.error(err);process.exitCode=1;});
