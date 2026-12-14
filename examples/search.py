import argparse
import json
from pathlib import Path
from urllib.parse import urlencode
from uuid import uuid4

operations = json.loads(Path(__file__).with_name('operations.json').read_text())
p = argparse.ArgumentParser(description='Preview a OneFeedAPI search. Default mode never sends a request.')
p.add_argument('operation', choices=operations)
p.add_argument('query')
p.add_argument('--max-price', help='USD limit. Providing this flag sends one paid request.')
args = p.parse_args()
params = {'query': args.query}
if args.operation == 'douyin.xingtu.creators.search':
    params['search_type'] = 'content'
path = operations[args.operation]['path']
print('GET', path + '?' + urlencode(params))
if args.max_price is None:
    print('Preview only. Check the current price and empty-result policy before calling.')
else:
    from onefeedapi import OneFeedAPI
    print(json.dumps(OneFeedAPI().call(args.operation, params, max_price=args.max_price,
          idempotency_key=str(uuid4())), ensure_ascii=False, indent=2))
