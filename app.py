from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
<!DOCTYPE html>
<html lang="ku" dir="rtl">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>UGLY DEVIL | یاریگەها مەجاز</title>
<style>
:root{--bg:#090a12;--panel:#141827;--panel2:#1c2234;--line:#ffffff14;--gold:#f5c96a;--gold2:#ffe7ae;--muted:#aab1c1;--red:#ff5579;--green:#54d8a5}
*{box-sizing:border-box}
body{margin:0;min-height:100vh;background:radial-gradient(ellipse at 70% -15%,#51202d 0,#191421 38%,var(--bg) 75%);color:#f7f4ee;font-family:Arial,sans-serif}
button,select{font:inherit}
.topbar{max-width:1320px;margin:auto;padding:18px 24px;display:flex;align-items:center;justify-content:space-between;gap:18px}
.brand{display:flex;align-items:center;gap:12px}.logo{width:48px;height:48px;border-radius:15px;background:linear-gradient(145deg,#ff8b9e,#7b1740);display:grid;place-items:center;font-size:27px;box-shadow:0 8px 28px #ff557933}.brand h1{font-size:21px;letter-spacing:1.2px;margin:0}.brand small{display:block;color:var(--muted);margin-top:4px}
.wallet{display:flex;align-items:center;gap:12px}.bonus{background:linear-gradient(130deg,#ffd978,#ff8e5e);border:0;border-radius:11px;padding:10px 13px;color:#2a160b;font-weight:bold;cursor:pointer;box-shadow:0 5px 20px #ff8e5e22}.bonus:disabled{opacity:.55;cursor:default}.balance{padding:10px 14px;border-radius:13px;border:1px solid #f5c96a44;background:#f5c96a10;color:var(--gold2)}.balance b{font-size:19px;margin-inline-start:5px}.reset{background:#ffffff0b;color:#d4d8e2;border:1px solid var(--line);border-radius:10px;padding:10px 12px;cursor:pointer}
main{max-width:1320px;margin:auto;padding:12px 24px 50px}
.hero{position:relative;overflow:hidden;padding:32px;border:1px solid #ffffff16;border-radius:24px;background:linear-gradient(110deg,#251722,#171a29 58%,#202034);box-shadow:0 22px 60px #0005}
.hero:after{content:"♠";position:absolute;left:5%;top:-42px;font-size:210px;color:#ffffff06;transform:rotate(-15deg)}
.kicker{font-size:12px;color:var(--gold);letter-spacing:2px}.hero h2{font-size:clamp(27px,4vw,42px);margin:11px 0}.hero p{max-width:690px;color:#c2c6d1;line-height:1.8;margin:0}.hero-stats{display:flex;gap:9px;flex-wrap:wrap;margin-top:20px}.pill{border:1px solid #ffffff1b;background:#ffffff09;color:#e8e4db;padding:8px 12px;border-radius:99px;font-size:12px}
.notice{margin:16px 0 22px;padding:11px 15px;border-radius:12px;background:#f5c96a0d;border:1px solid #f5c96a2c;color:#e8d9b6;font-size:13px}
.shell{display:grid;grid-template-columns:255px minmax(0,1fr);gap:18px;align-items:start}
.sidebar,.content{border:1px solid var(--line);border-radius:20px;background:linear-gradient(150deg,#171c2b,#10131d);box-shadow:0 16px 45px #0004}
.sidebar{padding:15px;position:sticky;top:12px}.side-title{font-size:12px;color:var(--muted);margin:6px 9px 12px}
.category{display:flex;width:100%;align-items:center;gap:10px;padding:12px 11px;margin:4px 0;border:1px solid transparent;border-radius:12px;background:transparent;color:#e8eaf0;text-align:right;cursor:pointer}
.category:hover,.category.active{background:#f5c96a11;border-color:#f5c96a40;color:var(--gold2)}
.cat-icon{font-size:20px}.cat-count{margin-inline-start:auto;color:#a9afbf;font-size:12px}
.side-foot{border-top:1px solid var(--line);margin-top:12px;padding:13px 8px 4px;color:var(--muted);font-size:12px;line-height:1.8}
.content{padding:clamp(16px,3vw,28px);min-height:610px}
.section-head{display:flex;align-items:end;justify-content:space-between;gap:16px;margin-bottom:18px}.section-head h2{margin:0;font-size:22px}.section-head p{margin:7px 0 0;color:var(--muted);font-size:13px}.search{background:#202638;color:#fff;border:1px solid #ffffff20;border-radius:10px;padding:10px 12px;width:190px;outline:none}.search:focus{border-color:#f5c96a88}
.grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px}.game-card{position:relative;min-height:160px;padding:16px;border-radius:16px;border:1px solid #ffffff12;background:linear-gradient(150deg,#202638,#171b28);transition:transform .18s,border-color .18s,background .18s;display:flex;flex-direction:column}.game-card:hover{transform:translateY(-3px);border-color:#f5c96a70;background:linear-gradient(150deg,#2b3042,#191d2b)}
.game-icon{font-size:29px}.game-card h3{font-size:15px;margin:10px 0 6px}.game-card p{color:var(--muted);font-size:12px;line-height:1.55;margin:0 0 14px;flex:1}.play-small{width:100%;border:1px solid #f5c96a44;background:#f5c96a11;color:var(--gold2);padding:9px;border-radius:9px;cursor:pointer}.play-small:hover{background:#f5c96a24}
.arena{display:none;margin-top:22px;padding:20px;border-radius:18px;border:1px solid #f5c96a50;background:radial-gradient(ellipse at 50% 0,#39202c,#151927 70%);scroll-margin-top:15px}.arena.open{display:block}.arena-head{display:flex;align-items:center;justify-content:space-between;gap:12px;border-bottom:1px solid var(--line);padding-bottom:14px}.arena-title{display:flex;align-items:center;gap:11px}.arena-title span{font-size:31px}.arena-title h3{margin:0;font-size:21px}.arena-title p{margin:5px 0 0;color:var(--muted);font-size:13px}.close{background:#ffffff0b;color:#ccd0da;border:1px solid var(--line);border-radius:9px;padding:8px 11px;cursor:pointer}
.playfield{min-height:155px;display:grid;place-items:center;text-align:center;padding:18px}.symbols{display:flex;gap:9px;justify-content:center;flex-wrap:wrap}.symbol{width:62px;height:62px;display:grid;place-items:center;border-radius:13px;background:linear-gradient(145deg,#30384d,#1d2230);border:1px solid #ffffff22;font-size:32px;box-shadow:inset 0 0 18px #0005}.symbol.spin{animation:blink .15s infinite alternate}@keyframes blink{to{transform:translateY(-4px);filter:brightness(1.5)}}
.outcome{color:var(--gold2);font-size:17px;line-height:1.65;min-height:30px}.outcome.win{color:var(--green)}.outcome.lose{color:#ffc2cb}.betbar{display:flex;justify-content:center;align-items:center;gap:10px;flex-wrap:wrap}.betbar label{font-size:13px;color:var(--muted)}.bet-select{background:#202638;color:#fff;border:1px solid #ffffff22;border-radius:9px;padding:10px 13px}.play-main{border:0;border-radius:10px;padding:11px 20px;background:linear-gradient(130deg,#ffe7a6,#d99f42);color:#25180a;font-weight:bold;cursor:pointer;box-shadow:0 6px 18px #d99f4233}.play-main:disabled{opacity:.45;cursor:not-allowed}.help{font-size:11px;color:var(--muted);text-align:center;margin-top:13px}
.empty{grid-column:1/-1;padding:32px;text-align:center;color:var(--muted)}.free-panel{display:none;width:min(760px,100%);margin:auto}.free-mode{display:none}.free-mode canvas{width:100%;height:auto;background:linear-gradient(#11182b,#25213a);border:1px solid #ffffff20;border-radius:14px;display:block;margin:8px auto 15px}.mem-grid{display:grid;grid-template-columns:repeat(4,minmax(52px,86px));justify-content:center;gap:9px;margin:12px auto 18px}.mem-card{height:70px;border:1px solid #ffffff22;border-radius:12px;background:linear-gradient(145deg,#2b3450,#161d30);color:white;font-size:30px;cursor:pointer}.mem-card.open,.mem-card.matched{background:linear-gradient(145deg,#60304b,#34203b);border-color:#f5c96a70}.bonus-note{font-size:11px;color:#49320a}
footer{text-align:center;color:#737d91;font-size:12px;padding:24px}
@media(max-width:900px){.shell{grid-template-columns:1fr}.sidebar{position:static;display:flex;overflow-x:auto;gap:6px;padding:9px}.side-title,.side-foot{display:none}.category{width:auto;min-width:max-content;margin:0}.cat-count{margin-inline-start:2px}.grid{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:560px){.topbar{padding:13px 14px}.brand h1{font-size:17px}.wallet{gap:6px;flex-wrap:wrap;justify-content:flex-end}.bonus{font-size:11px;padding:8px}.balance{font-size:12px;padding:9px}.reset{font-size:11px;padding:9px 8px}main{padding:8px 13px 32px}.hero{padding:23px 18px}.hero:after{font-size:145px;left:0}.content{padding:14px}.section-head{align-items:stretch;flex-direction:column}.search{width:100%}.grid{grid-template-columns:1fr 1fr;gap:8px}.game-card{padding:12px;min-height:155px}.game-card h3{font-size:13px}.game-card p{font-size:11px}.symbol{width:52px;height:52px;font-size:27px}.arena{padding:14px}}
</style>
</head>
<body>
<header class="topbar">
  <div class="brand"><div class="logo">😈</div><div><h1>UGLY DEVIL</h1><small>یاریگەها خاڵێن مەجاز</small></div></div>
  <div class="wallet"><button class="bonus" onclick="claimBonus()">🎁 بۆنەسێ ڕۆژانە +١٠٠</button><div class="balance">خاڵێن تە <b id="balance">500</b> ✦</div><button class="reset" onclick="resetPoints()">ڕێستکرنا خاڵان</button></div>
</header>
<main>
  <section class="hero">
    <div class="kicker">بەخێربێی بۆ یاریگەهێ</div>
    <h2>یارییەکا هەلبژێرە، بەختێ خۆ تاقی بکە</h2>
    <p>لە ناڤ سلۆتان، کارتان، چەرخ و یاریێن تاس و بەختێدا یاری بکە. یارییەکە هەلبژێرە و دگرووپا خۆدا دەست پێ بکە.</p>
    <div class="hero-stats"><span class="pill">🎮 ٣٨ یاری</span><span class="pill">🎰 ١٠ سلۆت</span><span class="pill">🃏 ٩ یارییا کارتێ</span><span class="pill">✨ خاڵێن مەجاز</span></div>
  </section>
  <div class="notice">ئەم ماڵپەڕە بۆ خۆشگوزەرانییە. پارەی ڕاستەقینە، پارەدان و گۆڕینا خاڵان بۆ پارە تێدا نینە.</div>
  <div class="shell">
    <nav class="sidebar" aria-label="گرووپێن یارییان">
      <div class="side-title">گرووپێک هەلبژێرە</div>
      <button class="category active" data-cat="all"><span class="cat-icon">✦</span> هەمی یارییان <span class="cat-count">٣٨</span></button>
      <button class="category" data-cat="slots"><span class="cat-icon">🎰</span> سلۆتان <span class="cat-count">١٠</span></button>
      <button class="category" data-cat="cards"><span class="cat-icon">🃏</span> کارتان <span class="cat-count">٩</span></button>
      <button class="category" data-cat="wheels"><span class="cat-icon">🎡</span> چەرخ <span class="cat-count">٥</span></button>
      <button class="category" data-cat="dice"><span class="cat-icon">🎲</span> تاس <span class="cat-count">٦</span></button>
      <button class="category" data-cat="luck"><span class="cat-icon">🍀</span> بەخت <span class="cat-count">٦</span></button>
      <button class="category" data-cat="free"><span class="cat-icon">🕹️</span> فری و بۆنەس <span class="cat-count">٢</span></button>
      <div class="side-foot">خاڵێن دەستپێکێ: ٥٠٠<br>خاڵێن تە ل وێبگەڕێ دپارێزرێن.</div>
    </nav>
    <section class="content">
      <div class="section-head"><div><h2 id="listTitle">هەمی یارییان</h2><p id="listSubtitle">٣٨ یاری بۆ هەلبژاردن</p></div><input id="search" class="search" type="search" placeholder="لێگەڕیان ل ناڤ یارییان..."></div>
      <div id="gameGrid" class="grid"></div>
      <section id="arena" class="arena">
        <div class="arena-head"><div class="arena-title"><span id="arenaIcon">🎮</span><div><h3 id="arenaName">یاری</h3><p id="arenaDesc"></p></div></div><button class="close" onclick="closeArena()">داخستن ✕</button></div>
        <div class="playfield"><div style="width:100%"><div id="playSymbols" class="symbols"></div><div id="outcome" class="outcome">یاری بکە بۆ دیتنا ئەنجامێ.</div><div id="freePanel" class="free-panel"><div id="runnerWrap" class="free-mode"><canvas id="runnerCanvas" width="760" height="230"></canvas><button class="play-main" id="runnerStart" onclick="startRunner()">🏃 دەست پێ بکە</button><p class="help">Space یان کلیک بکە بۆ بازدان و خۆ ژ بەربەستان بپارێزە.</p></div><div id="memoryWrap" class="free-mode"><div id="memoryGrid" class="mem-grid"></div><button class="play-main" onclick="newMemory()">🔄 یارییا نوو</button><p id="memoryStatus" class="outcome">هەڤالێن وەک ئێک بدۆزەوە!</p></div></div></div></div>
        <div class="betbar"><label for="bet">خاڵێ یاریێ:</label><select id="bet" class="bet-select"><option value="10">١٠</option><option value="25">٢٥</option><option value="50">٥٠</option></select><label id="choiceLabel" for="choice">هەلبژاردن:</label><select id="choice" class="bet-select"></select><button id="playButton" class="play-main" onclick="playCurrent()">یاری بکە</button></div>
        <div id="betHelp" class="help">خاڵ تەنێ مەجازین؛ دتوانی ژێرەکی خاڵێن یاریێ هەلبژێری.</div>
      </section>
    </section>
  </div>
</main>
<footer>UGLY DEVIL · یاریگەها مەجاز</footer>
<script>
const categories=[
 {id:"slots",title:"سلۆتان",games:[
  ["classic","🎰","سلۆتا کلاسیک","سێ وێنە بگێڕە؛ دوو یەکسان خاڵ ددەن.","slots"],
  ["devil","😈","سلۆتا دێڤڵ","پێنج خانە بگێڕە و زنجیرەیەکا وەک ئێک بدۆزەوە.","slots"],
  ["gems","💎","سلۆتا گەوهەر","سێ گەوهەر یەکسان بکە بۆ خاڵێن زۆر.","slots"],
  ["fruit","🍒","بارانا میوەیان","نیشانەی میوەیان بگێڕە؛ سێ دانەی وەک ئێک ببە.","slots"],
  ["lucky7","7️⃣","حەفتا بەختیار","حەفتا بگێڕە؛ ژمارەیا حەفتێ خاڵێن تایبەت ددەت.","slots"],
  ["cosmic","🌌","سلۆتا ئەستێران","نیشانەی ئەستێران یەکسان بکە.","slots"],
  ["treasure","🗝️","سندوقێ زێڕی","سێ کلیل بگێڕە؛ سندوق ڤەکە.","slots"],
  ["neon","⚡","سلۆتا نیۆن","ڕەنگ و نیشانەی نیۆن تێکەل بکە.","slots"],
  ["golden","🏆","سلۆتا زێڕین","نیشانەی تاج و زێڕ پێکڤە ببە.","slots"],
  ["pirate","🏴‍☠️","سلۆتا دزێ دەریایی","سندوق و گەنجی نهێنی بدۆزەوە.","slots"]
 ]},
 {id:"cards",title:"یاریێن کارتان",games:[
  ["blackjack","🂡","٢١ ـی کارت","نزیک ببەڤە ژ ٢١؛ یاریزانێ دژ ببە.","cards"],
  ["poker","♣","پوکەرێ ٥ کارتی","دەستێ باشتر ژ یاریزانێ دژ چێ بکە.","cards"],
  ["highcard","🃏","کارتی بلند","کارتێ بلندتر ببە.","cards"],
  ["baccarat","♦","باكارا","ژمارەیا کارتێ تە نزیک ببەڤە ژ ٩.","cards"],
  ["war","⚔️","شەڕێ کارتان","کارتەکەت و کارتا دژت پێکڤە ببینە.","cards"],
  ["redblack","♥","سور یان ڕەش","ڕەنگێ کارتا داهاتی پێشبینی بکە.","cards"],
  ["quick21","🂱","٢١ ـی خێرا","سێ کارت بەکاربینە و ژ ٢١ مەبەزێ.","cards"],
  ["stud","♠️","ستود پوکەر","دەستێ کارتێ خۆ ل دژ کارتێ نهێنی تاقی بکە.","cards"],
  ["threecard","🂮","پوکەرێ سێ کارتی","بە سێ کارت دەستەکێ باشتر چێ بکە.","cards"]
 ]},
 {id:"wheels",title:"یاریێن چەرخێ",games:[
  ["roulette","🎡","ڕوولێت ٣٧ ژمارە","ژمارەیەک هەلبژێرە و چەرخ بگێڕە.","wheels"],
  ["colorwheel","🔴","چەرخێ ڕەنگان","سور یان ڕەش هەلبژێرە.","wheels"],
  ["wheel12","🌈","چەرخێ ١٢ بەشان","بەشەکێ ژ چەرخێ هەلبژێرە.","wheels"],
  ["doublezero","🎯","دوو سفر","ژمارەیا چەرخێ ٠ تا ٣٧ پێشبینی بکە.","wheels"],
  ["luckywheel","🎁","چەرخێ دیاریان","چەرخ بگێڕە و دیارییا خاڵان ببە.","wheels"]
 ]},
 {id:"dice",title:"یاریێن تاسێ",games:[
  ["duel","🎲","دوئێلێ تاسێ","تاسێ تە ل یاریزانێ دژ زێدەتر بهێنە.","dice"],
  ["overunder","⬆️","سەر یان بن","پێشبینی بکە کۆی دوو تاسان زێدەتر یان کێمتر ژ ٧ بیت.","dice"],
  ["sevenroll","7️⃣","هەفت بدۆزەوە","کۆی تاسان ٧ بکە.","dice"],
  ["doubles","🎲","دوو ژمارەی وەک ئێک","دوو تاسێ وەک ئێک بهێنە.","dice"],
  ["triple","🎲","سێ تاس","سێ تاس بەرز بکە و کۆیان ببینە.","dice"],
  ["dicepoker","🎲","پوکەرێ تاسێ","دوو ژمارە یان زێدەتر وەک ئێک بهێنە.","dice"]
 ]},
 {id:"luck",title:"یاریێن بەختێ",games:[
  ["coin","🪙","سەر یان پشت","ئەنجامێ سەکێ پێشبینی بکە.","luck"],
  ["chest","🧰","سندوقێ نهێنی","سندوقەکا خێرێ ژ ٣ هەلبژێرە.","luck"],
  ["doors","🚪","دەرگەهێن نهێنی","دەرگەهەک هەلبژێرە؛ یەک ژ وان پڕە ژ خاڵان.","luck"],
  ["luckyNumber","🔮","ژمارەیا بەختیار","ژمارەیەک ل ١ تا ١٠ پێشبینی بکە.","luck"],
  ["ladder","🪜","پلەیێن بەختێ","پێشبینی بکە نیشانە دێ بلند یان نزم بیت.","luck"],
  ["crystal","✨","کریستالا نهێنی","کریستالێ نهێنی هەلبژێرە و ئەنجام ببینە.","luck"]
 ]},
 {id:"free",title:"یاریێن فری",games:[
  ["freeRun","🏃","دێڤڵ رانەر","بەربەستان ببەزێ و خاڵێ خۆیی کۆڤە بکە.","free"],
  ["memory","🧠","یارییا بیرڤەری","کارتێن وەک ئێک بدۆزەوە؛ بەلامبەر و فری.","free"]
 ]}
];
const categoryNames={all:"هەمی یارییان",slots:"سلۆتان",cards:"یاریێن کارتان",wheels:"یاریێن چەرخێ",dice:"یاریێن تاسێ",luck:"یاریێن بەختێ",free:"یاریێن فری و بۆنەس"};
const allGames=categories.flatMap(c=>c.games.map(g=>({id:g[0],icon:g[1],name:g[2],desc:g[3],cat:g[4]})));
let activeCategory="all", currentGame=null;const savedPoints=localStorage.getItem("uglyDevilPoints")||localStorage.getItem("shawiBalance");let balance=savedPoints===null?500:Number(savedPoints);
if(!Number.isFinite(balance)||balance<0)balance=500;
const $=id=>document.getElementById(id);
const arabicDigits=n=>String(n).replace(/[0-9]/g,d=>"٠١٢٣٤٥٦٧٨٩"[Number(d)]);
function showBalance(){$("balance").textContent=arabicDigits(balance);localStorage.setItem("uglyDevilPoints",balance);}
function resetPoints(){balance=500;showBalance();if(currentGame)setOutcome("خاڵەکان گەڕانەوە بۆ ٥٠٠.");}
function claimBonus(){const today=new Date().toISOString().slice(0,10);if(localStorage.getItem("uglyBonusDate")===today){alert("بۆنەسێ ئەڤڕۆ وەرگرتی؛ سبەی دووبارە وەرگرە.");return;}balance+=100;localStorage.setItem("uglyBonusDate",today);showBalance();alert("🎁 بۆنەسێ ١٠٠ خاڵی وەرگرت!");}
function filteredGames(){const q=$("search").value.trim().toLowerCase();return allGames.filter(g=>(activeCategory==="all"||g.cat===activeCategory)&&(!q||(g.name+" "+g.desc).toLowerCase().includes(q)));}
function renderGames(){const games=filteredGames();$("listTitle").textContent=categoryNames[activeCategory];$("listSubtitle").textContent=arabicDigits(games.length)+" یاری بۆ هەلبژاردن";$("gameGrid").innerHTML=games.length?games.map(g=>'<article class="game-card"><div class="game-icon">'+g.icon+'</div><h3>'+g.name+'</h3><p>'+g.desc+'</p><button class="play-small" data-game="'+g.id+'">یاری بکە ←</button></article>').join(""):'<div class="empty">هیچ یارییەک نەدۆزرایەوە.</div>';document.querySelectorAll(".play-small").forEach(b=>b.addEventListener("click",()=>openGame(b.dataset.game)));}document.querySelectorAll(".category").forEach(b=>b.addEventListener("click",()=>{document.querySelectorAll(".category").forEach(x=>x.classList.remove("active"));b.classList.add("active");activeCategory=b.dataset.cat;renderGames();}));
$("search").addEventListener("input",renderGames);
function openGame(id){currentGame=allGames.find(g=>g.id===id);$("arena").classList.add("open");$("arenaIcon").textContent=currentGame.icon;$("arenaName").textContent=currentGame.name;$("arenaDesc").textContent=currentGame.desc;$("playSymbols").innerHTML="";setOutcome("یاری بکە بۆ دیتنا ئەنجامێ.");const free=currentGame.cat==="free";$("freePanel").style.display=free?"block":"none";document.querySelector(".betbar").style.display=free?"none":"flex";$("betHelp").style.display=free?"none":"block";$("playSymbols").style.display=free?"none":"flex";$("outcome").style.display=free?"none":"block";$("runnerWrap").style.display=id==="freeRun"?"block":"none";$("memoryWrap").style.display=id==="memory"?"block":"none";if(id==="freeRun")drawRunnerIdle();if(id==="memory")newMemory();setChoiceOptions();$("arena").scrollIntoView({behavior:"smooth",block:"nearest"});}
function closeArena(){$("arena").classList.remove("open");runActive=false;cancelAnimationFrame(runFrame);currentGame=null;}
function setOutcome(text,kind=""){$("outcome").textContent=text;$("outcome").className="outcome "+kind;}
function setChoiceOptions(){const config={roulette:["0","1","2","3","4","5","6","7","8","9","10","11","12","13","14","15","16","17","18","19","20","21","22","23","24","25","26","27","28","29","30","31","32","33","34","35","36"],doublezero:["0","1","2","3","4","5","6","7","8","9","10","11","12","13","14","15","16","17","18","19","20","21","22","23","24","25","26","27","28","29","30","31","32","33","34","35","36","37"],colorwheel:["سور","ڕەش"],redblack:["سور","ڕەش"],coin:["سەر","پشت"],overunder:["زێدەتر ژ ٧","کێمتر ژ ٧"],ladder:["بلند","نزم"],luckyNumber:["١","٢","٣","٤","٥","٦","٧","٨","٩","١٠"],wheel12:["١","٢","٣","٤","٥","٦","٧","٨","٩","١٠","١١","١٢"],doors:["١","٢","٣"],chest:["١","٢","٣"],crystal:["١","٢","٣"]};const opts=config[currentGame.id];$("choice").innerHTML=(opts||["خۆکار"]).map((v,i)=>'<option value="'+(opts?i:"auto")+'">'+v+'</option>').join("");$("choiceLabel").style.display=opts?"inline":"none";$("choice").style.display=opts?"inline":"none";}
function symbols(items,spin=false){$("playSymbols").innerHTML=items.map(x=>'<span class="symbol '+(spin?"spin":"")+'">'+x+'</span>').join("");}
function rand(n){return Math.floor(Math.random()*n);}
function randomSymbols(pool,n){return Array.from({length:n},()=>pool[rand(pool.length)]);}
function playCurrent(){if(!currentGame)return;const bet=Number($("bet").value);if(balance<bet){setOutcome("خاڵێن تە بۆ ئەڤ یارییێ ناکەڤن.","lose");return;}$("playButton").disabled=true;setOutcome("یاری دچێت...");const g=currentGame;symbols(["✨","🎲","🃏"],true);setTimeout(()=>{const result=resolveGame(g.id,Number($("choice").value),bet);symbols(result.icons||[g.icon]);if(result.win){balance+=result.delta;setOutcome(result.text+"  +"+arabicDigits(result.delta)+" خاڵ","win");}else if(result.tie){setOutcome(result.text,"");}else{balance=Math.max(0,balance-bet);setOutcome(result.text+"  −"+arabicDigits(bet)+" خاڵ","lose");}showBalance();$("playButton").disabled=false;},650);}
function resolveGame(id,pick,bet){
 const pool=["🍒","🍋","⭐","🔔","💎","7️⃣","😈","🍀","🗝️"];
 if(["classic","devil","gems","fruit","lucky7","cosmic","treasure","neon","golden","pirate"].includes(id)){const n=id==="devil"||id==="cosmic"?5:3,a=randomSymbols(pool,n),counts={};a.forEach(x=>counts[x]=(counts[x]||0)+1);const m=Math.max(...Object.values(counts));let mult=m>=n?(id==="treasure"?10:8):m===2?2:0;if(id==="lucky7"&&a.includes("7️⃣"))mult=Math.max(mult,4);return {icons:a,win:mult>0,delta:bet*mult,text:mult?"نیشانەکان پێکڤە هاتن؛ برد!":"نیشانەکان جیاواز بوون."};}
 if(["roulette","doublezero","wheel12","colorwheel","luckywheel"].includes(id)){let n=id==="doublezero"?rand(38):id==="wheel12"?1+rand(12):rand(37),color=n%2?"سوور":"ڕەش";if(id==="luckywheel"){n=1+rand(12);const win=n>=9;return {icons:["🎡",arabicDigits(n),"✨"],win,delta:bet*(n===12?8:n>=9?3:0),text:win?"چەرخ دیاریا خاڵی دایە؛ تە بردی!":"چەرخ خاڵی دیاری نەدا."};}let win=id==="roulette"||id==="doublezero"?n===pick:id==="wheel12"?n===pick+1:color===(pick===0?"سور":"ڕەش");return {icons:["🎡",arabicDigits(n),color==="سوور"?"🔴":"⚫"],win,delta:win?bet*(id==="wheel12"?10:id==="colorwheel"?2:35):0,text:"ئەنجام: "+arabicDigits(n)+" — "+color+(win?"؛ پێشبینییا تە ڕاست بوو!":"؛ پێشبینییا تە نەهات.")};}
 if(["duel","overunder","sevenroll","doubles","triple","dicepoker"].includes(id)){const a=1+rand(6),b=1+rand(6),c=1+rand(6),sum=a+b;let win=false,tie=false,text="",icons=["⚀⚁⚂⚃⚄⚅"[a-1],"⚀⚁⚂⚃⚄⚅"[b-1]];if(id==="duel"){win=a>b;tie=a===b;text="تاسێ تە "+arabicDigits(a)+" و تاسێ دژ "+arabicDigits(b)+ (win?"؛ تە بردی.":tie?"؛ یەکسان بوون.":"؛ یاریزانێ دژ برد.");}if(id==="overunder"){win=(pick===0&&sum>7)||(pick===1&&sum<7);text="کۆما تاسان "+arabicDigits(sum)+" بوو؛ "+(win?"پێشبینییا تە ڕاست بوو.":"پێشبینییا تە نەهات.");}if(id==="sevenroll"){win=sum===7;text="کۆما تاسان "+arabicDigits(sum)+" بوو؛ "+(win?"هەفت هات!":"هەفت نەهات.");}if(id==="doubles"){win=a===b;text="تاسان "+arabicDigits(a)+" و "+arabicDigits(b)+"؛ "+(win?"دوو ژمارە وەک ئێک هاتن!":"ژمارەکان جیاواز بوون.");}if(id==="triple"){icons.push("⚀⚁⚂⚃⚄⚅"[c-1]);win=a===b&&b===c;text="کۆما سێ تاسان "+arabicDigits(a+b+c)+" بوو؛ "+(win?"سێ تاس وەک ئێک هاتن!":"ئەنجامێ تاسێ.");}if(id==="dicepoker"){icons.push("⚀⚁⚂⚃⚄⚅"[c-1]);win=a===b||b===c||a===c;text="تاسان "+arabicDigits(a)+"، "+arabicDigits(b)+"، "+arabicDigits(c)+"؛ "+(win?"ژمارەی دووبارە هات!":"دووبارە نەهات.");}return {icons,win,tie,delta:win?bet*(id==="sevenroll"?4:2):0,text};}
 if(["blackjack","poker","highcard","baccarat","war","redblack","quick21","stud","threecard"].includes(id)){let p=rand(13)+1,d=rand(13)+1,pt=p,dt=d,tie=false,win=false,text="",icons=["🂠","🂠"];if(id==="blackjack"||id==="quick21"){p=rand(11)+10;d=rand(11)+10;pt=p;dt=d;win=pt<=21&&(dt>21||pt>dt);tie=pt===dt;text="کارتێ تە "+arabicDigits(pt)+"؛ کارتێ دژ "+arabicDigits(dt)+".";icons=[pt>20?"🂡":"🂫",dt>20?"🂱":"🂭"];}else if(id==="poker"||id==="stud"||id==="threecard"){p=rand(9)+1;d=rand(9)+1;win=p>d;tie=p===d;text="دەستێ تە "+arabicDigits(p)+"؛ دەستێ دژ "+arabicDigits(d)+".";icons=["♠"+arabicDigits(p),"♥"+arabicDigits(d)];}else if(id==="baccarat"){p=(p+rand(9))%10;d=(d+rand(9))%10;win=p>d;tie=p===d;text="ژمارەیا تە "+arabicDigits(p)+"؛ ژمارەیا دژ "+arabicDigits(d)+".";icons=["♦"+arabicDigits(p),"♣"+arabicDigits(d)];}else if(id==="redblack"){const color=rand(2)?"سور":"ڕەش";win=(pick===0&&color==="سور")||(pick===1&&color==="ڕەش");text="کارتی دەرکەفتی "+color+" بوو." ;icons=[color==="سور"?"♥":"♠"];}else{win=p>d;tie=p===d;text="کارتێ تە "+arabicDigits(p)+"؛ کارتێ دژ "+arabicDigits(d)+".";icons=["🃏"+arabicDigits(p),"🂠"+arabicDigits(d)];}return {icons,win,tie,delta:win?bet*2:0,text};}
 if(id==="coin"){const face=rand(2)?"سەر":"پشت",win=(pick===0&&face==="سەر")||(pick===1&&face==="پشت");return {icons:[face==="سەر"?"🌕":"🌑"],win,delta:bet*2,text:"سەکە هاتە "+face+"."};}
 if(["chest","doors","crystal"].includes(id)){const prize=rand(3),win=pick===prize;return {icons:[id==="chest"?"🧰":id==="doors"?"🚪":"✨",arabicDigits(pick+1)],win,delta:bet*3,text:win?"هەلبژاردنا تە دیاریا خاڵی هەبوو!":"ئەو هەلبژاردنە خاڵی تێدا نەبوو."};}
 if(id==="luckyNumber"){const n=1+rand(10),win=n===pick+1;return {icons:["🔮",arabicDigits(n)],win,delta:bet*8,text:"ژمارەیا نهێنی "+arabicDigits(n)+" بوو؛ "+(win?"تە دروست پێشبینی کر!":"پێشبینییا تە نەهات.")};}
 if(id==="ladder"){const up=rand(2)===0,win=(pick===0&&up)||(pick===1&&!up);return {icons:[up?"⬆️":"⬇️"],win,delta:bet*2,text:"نیشانە "+(up?"بلند":"نزم")+" چوو."};}
 return {icons:["✨"],win:false,delta:0,text:"دووبارە تاقی بکەوە."};
}
function newMemory(){const faces=["🍒","⭐","🍋","💎","🔔","7️⃣"],cards=[...faces,...faces].sort(()=>Math.random()-.5);let first=null,locked=false,matched=0,moves=0;$("memoryStatus").textContent="هەڤالێن وەک ئێک بدۆزەوە!";$("memoryGrid").innerHTML=cards.map((v,i)=>'<button class="mem-card" data-i="'+i+'" data-face="'+v+'">?</button>').join("");document.querySelectorAll(".mem-card").forEach(btn=>btn.addEventListener("click",()=>{if(locked||btn.classList.contains("matched")||btn.classList.contains("open"))return;btn.textContent=btn.dataset.face;btn.classList.add("open");if(first===null){first=btn;return;}moves++;if(first.dataset.face===btn.dataset.face){first.classList.add("matched");btn.classList.add("matched");first=null;matched+=2;if(matched===cards.length)$("memoryStatus").textContent="🎉 تە برد! "+arabicDigits(moves)+" جار کارت ڤەکرن.";}else{locked=true;const previous=first;first=null;setTimeout(()=>{previous.textContent="?";btn.textContent="?";previous.classList.remove("open");btn.classList.remove("open");locked=false;},650);}}));}
let runFrame=0,runActive=false,runScore=0,playerY=0,playerV=0,obstacleX=760,lastRun=0;
function drawRunnerIdle(){const c=$("runnerCanvas"),ctx=c.getContext("2d");ctx.clearRect(0,0,c.width,c.height);ctx.fillStyle="#11182b";ctx.fillRect(0,0,c.width,c.height);ctx.fillStyle="#7d3155";ctx.fillRect(0,190,c.width,40);ctx.fillStyle="#f5c96a";ctx.fillRect(0,188,c.width,3);ctx.font="40px Arial";ctx.fillText("😈",65,183);ctx.fillStyle="#aeb8d2";ctx.font="16px Arial";ctx.fillText("دەست پێ بکە؛ Space یان کلیک بۆ بازدان",225,75);ctx.fillStyle="#ff5579";ctx.fillRect(560,160,25,28);}
function startRunner(){if(runActive)return;runActive=true;runScore=0;playerY=0;playerV=0;obstacleX=760;lastRun=0;$("runnerStart").textContent="🏃 یاری دچێت...";function frame(time){if(!runActive)return;const c=$("runnerCanvas"),ctx=c.getContext("2d");if(!lastRun)lastRun=time;const dt=Math.min((time-lastRun)/16,2);lastRun=time;obstacleX-=5*dt;if(obstacleX< -30){obstacleX=760;runScore++;}playerV-=.8*dt;playerY=Math.max(0,playerY+playerV*dt);if(playerY===0)playerV=0;ctx.clearRect(0,0,c.width,c.height);ctx.fillStyle="#11182b";ctx.fillRect(0,0,c.width,c.height);ctx.fillStyle="#7d3155";ctx.fillRect(0,190,c.width,40);ctx.fillStyle="#f5c96a";ctx.fillRect(0,188,c.width,3);ctx.font="40px Arial";ctx.fillText("😈",65,183-playerY);ctx.fillStyle="#ff5579";ctx.fillRect(obstacleX,160,25,28);ctx.fillStyle="#ffe7ae";ctx.font="bold 17px Arial";ctx.fillText("خاڵ: "+arabicDigits(runScore),620,32);if(obstacleX<100&&obstacleX>65&&playerY<24){runActive=false;$("runnerStart").textContent="🔄 دووبارە یاری بکە";$("memoryStatus").textContent="";$("outcome").textContent="یاری تەواو بوو؛ "+arabicDigits(runScore)+" بەربەستت بەزاند!";$("outcome").style.display="block";return;}runFrame=requestAnimationFrame(frame);}runFrame=requestAnimationFrame(frame);}
function runnerJump(e){if(e&&e.type==="keydown"&&e.code!=="Space"&&e.code!=="ArrowUp")return;if(e&&e.type==="keydown")e.preventDefault();if(runActive&&playerY===0){playerV=12;}}
document.addEventListener("keydown",runnerJump);$("runnerCanvas").addEventListener("click",runnerJump);
renderGames();showBalance();
</script>
</body>
</html>
    """

if __name__ == "__main__":
    app.run()






