// node scripts/add_features.js prep_text.json data.json
const fs=require('fs'),F=require('../features.js');
const rows=JSON.parse(fs.readFileSync(process.argv[2],'utf8'));
for(const r of rows){const t=r._t||{};delete r._t;const x=F.extract(t.pros,t.cons,t.best,t.desc,r.n);if(Object.keys(x.f).length)r.f=x.f;r.t=x.a}
fs.writeFileSync(process.argv[3],JSON.stringify(rows));console.log(rows.length,'products');
