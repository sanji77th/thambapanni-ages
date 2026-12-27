// Checks every built-in mission with the same rules the game uses for zip files. Run: node tools/check-missions.js
const fs=require('fs'),path=require('path'),vm=require('vm'),G=path.join(__dirname,'../app/game/'),rd=f=>fs.readFileSync(G+f,'utf8');
const keys=(src,name)=>{const a=src.indexOf('const '+name+'={'),b=src.indexOf('\n};',a),c=src.indexOf('}};',a),e=name==='BUILD'?b:c;const t=src.slice(a,e),r={};for(const m of t.matchAll(name==='BUILD'?/^ ([a-z]+)(?=\(\)|:\(\))|,([a-z]+)(?=:\(\)=>)/gm:/(?:^|,|\{)\s*([a-z]+):\{n:/gm))r[m[1]||m[2]]=1;return r};
const sim=rd('sim.js'),c={KU:keys(sim,'KU'),KB:keys(sim,'KB'),BUILD:keys(rd('actors.js'),'BUILD'),Object,TextDecoder,console};vm.createContext(c);
vm.runInContext(rd('missions.js').split('const idb=')[0]+';this.checkMission=checkMission',c);let bad=0;
const l=[...JSON.parse(rd('missions/index.json')).map(f=>G+'missions/'+f),path.join(__dirname,'../docs/sample-mission.json')];
for(const f of l){const e=c.checkMission(JSON.parse(fs.readFileSync(f,'utf8')));console.log((e.length?'FAIL ':'ok   ')+path.basename(f)+(e.length?'\n  '+e.join('\n  '):''));bad+=e.length}
for(const f of fs.readdirSync(G).filter(f=>f.endsWith('.js')))new vm.Script(rd(f),{filename:f});process.exit(bad?1:0);
