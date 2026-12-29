// Build with the package versions in icons/README.md. Daily routing builds need no npm packages.
const { Resvg } = require("@resvg/resvg-js");
const fs = require("node:fs");
const path = require("node:path");
const labels = require("./labels.json");
const policies = [
  ["节点","rocket","rocket","2474ed"],["自动选择","auto","zap","009a88"],
  ["故障转移","fallback","repeat-2","d97813"],["全部节点","folders","folders","506580"],
  ["大陆","china"],["海外","world","globe","167ccc"],
  ["兜底","fish","$fish","087ac1"],
  ["香港节点","hk"],["台湾节点","cn"],["日本节点","jp"],["韩国节点","kr"],
  ["新加坡节点","sg"],["美国节点","us"],["英国节点","gb"],["大陆节点","cn"],
  ["其他节点","earth","earth","337a79"],["广告过滤","ads","ban","df4049"],
  ["隐私保护","shield","shield-check","7c51ba"],["防劫持","lock","lock","008f75"],
  ["HTTPDNS","compass","compass","c56c17"],["AI","robot","bot","684ae4"],
  ["GitHub","github","@github","262b36"],["微软服务","microsoft","grid-2x2","137ccc"],
  ["OneDrive","onedrive","cloud","0061c9"],["苹果服务","apple","@apple","39404f"],
  ["国内媒体","china-media","tv","ea5867"],["影音","media","clapperboard","8051d4"],
  ["通讯","chat","messages-square","00a287"],["下载测速","inbox","$inbox","1a76b8"],
  ["Google","google","@google","3479e5"],["Telegram","telegram","@telegram","179ed9"],
  ["YouTube","youtube","@youtube","ed1726"],["Spotify","spotify","@spotify","12894b"],
  ["Netflix","netflix","@netflix","b91123"],["TikTok","tiktok","@tiktok","171828"],
  ["Disney+","disney","castle","173c99"],["Bilibili","bilibili","@bilibili","ed6c9a"],
  ["Speedtest","speedtest","gauge","4a4397"],["下载服务","download","download","126cbe"],
  ["游戏服务","games","gamepad-2","5246b8"]
];
const byKey = new Map(policies.map(row => [row[0], row]));
const rows = Object.keys(labels).map(key => byKey.get(key));
if (rows.some(row => !row) || rows.length !== policies.length) throw Error("Policy icon mismatch");

// Flat geographic badges, drawn for small policy menus.
const rect = (color, x=0, y=0, w=128, h=128) =>
  `<rect x="${x}" y="${y}" width="${w}" height="${h}" fill="#${color}"/>`;
const circle = (color, x, y, r) => `<circle fill="#${color}" cx="${x}" cy="${y}" r="${r}"/>`;
function star(color,x,y,r) {
  const points = Array.from({length:10},(_,i)=>{
    const a = Math.PI*i/5-Math.PI/2, d = i%2 ? .43*r : r;
    return [x+Math.cos(a)*d,y+Math.sin(a)*d].join(",");
  });
  return `<polygon fill="#${color}" points="${points.join(" ")}"/>`;
}
const stripes = (colors,vertical=false) => colors.split(" ").map((c,i,a)=>{
  const n=128/a.length;
  return vertical ? rect(c,n*i,0,n+1) : rect(c,0,n*i,128,n+1);
}).join("");
const red="e43340", white="ffffff", blue="21418b", green="17985a", gold="ffda35";
const cross = (c,w,x=64) => rect(c,x-w/2,0,w)+rect(c,0,64-w/2,128,w);
const badges = {
  china:rect("dc303c")+star(gold,39,52,31)+[[66,17],[87,35],[87,62],[66,81]].map(([x,y])=>star(gold,x,y,9)).join(""),
  cn:rect("e32c32")+star(gold,43,64,35)+[[76,24],[98,47],[98,81],[76,104]].map(([x,y])=>star(gold,x,y,10)).join(""),
  hk:rect("e42339")+Array.from({length:5},(_,i)=>`<path transform="rotate(${72*i} 64 64)" fill="white" d="M64 62Q26 34 71 14Q59 30 74 41Q82 51 64 62"/>`).join(""),
  jp:rect(white)+circle("c91d42",64,64,35),
  kr:rect(white)+'<g transform="rotate(30 64 64)"><circle cx="64" cy="64" r="36" fill="#184599"/><path fill="#e32c43" d="M28 64a36 36 0 0 1 72 0a18 18 0 0 0-36 0a18 18 0 0 1-36 0"/></g>',
  sg:stripes(red+" "+white)+circle(white,45,34,24)+circle(red,54,31,21)+star(white,83,31,15),
  us:stripes("cf3449 ffffff cf3449 ffffff cf3449 ffffff cf3449")+rect("223776",0,0,69,73)+star(white,34,36,24),
  gb:rect(blue)+'<path stroke="#fff" stroke-width="17" d="M0 0L128 128M0 128L128 0"/>'+cross(white,38)+cross(red,22),
  fr:stripes("183884 ffffff e33747",true),de:stripes("202437 db3239 ffcc22"),
  it:stripes("159558 ffffff df3542",true),nl:stripes("c93440 ffffff 204887"),
  ru:stripes("ffffff 2251aa e13a41"),in:stripes("ff913f ffffff 19894b")+circle(blue,64,64,14)+circle(white,64,64,8),
  id:stripes("e42d3e ffffff"),pl:stripes("ffffff e5344b"),ua:stripes("1672ce ffd633"),
  vn:rect("df2635")+star(gold,64,64,43),th:stripes("da2739 ffffff 27367d 27367d ffffff da2739"),
  se:rect("116daf")+cross(gold,22,49),fi:rect(white)+cross("175298",25,50),
  ch:rect("df2936")+rect(white,51,22,26,84)+rect(white,22,51,84,26),
  es:stripes("c62939 ffc32b ffc32b c62939"),ie:stripes("149462 ffffff ff8834",true),
  be:stripes("1e2028 ffda35 e43340",true),at:stripes("e73243 ffffff e73243"),
  dk:rect("c92242")+cross(white,20,48),br:rect("10934f")+'<path fill="#ffdb39" d="M7 64L64 19L121 64L64 109Z"/>'+circle(blue,64,64,24),
  tr:rect(red)+circle(white,52,64,36)+circle(red,63,64,30)+star(white,91,64,17)
};
rows.push(...Object.entries({fr:"法国",de:"德国",it:"意大利",nl:"荷兰",ru:"俄罗斯",in:"印度",id:"印度尼西亚",pl:"波兰",ua:"乌克兰",vn:"越南",th:"泰国",se:"瑞典",fi:"芬兰",ch:"瑞士",es:"西班牙",ie:"爱尔兰",be:"比利时",at:"奥地利",dk:"丹麦",br:"巴西",tr:"土耳其"}).map(([id,n])=>[n+"节点",id]));
const brands = {
  instagram:"Instagram e14081",whatsapp:"WhatsApp 10aa63",reddit:"Reddit f45223",twitch:"Twitch 8549e8",
  discord:"Discord 5965ed",signal:"Signal 3078e8",x:"X 15171b",facebook:"Facebook 2672ed",
  wechat:"微信 10ad52",line:"LINE 09ae47",protonmail:"ProtonMail 7253df",gmail:"Gmail de4140",
  googlechrome:"Chrome 3475d8",googledrive:"Google云端硬盘 169763",googleplay:"GooglePlay 009fba",
  googlecloud:"GoogleCloud 357cea",googlegemini:"Gemini 6260da",claude:"Claude d5724f",
  anthropic:"Anthropic 302b29",perplexity:"Perplexity 117d80",huggingface:"HuggingFace e09a12",
  cloudflare:"Cloudflare ec8215",docker:"Docker 167bd5",gitlab:"GitLab e75b25",bitbucket:"Bitbucket 235bd2",
  npm:"npm c83636",python:"Python 336e9e",linux:"Linux 303440",android:"Android 138e5b",
  steam:"Steam 143b59",epicgames:"EpicGames 242832",playstation:"PlayStation 194eb5",ubisoft:"Ubisoft 252c3b",
  crunchyroll:"Crunchyroll f47424",plex:"Plex c68609",emby:"Emby 439b38",jellyfin:"Jellyfin 6159bc",
  soundcloud:"SoundCloud ee5610",deezer:"Deezer 8640da",hbo:"HBO 322654",max:"Max 2045bb",
  applemusic:"AppleMusic ec3e5d",appletv:"AppleTV 222632",zhihu:"知乎 2079ec",baidu:"百度 314bd8",alibabacloud:"阿里云 ef681b"
};
for (const [id,s] of Object.entries(brands)) {
  const [name,color]=s.split(" ");
  rows.push([name,id,"@"+id,color]);
}
rows.push(["ChatGPT","chatgpt","bot","129681"],["开发工具","developer","terminal","304b69"],
 ["云存储","storage","hard-drive","2d78b6"],["局域网","lan","router","388777"],
 ["邮件","mail","mail","4687da"],["白名单","allow","list-checks","199966"],
 ["屏蔽列表","block","shield-ban","d73c4b"],["RSS","rss","rss","f18715"],
 ["音乐","music","headphones","d14176"],["购物","shopping","shopping-bag","e56531"],
 ["DNS","dns","database","5264bc"],["直连","direct","arrow-up-right","13986a"],
 ["代理","proxy","send","346ddd"],["回国","return-cn","house","bf3043"],
 ["故障诊断","diagnostics","stethoscope","287995"],["订阅","subscription","cloud-download","1869b9"]);

// Solid silhouette with a cut-out eye, legible even in a 20px menu.
const artwork = {
  $fish: '<path fill-rule="evenodd" d="M6.5 12C10 5.2 18.5 5.2 22.4 12C18.5 18.8 10 18.8 6.5 12ZM16.5 11a1.15 1.15 0 1 0 2.3 0a1.15 1.15 0 1 0-2.3 0Z"/>'+
    '<path d="M8 12L2 7.5Q.6 12 2 16.5ZM9 9L9 5Q14 5 16 8ZM9 15L9 19Q14 19 16 16Z"/>',
  $inbox: '<path d="M12 2v11m-4-4 4 4 4-4M6 8H4l-2 7v5h20v-5l-2-7h-2M2 15h6l1.5 2h5l1.5-2h6"/>'
};
const render = svg => new Resvg(svg, {font:{loadSystemFonts:false}}).render().asPng();
const assets = [], icons = [];
const read = id => fs.readFileSync(require.resolve(id),"utf8");
for (const [name, id, glyph, color] of rows) {
  let art;
  if (!glyph) {
    if (!badges[id]) throw Error(id);
    art = '<g clip-path="url(#tile)">'+badges[id]+'</g>';
  } else {
    const brand = glyph.startsWith("@");
    let body = artwork[glyph];
    if (!body) {
      const svg = read(brand ? "simple-icons/icons/"+glyph.slice(1)+".svg" : "lucide-static/icons/"+glyph+".svg");
      body = svg.slice(svg.indexOf(">",svg.indexOf("<svg"))+1,svg.lastIndexOf("</svg>"));
    }
    const scale = glyph === "$fish" ? 3.9 : 3.25;
    const inset = 64 - 12 * scale;
    art = '<rect width="128" height="128" rx="30" fill="#'+color+'"/><rect width="128" height="128" rx="30" fill="url(#shine)"/>'+
      `<g transform="translate(${inset} ${inset}) scale(${scale})" `+(brand || glyph === "$fish" ? 'fill="white"' : 'fill="none" stroke="white" stroke-width="2.1" stroke-linejoin="round" stroke-linecap="round"')+'>'+body+'</g>';
  }
  const png = render('<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="128" height="128"><defs><clipPath id="tile"><rect width="128" height="128" rx="30"/></clipPath><linearGradient id="shine" x2="0" y2="1"><stop stop-color="white" stop-opacity=".13"/><stop offset="1" stop-opacity=".08"/></linearGradient></defs>'+art+'<rect x="1" y="1" width="126" height="126" rx="29" fill="none" stroke="#0f2235" stroke-opacity=".13" stroke-width="2"/></svg>');
  fs.writeFileSync(path.join(__dirname,"png",id+".png"),png);
  icons.push({name:labels[name] || name,url:"https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/"+id+".png"});
  if (name === "台湾节点") continue;
  const i=assets.length;
  assets.push('<image x="'+(20+i%12*78)+'" y="'+(20+Math.floor(i/12)*78)+'" width="58" height="58" xlink:href="data:image/png;base64,'+png.toString('base64')+'"/>');
}
// Older local copies still point to these filenames.
const aliases = {tw:"cn",final:"fish",nodes:"rocket",manual:"folders",mainland:"china",
  others:"earth",privacy:"shield",hijack:"lock",httpdns:"compass",ai:"robot",transfer:"inbox"};
for (const [old, current] of Object.entries(aliases)) {
  fs.copyFileSync(path.join(__dirname,"png",current+".png"),path.join(__dirname,"png",old+".png"));
}
fs.writeFileSync(path.join(__dirname,"MyRules.json"),JSON.stringify({name:"MyRules",description:"MyRules · 策略与地区",icons},null,2)+"\n");
fs.writeFileSync(path.join(__dirname,"preview.png"),render('<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="956" height="'+(20+78*Math.ceil(assets.length/12))+'"><rect width="100%" height="100%" rx="24" fill="#eef2f8"/>'+assets.join("")+'</svg>'));

// Keep the standalone override and the clickable catalog in sync.
const override = path.join(__dirname, "../scripts/override.js");
const js = read(override);
const iconMap = Object.fromEntries(icons.map(({url}, i) => [rows[i][0], url]));
const constants = Object.entries({labels, icons:iconMap})
  .map(([key, value]) => "const "+key+" = "+JSON.stringify(value,null,2)+";").join("\n");
fs.writeFileSync(override, js.replace(/const labels = [\s\S]*?(?=const merge = )/, () => constants+"\n"));
const docs = path.join(__dirname, "README.md");
const links = icons.map(({name,url}) => "["+name+"]("+url+")");
const lines = [];
for (let i=0; i<links.length; i+=6) lines.push(links.slice(i,i+6).join(" · "));
fs.writeFileSync(docs, read(docs).split("<!-- catalog -->")[0].trimEnd()+"\n\n<!-- catalog -->\n"+lines.join("\n\n")+"\n");
