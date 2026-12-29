// Build with the package versions in icons/README.md. Daily routing builds need no npm packages.
const { Resvg } = require("@resvg/resvg-js");
const fs = require("node:fs");
const path = require("node:path");
const rows = [
  ["节点","nodes","route","2474ed"],["自动选择","auto","zap","009a88"],
  ["故障转移","fallback","repeat-2","d97813"],["全部节点","manual","list-checks","506580"],
  ["大陆","mainland","house","d34b51"],["海外","world","globe","167ccc"],
  ["兜底","final","life-buoy","7959c7"],["个人节点","personal","server","3c5879"],
  ["香港节点","hk"],["台湾节点","tw"],["日本节点","jp"],["韩国节点","kr"],
  ["新加坡节点","sg"],["美国节点","us"],["英国节点","gb"],["大陆节点","cn"],
  ["其他节点","others","map-pin","637996"],["广告过滤","ads","ban","df4049"],
  ["隐私保护","privacy","eye-off","7c51ba"],["防劫持","hijack","shield-check","008f75"],
  ["HTTPDNS","httpdns","network","c56c17"],["AI","ai","sparkles","684ae4"],
  ["GitHub","github","@github","262b36"],["微软服务","microsoft","grid-2x2","137ccc"],
  ["OneDrive","onedrive","cloud","0061c9"],["苹果服务","apple","@apple","39404f"],
  ["国内媒体","china-media","tv","ea5867"],["影音","media","clapperboard","8051d4"],
  ["通讯","chat","messages-square","00a287"],["下载测速","transfer","arrow-down-to-line","2079d5"],
  ["Google","google","@google","3479e5"],["Telegram","telegram","@telegram","179ed9"],
  ["YouTube","youtube","@youtube","ed1726"],["Spotify","spotify","@spotify","12894b"],
  ["Netflix","netflix","@netflix","b91123"],["TikTok","tiktok","@tiktok","171828"],
  ["Disney+","disney","castle","173c99"],["Bilibili","bilibili","@bilibili","ed6c9a"],
  ["Speedtest","speedtest","gauge","4a4397"],["下载服务","download","download","126cbe"],
  ["游戏服务","games","gamepad-2","5246b8"]
];
const render = svg => new Resvg(svg).render().asPng();
const assets = [], icons = [];
const read = id => fs.readFileSync(require.resolve(id),"utf8");
for (const [name, id, glyph, color] of rows) {
  let art;
  if (!glyph) {
    let flag = read("flag-icons/flags/1x1/"+id+".svg");
    if (id === "us") {
      // Expand SVG markers explicitly for rasterizers without marker support.
      let stars = "";
      for (let y=0; y<9; y++) for (let x=0; x<6-y%2; x++)
        stars += `<path transform="translate(${17+65*x+32.5*(y%2)} ${1+30.6*y})" fill="#fff" d="m15 0 9.3 28.6L0 11h30L5.7 28.6Z"/>`;
      flag = flag.slice(0,flag.indexOf("<marker"))+stars+"</svg>";
    }
    art = '<g clip-path="url(#tile)"><g transform="scale(.25)">'+flag.slice(flag.indexOf(">")+1,flag.lastIndexOf("</svg>"))+'</g></g>';
  } else {
    const brand = glyph.startsWith("@");
    const svg = read(brand ? "simple-icons/icons/"+glyph.slice(1)+".svg" : "lucide-static/icons/"+glyph+".svg");
    const body = svg.slice(svg.indexOf(">",svg.indexOf("<svg"))+1,svg.lastIndexOf("</svg>"));
    art = '<rect width="128" height="128" rx="30" fill="#'+color+'"/><rect width="128" height="128" rx="30" fill="url(#shine)"/>'+
      '<g transform="translate(25 25) scale(3.25)" '+(brand ? 'fill="white"' : 'fill="none" stroke="white" stroke-width="2.1" stroke-linejoin="round" stroke-linecap="round"')+'>'+body+'</g>';
  }
  const png = render('<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="128" height="128"><defs><clipPath id="tile"><rect width="128" height="128" rx="30"/></clipPath><linearGradient id="shine" x2="0" y2="1"><stop stop-color="white" stop-opacity=".13"/><stop offset="1" stop-opacity=".08"/></linearGradient></defs>'+art+'<rect x="1" y="1" width="126" height="126" rx="29" fill="none" stroke="#0f2235" stroke-opacity=".13" stroke-width="2"/></svg>');
  fs.writeFileSync(path.join(__dirname,"png",id+".png"),png);
  icons.push({name,url:"https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/"+id+".png"});
  const i=assets.length;
  assets.push('<image x="'+(20+i%7*92)+'" y="'+(20+Math.floor(i/7)*92)+'" width="72" height="72" xlink:href="data:image/png;base64,'+png.toString('base64')+'"/>');
}
fs.writeFileSync(path.join(__dirname,"MyRules.json"),JSON.stringify({name:"MyRules",description:"MyRules · 策略与地区",icons},null,2)+"\n");
fs.writeFileSync(path.join(__dirname,"preview.png"),render('<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="664" height="572"><rect width="100%" height="100%" rx="24" fill="#eef2f8"/>'+assets.join("")+'</svg>'));
