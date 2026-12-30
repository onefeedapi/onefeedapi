"""Build the public collection from the repository's search examples."""
import json
from pathlib import Path

base = Path(__file__).parent
ops = json.loads((base / '../../examples/operations.json').read_text())
guard = r"""
const token = pm.environment.get('ONEFEEDAPI_KEY');
const cap = pm.environment.get('MAX_PRICE_USD');
const query = pm.environment.get('SEARCH_QUERY');
if (!token || !query || !String(query).trim() || !/^(0|[1-9]\d*)(\.\d{1,6})?$/.test(cap) ||
    !(Number(cap) > 0) || !Number.isFinite(Number(cap)) || pm.environment.get('LIVE_OPERATION') !== pm.info.requestName) {
  console.warn('Skipped. Set local key, query, positive USD cap and LIVE_OPERATION matching this request name.');
  pm.execution.skipRequest();
} else {
  pm.variables.set('searchText', encodeURIComponent(query));
  pm.request.headers.upsert({key: 'Authorization', value: 'Bearer ' + token});
  pm.request.headers.upsert({key: 'X-Max-Price', value: String(cap)});
}
"""
check = """pm.test('Search returned data', () => {
  pm.response.to.have.status(200);
  pm.expect(pm.response.json().data).to.exist;
});"""
collection = {
    'info': {'name': 'OneFeedAPI | RedNote, Douyin and WeChat search',
             'description': 'Select a single request by name. Set ONEFEEDAPI_KEY, SEARCH_QUERY, MAX_PRICE_USD and LIVE_OPERATION in a private local environment. Each live request may incur a charge. Clear LIVE_OPERATION after use. See https://onefeedapi.com/pricing/ for prices.',
             'schema': 'https://schema.getpostman.com/json/collection/v2.1.0/collection.json'},
    'event': [{'listen': kind, 'script': {'type':'text/javascript','exec':code.strip().splitlines()}}
              for kind,code in [('prerequest',guard),('test',check)]],
    'item': []
}
for op in ['xiaohongshu.notes.search','douyin.videos.search','wechat_mp.accounts.search','douyin.xingtu.creators.search','xiaohongshu.pgy.creators.search','wechat_channels.videos.search']:
    path = ops[op]['path']
    url = 'https://onefeedapi.com'+path+'?query={{searchText}}'
    if op.startswith('douyin.xingtu'):
        url += '&search_type=content'
    collection['item'].append({'name':op,'request':{'method':'GET','url':url,
        'description':ops[op]['title']+' · '+ops[op]['zh']+'\n\nhttps://onefeedapi.com/apis/'+path[4:]+'/'}})
(base / 'OneFeedAPI.postman_collection.json').write_text(json.dumps(collection,ensure_ascii=False,indent=2)+'\n')
