const newman = require('newman');
const assert = require('node:assert/strict');
const http = require('node:http');
const c = require('./OneFeedAPI.postman_collection.json');
const hits = [];
const server = http.createServer((req,res)=>{
  hits.push(req);
  res.setHeader('Content-Type','application/json');
  res.end(JSON.stringify({data:{items:[]}}));
});
server.listen(0,'127.0.0.1',async()=>{
  try {
    for (const item of c.item) {
      assert.equal(new URL(item.request.url).origin,'https://onefeedapi.com');
      item.request.url=item.request.url.replace('https://onefeedapi.com','http://127.0.0.1:'+server.address().port);
    }
    const run = values=>new Promise((resolve,reject)=>newman.run({collection:c,environment:{values:Object.entries(values).map(([key,value])=>({key,value,enabled:true}))}},(err,result)=>err?reject(err):resolve(result.run.failures)));
    assert.deepEqual(await run({}),[]);
    assert.equal(hits.length,0);
    for(const item of c.item) {
      assert.deepEqual(await run({ONEFEEDAPI_KEY:'TEST_ONLY',MAX_PRICE_USD:'0.03',SEARCH_QUERY:'茶 & café',LIVE_OPERATION:item.name}),[]);
      assert.equal(hits.length,1);
      const hit=hits.pop(), url=new URL(hit.url,'http://localhost');
      assert.equal(url.pathname,'/v1/'+item.name.replaceAll('.','/'));
      assert.equal(url.searchParams.get('query'),'茶 & café');
      assert.equal(hit.headers.authorization,'Bearer TEST_ONLY');
      assert.equal(hit.headers['x-max-price'],'0.03');
    }
    console.log('PASS default skip, 6 isolated searches');
  } finally {server.close()}
});
