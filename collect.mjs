import g from 'google-play-scraper';
import fs from 'node:fs';
const stamp = () => new Date().toISOString();
const dir = 'runs/'+stamp().replace(/[:.]/g,'-');
fs.mkdirSync(dir,{recursive:true});
const log = (event, details={}) => {
  const line = JSON.stringify({utc:stamp(),event,...details});
  fs.appendFileSync(dir+'/events.jsonl',line+'\n');
  console.log(line);
};
function save(name,data) {
  fs.writeFileSync(dir+'/'+name+'.json', JSON.stringify(data,null,2)+'\n',{flag:'wx'});
}
const opts = {lang:'en', country:'bd', requestOptions:{timeout:{request:25000},retry:{limit:1}}};
log('start',{dir,chart:'TOP_FREE',country:'bd',language:'en',node:process.version});
try {
  const apps = await g.list({...opts,collection:g.collection.TOP_FREE,num:Number(process.argv[2] || 10)});
  if (!apps.length) throw Error('Empty chart');
  const chart = apps.map(({title,appId},i)=>({rank:i+1,title,appId}));
  save('chart',chart);
  log('chart',{count:chart.length});
  for (const {appId,rank} of chart) {
    try {
      if (!/^[a-zA-Z0-9_]+(\.[a-zA-Z0-9_]+)+$/.test(appId)) throw Error('Invalid package');
      const data=await g.datasafety({...opts,appId});
      save(appId,data);
      log('label',{appId,rank,collected:(data.collectedData??data.dataCollected)?.length,shared:(data.sharedData??data.dataShared)?.length,policy:!!data.privacyPolicyUrl});
    } catch(e) {log('label_error',{appId,error:e.message.slice(0,160)});process.exitCode=1;}
  }
  log('end');
} catch(e) {log('chart_error',{error:e.message.slice(0,160)});process.exitCode=1;}
