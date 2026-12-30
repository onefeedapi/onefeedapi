import {createAction, createPiece, PieceAuth, Property} from '@activepieces/pieces-framework';

const auth = PieceAuth.SecretText({
  displayName: 'OneFeedAPI key',
  description: 'Create a dedicated key at https://onefeedapi.com/. Never paste it into a search field.',
  required: true,
});

function search(name: string, displayName: string, path: string) {
  return createAction({
    name, displayName, auth,
    description: 'Preview a query locally or fetch one page. Live execution can incur charges.',
    props: {
      query: Property.ShortText({displayName:'Search terms', required:true}),
      maxPrice: Property.ShortText({displayName:'Maximum USD per request', required:true}),
      live: Property.Checkbox({displayName:'Run a live request', required:false, defaultValue:false}),
    },
    async run({auth, propsValue}) {
      const query = propsValue.query.trim();
      const cap = propsValue.maxPrice.trim();
      if (!query || !/^(0|[1-9]\d*)(\.\d{1,6})?$/.test(cap) || !(Number(cap)>0) || !Number.isFinite(Number(cap))) {
        throw new Error('Supply search terms and a positive USD cap with up to six decimal places.');
      }
      const url = new URL(path, 'https://onefeedapi.com');
      url.searchParams.set('query',query);
      if (propsValue.live !== true) return {preview:true, url:url.href, maxPrice:cap};
      if (!auth?.secret_text) throw new Error('Missing OneFeedAPI key');
      const result = await fetch(url, {
        headers: {Authorization:'Bearer '+auth.secret_text, 'X-Max-Price':cap},
        signal:AbortSignal.timeout(60000), redirect:'error'
      });
      if (!result.ok) throw new Error('OneFeedAPI returned HTTP '+result.status);
      const body = await result.json();
      if (body?.data == null) throw new Error('Missing response data');
      return body;
    },
  });
}

export const actions = [
  search('search_notes','Search RedNote notes','/v1/xiaohongshu/notes/search'),
  search('search_videos','Search Douyin videos','/v1/douyin/videos/search'),
  search('search_publishers','Find WeChat Official Accounts','/v1/wechat_mp/accounts/search'),
];

export const onefeedapi = createPiece({
  displayName:'OneFeedAPI', auth,
  logoUrl:'https://raw.githubusercontent.com/onefeedapi/onefeedapi/main/logo.svg',
  authors:['onefeedapi'], actions, triggers:[],
});
