const assert = require('node:assert/strict');
const {test} = require('node:test');
const {actions} = require('./dist');
for(const [i, action] of actions.entries()) test(action.name,async t=>{
  const params={query:'跑步 & tea', maxPrice:'0.012345'};
  const run=props=>action.run({auth:{secret_text:'TEST_ONLY'}, propsValue:{...params,...props}});
  const mock=t.mock.method(global,'fetch',async (url,options)=>{
    assert.equal(url.origin,'https://onefeedapi.com');
    assert.equal(url.pathname,['/v1/xiaohongshu/notes/search','/v1/douyin/videos/search','/v1/wechat_mp/accounts/search'][i]);
    assert.equal(url.searchParams.get('query'),params.query);
    assert.equal(options.headers.Authorization,'Bearer TEST_ONLY');
    assert.equal(options.headers['X-Max-Price'],params.maxPrice);
    return Response.json({data:{items:[]}});
  });
  assert.equal((await run({})).preview,true);
  for(const maxPrice of ['0','1e3','-1','0.0000001']) await assert.rejects(run({live:true,maxPrice}));
  assert.equal(mock.mock.callCount(),0);
  assert.deepEqual(await run({live:true}),{data:{items:[]}});
  mock.mock.mockImplementation(async()=>new Response('',{status:502}));
  await assert.rejects(run({live:true}),/502/);
  assert.equal(mock.mock.callCount(),2);
});
