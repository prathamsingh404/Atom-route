"""Offline, schedule-derived report with a time scrubber."""

import json
from html import escape

from .hardware import Hardware
from .physical import Schedule
from .visual import drawing, timeline


def report_html(h: Hardware, s: Schedule, result: dict) -> str:
    def encode(obj):
        return (
            json.dumps(obj, ensure_ascii=True, allow_nan=False)
            .replace("<", "\\u003c")
            .replace(">", "\\u003e")
            .replace("&", "\\u0026")
        )

    issues = result.get("issues", [])
    data = encode(dict(s=s.model_dump(), h=h.model_dump(), issues=issues))
    status = escape(result["status"])
    details = escape(json.dumps(result, indent=2))
    safe = not issues
    static = drawing(h, s) if safe else ""
    chart = timeline(s) if safe else ""
    return (
        f"""<!doctype html><html lang="en"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>AtomRoute · {status}</title>
<style>
body{{margin:32px auto;padding:0 18px;max-width:1060px;color:#152d41;background:#f3f6f7;font:16px/1.5 system-ui}}
header,nav{{display:flex;align-items:center;flex-wrap:wrap;gap:10px}} header{{justify-content:space-between}}
h1{{font-size:30px;letter-spacing:-1px}} h2{{font-size:19px}}
section,details{{padding:18px;margin:16px 0;background:white;border:1px solid #cedbe0;border-radius:10px}}
button,select{{font:inherit;color:white;background:#195d68;border:0;padding:7px 16px;border-radius:6px;cursor:pointer}}
input{{flex:1;accent-color:#195d68}}canvas,svg{{width:100%}}pre{{white-space:pre-wrap;overflow-wrap:anywhere;font-size:13px}}
strong{{color:{"#106b59" if safe else "#a12e21"}}} summary{{cursor:pointer}}
</style><header><h1>AtomRoute / {escape(h.name)}</h1><strong>{status} · {h.model}</strong></header>
{escape(s.method)} · {len(s.initial)} atoms · {s.span} ns · {escape(h.description)}
<section><h2>Execution replay</h2><canvas width="960" height="350" aria-label="Atom positions"></canvas>
<nav><button id="prev">− Step</button><button id="play">Play</button><button id="next">Step +</button>
<input type="range" id="time" aria-label="Time" min="0" step=".01"><output id="stamp"></output>
<select aria-label="Speed" id="speed"><option value=".25">¼×</option><option selected value="1">1×</option><option value="4">4×</option></select></nav>
<p id="active"></p><pre>{escape(json.dumps(issues, indent=2)) if issues else "Interpolation for inspection only. Clearance is checked analytically."}</pre></section>
<section><h2>Timeline · ns</h2>{chart}<p>Teal movement · navy rotation · rust CZ · purple readout · ochre transfer</p></section>
<details><summary>Operations, resources and logical dependencies</summary><pre>{escape(json.dumps([dict(id=o.id, interval_ns=[o.start, o.end], atoms=o.atoms, resource=o.kind, controls=next((e.controls for e in h.edges if (e.src, e.dst) == (o.src, o.dst)), ()), gate=o.gate, predecessors=result.get("dependencies", {}).get(str(o.gate), [])) for o in sorted(s.ops, key=lambda op: op.start)], indent=2))}</pre></details>
<details><summary>Initial placement and used paths</summary>{static}</details>
<details open><summary>Execution data and verification</summary><pre>{details}</pre></details>
<p>Run <code>atomroute reproduce RUN_DIRECTORY</code> on a saved compilation. All estimates are model-specific.</p>
<script>const data={data};"""
        + PLAYER
        + "</script></html>"
    )


PLAYER = r"""
const $=id=>document.getElementById(id), {h,s,issues}=data, bar=$('time');
const ctx=document.querySelector('canvas').getContext('2d'), ops=s.ops.slice().sort((a,b)=>a.start-b.start);
const times=[...new Set([0,...ops.flatMap(o=>[o.start,o.start+o.duration])])].sort((a,b)=>a-b);
const end=times.at(-1); bar.max=end;bar.value=0;
const points=Object.values(h.traps).map(t=>t.xy);
const xs=points.map(p=>p[0]),ys=points.map(p=>p[1]);
const X=Math.min(...xs),Y=Math.min(...ys);
const scale=Math.min(780/Math.max(1,Math.max(...xs)-X),245/Math.max(1,Math.max(...ys)-Y));
function xy(k){const p=h.traps[k]?.xy||[X,Y];return [480+(p[0]-(X+Math.max(...xs))/2)*scale,175-(p[1]-(Y+Math.max(...ys))/2)*scale]}
function line(a,b,c,w=1){ctx.beginPath();ctx.moveTo(...a);ctx.lineTo(...b);ctx.strokeStyle=c;ctx.lineWidth=w;ctx.stroke()}
function dot([x,y],r,c){ctx.beginPath();ctx.arc(x,y,r,0,Math.PI*2);ctx.fillStyle=c;ctx.fill()}
function draw(){
 const t=+bar.value; $('stamp').textContent=t.toFixed(2)+' ns';
 ctx.clearRect(0,0,960,350);ctx.font='14px system-ui';ctx.textAlign='center';
 const pos=s.initial.map(xy),active=ops.filter(o=>o.start<=t&&o.start+o.duration>t);
 if(points.length<=12){
   for(const [id,zone] of Object.entries(h.zones)){
     const loc=Object.keys(h.traps).filter(k=>h.traps[k].zone===id).map(xy);
     if(!loc.length)continue;
     const y=loc[0][1];
     ctx.fillStyle='#edf4f6';ctx.fillRect(12,y-34,936,72);
     ctx.fillStyle='#2d5664';ctx.textAlign='left';ctx.fillText(zone.kind.toUpperCase(),30,y+4);ctx.textAlign='center'
   }
 }
 for(const e of h.edges)if(e.enabled)line(xy(e.src),xy(e.dst),'#e3eaec');
 for(const k of Object.keys(h.traps)){const p=xy(k);dot(p,6,'#91a9bb');ctx.fillStyle='#354652';ctx.fillText(k,p[0],p[1]+33)}
 for(const o of ops)if(o.kind==='move'){
   const a=xy(o.src),b=xy(o.dst),f=Math.max(0,Math.min(1,(t-o.start)/o.duration));
   if(t>=o.start)pos[o.atoms[0]]=a.map((v,i)=>v+f*(b[i]-v));
   if(issues.some(d=>d.operations.includes(o.id)))line(a,b,'#cc432a',3);
 }
 for(const o of active)if(o.kind==='cz'&&o.atoms.every(i=>pos[i]))line(...o.atoms.map(i=>pos[i]),'#b44c28',5);
 pos.forEach((p,i)=>{const op=active.find(o=>o.atoms.includes(i));
 dot(p,16,issues.some(d=>d.atoms.includes(i))?'#c13b23':op?'#087a72':'#18364a');
 ctx.fillStyle='white';ctx.fillText('a'+i,p[0],p[1]+5)});
 $('active').textContent=active.map(o=>o.id+' · '+o.kind+' ('+o.atoms.join(', ')+')').join('   ')||'No active instructions';
}
let running=false,last=0;
function stop(){running=false;$('play').textContent='Play'}
function tick(now){if(!running)return;bar.value=+bar.value+(now-last)*end*parseFloat($('speed').value)/10000;last=now;draw();if(+bar.value>=end)stop();else requestAnimationFrame(tick)}
$('play').onclick=()=>{if(running){stop();return}if(+bar.value>=end)bar.value=0;running=true;last=performance.now();$('play').textContent='Pause';requestAnimationFrame(tick)};
$('prev').onclick=()=>{stop();bar.value=times.filter(t=>t<+bar.value).at(-1)??0;draw()};
$('next').onclick=()=>{stop();bar.value=times.find(t=>t>+bar.value)??end;draw()};
bar.oninput=()=>{stop();draw()};draw();
"""
