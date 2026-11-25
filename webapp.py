<!DOCTYPE html>
<html lang="ru">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1, maximum-scale=1, user-scalable=no">
<meta name="theme-color" content="#09090d">

<title>JAKONI UP</title>

<script src="https://telegram.org/js/telegram-web-app.js"></script>

<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&display=swap');

:root {
    --bg:#08080c;
    --panel:#111117;
    --panel2:#171720;
    --border:rgba(255,255,255,.08);
    --red:#ff174d;
    --red2:#ff1744;
    --purple:#b12cff;
    --blue:#4b8cff;
    --green:#35e69a;
    --text:#ffffff;
    --muted:#858594;
    --gold:#ffc45c;
}

* {
    box-sizing:border-box;
    -webkit-tap-highlight-color:transparent;
}

html {
    scroll-behavior:smooth;
}

body {
    margin:0;
    background:
        radial-gradient(ellipse at 50% -15%,rgba(255,40,85,.15),transparent 45%),
        radial-gradient(ellipse at 100% 40%,rgba(110,65,255,.09),transparent 35%),
        var(--bg);
    color:var(--text);
    font-family:Inter,Arial,sans-serif;
    min-height:100vh;
    overflow-x:hidden;
}

button,input {
    font-family:inherit;
}

button {
    cursor:pointer;
    border:none;
}

#app {
    width:100%;
    max-width:600px;
    margin:auto;
    min-height:100vh;
    padding-bottom:112px;
}

/* HEADER */

.header {
    display:flex;
    align-items:center;
    justify-content:space-between;
    padding:17px 17px 12px;
}

.logo {
    font-size:23px;
    font-weight:900;
    letter-spacing:-1.5px;
    font-style:italic;
}

.logo span {
    color:var(--red);
    text-shadow:0 0 18px rgba(255,49,88,.6);
}

.header-right {
    display:flex;
    align-items:center;
    gap:6px;
}

.online-pill {
    background:rgba(53,230,154,.09);
    border:1px solid rgba(53,230,154,.2);
    color:var(--green);
    padding:7px 10px;
    border-radius:20px;
    font-size:10px;
    font-weight:800;
}

.online-dot {
    display:inline-block;
    width:6px;
    height:6px;
    background:var(--green);
    border-radius:50%;
    margin-right:5px;
    box-shadow:0 0 9px var(--green);
    animation:pulse 1.5s infinite;
}

.avatar {
    width:34px;
    height:34px;
    border-radius:11px;
    background:linear-gradient(135deg,var(--red),var(--purple));
    display:flex;
    align-items:center;
    justify-content:center;
    font-size:15px;
    font-weight:900;
}

/* COMMON */

.page {
    display:none;
    padding:5px 15px 25px;
    animation:pageIn .25s ease;
}

.page.active {
    display:block;
}

@keyframes pageIn {
    from {opacity:0;transform:translateY(8px)}
    to {opacity:1;transform:translateY(0)}
}

.section-title {
    font-size:19px;
    font-weight:900;
    letter-spacing:-.5px;
    margin:22px 0 13px;
}

.section-subtitle {
    color:var(--muted);
    font-size:11px;
    margin-top:-7px;
    margin-bottom:14px;
}

.muted {
    color:var(--muted);
}

.panel {
    background:linear-gradient(145deg,#171720,#101016);
    border:1px solid var(--border);
    border-radius:17px;
}

.primary-btn {
    width:100%;
    padding:15px;
    border-radius:12px;
    color:white;
    font-size:13px;
    font-weight:900;
    letter-spacing:.3px;
    background:linear-gradient(100deg,#ff3158,#a52cff);
    box-shadow:0 6px 25px rgba(255,49,88,.2);
    transition:.2s;
}

.primary-btn:active {
    transform:scale(.97);
}

.primary-btn:disabled {
    opacity:.45;
}

.secondary-btn {
    background:#242431;
    color:white;
    border:1px solid var(--border);
    border-radius:11px;
    padding:12px;
    font-size:12px;
    font-weight:800;
}

.small-label {
    font-size:9px;
    color:var(--muted);
    text-transform:uppercase;
    letter-spacing:1px;
    font-weight:800;
}

/* BALANCE */

.balance-card {
    position:relative;
    overflow:hidden;
    padding:21px;
    border-radius:20px;
    background:
        radial-gradient(circle at 90% 10%,rgba(255,49,88,.32),transparent 45%),
        linear-gradient(135deg,#21121c,#171322 55%,#15101f);
    border:1px solid rgba(255,49,88,.3);
    box-shadow:0 12px 35px rgba(0,0,0,.3);
}

.balance-card:after {
    content:"J";
    position:absolute;
    right:10px;
    top:-25px;
    font-size:150px;
    font-weight:900;
    font-style:italic;
    color:rgba(255,255,255,.035);
    pointer-events:none;
}

.balance-top {
    display:flex;
    justify-content:space-between;
    align-items:center;
}

.balance-title {
    font-size:10px;
    color:#c2b4c3;
    font-weight:800;
    letter-spacing:1px;
}

.balance-value {
    font-size:35px;
    font-weight:900;
    margin-top:12px;
    letter-spacing:-1.5px;
    text-shadow:0 0 22px rgba(255,23,77,.35);
}

.balance-value span {
    font-size:15px;
    color:var(--red);
}

.balance-bottom {
    display:flex;
    gap:10px;
    margin-top:19px;
}

.balance-stat {
    background:rgba(255,255,255,.055);
    padding:10px;
    border-radius:10px;
    flex:1;
}

.balance-stat b {
    display:block;
    font-size:13px;
    margin-top:4px;
}

.balance-stat small {
    font-size:9px;
    color:var(--muted);
}

/* LIVE */

.live-head {
    display:flex;
    align-items:center;
    justify-content:space-between;
}

.live-title {
    font-weight:900;
    font-size:14px;
}

.live-badge {
    color:var(--red);
    font-size:9px;
    font-weight:900;
    letter-spacing:1px;
}

.live-feed {
    display:flex;
    gap:9px;
    overflow-x:auto;
    padding:5px 0 12px;
    scrollbar-width:none;
}

.live-feed::-webkit-scrollbar {
    display:none;
}

.live-item {
    flex:0 0 100px;
    height:115px;
    background:#15151e;
    border:1px solid var(--border);
    border-radius:12px;
    padding:8px;
    text-align:center;
    animation:feedIn .3s ease;
}

.live-item img {
    width:58px;
    height:55px;
    object-fit:contain;
}

.live-item b {
    display:block;
    font-size:9px;
    white-space:nowrap;
    overflow:hidden;
    text-overflow:ellipsis;
    margin-top:5px;
}

.live-item small {
    display:block;
    color:var(--green);
    font-size:9px;
    margin-top:4px;
}

@keyframes feedIn {
    from {opacity:0;transform:translateX(15px)}
    to {opacity:1;transform:translateX(0)}
}

/* HERO */

.hero {
    margin-top:17px;
    padding:20px;
    border-radius:18px;
    position:relative;
    overflow:hidden;
    background:
        linear-gradient(110deg,rgba(255,49,88,.17),rgba(120,60,255,.1)),
        #13121b;
    border:1px solid rgba(255,49,88,.22);
}

.hero:after {
    content:"⚡";
    position:absolute;
    right:17px;
    top:10px;
    font-size:65px;
    opacity:.18;
    transform:rotate(-15deg);
}

.hero h2 {
    font-size:21px;
    line-height:1.15;
    font-weight:900;
    margin:0 0 8px;
    max-width:75%;
}

.hero h2 span {
    color:var(--red);
}

.hero p {
    font-size:10px;
    color:#aaa;
    margin:0;
}

/* CASES */

.case-grid {
    display:grid;
    grid-template-columns:repeat(2,minmax(0,1fr));
    gap:11px;
}

.case-card {
    min-width:0;
    position:relative;
    overflow:hidden;
    padding:13px;
    min-height:180px;
    border-radius:16px;
    background:linear-gradient(145deg,#1a1923,#101016);
    border:1px solid var(--border);
    transition:.2s;
}

.case-card:active {
    transform:scale(.97);
}
.admin-task-list { display:flex; flex-direction:column; gap:8px; margin-top:8px; }
.admin-task-row { display:flex; align-items:center; justify-content:space-between; gap:8px; padding:9px; border:1px solid var(--border); border-radius:12px; background:#111017; }
.admin-task-row small { color:var(--muted); display:block; margin-top:3px; }
.admin-task-actions { display:flex; gap:6px; flex-shrink:0; }
.admin-task-actions button { border:1px solid var(--border); background:#24222d; color:#fff; border-radius:9px; padding:7px 9px; font-size:9px; font-weight:800; }
#broadcastText,#broadcastButtons { width:100%; min-height:90px; resize:vertical; background:#0d0c14; color:#fff; border:1px solid rgba(255,255,255,.12); border-radius:11px; padding:11px; font:12px/1.5 Inter,Arial,sans-serif; }
#broadcastMedia { width:100%; padding:10px; background:#0d0c14; color:#ddd; border:1px solid var(--border); border-radius:11px; }
.broadcast-progress { height:6px; background:#302637; border-radius:10px; overflow:hidden; margin-top:7px; }
.broadcast-progress span { display:block; height:100%; background:linear-gradient(90deg,var(--red),var(--purple)); box-shadow:0 0 12px var(--red); }
.promo-open-box { margin:10px 0; padding:10px; border:1px solid rgba(255,45,115,.4); border-radius:14px; background:rgba(255,45,115,.06); }

.case-art {
    height:105px;
    display:flex;
    align-items:center;
    justify-content:center;
    font-size:53px;
    filter:drop-shadow(0 7px 15px rgba(255,49,88,.2));
}
.case-art img {
    width:112px;
    height:104px;
    object-fit:contain;
    filter:drop-shadow(0 8px 18px rgba(255,49,88,.24));
}
.promo-case-card {
    border-color:rgba(255,45,115,.65);
    background:linear-gradient(145deg,#241421,#111016);
}

.case-card h3 {
    font-size:11px;
    font-weight:900;
    margin:8px 0 5px;
}

.case-price {
    color:var(--gold);
    font-size:11px;
    font-weight:900;
}

.case-tag {
    position:absolute;
    right:9px;
    top:9px;
    font-size:8px;
    color:var(--red);
    font-weight:900;
}

/* MULTI OPEN */
.open-count { margin:12px 0 10px; padding:10px 12px; border:1px solid var(--border); border-radius:14px; background:linear-gradient(145deg,#171720,#101016); }
.open-count-buttons { display:flex; gap:7px; margin-top:7px; }
.open-count-btn { flex:1; border:1px solid var(--border); background:#22212b; color:#aaa; border-radius:10px; padding:10px; font-weight:900; }
.open-count-btn.active { color:#fff; border-color:var(--red); background:linear-gradient(100deg,rgba(255,49,88,.25),rgba(165,44,255,.25)); box-shadow:0 0 16px rgba(255,49,88,.16); }
.open-total { text-align:center; margin-top:7px; font-size:9px; color:var(--muted); }
.roulette-glow { position:absolute; inset:15% 35%; background:radial-gradient(circle,rgba(255,49,88,.35),transparent 70%); filter:blur(18px); pointer-events:none; }
.result-batch { grid-template-columns:repeat(2,minmax(0,1fr)); gap:8px; max-height:330px; overflow:auto; }
.result-batch-card { background:#171720; border:1px solid var(--border); border-radius:12px; padding:8px; text-align:center; }
.result-batch-card img { width:100%; height:80px; object-fit:contain; }
.result-batch-card b { display:block; font-size:8px; line-height:1.3; margin-top:4px; }
.result-batch-card span { display:block; color:var(--gold); font-size:9px; margin-top:4px; }

/* CASE PAGE */

.back-row {
    display:flex;
    align-items:center;
    gap:10px;
    margin:8px 0 18px;
}

.back-btn {
    background:#1c1b25;
    color:white;
    border:1px solid var(--border);
    width:35px;
    height:35px;
    border-radius:10px;
    font-size:17px;
}

.case-heading {
    font-size:19px;
    font-weight:900;
}

.case-info {
    color:var(--muted);
    font-size:10px;
}

.roulette-box {
    position:relative;
    overflow:hidden;
    height:140px;
    border-radius:16px;
    background:
        radial-gradient(ellipse at center,rgba(130,75,255,.15),transparent 65%),
        #111119;
    border:1px solid rgba(135,87,255,.3);
    margin:18px 0;
}

.roulette-pointer {
    position:absolute;
    z-index:5;
    left:50%;
    top:0;
    bottom:0;
    width:2px;
    background:var(--red);
    box-shadow:0 0 12px var(--red);
}

.roulette-pointer:before {
    content:"▼";
    position:absolute;
    top:0;
    left:-6px;
    color:var(--red);
    font-size:12px;
}

.roulette-track {
    height:100%;
    display:flex;
    align-items:center;
    gap:9px;
    padding:0 50%;
    width:max-content;
    transform:translateX(0);
}

.roulette-card {
    flex:0 0 105px;
    width:105px;
    height:105px;
    border-radius:12px;
    border:1px solid var(--border);
    background:#1b1b27;
    display:flex;
    flex-direction:column;
    justify-content:center;
    align-items:center;
    padding:7px;
}

.roulette-card img {
    width:65px;
    height:60px;
    object-fit:contain;
}

.roulette-card small {
    font-size:8px;
    color:#ccc;
    text-align:center;
    margin-top:5px;
}

.roulette-card.winner {
    border-color:var(--gold);
    box-shadow:0 0 25px rgba(255,196,92,.4);
}

.item-grid {
    display:grid;
    grid-template-columns:repeat(3,minmax(0,1fr));
    gap:8px;
}

.item-card {
    min-width:0;
    padding:9px 6px;
    background:#15151e;
    border:1px solid var(--border);
    border-radius:12px;
    text-align:center;
}

.item-card img {
    width:100%;
    height:62px;
    object-fit:contain;
}

.item-card b {
    display:block;
    font-size:8px;
    line-height:1.3;
    margin-top:4px;
    overflow-wrap:anywhere;
}

.item-card small {
    color:var(--gold);
    font-size:9px;
    display:block;
    margin-top:5px;
}

.skin-image-fallback {
    height:60px; width:100%; display:flex; flex-direction:column;
    align-items:center; justify-content:center; gap:3px;
    border-radius:8px; background:radial-gradient(circle at 50% 35%,#343047,#171720 72%);
    color:#b9a8ff; overflow:hidden;
}
.skin-image-fallback span {font-size:16px;font-weight:900;letter-spacing:2px}
.skin-image-fallback small {max-width:95%;font-size:8px;color:#aaa;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}

/* Единый компонент изображения предмета для кейсов, рулетки, ленты, апгрейда и инвентаря */
.skin-visual {
    display:flex;
    align-items:center;
    justify-content:center;
    width:100%;
    min-width:0;
    min-height:0;
    overflow:hidden;
    border-radius:9px;
    background:radial-gradient(ellipse at 50% 55%,rgba(132,91,255,.13),rgba(20,19,29,0) 72%);
}
.skin-visual img.skin-image {
    display:block;
    width:100%;
    height:100%;
    max-width:100%;
    object-fit:contain;
    opacity:0;
    transform:translateY(5px) scale(.96);
    filter:drop-shadow(0 0 9px rgba(137,100,255,.22));
    transition:opacity .38s ease,transform .38s ease,filter .38s ease;
}
.skin-visual img.skin-image.is-loaded {
    opacity:1;
    transform:translateY(0) scale(1);
    filter:drop-shadow(0 0 11px rgba(137,100,255,.3));
}
.skin-visual .skin-image-fallback {width:100%;height:100%;min-height:55px;}
.item-card .skin-visual {height:100px;margin-bottom:3px;}
.roulette-card .skin-visual {width:100%;height:72px;}
.live-item .skin-visual {height:58px;}
.inventory-card .skin-visual {width:82px;height:76px;flex:0 0 82px;}
.upgrade-item .skin-visual {height:74px;margin-bottom:4px;}
.result-batch-card .skin-visual {height:96px;}
.case-art .skin-visual {height:112px;}
.result-single-visual {width:100%;height:145px;margin:0 auto 8px;}
#resultImage {width:150px;height:135px;object-fit:contain;filter:drop-shadow(0 0 15px rgba(137,100,255,.3));}
@media (prefers-reduced-motion:reduce) {
    .skin-visual img.skin-image {transition:none;transform:none;}
}

/* UPGRADE */

.upgrade-banner {
    padding:17px;
    background:
        radial-gradient(circle at 100% 0,rgba(135,87,255,.25),transparent 55%),
        #171521;
    border:1px solid rgba(135,87,255,.25);
    border-radius:16px;
    margin-bottom:15px;
}

.upgrade-banner h2 {
    margin:0;
    font-size:19px;
    font-weight:900;
}

.upgrade-banner p {
    color:var(--muted);
    font-size:10px;
    margin-bottom:0;
}

.upgrade-layout {
    display:grid;
    grid-template-columns:1fr 1fr;
    gap:9px;
}

.upgrade-panel {
    min-width:0;
    background:#111119;
    border:1px solid var(--border);
    border-radius:13px;
    padding:9px;
}

.upgrade-panel-title {
    font-size:10px;
    font-weight:900;
    margin-bottom:9px;
}

.upgrade-list {
    display:grid;
    grid-template-columns:repeat(2,minmax(0,1fr));
    gap:7px;
    max-height:330px;
    overflow-y:auto;
    scrollbar-width:thin;
    scrollbar-color:#45404e transparent;
}

.upgrade-item {
    min-width:0;
    background:#1a1a25;
    border:1px solid transparent;
    border-radius:9px;
    padding:6px 4px;
    text-align:center;
}

.upgrade-item.selected {
    border-color:var(--red);
    background:rgba(255,49,88,.1);
    box-shadow:0 0 12px rgba(255,49,88,.12);
}

.upgrade-item img {
    width:100%;
    height:55px;
    object-fit:contain;
}

.upgrade-item b {
    display:block;
    font-size:8px;
    line-height:1.3;
    height:22px;
    overflow:hidden;
}

.upgrade-item small {
    font-size:9px;
    color:var(--gold);
    display:block;
    margin-top:4px;
}

.upgrade-chance {
    margin:14px 0;
    padding:15px;
    background:#15151e;
    border:1px solid var(--border);
    border-radius:13px;
    text-align:center;
}

.chance-number {
    font-size:29px;
    font-weight:900;
    color:var(--green);
}

.chance-bar {
    height:7px;
    border-radius:10px;
    background:#30303b;
    margin-top:10px;
    overflow:hidden;
}

.chance-fill {
    height:100%;
    width:0;
    background:linear-gradient(90deg,var(--red),var(--green));
    border-radius:10px;
    transition:.4s;
}

.upgrade-wheel-wrap {display:flex;justify-content:center;align-items:center;margin:12px auto 18px;padding:5px}
.upgrade-wheel {--chance-angle:0deg;position:relative;width:min(76vw,270px);height:min(76vw,270px);border-radius:50%;background:conic-gradient(from 0deg,#2b2637 0deg 360deg);border:8px solid #292333;box-shadow:0 0 0 2px rgba(177,44,255,.45),0 0 30px rgba(135,87,255,.28),inset 0 0 22px #050509}
.wheel-success-zone {position:absolute;inset:0;border-radius:50%;background:conic-gradient(from 0deg,rgba(53,230,154,.9) 0deg var(--chance-angle),rgba(255,255,255,.035) var(--chance-angle) 360deg);mask:radial-gradient(circle,transparent 0 57%,#000 58% 100%)}
.wheel-pointer {position:absolute;z-index:4;left:50%;top:4px;width:4px;height:calc(50% - 7px);transform-origin:50% calc(100% - 1px);transform:translateX(-50%) rotate(0deg)}
.wheel-pointer i {position:absolute;top:-3px;left:50%;transform:translateX(-50%);width:0;height:0;border-left:10px solid transparent;border-right:10px solid transparent;border-top:22px solid #fff;filter:drop-shadow(0 0 8px #ff3158)}
.wheel-center {position:absolute;inset:31%;border-radius:50%;background:radial-gradient(circle,#282238,#100f17 75%);border:1px solid rgba(255,255,255,.2);display:flex;flex-direction:column;align-items:center;justify-content:center;z-index:2;box-shadow:0 0 18px rgba(0,0,0,.6)}
.wheel-center strong {font-size:clamp(24px,8vw,37px);font-weight:900;color:var(--green)}
.wheel-center small {font-size:7px;letter-spacing:.8px;color:#aaa;margin-top:3px}

/* MINES */

.mines-info {
    display:flex;
    gap:9px;
    margin-bottom:14px;
}

.mines-stat {
    flex:1;
    background:#171720;
    border:1px solid var(--border);
    padding:12px;
    border-radius:12px;
}

.mines-stat b {
    display:block;
    margin-top:5px;
    font-size:17px;
}

.mines-settings {
    padding:15px;
    margin-bottom:13px;
}

.mines-settings input {
    width:100%;
    background:#0b0b11;
    border:1px solid #333342;
    padding:13px;
    color:white;
    border-radius:10px;
    outline:none;
    margin-top:7px;
    margin-bottom:12px;
    font-size:14px;
}

.mines-grid {
    display:grid;
    grid-template-columns:repeat(5,minmax(0,1fr));
    gap:8px;
    margin:15px 0;
}

.mine-cell {
    aspect-ratio:1;
    border-radius:11px;
    background:linear-gradient(145deg,#282333,#17151e);
    border:1px solid rgba(135,87,255,.22);
    color:white;
    font-size:21px;
    box-shadow:inset 0 -4px 0 rgba(0,0,0,.3);
    transition:.15s;
}

.mine-cell:active {
    transform:scale(.92);
}

.mine-cell.safe {
    background:rgba(53,230,154,.15);
    border-color:var(--green);
    animation:cellOpen .25s;
}

.mine-cell.boom {
    background:rgba(255,49,88,.2);
    border-color:var(--red);
    animation:boom .35s;
}

@keyframes cellOpen {
    from {transform:scale(.7)}
    to {transform:scale(1)}
}

@keyframes boom {
    0%,100% {transform:translateX(0)}
    25% {transform:translateX(-4px)}
    75% {transform:translateX(4px)}
}

/* INVENTORY */

.inventory-card {
    display:flex;
    align-items:center;
    gap:12px;
    background:#15151e;
    border:1px solid var(--border);
    border-radius:13px;
    padding:10px;
    margin-bottom:9px;
}

.inventory-card img {
    width:70px;
    height:65px;
    object-fit:contain;
}

.inventory-details {
    flex:1;
    min-width:0;
}

.inventory-details b {
    display:block;
    font-size:11px;
    overflow-wrap:anywhere;
}

.inventory-details small {
    color:var(--gold);
    font-size:10px;
    display:block;
    margin-top:5px;
}

.inventory-actions {
    display:flex;
    flex-direction:column;
    gap:6px;
}

.inventory-actions button {
    font-size:9px;
    padding:8px;
    border-radius:8px;
    color:white;
    background:#302536;
}

.trade-input {
    width:100%;
    background:#0b0b11;
    color:white;
    border:1px solid #383442;
    padding:13px;
    border-radius:10px;
    margin:10px 0;
    font-size:11px;
    outline:none;
}

/* PROFILE */

.profile-card {
    padding:19px;
    text-align:center;
    margin-bottom:14px;
}

.profile-avatar {
    width:65px;
    height:65px;
    border-radius:20px;
    display:flex;
    align-items:center;
    justify-content:center;
    background:linear-gradient(135deg,var(--red),var(--purple));
    font-size:27px;
    font-weight:900;
    margin:0 auto 12px;
}

.profile-card h2 {
    font-size:17px;
    margin:0 0 5px;
}

.profile-card p {
    font-size:10px;
    color:var(--muted);
}

.ref-box {
    background:#171720;
    border:1px solid var(--border);
    padding:13px;
    border-radius:12px;
    overflow-wrap:anywhere;
    font-size:10px;
    margin:10px 0;
}

.history-row {
    display:flex;
    justify-content:space-between;
    padding:12px 0;
    border-bottom:1px solid var(--border);
    font-size:10px;
    gap:10px;
}

.history-row:last-child {
    border:0;
}

/* NAV */

.bottom-nav {
    position:fixed;
    z-index:50;
    bottom:0;
    left:0;
    right:0;
    padding:9px 8px calc(9px + env(safe-area-inset-bottom));
    background:rgba(10,10,15,.95);
    backdrop-filter:blur(18px);
    border-top:1px solid rgba(255,255,255,.08);
}

.nav-inner {
    max-width:600px;
    margin:auto;
    display:grid;
    grid-template-columns:repeat(6,minmax(0,1fr));
    gap:1px;
}

.nav-btn {
    min-width:0;
    background:transparent;
    color:#777785;
    display:flex;
    flex-direction:column;
    align-items:center;
    gap:4px;
    padding:6px 0;
    border-radius:10px;
    font-size:8px;
    font-weight:800;
}

.nav-btn .icon {
    font-size:19px;
}

.nav-btn.active {
    color:white;
    background:rgba(255,49,88,.12);
}

.nav-btn.active .icon {
    filter:drop-shadow(0 0 7px var(--red));
}

/* TOAST */

.toast {
    position:fixed;
    z-index:100;
    left:50%;
    bottom:100px;
    transform:translate(-50%,20px);
    opacity:0;
    pointer-events:none;
    background:#24232e;
    border:1px solid rgba(255,255,255,.1);
    color:white;
    border-radius:12px;
    padding:13px 18px;
    font-size:11px;
    font-weight:800;
    max-width:90%;
    text-align:center;
    transition:.25s;
}

.toast.show {
    opacity:1;
    transform:translate(-50%,0);
}

/* RESULT MODAL */

.modal {
    position:fixed;
    z-index:90;
    inset:0;
    background:rgba(0,0,0,.8);
    backdrop-filter:blur(10px);
    display:none;
    align-items:center;
    justify-content:center;
    padding:20px;
}

.modal.show {
    display:flex;
    animation:pageIn .2s;
}

.modal-box {
    width:100%;
    max-width:340px;
    background:linear-gradient(145deg,#211923,#12121a);
    border:1px solid rgba(255,196,92,.35);
    border-radius:20px;
    padding:22px;
    text-align:center;
    box-shadow:0 0 50px rgba(255,49,88,.15);
}

.modal-box img {
    width:150px;
    height:125px;
    object-fit:contain;
}

.modal-box h2 {
    font-size:19px;
    margin:12px 0 6px;
}

.modal-box p {
    color:var(--muted);
    font-size:11px;
}

.modal-value {
    color:var(--gold);
    font-weight:900;
    font-size:24px;
    margin:13px;
}

/* LOADING */

.loading {
    opacity:.5;
    pointer-events:none;
}

.empty {
    text-align:center;
    color:var(--muted);
    font-size:11px;
    padding:25px 10px;
}

@keyframes pulse {
    50% {opacity:.4}
}

@media(max-width:370px) {
    .case-grid {gap:8px}
    .case-card {padding:10px}
    .upgrade-layout {gap:6px}
    .upgrade-panel {padding:6px}
    .upgrade-list {gap:5px}
    .balance-value {font-size:29px}
}

@media(prefers-reduced-motion:reduce) {
    *,*:before,*:after {
        animation-duration:.01ms!important;
        transition-duration:.01ms!important;
    }
}

/* Neon 3D refresh + referral race */
.panel,.upgrade-panel,.profile-card,.inventory-card{border:1px solid rgba(236,83,177,.22);box-shadow:0 12px 32px rgba(0,0,0,.28),inset 0 1px rgba(255,255,255,.045);backdrop-filter:blur(12px)}
.primary-btn{background:linear-gradient(115deg,#ff3f91,#b44cff);box-shadow:0 7px 22px rgba(239,55,151,.25),inset 0 1px rgba(255,255,255,.25);transition:transform .18s,filter .18s}
.primary-btn:active,.secondary-btn:active{transform:translateY(2px) scale(.985)}
.race-tabs{display:grid;grid-template-columns:1fr 1fr;gap:9px;margin:12px 0}.race-tab{padding:14px;border-radius:15px;background:#211b27;color:#e9dce8;border:1px solid #503448;font-weight:800}.race-tab.active{background:linear-gradient(120deg,#54253f,#34223f);border-color:#ed559b;box-shadow:0 0 20px #e83d8b33}
.race-board{padding:14px}.race-podium{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px;margin:12px 0 16px;align-items:stretch}.race-podium-card{min-width:0;display:flex;flex-direction:column;align-items:center;text-align:center;padding:12px 5px;border-radius:17px;background:linear-gradient(155deg,#392b36,#211b28 70%);border:1px solid #76516a;box-shadow:inset 0 1px #ffffff12,0 8px 20px #0005;gap:6px}.race-podium-card.place-1{transform:translateY(-7px);border-color:#d8ae55;box-shadow:0 0 22px #e5b34b22}.race-podium-card.place-2{border-color:#a5a3b9}.race-podium-card.place-3{border-color:#a87855}.podium-medal{font-size:28px}.race-place{font-size:10px;font-weight:900;color:#ffd58a}.race-podium-card b{font-size:12px;overflow-wrap:anywhere}.race-podium-card strong{font-size:12px;color:#ffd66d}.race-podium-card small{font-size:10px;color:var(--muted)}.race-podium-card em{font-size:10px;font-style:normal;color:#ff9dce;overflow-wrap:anywhere}.race-row{display:grid;grid-template-columns:34px minmax(0,1fr) auto;align-items:center;gap:9px;padding:12px 9px;margin-top:8px;border-radius:15px;background:linear-gradient(110deg,#29212d,#211b27);border:1px solid #483345}.race-number{background:#3b2d3c;border-radius:9px;padding:7px;text-align:center;font-weight:900}.race-row b{font-size:13px}.race-row small{grid-column:2;font-size:10px;color:var(--muted)}.race-row strong{grid-column:3;grid-row:1/3;color:#ffd36b;font-size:11px;text-align:right;max-width:110px;overflow-wrap:anywhere}.race-prize-edit{display:grid;grid-template-columns:65px 1fr 1fr;gap:7px;align-items:center;margin:10px 0}.race-prize-edit b{font-size:12px}.race-prize-edit input:last-child{grid-column:2/4}.invite-card{padding:20px;margin:18px 0;background:radial-gradient(ellipse at 100% 0%,#9a2c7540,transparent 48%),linear-gradient(145deg,#241321,#17111e);border-radius:24px}.invite-card h2{margin:0 0 7px;font-size:22px}.invite-card p{color:#c6b4c8;font-size:13px;line-height:1.5}.invite-card p b{color:#ffd56e}.invite-stats{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin:16px 0}.invite-stats div{background:#100b16;border-radius:15px;padding:13px 5px;text-align:center}.invite-stats b{display:block;font-size:22px}.invite-stats small{display:block;color:var(--muted);font-size:10px;margin-top:5px}.invite-actions{display:grid;grid-template-columns:1fr 1fr;gap:9px}.invite-actions button{margin:0;padding:13px 5px;font-size:12px}.invite-list-btn{width:100%;margin-top:12px;padding:15px;border-radius:16px;background:linear-gradient(100deg,#3b1b39,#281c35);border:1px solid #8b3d76;color:white;text-align:left;font-weight:800}.invite-list-btn span{float:right;font-size:22px}


/* JACONI neon motion + screenshot-style referral podium */
:root{--moon:#d9d7e8}
body{background-image:radial-gradient(ellipse at 8% 8%,rgba(235,42,139,.16),transparent 32%),radial-gradient(ellipse at 92% 28%,rgba(137,54,255,.17),transparent 35%),radial-gradient(ellipse at 50% 85%,rgba(255,73,158,.08),transparent 40%)}
.panel,.upgrade-panel,.profile-card,.inventory-card,.invite-card{position:relative;overflow:hidden}
.panel:before,.upgrade-panel:before,.profile-card:before,.inventory-card:before{content:"";position:absolute;inset:0;pointer-events:none;background:linear-gradient(125deg,rgba(255,255,255,.055),transparent 28%,transparent 70%,rgba(255,63,159,.045))}
.primary-btn,.race-tab,.upgrade-wheel{will-change:transform,filter}
.primary-btn{filter:saturate(1.12)}
.primary-btn:not(:disabled):hover{filter:brightness(1.16);box-shadow:0 0 24px rgba(239,55,151,.38),inset 0 1px rgba(255,255,255,.3)}
.upgrade-launch-btn{display:block;width:min(100%,430px);margin:0 auto 5px;padding:16px 18px;font-size:15px;letter-spacing:.04em;box-shadow:0 0 24px rgba(239,55,151,.28),0 9px 25px rgba(0,0,0,.3)}
.upgrade-launch-note{text-align:center;font-size:9px;color:var(--muted);margin:0 0 14px}
.upgrade-wheel{box-shadow:0 0 0 2px rgba(177,44,255,.45),0 0 28px rgba(221,51,163,.24),0 0 65px rgba(128,55,255,.16)}
.race-board{padding:16px 13px 18px;background:radial-gradient(ellipse at 50% 0%,rgba(255,79,165,.12),transparent 52%),linear-gradient(155deg,#241a28,#1b1520 70%);border:1px solid rgba(224,132,190,.38);box-shadow:0 14px 38px #0007,0 0 24px rgba(224,65,155,.09)}
.race-podium{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:9px;margin:18px 0 17px;align-items:end}
.race-podium-card{min-width:0;position:relative;display:flex;flex-direction:column;align-items:center;text-align:center;padding:42px 7px 12px;border-radius:17px;background:linear-gradient(155deg,#3a2938,#211a29 72%);border:1px solid #805a76;box-shadow:inset 0 1px #ffffff18,0 9px 20px #0006;gap:7px;overflow:visible}
.race-podium-card:after{content:"";position:absolute;inset:0;border-radius:inherit;pointer-events:none;background:linear-gradient(135deg,rgba(255,255,255,.10),transparent 34%,transparent 70%,rgba(255,61,155,.08))}
.race-podium-card.place-1{min-height:218px;border-color:#e4bb67;box-shadow:0 0 25px rgba(236,181,75,.19),inset 0 1px #fff3;z-index:2}
.race-podium-card.place-3{min-height:188px;border-color:#b88b67}
.race-podium-card.place-2{min-height:202px;border-color:#aaa1c5}
.race-ribbon{position:absolute;top:0;left:10%;width:80%;padding:8px 2px 10px;background:linear-gradient(110deg,#ffe29b,#f2c96c);color:#342333;font-size:12px;font-weight:950;clip-path:polygon(0 0,100% 0,100% 82%,50% 100%,0 82%);text-shadow:none}
.place-2 .race-ribbon{background:linear-gradient(110deg,#eee8ff,#cfc4ee)}
.place-3 .race-ribbon{background:linear-gradient(110deg,#ffd9ae,#c88d64)}
.podium-medal{font-size:32px;filter:drop-shadow(0 4px 9px #0008);margin-top:1px}
.race-podium-card b{font-size:12px;line-height:1.25;overflow-wrap:anywhere;position:relative;z-index:1}
.race-podium-card strong{font-size:11px;color:#ffdc83;position:relative;z-index:1}
.race-podium-card small{font-size:10px;color:#c9b9ca;position:relative;z-index:1}
.race-podium-card em{font-size:10px;font-style:normal;color:#ffadd5;overflow-wrap:anywhere;position:relative;z-index:1}
.race-row{background:linear-gradient(110deg,#2b202e,#211a28);border:1px solid rgba(164,111,151,.5);box-shadow:inset 0 1px #ffffff0b,0 5px 12px #0003}
.race-number{background:linear-gradient(145deg,#443347,#302333);color:#f4e9f3}
@media(max-width:380px){.race-podium{gap:6px}.race-podium-card{padding-left:4px;padding-right:4px}.race-podium-card b{font-size:10px}.race-podium-card em{font-size:9px}.race-ribbon{font-size:10px}}


/* Compact referral directory and skin exchange picker */
.referral-list-head{display:flex;justify-content:space-between;align-items:center;margin:16px 2px 9px;font-size:11px;letter-spacing:.06em;color:#f5d5ec}
.referral-list-head small{font-size:10px;color:var(--muted);letter-spacing:0}
.referral-list{display:grid;gap:7px;min-height:36px}
.referral-row{display:grid;grid-template-columns:38px minmax(0,1fr) auto;gap:9px;align-items:center;padding:9px;border-radius:14px;background:linear-gradient(110deg,#211a28,#17131e);border:1px solid #493246}
.referral-avatar{width:38px;height:38px;border-radius:50%;object-fit:cover;background:#49334b;border:1px solid #a65b91}
.referral-avatar-fallback{display:grid;place-items:center;color:#fff;font-weight:900;font-size:15px}
.referral-main{min-width:0}.referral-main b{display:block;font-size:12px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.referral-main small{display:block;font-size:9px;color:var(--muted);margin-top:3px;line-height:1.35}
.referral-status{font-size:9px;font-weight:800;padding:5px 7px;border-radius:20px;white-space:nowrap}.referral-status.active{color:#8ff0bd;background:#16432f}.referral-status.inactive{color:#c2b8c9;background:#39313f}
.referral-pagination{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin-top:10px}.referral-pagination button{margin:0;padding:10px 8px;font-size:11px}.referral-pagination button:disabled{opacity:.35;filter:grayscale(1)}
.exchange-modal-backdrop{position:fixed;inset:0;z-index:9999;background:#050309c9;display:flex;align-items:center;justify-content:center;padding:18px;backdrop-filter:blur(8px)}
.exchange-modal{width:min(100%,440px);max-height:min(82vh,720px);overflow:hidden;border:1px solid #78466f;border-radius:23px;background:linear-gradient(155deg,#251b2b,#15121c);box-shadow:0 22px 70px #000b;display:flex;flex-direction:column}
.exchange-modal-head{padding:17px 17px 12px;display:flex;justify-content:space-between;align-items:flex-start;gap:10px}.exchange-modal-head b{font-size:15px}.exchange-modal-head small{display:block;color:var(--muted);font-size:10px;margin-top:5px}.exchange-close{border:0;border-radius:50%;width:32px;height:32px;background:#ffffff16;color:#fff;font-size:19px}
.exchange-target-list{overflow:auto;padding:0 13px 10px;display:grid;gap:7px}.exchange-target{display:grid;grid-template-columns:48px minmax(0,1fr) auto;gap:10px;align-items:center;padding:8px;border-radius:14px;background:#ffffff08;border:1px solid #ffffff12;color:#fff;text-align:left}.exchange-target img{width:48px;height:42px;object-fit:contain}.exchange-target b{display:block;font-size:11px;line-height:1.3}.exchange-target small{display:block;color:#d4a7ca;font-size:10px;margin-top:4px}.exchange-target strong{font-size:11px;color:#ffd36b;white-space:nowrap}.exchange-target:active{transform:scale(.985);border-color:#d34b9b}
.exchange-modal-foot{display:flex;align-items:center;justify-content:space-between;gap:10px;padding:11px 14px;border-top:1px solid #ffffff12}.exchange-modal-foot small{font-size:10px;color:var(--muted)}.exchange-modal-foot button{margin:0;padding:9px 12px;font-size:11px}.exchange-empty{padding:22px 10px;text-align:center;color:var(--muted);font-size:12px}


/* BATTLE PASS */
.bp-card{padding:14px;margin:14px 0 18px;border:1px solid rgba(177,44,255,.42);background:linear-gradient(135deg,#21122f,#11111b 68%,#24152b);border-radius:18px;box-shadow:0 12px 34px #0008;overflow:hidden}
.header-balance{font-size:11px;font-weight:900;color:#f4d7ff;background:#ffffff0d;border:1px solid #ffffff20;border-radius:10px;padding:8px 9px;white-space:nowrap}
.bp-ticket{position:relative;margin-top:13px;padding:9px 0 10px;background:#09080f;border:1px dashed #9a64bd;border-radius:12px;overflow:hidden}
.bp-lane-label{font-size:9px;font-weight:950;letter-spacing:.8px;padding:0 11px 6px}.free-label{color:#e8e8f2}.premium-label{color:#d9a6ff;padding-top:8px;border-top:1px dashed #ffffff25}.premium-label span{color:#f0d7ff}
.bp-head{display:flex;justify-content:space-between;align-items:center;gap:10px}.bp-title{font-size:19px;font-weight:950;letter-spacing:.5px}.bp-sub{font-size:11px;color:var(--muted);margin-top:4px}.bp-badge{font-size:10px;font-weight:900;color:#e8c8ff;background:#7737a833;border:1px solid #a75ce966;padding:7px 9px;border-radius:20px}
.bp-progress{height:7px;background:#ffffff15;border-radius:9px;overflow:hidden;margin:13px 0 7px}.bp-progress>i{display:block;height:100%;background:linear-gradient(90deg,#8b3dff,#ff59bb);border-radius:9px;width:0}
.bp-progress-label{display:flex;justify-content:space-between;color:#aaa;font-size:10px}.bp-tracks{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin-top:13px}.bp-track{border:1px solid #ffffff16;border-radius:13px;padding:10px;background:#ffffff08}.bp-track b{display:block;font-size:12px;margin-bottom:4px}.bp-track small{font-size:10px;color:#aaa;line-height:1.4}.bp-actions{display:flex;gap:8px;margin-top:12px}.bp-actions button{flex:1;min-width:0;padding:11px 8px;border-radius:12px;font-size:11px}.bp-days{display:flex;gap:7px;overflow-x:auto;overflow-y:hidden;padding:0 10px 7px;scroll-snap-type:x mandatory;-webkit-overflow-scrolling:touch;scrollbar-width:thin;scrollbar-color:#9b54c7 #ffffff12}.bp-day{flex:0 0 76px;scroll-snap-align:start;border:1px solid #ffffff20;background:#ffffff08;border-radius:8px;padding:7px 4px;text-align:center;min-height:110px;display:flex;flex-direction:column;gap:6px}.bp-day b{display:block;font-size:9px;white-space:nowrap}.bp-day small{display:block;font-size:9px;color:#b9a9c6;margin-top:5px;line-height:1.2}.bp-reward-strip{min-height:28px;display:flex;align-items:center;justify-content:center;border-radius:5px;font-size:10px;font-weight:900;line-height:1.1;padding:3px 2px}.bp-free-reward{background:#ffffff12;color:#f0eff8}.bp-premium-reward{background:#7137a633;color:#edcaff;border:1px solid #a75ce933}.bp-mystery-skin{position:relative;display:inline-flex;align-items:center;justify-content:center;width:36px;height:25px;filter:grayscale(1) brightness(.55);opacity:.85}.bp-mystery-skin svg{width:38px;height:20px;color:#b8b8c2}.bp-mystery-skin i{position:absolute;font-style:normal;font-size:13px;font-weight:1000;color:#fff;text-shadow:0 1px 4px #000;filter:none}.bp-day .bp-free-reward{color:#d9d9e5}.bp-day .bp-premium-reward{color:#e8b9ff}.bp-day.done{border-color:#39d99a88;background:#1b6c4b22}.bp-day.current{border-color:#c05aff;box-shadow:0 0 12px #a83cff33}.bp-day.locked{opacity:.6}.bp-note{font-size:10px;color:#aaa;line-height:1.45;margin-top:10px}
.avatar{cursor:pointer;border:0}.avatar-menu{display:none;position:absolute;right:0;top:48px;z-index:1000;min-width:155px;padding:7px;background:#19151f;border:1px solid #ffffff20;border-radius:13px;box-shadow:0 12px 30px #000b}.avatar-menu.open{display:block}.avatar-menu button{display:block;width:100%;text-align:left;background:transparent;border:0;color:#fff;padding:11px;border-radius:9px;font-weight:800}.avatar-menu button:active{background:#ffffff12}.header-right{position:relative}


/* BATTLE PASS clean ticket + referral race preview */
.bp-card{width:calc(100% + 16px);margin:14px -8px 18px;padding:16px;border-radius:22px;background:radial-gradient(ellipse at 100% 0%,#8b36b733,transparent 48%),linear-gradient(145deg,#21162b,#100f19 70%,#24152a);border-color:#8b43a7;box-shadow:0 16px 38px #0008,0 0 24px #9a3dc522}
.bp-ticket{padding:10px 4px;border-radius:16px;background:linear-gradient(145deg,#0c0b12,#17111f);border-color:#a86ac8}
.bp-days{gap:9px;padding:4px 8px 10px}
.bp-day{flex-basis:92px;min-height:124px;padding:8px 6px;border-radius:12px;gap:7px}
.bp-day b{font-size:9px;letter-spacing:.25px}
.bp-reward-strip{min-height:38px;flex-direction:column;gap:3px;padding:5px 3px;border-radius:8px;white-space:normal;overflow:hidden}
.bp-reward-strip small{font-size:9px;font-weight:900;line-height:1;color:#fff9;margin:0}
.bp-reward-strip strong{font-size:11px;line-height:1.1;max-width:100%;overflow-wrap:anywhere}
.bp-claim-reward{width:100%;border:1px solid #ffffff35;cursor:pointer;box-shadow:0 3px 9px #0004}
.bp-free-reward{background:linear-gradient(145deg,#24414b,#172c37);border:1px solid #5792a5;color:#e9faff}
.bp-premium-reward{background:linear-gradient(145deg,#583b20,#35231d);border:1px solid #b9874e;color:#fff0c8}
.bp-actions{margin-top:12px}.bp-actions button{width:100%;padding:14px 10px;border-radius:14px;font-size:12px}
.home-race-card{margin:18px 0;padding:16px;border:1px solid #8c3d70;border-radius:22px;background:radial-gradient(ellipse at 100% 0%,#a42d7130,transparent 55%),linear-gradient(145deg,#211521,#100d17);box-shadow:0 12px 30px #0006}
.home-race-head{display:flex;justify-content:space-between;align-items:center;gap:8px;margin-bottom:12px}.home-race-head h2{font-size:19px;margin:0}.home-race-head p{font-size:11px;color:#bdaabb;margin:5px 0 0}.home-race-head>span{font-size:9px;font-weight:900;color:#ff8bbd;border:1px solid #a63c76;border-radius:20px;padding:6px 8px}
.home-race-row{display:grid;grid-template-columns:28px 34px minmax(0,1fr) auto;align-items:center;gap:9px;padding:9px 7px;margin-top:7px;border:1px solid #69425e;border-radius:13px;background:#ffffff08}.home-race-row img,.home-race-avatar{width:34px;height:34px;border-radius:50%;object-fit:cover;background:#56314f;display:grid;place-items:center;font-weight:900}.home-race-place{background:#503b37;border-radius:9px;padding:7px;text-align:center;font-weight:900;color:#ffdb8b}.home-race-row b{font-size:12px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}.home-race-row strong{font-size:11px;color:#ffda75;white-space:nowrap}.home-race-join{width:100%;margin-top:13px;padding:14px 10px;font-size:11px}.home-race-join b{float:right;font-size:18px;line-height:12px}
.race-join-btn{width:100%;margin:12px 0;padding:15px;border-radius:15px}.race-join-btn:disabled{opacity:.65;background:linear-gradient(110deg,#236d50,#174c3c);box-shadow:none}
.race-avatar{width:40px;height:40px;border-radius:50%;object-fit:cover;background:#56314f;border:1px solid #a65b91;display:block}.race-avatar-fallback{display:grid;place-items:center;font-weight:900;color:#fff}.race-podium-card .race-avatar{width:54px;height:54px;margin-top:2px}.race-row{grid-template-columns:30px 36px minmax(0,1fr) auto}.race-row b{grid-column:3;grid-row:1;font-size:12px}.race-row small{grid-column:3;grid-row:2}.race-row strong{grid-column:4;grid-row:1/3}
@media(min-width:500px){.bp-card{width:calc(100% + 24px);margin-left:-12px;margin-right:-12px}}
</style>
</head>

<body>

<div id="app">

<header class="header">
    <div class="logo">JAKONI <span>UP</span></div>

    <div class="header-right">
        <div class="online-pill">
            <span class="online-dot"></span>
            <span id="onlineCount">0</span> ONLINE
        </div>
        <div class="header-balance"><span id="headerBalance">0.00</span> 🌑</div>

        <button class="avatar" id="headerAvatar" type="button" aria-label="Меню пользователя" onclick="toggleAvatarMenu()">J</button>
        <div class="avatar-menu" id="avatarMenu"><button onclick="showPage('inventory');toggleAvatarMenu(true)">🎒 Инвентарь</button></div>
    </div>
</header>


<!-- HOME -->

<section class="page active" id="page-home">

    <div class="bp-card" id="battlePassCard">
      <div class="bp-head"><div><div class="bp-title">⚔️ BATTLE PASS</div><div class="bp-sub">30 дней наград · личный прогресс</div></div><span class="bp-badge" id="bpBadge">FREE</span></div>
      <div class="bp-progress"><i id="bpProgressBar"></i></div><div class="bp-progress-label"><span id="bpProgressText">0 / 30 дней</span><span id="bpTimer">День 1 доступен</span></div>
      <div class="bp-ticket">
        <div class="bp-days" id="bpDays"><div class="empty">Загружаем награды...</div></div>
      </div>
      <div class="bp-actions"><button class="secondary-btn" id="bpPremiumButton" onclick="buyBattlePassPremium()">КУПИТЬ PREMIUM · 899 🌑</button></div>
      <div class="bp-note" id="bpNote">Следующий день открывается через 24 часа после предыдущего получения. Пропуски не сжигают награды.</div>
    </div>







    <section class="home-race-card">
      <div class="home-race-head"><div><h2>🏆 Гонка рефералов</h2><p>Топ участников по приглашённым друзьям</p></div><span>LIVE</span></div>
      <div id="homeRacePreview"><div class="empty">Загрузка участников...</div></div>
      <button class="primary-btn home-race-join" onclick="showPage('race')">УЧАСТВОВАТЬ В РЕФЕРАЛЬНОЙ ГОНКЕ <b>›</b></button>
    </section>
</section>


<!-- CASES TAB -->
<section class="page" id="page-cases">

    <div style="margin:8px 0 18px">
        <div class="live-head"><div class="live-title">🔴 LIVE DROP</div><div class="live-badge">В РЕАЛЬНОМ ВРЕМЕНИ</div></div>
        <div class="live-feed" id="liveFeed"><div class="empty">Загружаем последние дропы...</div></div>
    </div>

    <div class="hero">
      <h2>ОТКРЫВАЙ.<br><span>ЗАБИРАЙ.</span><br>ПОБЕЖДАЙ.</h2>
      <p>ТВОЙ ПУТЬ К РЕДКИМ CS2 СКИНАМ НАЧИНАЕТСЯ ЗДЕСЬ.</p>
    </div>

    <div class="section-title">🎁 КЕЙСЫ</div>
    <div class="section-subtitle">ВЫБИРАЙ КЕЙС И ЗАБИРАЙ РЕДКИЕ ПРЕДМЕТЫ</div>

    <div class="case-grid" id="caseGrid"></div>

</section>


<!-- CASE -->

<section class="page" id="page-case">

    <div class="back-row">
        <button class="back-btn" onclick="showPage('cases')">‹</button>

        <div>
            <div class="case-heading" id="caseTitle">КЕЙС</div>
            <div class="case-info" id="casePrice">JAKONI STARS</div>
        </div>
    </div>

    <div class="roulette-box">
        <div class="roulette-glow"></div>
        <div class="roulette-pointer"></div>
        <div class="roulette-track" id="rouletteTrack"></div>
    </div>

    <div class="open-count" id="openCountBox">
        <div class="small-label">СКОЛЬКО ОТКРЫТЬ</div>
        <div class="open-count-buttons">
            <button class="open-count-btn active" data-count="1" onclick="setOpenCount(1)">1×</button>
            <button class="open-count-btn" data-count="3" onclick="setOpenCount(3)">3×</button>
            <button class="open-count-btn" data-count="5" onclick="setOpenCount(5)">5×</button>
        </div>
        <div class="open-total" id="openTotal">1 кейс · 0.00 🌑</div>
    </div>

    <button class="primary-btn" id="openCaseBtn" onclick="openCase()">
        🔥 ОТКРЫТЬ КЕЙС
    </button>

    <div class="section-title">ВОЗМОЖНЫЙ ДРОП</div>
    <div class="item-grid" id="caseItems"></div>

</section>


<!-- UPGRADE -->
<section class="page" id="page-upgrade">
    <div class="upgrade-banner">
        <h2>⚡ UPGRADE</h2>
        <p>ТОЛЬКО CS2 · КАТАЛОГ ИЗ 170 ПРЕДМЕТОВ · ФИКСИРОВАННЫЕ ЦЕНЫ 🌑</p>
    </div>

    <div class="upgrade-wheel-wrap">
        <div class="upgrade-wheel" id="upgradeAnimation" style="--chance-angle:0deg">
            <div class="wheel-success-zone" id="wheelSuccessZone"></div>
            <div class="wheel-pointer" id="wheelPointer"><i></i></div>
            <div class="wheel-center"><strong id="wheelChance">0%</strong><small>ШАНС ПОБЕДЫ</small></div>
        </div>
    </div>

    <button class="primary-btn upgrade-launch-btn" id="upgradeBtn" onclick="doUpgrade()">⚡ ЗАПУСТИТЬ АПГРЕЙД</button>
    <div class="panel" style="padding:10px;margin:8px auto;max-width:430px"><label class="small-label" for="upgradeAddBalance">ДОБАВИТЬ К СТАВКЕ, 🌑</label><input class="trade-input" id="upgradeAddBalance" type="number" min="0" step="0.01" value="0" placeholder="0" oninput="updateChance()"></div>
    <div class="upgrade-launch-note">RTP 70% · ДОПОЛНИТЕЛЬНАЯ СТАВКА УВЕЛИЧИВАЕТ ШАНС · РЕЗУЛЬТАТ НА СЕРВЕРЕ</div>

    <div class="upgrade-layout">
        <div class="upgrade-panel">
            <div class="upgrade-panel-title">📥 ТВОИ ПРЕДМЕТЫ</div>
            <select class="trade-input" style="margin:0 0 8px;padding:8px" id="sourceSort" onchange="sortUpgradeLists()"><option value="asc">Дешевле → дороже</option><option value="desc">Дороже → дешевле</option></select>
            <div class="upgrade-list" id="upgradeSources"><div class="empty">Загрузка...</div></div>
        </div>
        <div class="upgrade-panel">
            <div class="upgrade-panel-title">🎯 CS2 · <span id="upgradeCatalogCount">0/170</span></div>
            <select class="trade-input" style="margin:0 0 8px;padding:8px" id="targetSort" onchange="sortUpgradeLists()"><option value="asc">Дешевле → дороже</option><option value="desc">Дороже → дешевле</option></select>
            <div class="upgrade-list" id="upgradeTargets"><div class="empty">Загружаем каталог Steam...</div></div>
        </div>
    </div>

</section>


<!-- MINES -->

<section class="page" id="page-mines">

    <div class="upgrade-banner">
        <h2>💣 MINES</h2>
        <p>ИЩИ БЕЗОПАСНЫЕ КЛЕТКИ. НЕ ПОПАДИСЬ НА МИНУ.</p>
    </div>

    <div class="mines-info">
        <div class="mines-stat">
            <div class="small-label">МНОЖИТЕЛЬ</div>
            <b id="mineMultiplier">1.00x</b>
        </div>

        <div class="mines-stat">
            <div class="small-label">ВОЗМОЖНЫЙ ВЫИГРЫШ</div>
            <b id="minePayout">0.00 🌑</b>
        </div>
    </div>

    <div class="panel mines-settings" id="mineSettings">

        <div class="small-label">СТАВКА В JAKONI STARS</div>
        <input type="number" id="mineStake" value="10" min="1" max="1000">

        <div class="small-label">КОЛИЧЕСТВО МИН</div>
        <input type="number" id="mineCount" value="3" min="2" max="24">

        <button class="primary-btn" onclick="startMines()">
            💣 НАЧАТЬ ИГРУ
        </button>
    </div>

    <div class="mines-grid" id="minesGrid"></div>

    <button class="primary-btn" id="cashoutBtn" onclick="cashout()" style="display:none">
        💰 ЗАБРАТЬ ВЫИГРЫШ
    </button>

</section>


<!-- TASKS -->
<section class="page" id="page-tasks">
  <div class="upgrade-banner"><h2>🎯 ЗАДАНИЯ</h2><p>Выполняй активности и забирай награды в лунах.</p></div>
  <div id="tasksList"><div class="empty">Загрузка заданий...</div></div>
  <div id="adminTasksPanel" class="panel" style="display:none;padding:14px;margin-top:18px">
    <h3 style="margin:0 0 12px">🛠 АДМИН-ПАНЕЛЬ · ЗАДАНИЯ</h3>
    <input class="trade-input" id="adminTaskTitle" placeholder="Название задания">
    <input class="trade-input" id="adminTaskDescription" placeholder="Описание / условие">
    <select class="trade-input" id="adminTaskType" onchange="toggleTaskChannel()">
      <option value="manual">Обычное задание</option>
      <option value="telegram_subscription">Проверка подписки на Telegram-канал</option>
    </select>
    <input class="trade-input" id="adminTaskChannel" placeholder="Username канала, например @jakoni_news" style="display:none">
    <input class="trade-input" id="adminTaskReward" type="number" min="0.01" step="0.01" placeholder="Награда, 🌑">
    <button class="primary-btn" onclick="adminCreateTask()">ДОБАВИТЬ ЗАДАНИЕ</button>
    <div class="small-label" style="margin-top:16px">УПРАВЛЕНИЕ ЗАДАНИЯМИ</div>
    <div id="adminTaskList" class="admin-task-list"></div>
    <hr style="border:0;border-top:1px solid var(--border);margin:16px 0">
    <h3 style="margin:0 0 10px">🎟️ ПРОМОКОДЫ · БЕСПЛАТНЫЙ КЕЙС</h3>
    <input class="trade-input" id="adminPromoCode" placeholder="Промокод, например FREE100">
    <select class="trade-input" id="adminPromoCase">
      <option value="promo_free">🎁 БЕСПЛАТНЫЙ ПРОМО-КЕЙС</option>
      <option value="starter">ПЕРВЫЙ ДРОП</option>
      <option value="bronze">БРОНЗОВЫЙ РЕЙД</option>
      <option value="silver">СЕРЕБРЯНЫЙ АРСЕНАЛ</option>
      <option value="gold">ЗОЛОТОЙ СЕЙФ</option>
      <option value="platinum">ПЛАТИНОВЫЙ КОНТРАКТ</option>
      <option value="diamond">АЛМАЗНЫЙ УРОВЕНЬ</option>
      <option value="elite">ЭЛИТНЫЙ ЛУТ</option>
      <option value="jackpot">ДЖЕКПОТ 777</option>
    </select>
    <input class="trade-input" id="adminPromoUses" type="number" min="1" placeholder="Количество активаций">
    <button class="primary-btn" onclick="adminCreatePromo()">СОЗДАТЬ ПРОМОКОД</button>
    <div id="adminPromoList" class="admin-task-list"></div>
    <hr style="border:0;border-top:1px solid var(--border);margin:16px 0">
    <h3>🌑 ПРОМОКОДЫ НА БАЛАНС</h3>
    <input class="trade-input" id="adminStarPromoCode" placeholder="Код, например BONUS100">
    <input class="trade-input" id="adminStarPromoAmount" type="number" min="0.01" step="0.01" placeholder="Начисление, 🌑">
    <input class="trade-input" id="adminStarPromoUses" type="number" min="1" placeholder="Количество активаций">
    <button class="primary-btn" onclick="adminCreateStarPromo()">СОЗДАТЬ STAR-ПРОМОКОД</button>
    <div id="adminStarPromoList" class="admin-task-list"></div>
    <hr style="border:0;border-top:1px solid var(--border);margin:16px 0">
    <h3>📦 ЗАЯВКИ НА ВЫВОД</h3><div id="adminWithdrawList" class="admin-task-list">Загрузка...</div>
    <hr style="border:0;border-top:1px solid var(--border);margin:18px 0">
    <h3 style="margin:0 0 8px">📢 ЦЕНТР РАССЫЛОК</h3>
    <p class="muted" style="font-size:10px">Создай сообщение, добавь фото, видео или GIF и URL-кнопки. Сначала отправь тест себе, затем запускай рассылку.</p>
    <input class="trade-input" id="broadcastTitle" maxlength="100" placeholder="Название рассылки">
    <textarea class="trade-input" id="broadcastText" rows="5" maxlength="4096" placeholder="Текст сообщения. HTML: &lt;b&gt;жирный&lt;/b&gt;, &lt;i&gt;курсив&lt;/i&gt;, &lt;a href="https://..."&gt;ссылка&lt;/a&gt;"></textarea>
    <div class="small-label" style="margin:10px 0 6px">ВЛОЖЕНИЕ (НЕОБЯЗАТЕЛЬНО)</div>
    <select class="trade-input" id="broadcastMediaType"><option value="photo">📷 Фото</option><option value="video">🎬 Видео</option><option value="animation">🎞 GIF</option></select>
    <input class="trade-input" id="broadcastMedia" type="file" accept="image/*,video/mp4,image/gif">
    <div id="broadcastMediaPreview" class="muted" style="font-size:10px;margin:4px 0 10px">Файл не выбран</div>
    <div class="small-label" style="margin:10px 0 6px">АУДИТОРИЯ</div>
    <select class="trade-input" id="broadcastTarget"><option value="all">Все активные пользователи бота</option><option value="active_7d">Активные за последние 7 дней</option></select>
    <div class="small-label" style="margin:12px 0 6px">КНОПКИ · ОДНА НА СТРОКУ (НАЗВАНИЕ | HTTPS-ССЫЛКА)</div>
    <textarea class="trade-input" id="broadcastButtons" rows="4" placeholder="🎁 Открыть JAKONI | https://t.me/jakonigifts_bot
📢 Наш канал | https://t.me/your_channel"></textarea>
    <button class="secondary-btn" style="width:100%;margin:8px 0" onclick="previewBroadcast()">👁 ПРЕДПРОСМОТР</button>
    <div id="broadcastPreview" class="panel" style="display:none;padding:12px;margin:8px 0;white-space:pre-wrap;overflow-wrap:anywhere"></div>
    <button class="primary-btn" onclick="createBroadcast()">СОХРАНИТЬ РАССЫЛКУ</button>
    <div id="broadcastDraftActions" style="display:none;gap:8px;margin-top:8px">
      <button class="secondary-btn" style="flex:1" onclick="testBroadcast()">🧪 ТЕСТ СЕБЕ</button>
      <button class="primary-btn" style="flex:1" onclick="startBroadcast()">🚀 НАЧАТЬ</button>
    </div>
    <div class="small-label" style="margin-top:18px">ИСТОРИЯ И СТАТИСТИКА</div>
    <div id="broadcastHistory" class="admin-task-list">Загрузка...</div>
  </div>
</section>

<!-- REFERRAL RACE -->
<section class="page" id="page-race">
  <div class="upgrade-banner"><h2>🏁 РЕФЕРАЛЬНАЯ ГОНКА</h2><p>Топ участников по количеству приглашённых друзей.</p></div>
  <div class="panel" style="padding:13px;margin-bottom:12px"><div class="small-label">ТВОЯ ССЫЛКА</div><div class="ref-box" id="raceRefLink">Загрузка...</div><button class="primary-btn" onclick="copyRef()">СКОПИРОВАТЬ ССЫЛКУ</button><p class="muted" style="font-size:10px">Реферальные уровни: 12 🌑 / 6 🌑 / 3 🌑</p></div>
  <button class="primary-btn race-join-btn" id="raceJoinButton" onclick="joinReferralRace()">🏁 УЧАСТВОВАТЬ В ГОНКЕ</button>
  <div class="race-tabs"><button class="race-tab active" data-race-mode="weekly" onclick="setRaceMode('weekly')">За неделю</button><button class="race-tab" data-race-mode="all" onclick="setRaceMode('all')">За всё время</button></div>
  <div id="raceTable"><div class="empty">Загрузка рейтинга...</div></div>
  <div id="adminRacePanel" class="panel" style="display:none;padding:14px;margin-top:16px">
    <h3 style="margin:0 0 8px">🛠 ПРИЗЫ ТОП-10</h3><p class="muted">Для каждого места выбери монеты бота или скин. Название скина указывается вручную; фактическая отправка предмета выполняется администратором.</p>
    <div id="racePrizeInputs"></div>
    <button class="primary-btn" onclick="adminSavePrizes()">СОХРАНИТЬ ПРИЗЫ</button>
  </div>
</section>

<!-- INVENTORY -->

<section class="page" id="page-inventory">

    <div class="section-title">🎒 МОЙ ИНВЕНТАРЬ</div>
    <div class="section-subtitle">ТВОИ ПОЛУЧЕННЫЕ ПРЕДМЕТЫ</div>

    <div class="panel" style="padding:14px;margin:12px 0">
      <div class="small-label">🎟️ АКТИВИРОВАТЬ ПРОМОКОД НА ЛУНЫ</div>
      <input class="trade-input" id="starPromoInput" placeholder="ВВЕДИ ПРОМОКОД" maxlength="64">
      <button class="primary-btn" onclick="redeemStarPromo()">АКТИВИРОВАТЬ</button>
    </div>
    <div id="inventoryList">
        <div class="empty">Загрузка инвентаря...</div>
    </div>

    <div class="invite-card panel" id="inventoryInviteCard">
      <h2>Приглашай друзей ✦</h2>
      <p>Приглашай друзей по своей ссылке, следи за активностью команды и поднимайся в таблице лидеров.</p>
      <div class="invite-stats"><div><b id="inviteTotal">0</b><small>приглашено</small></div><div><b id="inviteActive">0</b><small>активны</small></div><div><b id="inviteEarned">0 🪙</b><small>заработано</small></div></div>
      <div class="invite-actions"><button class="primary-btn" onclick="shareInvite()">Пригласить</button><button class="secondary-btn" onclick="copyRef()">Копировать ссылку</button></div>
      <div class="referral-list-head"><b>👥 ТВОИ РЕФЕРАЛЫ</b><small id="referralPageInfo">Страница 1</small></div>
      <div id="referralList" class="referral-list"><div class="empty">Загрузка списка...</div></div>
      <div class="referral-pagination"><button id="referralPrev" class="secondary-btn" onclick="changeReferralPage(-1)" disabled>← Назад</button><button id="referralNext" class="secondary-btn" onclick="changeReferralPage(1)" disabled>Вперёд →</button></div>
      <button class="invite-list-btn" onclick="showPage('race')">🏆 Участвовать в реферальной гонке <span>›</span></button>
    </div>

    <div class="section-title">🔗 STEAM TRADE URL</div>

    <div class="panel" style="padding:14px">
        <div class="small-label">ССЫЛКА ДЛЯ ПОЛУЧЕНИЯ ПРЕДМЕТОВ</div>

        <input
            class="trade-input"
            id="tradeUrl"
            placeholder="https://steamcommunity.com/tradeoffer/new/..."
        >

        <button class="primary-btn" onclick="saveTrade()">
            СОХРАНИТЬ TRADE URL
        </button>

        <p style="font-size:9px;color:var(--muted);line-height:1.5">
            Минимальный вывод от 85 🌑. Один вывод на пользователя каждые 24 часа.
        </p>
    </div>

</section>


<!-- PROFILE -->

<section class="page" id="page-profile">

    <div class="profile-card panel">
        <div class="profile-avatar" id="profileAvatar">J</div>
        <h2 id="profileName">Игрок JAKONI</h2>
        <p id="profileId">ID: —</p>
    </div>

    <div class="section-title">👥 РЕФЕРАЛЬНАЯ СИСТЕМА</div>

    <div class="panel" style="padding:15px">
        <div class="small-label">ТВОЯ РЕФЕРАЛЬНАЯ ССЫЛКА</div>
        <div class="ref-box" id="refLink">Загрузка...</div>

        <button class="primary-btn" onclick="copyRef()">
            📋 СКОПИРОВАТЬ ССЫЛКУ
        </button>
    </div>

    <div class="section-title">📊 СТАТИСТИКА</div>

    <div class="mines-info">
        <div class="mines-stat">
            <div class="small-label">РЕФЕРАЛЫ</div>
            <b id="profileRefs">0</b>
        </div>

        <div class="mines-stat">
            <div class="small-label">ЗАКАЗЫ</div>
            <b id="profileOrders">0</b>
        </div>
    </div>

    <div class="section-title">📜 ИСТОРИЯ ОПЕРАЦИЙ</div>

    <div class="panel" style="padding:13px" id="historyList">
        <div class="empty">Пока нет операций</div>
    </div>

</section>

</div>


<!-- NAVIGATION -->

<nav class="bottom-nav">
    <div class="nav-inner">

        <button class="nav-btn active" data-page="home" onclick="showPage('home')"><span class="icon">🏠</span>ГЛАВНАЯ</button>
        <button class="nav-btn" data-page="cases" onclick="showPage('cases')"><span class="icon">🎁</span>КЕЙСЫ</button>

        <button class="nav-btn" data-page="upgrade" onclick="showPage('upgrade')">
            <span class="icon">⚡</span>
            АПГРЕЙД
        </button>

        <button class="nav-btn" data-page="mines" onclick="showPage('mines')">
            <span class="icon">💣</span>
            MINES
        </button>

        <button class="nav-btn" data-page="tasks" onclick="showPage('tasks')"><span class="icon">🎯</span>ЗАДАНИЯ</button>
        <button class="nav-btn" data-page="race" onclick="showPage('race')"><span class="icon">🏁</span>ГОНКА</button>

    </div>
</nav>


<!-- RESULT MODAL -->

<div class="modal" id="resultModal">
    <div class="modal-box">

        <div id="resultSingle">
            <div class="skin-visual result-single-visual"><img id="resultImage" class="skin-image" src="" alt="" onload="this.classList.add('is-loaded')" onerror="skinImageFailed(this)"></div>
            <h2 id="resultTitle">ПОЛУЧЕНО!</h2>
            <p id="resultName">Предмет</p>
            <div class="modal-value" id="resultValue">0 🌑</div>
        </div>
        <div id="resultBatch" class="result-batch" style="display:none"></div>

        <button class="primary-btn" onclick="closeResult()">
            ЗАБРАТЬ
        </button>

    </div>
</div>


<div class="toast" id="toast"></div>


<script>

/* =====================================================
   TELEGRAM
===================================================== */

const tg = window.Telegram?.WebApp;

if (tg) {
    tg.ready();
    tg.expand();

    try {
        tg.setHeaderColor('#08080c');
        tg.setBackgroundColor('#08080c');
    } catch(e) {}
}

const INIT_DATA = tg?.initData || '';

const API_BASE = '';

let profile = null;
let cases = [];
let currentCase = null;
let caseItems = [];

let inventory = [];
let targets = [];

let selectedSource = null;
let selectedTarget = null;

let currentGame = null;
let mineMultiplier = 1;
let minePayout = 0;

let busy = false;
let rouletteBusy = false;
let openCaseCount = 1;


/* =====================================================
   HELPERS
===================================================== */

function money(v) {
    return (Number(v || 0) / 100).toFixed(2);
}

function escapeHtml(s) {
    return String(s ?? '').replace(/[&<>"']/g, c => ({
        '&':'&amp;',
        '<':'&lt;',
        '>':'&gt;',
        '"':'&quot;',
        "'":'&#39;'
    }[c]));
}

function notify(text) {
    const el = document.getElementById('toast');

    el.textContent = text;
    el.classList.add('show');

    clearTimeout(window.toastTimer);

    window.toastTimer = setTimeout(() => {
        el.classList.remove('show');
    }, 2600);
}

function itemImage(url) {
    if (!url) return '';
    return escapeHtml(url);
}

function resetResultImage() {
    const img = document.getElementById('resultImage');
    if (!img) return null;
    const next = img.nextElementSibling;
    if (next && next.classList.contains('skin-image-fallback')) next.remove();
    img.style.display = '';
    img.classList.remove('is-loaded');
    img.dataset.failed = '0';
    img.onerror = () => skinImageFailed(img);
    return img;
}

function skinImageFailed(img) {
    if (!img || img.dataset.failed === '1') return;
    img.dataset.failed = '1';
    const name = img.alt || 'Предмет';
    const fallback = document.createElement('div');
    fallback.className = 'skin-image-fallback';
    fallback.setAttribute('role', 'img');
    fallback.setAttribute('aria-label', name);
    const icon = document.createElement('span');
    icon.textContent = '✦';
    const label = document.createElement('small');
    label.textContent = 'Изображение недоступно';
    fallback.append(icon, label);

    // Не удаляем общий resultImage из DOM: его повторно используют
    // результаты открытия кейсов и апгрейдов.
    if (img.id === 'resultImage') {
        img.style.display = 'none';
        const next = img.nextElementSibling;
        if (next && next.classList.contains('skin-image-fallback')) next.remove();
        img.insertAdjacentElement('afterend', fallback);
        return;
    }
    img.replaceWith(fallback);
}

function imageHtml(url, name='') {
    const src = itemImage(url);
    if (!src) {
        return `<div class="skin-visual"><div class="skin-image-fallback" role="img" aria-label="${escapeHtml(name)}"><span>✦</span><small>Изображение загружается</small></div></div>`;
    }
    return `<div class="skin-visual"><img class="skin-image" src="${src}" alt="${escapeHtml(name)}" loading="lazy" decoding="async" onload="this.classList.add('is-loaded')" onerror="skinImageFailed(this)"></div>`;
}

async function api(path, method='GET', body=null) {

    const headers = {
        'X-Telegram-Init-Data': INIT_DATA
    };

    if (body !== null) {
        headers['Content-Type'] = 'application/json';
    }

    const response = await fetch(API_BASE + path, {
        method,
        headers,
        body: body !== null ? JSON.stringify(body) : null
    });

    let data = {};

    try {
        data = await response.json();
    } catch(e) {}

    if (!response.ok) {
        throw new Error(data.detail || data.message || `Ошибка сервера (HTTP ${response.status})`);
    }

    return data;
}


/* =====================================================
   BATTLE PASS
===================================================== */
let battlePassData = null;
let bpRefreshTimer = null;
const bpRewardPreview = [
  '5 🌑','7 🌑','10 🌑','Скин','15 🌑','10 🌑','25 🌑','12 🌑','15 🌑','30 🌑',
  '17 🌑','Скин','20 🌑','37 🌑','50 🌑','25 🌑','30 🌑','Скин','40 🌑','60 🌑',
  '50 🌑','Скин','62 🌑','75 🌑','Скин','87 🌑','100 🌑','Редкий скин','125 🌑','Эпик'
];
const bpPremiumPreview = [
  '15 🌑','Скин','25 🌑','35 🌑','Скин','40 🌑','50 🌑','Скин','60 🌑','Скин',
  '50 🌑','75 🌑','Скин','100 🌑','Эпик','75 🌑','100 🌑','Скин','125 🌑','150 🌑',
  '2 скина','150 🌑','Эпик','175 🌑','200 🌑','Скин','225 🌑','250 🌑','Эпик','Легендарный'
];
async function loadBattlePass(){
  const box=document.getElementById('bpDays'); if(!box)return;
  try{
    battlePassData=await api('/api/battle-pass');
    const d=battlePassData, progress=Number(d.progress_day||0), next=progress+1;
    document.getElementById('bpProgressText').textContent=`${progress} / 30 дней`;
    document.getElementById('bpProgressBar').style.width=(progress/30*100)+'%';
    document.getElementById('bpBadge').textContent=d.premium?'PREMIUM АКТИВЕН':'FREE';
    document.getElementById('bpPremiumButton').textContent=d.premium?'PREMIUM АКТИВЕН':'КУПИТЬ PREMIUM · 899 🌑';
    document.getElementById('bpPremiumButton').disabled=!!d.premium;
    document.getElementById('bpTimer').textContent=progress>=30?'Все дни пройдены':(d.ready?`День ${next} доступен`:`Следующий через ${formatBpTime(d.seconds_to_next)}`);
    const claimed=new Set((d.claims||[]).map(x=>`${x.day}:${x.track}`));
    box.innerHTML=Array.from({length:30},(_,i)=>{
      const day=i+1,done=day<=progress,cur=day===next&&d.ready;
      const icon=done?'✓':cur?'●':'🔒';
      const freeSkin=/скин|эпик/i.test(bpRewardPreview[i]);
      const freeReward=freeSkin?'<span class="bp-mystery-skin"><svg viewBox="0 0 48 20" aria-hidden="true"><path d="M2 7h8l3-4h8l3 4h7l3 3h11v4H32l-4-2h-7l-2 5h-5l1-6H7L5 9H2z" fill="currentColor"/></svg><i>?</i></span>':`<span>${bpRewardPreview[i]}</span>`;
      const canFree=cur&&!claimed.has(day+':free');
      const canPremium=cur&&d.premium&&!claimed.has(day+':premium');
      const freeHtml=canFree?`<button class="bp-reward-strip bp-free-reward bp-claim-reward" onclick="claimBattlePass('free')"><small>Забрать</small><strong>${freeReward}</strong></button>`:`<div class="bp-reward-strip bp-free-reward"><strong>${freeReward}</strong></div>`;
      const premText=bpPremiumPreview[i].replace(/💎/g,'🌑');
      const premHtml=canPremium?`<button class="bp-reward-strip bp-premium-reward bp-claim-reward" onclick="claimBattlePass('free')"><small>Забрать</small><strong>${premText}</strong></button>`:`<div class="bp-reward-strip bp-premium-reward"><strong>${premText}</strong></div>`;
      return `<div class="bp-day ${done?'done':cur?'current':'locked'}"><b>${icon} ДЕНЬ ${day}</b>${freeHtml}${premHtml}</div>`;
    }).join('');
    if(d.premium)document.getElementById('bpNote').textContent='PREMIUM активен: при получении доступного дня начисляются обе награды.';
  }catch(e){box.innerHTML=`<div class="empty">${escapeHtml(e.message||'Не удалось загрузить BATTLE PASS')}</div>`}
}
function formatBpTime(sec){sec=Math.max(0,Number(sec)||0);const h=Math.floor(sec/3600),m=Math.floor((sec%3600)/60),s=sec%60;return `${h}ч ${m}м ${s}с`}
async function claimBattlePass(track){
  try{const r=await api('/api/battle-pass/claim','POST',{track});notify(r.message||'Награда получена');await Promise.all([loadBattlePass(),loadMe(),loadInventory()]);}
  catch(e){notify(e.message)}
}
async function buyBattlePassPremium(){
  if(!confirm('Купить BATTLE PASS PREMIUM за 899 🌑? Награды за уже открытые дни будут выданы сразу.'))return;
  try{const r=await api('/api/battle-pass/premium','POST',{});notify(r.message||'PREMIUM активирован');await Promise.all([loadBattlePass(),loadMe(),loadInventory()]);}
  catch(e){notify(e.message)}
}
function toggleAvatarMenu(forceClose=false){const menu=document.getElementById('avatarMenu');if(!menu)return;if(forceClose)menu.classList.remove('open');else menu.classList.toggle('open')}
document.addEventListener('click',e=>{const menu=document.getElementById('avatarMenu'),avatar=document.getElementById('headerAvatar');if(menu&&!menu.contains(e.target)&&e.target!==avatar)menu.classList.remove('open')});

/* =====================================================
   NAVIGATION
===================================================== */

function showPage(name) {

    document.querySelectorAll('.page').forEach(p => {
        p.classList.remove('active');
    });

    document.querySelectorAll('.nav-btn').forEach(b => {
        b.classList.toggle(
            'active',
            b.dataset.page === name
        );
    });

    const page = document.getElementById('page-' + name);

    if (!page) return;

    page.classList.add('active');

    if (name === 'home') { loadBattlePass(); loadRace(); }

    if (name === 'upgrade') {
        loadInventory();
        loadTargets();
    }

    if (name === 'inventory') {
        loadInventory();
        loadReferrals();
    }

    if (name === 'tasks') loadTasks();
    if (name === 'race') loadRace();

    if (name === 'profile') {
        loadMe();
    }

    if (tg) {
        tg.BackButton.hide();
    }

    window.scrollTo(0, 0);
}


function showBackButton() {
    if (tg) {
        tg.BackButton.show();

        tg.BackButton.onClick(() => {
            showPage('home');
        });
    }
}


/* =====================================================
   PROFILE
===================================================== */

async function loadMe() {

    try {

        profile = await api('/api/me');
        const adminTasks=document.getElementById('adminTasksPanel');
        const adminRace=document.getElementById('adminRacePanel');
        if(adminTasks) adminTasks.style.display=profile.is_admin?'block':'none';
        if(adminRace) adminRace.style.display=profile.is_admin?'block':'none';
        if(profile.is_admin) loadBroadcastHistory();

        const headerBalance=document.getElementById('headerBalance');
        if(headerBalance) headerBalance.textContent=money(profile.balance_cents);

        const earnedEl=document.getElementById('earned'); if(earnedEl) earnedEl.textContent=money(profile.earned_cents)+' 🌑';
        const referralsEl=document.getElementById('referrals'); if(referralsEl) referralsEl.textContent=profile.referrals||0;
        const ordersEl=document.getElementById('orders'); if(ordersEl) ordersEl.textContent=profile.orders||0;

        document.getElementById('profileRefs').textContent =
            profile.referrals || 0;
        ['inviteTotal','inviteActive'].forEach(id=>{const e=document.getElementById(id);if(e)e.textContent=(id==='inviteTotal'?(profile.referrals_total??profile.referrals):(profile.referrals||0));});
        const ie=document.getElementById('inviteEarned'); if(ie) ie.textContent=money(profile.referral_earned_cents||0)+' 🪙';

        document.getElementById('profileOrders').textContent =
            profile.orders || 0;

        document.getElementById('profileName').textContent =
            profile.name || 'Игрок JAKONI';

        document.getElementById('profileId').textContent =
            'ID: ' + profile.id;

        const initial = (
            profile.name || 'J'
        ).trim().charAt(0).toUpperCase();

        document.getElementById('profileAvatar').textContent =
            initial;

        document.getElementById('headerAvatar').textContent =
            initial;

        document.getElementById('refLink').textContent =
            profile.referral_link || 'Ссылка недоступна';
        const raceLink = document.getElementById('raceRefLink');
        if (raceLink) raceLink.textContent = profile.referral_link || 'Ссылка недоступна';

        document.getElementById('tradeUrl').value =
            profile.steam_trade_url || '';

        renderHistory(profile.history || []);

    } catch(e) {
        notify(e.message);
    }
}


function renderHistory(rows) {

    const el = document.getElementById('historyList');

    if (!rows.length) {
        el.innerHTML = '<div class="empty">Пока нет операций</div>';
        return;
    }

    el.innerHTML = rows.map(x => {

        const positive = x.amount_cents >= 0;

        return `
            <div class="history-row">
                <div>
                    <b>${escapeHtml(x.reason)}</b>
                    <div class="muted" style="margin-top:4px">
                        ${escapeHtml(x.created_at)}
                    </div>
                </div>

                <b style="color:${positive ? 'var(--green)' : 'var(--red)'}">
                    ${positive ? '+' : ''}${money(x.amount_cents)} 🌑
                </b>
            </div>
        `;

    }).join('');
}


/* =====================================================
   CASES
===================================================== */

async function loadCases() {
    try {
        const data = await api('/api/cases');
        cases = data.cases || [];
        document.getElementById('caseGrid').innerHTML = cases.map(c => {
            const isPromo = !!c.promo_only || c.id === 'promo_free';
            const isDailyFree = !!c.daily_free || c.id === 'daily_free';
            return `<div class="case-card ${(isPromo || isDailyFree) ? 'promo-case-card' : ''}" onclick="selectCase('${escapeHtml(c.id)}')">
                <div class="case-tag">${(isPromo || isDailyFree) ? 'FREE' : 'JAKONI'}</div>
                <div class="case-art">
                    ${c.case_image_url ? imageHtml(c.case_image_url, c.name) : `<span style="font-size:52px">${escapeHtml(c.emoji || '🎁')}</span>`}
                </div>
                <h3>${escapeHtml(c.name)}</h3>
                <div class="case-price">${isPromo ? '🎟️ ПО ПРОМОКОДУ' : (isDailyFree ? '🎁 БЕСПЛАТНО · 1 РАЗ В 24 ЧАСА' : `⚡ ${money(c.price_cents)} 🌑`)}</div>
            </div>`;
        }).join('');
    } catch(e) { notify(e.message); }
}


async function selectCase(id) {
    try {
        const data = await api('/api/cases/' + encodeURIComponent(id));
        currentCase = data.case;
        caseItems = data.items || [];
        document.getElementById('caseTitle').textContent = currentCase.name;
        const isPromo = currentCase.id === 'promo_free';
        const isDailyFree = currentCase.id === 'daily_free';
        document.getElementById('casePrice').textContent = isPromo ? 'БЕСПЛАТНО ПО ПРОМОКОДУ' : (isDailyFree ? 'БЕСПЛАТНО · 1 РАЗ В 24 ЧАСА' : 'Цена: ' + money(currentCase.price_cents) + ' 🌑');
        document.querySelector('.promo-open-box')?.remove();
        const countBox = document.getElementById('openCountBox');
        countBox.style.display = (isPromo || isDailyFree) ? 'none' : 'block';
        const openBtn = document.getElementById('openCaseBtn');
        openBtn.textContent = isPromo ? '🎟️ АКТИВИРОВАТЬ ПРОМОКОД' : (isDailyFree ? '🎁 ОТКРЫТЬ БЕСПЛАТНО' : '🔥 ОТКРЫТЬ КЕЙС');
        if (isPromo) {
            openBtn.insertAdjacentHTML('beforebegin', `<div class="promo-open-box"><input id="promoCodeInput" class="trade-input" placeholder="ВВЕДИ ПРОМОКОД" maxlength="64"><div class="muted" style="font-size:10px;margin-top:6px">Промокод выдаёт случайный предмет из этого кейса.</div></div>`);
        }
        document.getElementById('caseItems').innerHTML = caseItems.map(x => `<div class="item-card">${imageHtml(x.image_url, x.name)}<b>${escapeHtml(x.display_name || x.name)}</b><small>${money(x.price_cents)} 🌑</small></div>`).join('');
        setOpenCount(1);
        createRoulette(caseItems);
        showPage('case');
        showBackButton();
    } catch(e) { notify(e.message); }
}

function setOpenCount(count) {
    count = [1,3,5].includes(Number(count)) ? Number(count) : 1;
    window.openCaseCount = count;
    document.querySelectorAll('.open-count-btn').forEach(btn => btn.classList.toggle('active', Number(btn.dataset.count) === count));
    const total = (Number(currentCase?.price_cents || 0) * count) / 100;
    const label = count === 1 ? 'кейс' : 'кейса';
    const el = document.getElementById('openTotal');
    if (el) el.textContent = `${count} ${label} · ${total.toFixed(2)} 🌑`;
}


/* =====================================================
   ROULETTE
===================================================== */

function createRoulette(items, finalItem=null, durationMs=3000) {
    const track = document.getElementById('rouletteTrack');
    const list = [];
    const rounds = finalItem ? 52 : 34;
    for (let i = 0; i < rounds; i++) list.push(items[Math.floor(Math.random() * items.length)]);
    if (finalItem) list.push(finalItem); else list.push(items[0]);
    track.style.transition = 'none';
    track.style.transform = 'translateX(0px)';
    track.innerHTML = list.map(x => `<div class="roulette-card">${imageHtml(x.image_url, x.name)}<small>${escapeHtml(x.display_name || x.name)}</small></div>`).join('');
    return new Promise(resolve => {
        requestAnimationFrame(() => requestAnimationFrame(() => {
            if (!finalItem) { resolve(); return; }
            const cards = track.children, winner = cards[cards.length - 1], box = track.parentElement;
            const distance = (winner.offsetLeft + winner.offsetWidth / 2) - box.clientWidth / 2;
            track.style.transition = `transform ${durationMs}ms cubic-bezier(.08,.78,.08,1)`;
            track.style.transform = `translateX(${-distance}px)`;
            setTimeout(() => { winner.classList.add('winner'); resolve(); }, durationMs + 80);
        }));
    });
}

async function openCase() {
    if (!currentCase || busy) return;
    if (currentCase.id === 'promo_free') {
        const code = document.getElementById('promoCodeInput')?.value.trim();
        if (!code) { notify('Введи промокод'); return; }
        busy = true; const btn = document.getElementById('openCaseBtn'); btn.disabled = true; btn.textContent = '⏳ АКТИВИРУЕМ...';
        try {
            const result = await api('/api/promocode/redeem', 'POST', {code});
            await createRoulette(caseItems, {name:result.item.name,display_name:result.item.name,image_url:result.item.image_url,price_cents:result.item.value_cents},2600);
            showBatchResults([result.item], '🎁 БЕСПЛАТНЫЙ ДРОП!');
            await loadInventory(); await loadFeed(); await loadMe();
        } catch(e) { notify(e.message); }
        finally { busy=false; btn.disabled=false; btn.textContent='🎟️ АКТИВИРОВАТЬ ПРОМОКОД'; }
        return;
    }
    const count = window.openCaseCount || 1;
    busy=true; const btn=document.getElementById('openCaseBtn'); btn.disabled=true; btn.textContent=`⏳ ОТКРЫВАЕМ ${count}×...`;
    try {
        const result=await api('/api/cases/open','POST',{case_id:currentCase.id,count});
        const results=result.items || [result.item];
        for (const item of results) await createRoulette(caseItems,{name:item.name,display_name:item.name,image_url:item.image_url,price_cents:item.value_cents},count===1?3200:1500);
        showBatchResults(results,count===1?'🔥 ТВОЙ ДРОП!':`🔥 ${count} ДРОПА!`);
        await loadMe(); await loadInventory(); await loadFeed();
    } catch(e) { notify(e.message); }
    finally { busy=false; btn.disabled=false; btn.textContent=currentCase?.id==='daily_free'?'🎁 ОТКРЫТЬ БЕСПЛАТНО':'🔥 ОТКРЫТЬ КЕЙС'; }
}

function showBatchResults(items,title) {
    const single=document.getElementById('resultSingle'), batch=document.getElementById('resultBatch');
    if(items.length===1){
        single.style.display='block'; batch.style.display='none';
        const resultImage = resetResultImage();
        if (resultImage) {
            resultImage.src=items[0].image_url||'';
            resultImage.alt=items[0].name || 'Предмет';
            if (!items[0].image_url) skinImageFailed(resultImage);
        }
        document.getElementById('resultTitle').textContent=title;
        document.getElementById('resultName').textContent=items[0].name;
        document.getElementById('resultValue').textContent=money(items[0].value_cents)+' 🌑';
    } else {
        single.style.display='none'; batch.style.display='grid';
        batch.innerHTML=items.map(x=>`<div class="result-batch-card">${imageHtml(x.image_url,x.name)}<b>${escapeHtml(x.name)}</b><span>${money(x.value_cents)} 🌑</span></div>`).join('');
    }
    document.getElementById('resultModal').classList.add('show');
}


function closeResult() {

    document.getElementById('resultModal').classList.remove('show');

    loadInventory();
    loadFeed();
}


/* =====================================================
   LIVE DROP
===================================================== */

async function loadFeed() {

    try {

        const data = await api('/api/live');

        document.getElementById('onlineCount').textContent =
            data.online || 0;

        const drops = data.drops || [];

        document.getElementById('liveFeed').innerHTML =
            drops.length ? drops.map(x => `
                <div class="live-item">

                    ${imageHtml(x.image, x.item)}

                    <b>${escapeHtml(x.name)}</b>

                    <small>+${money(x.value)} 🌑</small>

                </div>
            `).join('') :
            '<div class="empty">Пока нет дропов</div>';

    } catch(e) {}
}


async function presence() {

    try {
        await api('/api/presence', 'POST', {});
    } catch(e) {}
}


/* =====================================================
   INVENTORY
===================================================== */

async function loadInventory() {

    try {

        const data = await api('/api/inventory');

        inventory = data.items || [];
        window.inventoryStats = data.stats || {opened_cases:0,upgrades:0,activated_promocodes:0};

        renderInventory();

        renderUpgradeSources();

    } catch(e) {
        notify(e.message);
    }
}


function renderInventory() {

    const el = document.getElementById('inventoryList');

    const stats = window.inventoryStats || {opened_cases:0,upgrades:0,activated_promocodes:0};
    if (!inventory.length) {
        el.innerHTML = `<div class="panel" style="padding:12px;margin:10px 0;display:grid;grid-template-columns:repeat(3,1fr);gap:8px;text-align:center"><div><b>${Number(stats.opened_cases||0)}</b><small class="muted" style="display:block">Открыто кейсов</small></div><div><b>${Number(stats.upgrades||0)}</b><small class="muted" style="display:block">Апгрейдов</small></div><div><b>${Number(stats.activated_promocodes||0)}</b><small class="muted" style="display:block">Промокодов</small></div></div><div class="panel empty">🎒 ТВОЙ ИНВЕНТАРЬ ПОКА ПУСТ.<br><br>Открой кейс и получи первый предмет!</div>`;
        return;
    }

    const statsHtml = `<div class="panel" style="padding:12px;margin:10px 0;display:grid;grid-template-columns:repeat(3,1fr);gap:8px;text-align:center"><div><b>${Number(stats.opened_cases||0)}</b><small class="muted" style="display:block">Открыто кейсов</small></div><div><b>${Number(stats.upgrades||0)}</b><small class="muted" style="display:block">Апгрейдов</small></div><div><b>${Number(stats.activated_promocodes||0)}</b><small class="muted" style="display:block">Промокодов</small></div></div>`;
    el.innerHTML = statsHtml + inventory.map(x => {

        const status = x.status === 'available'
            ? 'Доступен'
            : 'Заявка на вывод';

        return `
            <div class="inventory-card">

                ${imageHtml(x.image, x.name)}

                <div class="inventory-details">
                    <b>${escapeHtml(x.name)}</b>

                    <small>${money(x.value_cents)} 🌑</small>

                    <div class="muted" style="font-size:9px;margin-top:5px">
                        ${status}
                    </div>
                </div>

                <div class="inventory-actions">

                    ${x.status === 'available' ? `
                        <button onclick="sellItem(${x.id})">ПРОДАТЬ</button>
                        <button onclick="exchangeItem(${x.id})">ОБМЕНЯТЬ</button>
                        ${Number(x.value_cents||0) >= 8500
                            ? `<button onclick="withdraw(${x.id})">ВЫВЕСТИ</button>`
                            : `<button disabled title="Минимальная стоимость — 85 🌑">МИНИМУМ 85 🌑</button>`}
                    ` : ''}

                </div>

            </div>
        `;

    }).join('');
}


let exchangePicker = {itemId:null, page:1, pages:1, busy:false, targets:[]};

function closeExchangePicker(){document.getElementById('exchangePickerModal')?.remove();exchangePicker={itemId:null,page:1,pages:1,busy:false,targets:[]};}

async function exchangeItem(id) {
    const item = inventory.find(x => Number(x.id) === Number(id));
    if (!item) return;
    exchangePicker={itemId:Number(id),page:1,pages:1,busy:false,targets:[]};
    document.getElementById('exchangePickerModal')?.remove();
    const modal=document.createElement('div');
    modal.id='exchangePickerModal';modal.className='exchange-modal-backdrop';
    modal.innerHTML=`<div class="exchange-modal" role="dialog" aria-modal="true">
      <div class="exchange-modal-head"><div><b>🔄 Выбери предмет для обмена</b><small>Доступны скины стоимостью до ${money(item.value_cents)} 🌑</small></div><button class="exchange-close" onclick="closeExchangePicker()">×</button></div>
      <div id="exchangeTargetList" class="exchange-target-list"><div class="exchange-empty">Загружаем подходящие скины...</div></div>
      <div class="exchange-modal-foot"><small id="exchangePageInfo">Страница 1</small><div style="display:flex;gap:7px"><button id="exchangePrev" class="secondary-btn" onclick="changeExchangePage(-1)" disabled>←</button><button id="exchangeNext" class="secondary-btn" onclick="changeExchangePage(1)" disabled>→</button></div></div>
    </div>`;
    modal.addEventListener('click',e=>{if(e.target===modal)closeExchangePicker();});
    document.body.appendChild(modal);
    await loadExchangeTargets();
}

async function loadExchangeTargets(){
    if(exchangePicker.busy||!exchangePicker.itemId)return;
    exchangePicker.busy=true;
    const list=document.getElementById('exchangeTargetList');
    if(list)list.innerHTML='<div class="exchange-empty">Загружаем подходящие скины...</div>';
    try{
        const d=await api(`/api/inventory/exchange-targets?item_id=${exchangePicker.itemId}&page=${exchangePicker.page}`);
        exchangePicker.page=Number(d.page||1);exchangePicker.pages=Number(d.pages||1);
        if(!d.items?.length){list.innerHTML='<div class="exchange-empty">Нет подходящих предметов для обмена.</div>';}
        else { exchangePicker.targets=d.items; list.innerHTML=d.items.map((x,i)=>`<button class="exchange-target" onclick="selectExchangeTarget(${i})"><img src="${escapeHtml(x.image_url||'')}" alt="" onerror="this.style.visibility='hidden'"><span><b>${escapeHtml(x.display_name||x.name)}</b><small>Из каталога апгрейдов</small></span><strong>${money(x.value_cents)} 🌑</strong></button>`).join(''); }
        const info=document.getElementById('exchangePageInfo');if(info)info.textContent=`${exchangePicker.page} / ${exchangePicker.pages} · ${d.total} скинов`;
        const prev=document.getElementById('exchangePrev'),next=document.getElementById('exchangeNext');if(prev)prev.disabled=exchangePicker.page<=1;if(next)next.disabled=exchangePicker.page>=exchangePicker.pages;
    }catch(e){if(list)list.innerHTML=`<div class="exchange-empty">${escapeHtml(e.message)}</div>`;}
    finally{exchangePicker.busy=false;}
}

async function changeExchangePage(delta){const next=exchangePicker.page+delta;if(next<1||next>exchangePicker.pages)return;exchangePicker.page=next;await loadExchangeTargets();}

function selectExchangeTarget(index){const target=exchangePicker.targets[index];if(target)confirmInventoryExchange(exchangePicker.itemId,target.name);}

async function confirmInventoryExchange(id,targetName){
    if(!confirm('Обменять предмет на выбранный скин?'))return;
    try{const result=await api('/api/inventory/exchange','POST',{item_id:id,target_name:targetName});closeExchangePicker();notify(result.message||'Обмен выполнен');await loadInventory();await loadMe();}
    catch(e){notify(e.message);}
}

let referralPage=1,referralPages=1,referralLoading=false;
async function loadReferrals(){
    const list=document.getElementById('referralList');if(!list||referralLoading)return;
    referralLoading=true;list.innerHTML='<div class="empty">Загрузка рефералов...</div>';
    try{
        const d=await api(`/api/referrals?page=${referralPage}`);referralPage=Number(d.page||1);referralPages=Number(d.pages||1);
        list.innerHTML=(d.items||[]).map(r=>{
            const avatar=r.avatar?`<img class="referral-avatar" src="${escapeHtml(r.avatar)}" alt="" onerror="this.style.display='none'">`:`<div class="referral-avatar referral-avatar-fallback">${escapeHtml((r.name||'И').charAt(0).toUpperCase())}</div>`;
            const invited=r.invited_at?escapeHtml(String(r.invited_at)):'—';
            const activated=r.activated_at?escapeHtml(r.activated_at):'ещё не открывал Mini App';
            const last=r.last_active_at?`Последняя активность: ${escapeHtml(r.last_active_at)}`:'Активность не зафиксирована';
            return `<div class="referral-row">${avatar}<div class="referral-main"><b>${escapeHtml(r.name||'Игрок')}</b><small>Приглашён: ${invited}<br>Активирован: ${activated}<br>${last}</small></div><span class="referral-status ${r.active?'active':'inactive'}">${r.active?'АКТИВЕН':'НЕАКТИВЕН'}</span></div>`;
        }).join('')||'<div class="empty">Пока нет приглашённых друзей</div>';
        const info=document.getElementById('referralPageInfo');if(info)info.textContent=`Страница ${referralPage} из ${referralPages}`;
        const prev=document.getElementById('referralPrev'),next=document.getElementById('referralNext');if(prev)prev.disabled=referralPage<=1;if(next)next.disabled=referralPage>=referralPages;
    }catch(e){list.innerHTML=`<div class="empty">${escapeHtml(e.message)}</div>`;}
    finally{referralLoading=false;}
}
async function changeReferralPage(delta){const next=referralPage+delta;if(next<1||next>referralPages)return;referralPage=next;await loadReferrals();}

async function sellItem(id) {
    if (!confirm('Продать предмет по зафиксированной цене и получить луны на баланс?')) return;
    try {
        const result = await api('/api/inventory/sell', 'POST', {item_id:id});
        notify(result.message || 'Предмет продан');
        await loadInventory();
        await loadMe();
    } catch(e) { notify(e.message); }
}


async function saveTrade() {

    const url = document.getElementById('tradeUrl').value.trim();

    try {

        await api('/api/trade-url', 'POST', {
            url
        });

        notify('Steam Trade URL сохранён!');

    } catch(e) {
        notify(e.message);
    }
}


async function withdraw(id) {

    if (!confirm('Создать заявку на вывод этого предмета?')) {
        return;
    }

    try {

        const result = await api('/api/withdraw', 'POST', {
            item_id:id
        });

        notify(result.message || 'Заявка создана');

        await loadInventory();

    } catch(e) {
        notify(e.message);
    }
}


/* =====================================================
   UPGRADE
===================================================== */

async function loadTargets() {

    try {

        const data = await api('/api/upgrade/targets');

        targets = data.targets || [];
        const countEl = document.getElementById('upgradeCatalogCount');
        if (countEl) countEl.textContent = `${Number(data.catalog_count ?? targets.length)}/${Number(data.catalog_goal || 170)}`;
        renderTargets();
        if (data.catalog_loading) setTimeout(() => loadTargets(), 15000);

    } catch(e) {
        notify(e.message);
    }
}


function sortUpgradeLists(){
    renderUpgradeSources(); renderTargets();
}

function renderUpgradeSources() {

    const el = document.getElementById('upgradeSources');

    const available = inventory.filter(x => x.status === 'available').sort((a,b)=>{const d=a.value_cents-b.value_cents;return document.getElementById('sourceSort')?.value==='desc'?-d:d;});

    if (!available.length) {

        el.innerHTML = '<div class="empty">Нет предметов</div>';

        return;
    }

    el.innerHTML = available.map(x => `
        <div
            class="upgrade-item ${selectedSource?.id === x.id ? 'selected' : ''}"
            onclick="selectSource(${x.id})"
        >
            ${imageHtml(x.image, x.name)}

            <b>${escapeHtml(x.name)}</b>

            <small>${money(x.value_cents)} 🌑</small>
        </div>
    `).join('');
}


function renderTargets() {

    const el = document.getElementById('upgradeTargets');

    if (!targets.length) {
        el.innerHTML = '<div class="empty">Каталог Steam наполняется. Цены и иконки загружаются…</div>';
        return;
    }

    const sortedTargets=[...targets].sort((a,b)=>{const d=a.value_cents-b.value_cents;return document.getElementById('targetSort')?.value==='desc'?-d:d;});
    el.innerHTML = sortedTargets.map((x, index) => `
        <div
            class="upgrade-item ${selectedTarget?.name === x.name ? 'selected' : ''}"
            data-target="${escapeHtml(x.name)}" onclick="selectTargetFromElement(this)"
        >
            ${imageHtml(x.image_url, x.display_name)}

            <b>${escapeHtml(x.display_name)}</b>

            <small>${money(x.value_cents)} 🌑</small>
        </div>
    `).join('');
}


function selectSource(id) {

    selectedSource = inventory.find(
        x => x.id === id
    );

    renderUpgradeSources();

    updateChance();
}


function selectTargetFromElement(el) {
    const name = el?.dataset?.target || '';
    selectedTarget = targets.find(x => x.name === name) || null;
    renderTargets();
    updateChance();
}


function updateChance() {
    let chance = 0;
    const addMoon = Math.max(0, Number(document.getElementById('upgradeAddBalance')?.value || 0));
    if (selectedSource && selectedTarget && Number(selectedTarget.value_cents) > Number(selectedSource.value_cents)) {
        chance = Math.max(0.01, Math.min(90, Math.round(((Number(selectedSource.value_cents) + Math.round(addMoon*100)) * 0.70 / Number(selectedTarget.value_cents)) * 10000) / 100));
    }
    const wheel = document.getElementById('upgradeAnimation');
    if (wheel) {
        wheel.style.setProperty('--chance-angle', (chance * 3.6) + 'deg');
        document.getElementById('wheelChance').textContent = chance.toFixed(2).replace(/\.00$/,'') + '%';
    }
    const btn=document.getElementById('upgradeBtn');
    if(btn) btn.disabled=!!(selectedSource && selectedTarget && Number(selectedTarget.value_cents)<=Number(selectedSource.value_cents));
}


async function doUpgrade() {

    if (busy) return;

    if (!selectedSource || !selectedTarget) {
        notify('Сначала выбери исходный предмет и цель');
        return;
    }

    busy = true;

    const btn = document.getElementById('upgradeBtn');
    const animation = document.getElementById('upgradeAnimation');
    const pointer = document.getElementById('wheelPointer');

    btn.disabled = true;
    btn.textContent = '⚡ АПГРЕЙД ЗАПУЩЕН...';

    animation.classList.add('show', 'spinning');

    pointer.style.transition = 'none';
    pointer.style.transform = 'translateX(-50%) rotate(0deg)';
    void pointer.offsetWidth;

    try {

        // Сервер принимает решение о выигрыше.
        const result = await api('/api/upgrade', 'POST', {
            item_id:selectedSource.id,
            target_name:selectedTarget.name,
            add_balance_cents:Math.round(Math.max(0, Number(document.getElementById('upgradeAddBalance')?.value || 0))*100)
        });

        // Outcome is decided by backend; animation only visualizes that outcome.
        const chance = Number(result.chance || 0);
        const successArc = chance * 3.6;
        const stopAngle = result.win
            ? (4 + Math.random() * Math.max(1, successArc - 8))
            : (successArc + 8 + Math.random() * Math.max(1, 352 - successArc));
        const finalRotation = 360 * 5 + stopAngle;
        pointer.style.transition = 'transform 3.4s cubic-bezier(.12,.72,.08,1)';
        pointer.style.transform = `translateX(-50%) rotate(${finalRotation}deg)`;
        await new Promise(resolve => setTimeout(resolve, 3500));
        animation.classList.remove('show', 'spinning');

        // This modal is shared with case-opening results. Reset its mode before
        // rendering upgrade output, otherwise a previous multi-drop case can remain visible.
        const resultSingle = document.getElementById('resultSingle');
        const resultBatch = document.getElementById('resultBatch');
        resultSingle.style.display = 'block';
        resultBatch.style.display = 'none';
        resultBatch.innerHTML = '';

        if (result.win && result.target_item) {

            const item = result.target_item;

            const resultImage = resetResultImage();
            if (resultImage) {
                resultImage.src = item.image_url || '';
                resultImage.alt = item.display_name || item.name || 'Предмет апгрейда';
                if (!item.image_url) skinImageFailed(resultImage);
            }

            document.getElementById('resultTitle').textContent =
                '⚡ АПГРЕЙД УДАЛСЯ!';

            document.getElementById('resultName').textContent =
                item.display_name || item.name;

            document.getElementById('resultValue').textContent =
                money(item.value_cents) + ' 🌑';

        } else {

            const resultImage = resetResultImage();
            if (resultImage) {
                resultImage.removeAttribute('src');
                resultImage.alt = '';
            }

            document.getElementById('resultTitle').textContent =
                '💥 НЕ ПОВЕЗЛО!';

            document.getElementById('resultName').textContent =
                'Предмет потерян. Попробуй ещё раз!';

            document.getElementById('resultValue').textContent =
                result.chance + '% шанс';

        }

        document.getElementById('resultModal').classList.add('show');

        selectedSource = null;
        selectedTarget = null;

        updateChance();

        await loadInventory();
        await loadFeed();
        await loadMe();

    } catch(e) {

        animation.classList.remove('show', 'spinning');

        notify(e.message);

    } finally {

        busy = false;

        btn.disabled = false;
        btn.textContent = '⚡ ЗАПУСТИТЬ АПГРЕЙД';
    }
}


/* =====================================================
   MINES
===================================================== */

async function startMines() {

    if (busy) return;

    const stake = Math.round(
        Number(document.getElementById('mineStake').value) * 100
    );

    const mines = Number(
        document.getElementById('mineCount').value
    );

    if (!stake || stake < 100 || stake > 100000) {
        notify('Ставка должна быть от 1 до 1000 🌑');
        return;
    }

    if (mines < 2 || mines > 24) {
        notify('Количество мин: от 2 до 24');
        return;
    }

    try {

        const result = await api('/api/mines/start', 'POST', {
            stake,
            mines
        });

        currentGame = {
            session_id:result.session_id,
            stake,
            mines,
            revealed:[]
        };

        mineMultiplier = 1;
        minePayout = 0;

        document.getElementById('mineMultiplier').textContent =
            '1.00x';

        document.getElementById('minePayout').textContent =
            '0.00 🌑';

        document.getElementById('minesGrid').innerHTML =
            Array.from({length:25}, (_,i) => `
                <button class="mine-cell" id="mine-${i}" onclick="revealCell(${i})">
                    ?
                </button>
            `).join('');

        document.getElementById('cashoutBtn').style.display =
            'block';

        await loadMe();

        notify('Игра началась! Удачи!');

    } catch(e) {
        notify(e.message);
    }
}


async function revealCell(cell) {

    if (!currentGame) return;

    if (currentGame.revealed.includes(cell)) return;

    const button = document.getElementById('mine-' + cell);

    button.disabled = true;

    try {

        const result = await api('/api/mines/reveal', 'POST', {
            session_id:currentGame.session_id,
            cell
        });

        currentGame.revealed = result.revealed || [];

        if (result.mine) {

            (result.mine_cells || []).forEach(i => {

                const el = document.getElementById('mine-' + i);

                if (el) {
                    el.textContent = '💣';
                    el.classList.add('boom');
                }
            });

            button.textContent = '💥';
            button.classList.add('boom');

            notify('БАХ! Ты попал на мину.');

            currentGame = null;

            document.getElementById('cashoutBtn').style.display =
                'none';

            await loadMe();

            return;
        }

        button.textContent = '💎';
        button.classList.add('safe');

        mineMultiplier = result.multiplier;
        minePayout = result.payout_cents;

        document.getElementById('mineMultiplier').textContent =
            mineMultiplier.toFixed(2) + 'x';

        document.getElementById('minePayout').textContent =
            money(minePayout) + ' 🌑';

    } catch(e) {

        button.disabled = false;

        notify(e.message);
    }
}


async function cashout() {

    if (!currentGame) return;

    try {

        const result = await api('/api/mines/cashout', 'POST', {
            session_id:currentGame.session_id
        });

        notify(
            'Ты забрал ' + money(result.payout_cents) + ' 🌑!'
        );

        currentGame = null;

        document.getElementById('cashoutBtn').style.display =
            'none';

        await loadMe();

    } catch(e) {
        notify(e.message);
    }
}


/* =====================================================
   TASKS & REFERRAL RACE
===================================================== */
let currentBroadcastId = null;
let broadcastMediaData = '';
let broadcastMediaName = '';

document.addEventListener('change', async (event) => {
    if (event.target?.id !== 'broadcastMedia') return;
    const file = event.target.files?.[0];
    const preview = document.getElementById('broadcastMediaPreview');
    broadcastMediaData = ''; broadcastMediaName = '';
    if (!file) { preview.textContent = 'Файл не выбран'; return; }
    if (file.size > 20 * 1024 * 1024) { event.target.value=''; preview.textContent='Файл больше 20 МБ'; notify('Максимальный размер файла — 20 МБ'); return; }
    const type = document.getElementById('broadcastMediaType').value;
    const valid = type==='photo' ? file.type.startsWith('image/') && file.type!=='image/gif' : type==='video' ? file.type==='video/mp4' : file.type==='image/gif';
    if (!valid) { event.target.value=''; preview.textContent='Формат не соответствует выбранному типу'; notify('Выбери файл подходящего формата'); return; }
    const dataUrl = await new Promise((resolve,reject)=>{const reader=new FileReader();reader.onload=()=>resolve(reader.result);reader.onerror=reject;reader.readAsDataURL(file);});
    broadcastMediaData = String(dataUrl).split(',')[1] || ''; broadcastMediaName=file.name;
    preview.textContent = `Выбрано: ${file.name} · ${(file.size/1024/1024).toFixed(2)} МБ`;
});

function readBroadcastButtons() {
    const lines=(document.getElementById('broadcastButtons')?.value||'').split('\n').map(x=>x.trim()).filter(Boolean);
    return lines.map(line=>{const parts=line.split('|');return {text:(parts.shift()||'').trim(),url:parts.join('|').trim()};});
}

function previewBroadcast() {
    const text=document.getElementById('broadcastText').value.trim();
    const box=document.getElementById('broadcastPreview');
    if(!text){notify('Добавь текст сообщения');return;}
    const buttons=readBroadcastButtons();
    box.style.display='block';
    box.innerHTML=`<div style="font-weight:900;color:var(--gold);margin-bottom:8px">ПРЕДПРОСМОТР · JAKONI UP</div>${escapeHtml(text).replace(/&lt;(\/?)(b|i|u|s|code|pre)&gt;/gi,'<$1$2>').replace(/&lt;a href=&quot;([^&]+)&quot;&gt;([\s\S]*?)&lt;\/a&gt;/gi,'$2')}<div style="margin-top:10px;display:flex;flex-wrap:wrap;gap:6px">${buttons.map(b=>`<span class="secondary-btn">${escapeHtml(b.text||'Кнопка')}</span>`).join('')}</div>`;
}

async function createBroadcast() {
    try {
        const text=document.getElementById('broadcastText').value.trim();
        if(!text){notify('Добавь текст сообщения');return;}
        const data=await api('/api/admin/broadcasts','POST',{
            title:document.getElementById('broadcastTitle').value.trim()||'Рассылка', text,
            target:document.getElementById('broadcastTarget').value,
            media_type:broadcastMediaData?document.getElementById('broadcastMediaType').value:'',
            media_data:broadcastMediaData, media_name:broadcastMediaName, buttons:readBroadcastButtons()
        });
        currentBroadcastId=data.id;
        document.getElementById('broadcastDraftActions').style.display='flex';
        notify('Рассылка сохранена. Отправь тест перед запуском.');
        await loadBroadcastHistory();
    } catch(e){notify(e.message);}
}

async function testBroadcast(){if(!currentBroadcastId){notify('Сначала сохрани рассылку');return;}try{await api(`/api/admin/broadcasts/${currentBroadcastId}/test`,'POST',{});notify('Тестовое сообщение отправлено тебе в Telegram');}catch(e){notify(e.message);}}

async function startBroadcast(){if(!currentBroadcastId)return;if(!confirm('Запустить массовую рассылку? Сообщение получат выбранные пользователи.'))return;try{const d=await api(`/api/admin/broadcasts/${currentBroadcastId}/start`,'POST',{});notify(`Рассылка запущена · ${d.total} получателей`);await loadBroadcastHistory();}catch(e){notify(e.message);}}

async function loadBroadcastHistory(){
    const el=document.getElementById('broadcastHistory');if(!el||!profile?.is_admin)return;
    try{const d=await api('/api/admin/broadcasts');el.innerHTML=d.campaigns.map(c=>{const pct=c.total?Math.round((c.sent+c.failed)/c.total*100):0;return `<div class="admin-task-row" style="display:block"><div style="display:flex;justify-content:space-between;gap:8px"><b>#${c.id} · ${escapeHtml(c.title)}</b><b>${c.status==='completed'?'ГОТОВО':c.status==='sending'?'ОТПРАВКА':c.status==='paused'?'ПАУЗА':'ЧЕРНОВИК'}</b></div><small>${c.sent}/${c.total} доставлено · ошибок ${c.failed} · ${c.target==='active_7d'?'Активные 7 дней':'Все активные'}</small><div class="broadcast-progress"><span style="width:${pct}%"></span></div>${c.status==='draft'||c.status==='paused'?`<button class="secondary-btn" style="margin-top:7px" onclick="currentBroadcastId=${c.id};document.getElementById('broadcastDraftActions').style.display='flex';startBroadcast()">ЗАПУСТИТЬ / ПРОДОЛЖИТЬ</button>`:''}</div>`;}).join('')||'Рассылок пока нет';}
    catch(e){el.textContent=e.message;}
}

if (!window._broadcastHistoryTimer) window._broadcastHistoryTimer=setInterval(()=>{if(profile?.is_admin)loadBroadcastHistory();},5000);

function toggleTaskChannel() {
    const type = document.getElementById('adminTaskType')?.value;
    const field = document.getElementById('adminTaskChannel');
    if (field) field.style.display = type === 'telegram_subscription' ? 'block' : 'none';
}

async function loadTasks() {
    const el = document.getElementById('tasksList');
    try {
        const data = await api('/api/tasks');
        if (!data.tasks?.length) {
            el.innerHTML = '<div class="empty">Активных заданий пока нет</div>';
        } else {
            el.innerHTML = data.tasks.map(t => {
                const subscription = t.task_type === 'telegram_subscription';
                const channel = String(t.channel_username || '').replace(/^@/, '');
                return `<div class="panel" style="padding:14px;margin-bottom:10px">
                    <b>${escapeHtml(t.title)}</b>
                    <p class="muted" style="font-size:11px">${escapeHtml(t.description || '')}</p>
                    ${subscription ? `<a href="https://t.me/${encodeURIComponent(channel)}" target="_blank" rel="noopener" class="secondary-btn" style="display:inline-block;text-decoration:none;margin-bottom:10px">ОТКРЫТЬ КАНАЛ @${escapeHtml(channel)}</a>` : ''}
                    <div style="display:flex;justify-content:space-between;align-items:center;gap:8px">
                        <b style="color:var(--gold)">+${money(t.reward_cents)} 🌑</b>
                        <button class="secondary-btn" ${t.completed ? 'disabled' : ''} onclick="claimTask(${t.id},${subscription})">${t.completed ? 'ВЫПОЛНЕНО' : (subscription ? 'ПРОВЕРИТЬ ПОДПИСКУ' : 'ЗАБРАТЬ')}</button>
                    </div>
                </div>`;
            }).join('');
        }
        await loadAdminTasks();
        await loadAdminPromos();
    } catch(e) { el.innerHTML = `<div class="empty">Не удалось загрузить задания: ${escapeHtml(e.message)}<br><button class="secondary-btn" style="margin-top:10px" onclick="loadTasks()">ПОВТОРИТЬ</button></div>`; }
}

async function loadAdminTasks() {
    const el = document.getElementById('adminTaskList');
    if (!el || !profile?.is_admin) return;
    try {
        const data = await api('/api/admin/tasks');
        el.innerHTML = data.tasks.length ? data.tasks.map(t => `<div class="admin-task-row">
            <div><b>${escapeHtml(t.title)}</b><small>${t.active ? 'Активно' : 'Выключено'} · +${money(t.reward_cents)} 🌑</small></div>
            <div class="admin-task-actions"><button onclick="toggleAdminTask(${t.id},${t.active})">${t.active ? 'ВЫКЛ' : 'ВКЛ'}</button><button onclick="deleteAdminTask(${t.id})">УДАЛИТЬ</button></div>
        </div>`).join('') : '<div class="muted" style="font-size:10px">Заданий пока нет.</div>';
    } catch(e) { el.innerHTML = `<div class="muted">${escapeHtml(e.message)}</div>`; }
}

async function toggleAdminTask(id, active) {
    try { await api('/api/admin/tasks/' + id, 'PATCH', {active: !active}); await loadTasks(); notify(active ? 'Задание выключено' : 'Задание включено'); }
    catch(e) { notify(e.message); }
}

async function deleteAdminTask(id) {
    if (!confirm('Удалить это задание?')) return;
    try { await api('/api/admin/tasks/' + id, 'DELETE', {}); await loadTasks(); notify('Задание удалено'); }
    catch(e) { notify(e.message); }
}

async function adminCreatePromo() {
    try {
        const code = document.getElementById('adminPromoCode').value.trim().toUpperCase();
        const usesRaw = document.getElementById('adminPromoUses').value.trim();
        const case_id = document.getElementById('adminPromoCase').value;

        if (!code) { notify('Введи промокод'); return; }
        if (!/^[A-Z0-9_-]{3,64}$/.test(code)) {
            notify('Промокод: только A-Z, 0-9, _ и -; длина 3–64');
            return;
        }
        if (!usesRaw || !/^[0-9]+$/.test(usesRaw)) {
            notify('Укажи количество активаций');
            return;
        }
        const max_uses = Number(usesRaw);
        if (!Number.isSafeInteger(max_uses) || max_uses < 1 || max_uses > 1000000) {
            notify('Количество активаций: от 1 до 1 000 000');
            return;
        }
        if (!case_id) { notify('Выбери кейс'); return; }

        await api('/api/admin/promocodes', 'POST', {code, case_id, max_uses});
        document.getElementById('adminPromoCode').value = '';
        document.getElementById('adminPromoUses').value = '';
        await loadAdminPromos();
        notify('Промокод создан');
    } catch(e) { notify(e.message); }
}

async function loadAdminPromos() {
    const el = document.getElementById('adminPromoList');
    if (!el || !profile?.is_admin) return;
    try {
        const data = await api('/api/admin/promocodes');
        el.innerHTML = data.promocodes.length ? data.promocodes.map(p => `<div class="admin-task-row">
            <div><b>${escapeHtml(p.code)}</b><small>${p.uses}/${p.max_uses} активаций · ${p.active ? 'Активен' : 'Закрыт'}</small></div>
            <div class="admin-task-actions"><button onclick="deleteAdminPromo(${p.id})">ВЫКЛ</button></div>
        </div>`).join('') : '<div class="muted" style="font-size:10px">Промокодов пока нет.</div>';
    } catch(e) { el.innerHTML = `<div class="muted">${escapeHtml(e.message)}</div>`; }
    await loadAdminStarPromos(); await loadAdminWithdrawals();
}

async function deleteAdminPromo(id) {
    try { await api('/api/admin/promocodes/' + id, 'PATCH', {active:false}); await loadAdminPromos(); notify('Промокод отключён'); }
    catch(e) { notify(e.message); }
}

async function redeemStarPromo(){
  const input=document.getElementById('starPromoInput'); const code=input?.value.trim().toUpperCase();
  if(!code){notify('Введи промокод');return;}
  try{const r=await api('/api/star-promocode/redeem','POST',{code});notify(r.message||'Промокод активирован');input.value='';await loadMe();}
  catch(e){notify(e.message);}
}
async function adminCreateStarPromo(){
  try{const code=document.getElementById('adminStarPromoCode').value.trim().toUpperCase();const amount=document.getElementById('adminStarPromoAmount').value;const max_uses=Number(document.getElementById('adminStarPromoUses').value);
  await api('/api/admin/star-promocodes','POST',{code,amount,max_uses});notify('Star-промокод создан');document.getElementById('adminStarPromoCode').value='';await loadAdminStarPromos();}
  catch(e){notify(e.message);}
}
async function loadAdminStarPromos(){const el=document.getElementById('adminStarPromoList');if(!el||!profile?.is_admin)return;try{const d=await api('/api/admin/star-promocodes');el.innerHTML=d.promocodes.map(p=>`<div class="admin-task-row"><b>${escapeHtml(p.code)}</b><small>${money(p.reward_cents)} 🌑 · ${p.uses}/${p.max_uses}</small></div>`).join('')||'Промокодов пока нет';}catch(e){el.textContent=e.message;}}
async function loadAdminWithdrawals(){const el=document.getElementById('adminWithdrawList');if(!el||!profile?.is_admin)return;try{const d=await api('/api/admin/withdrawals');el.innerHTML=d.items.map(x=>`<div class="admin-task-row"><div><b>${escapeHtml(x.name)}</b><small>${escapeHtml(x.user_name)} · ID ${x.user_id} · ${money(x.value_cents)} 🌑<br><a href="${escapeHtml(x.trade_url)}" target="_blank">Steam Trade URL</a></small></div><div class="admin-task-actions"><button onclick="reviewWithdrawal(${x.id},'approve')">ОДОБРИТЬ</button><button onclick="reviewWithdrawal(${x.id},'reject')">ОТКЛОНИТЬ</button></div></div>`).join('')||'Новых заявок нет';}catch(e){el.textContent=e.message;}}
async function reviewWithdrawal(id,action){if(!confirm(action==='approve'?'Подтвердить заявку? Предмет нужно будет отправить вручную в Steam.':'Отклонить заявку и вернуть предмет в инвентарь?'))return;try{await api('/api/admin/withdrawals/'+id,'POST',{action});notify('Заявка обработана');await loadAdminWithdrawals();await loadInventory();}catch(e){notify(e.message);}}

async function claimTask(id, isSubscription=false) {
    try {
        const result = await api('/api/tasks/' + id + '/claim', 'POST', {});
        notify(`Награда начислена: ${money(result.reward_cents)} 🌑`);
        await loadTasks();
        await loadMe();
    } catch(e) { notify(e.message); }
}

async function adminCreateTask() {
    try {
        const type = document.getElementById('adminTaskType').value;
        const created = await api('/api/admin/tasks', 'POST', {
            title: document.getElementById('adminTaskTitle').value,
            description: document.getElementById('adminTaskDescription').value,
            task_type: type,
            channel_username: document.getElementById('adminTaskChannel').value,
            reward_cents: Math.round(Number(document.getElementById('adminTaskReward').value) * 100)
        });
        notify('Задание #' + created.id + ' создано и опубликовано');
        document.getElementById('adminTaskTitle').value = '';
        document.getElementById('adminTaskDescription').value = '';
        document.getElementById('adminTaskChannel').value = '';
        document.getElementById('adminTaskReward').value = '';
        await loadTasks();
    } catch(e) { notify(e.message); }
}

let raceMode = 'weekly';
function setRaceMode(mode) {
    raceMode = mode === 'all' ? 'all' : 'weekly';
    document.querySelectorAll('.race-tab').forEach(b => b.classList.toggle('active', b.dataset.raceMode === raceMode));
    loadRace();
}
function renderRacePrizeInputs(prizes=[]) {
    const el = document.getElementById('racePrizeInputs');
    if (!el) return;
    const byPlace = new Map((prizes || []).map(x => [Number(x.place), x]));
    el.innerHTML = Array.from({length:10}, (_,i) => {
        const place=i+1, row=byPlace.get(place)||{}, value=Number(row.reward_cents||0)/100;
        const kind=row.prize_type||'coins';
        return `<div class="race-prize-edit"><b>${place} место</b><select class="trade-input" id="racePrizeType${place}"><option value="coins" ${kind==='coins'?'selected':''}>Монеты бота</option><option value="skin" ${kind==='skin'?'selected':''}>Скин</option></select><input class="trade-input" id="racePrize${place}" type="number" min="0" step="0.01" value="${value.toFixed(2)}" placeholder="Монеты"/><input class="trade-input" id="raceSkin${place}" value="${escapeHtml(row.skin_name||'')}" placeholder="Название скина (если выбран скин)"/></div>`;
    }).join('');
}
async function loadRace() {
    const el=document.getElementById('raceTable');
    try {
        const d=await api('/api/race?mode='+raceMode), rows=d.leaderboard||[];
        const join=document.getElementById('raceJoinButton');
        if(join){join.textContent=d.joined?'✓ ВЫ УЧАСТВУЕТЕ В ГОНКЕ':'🏁 УЧАСТВОВАТЬ В ГОНКЕ';join.disabled=!!d.joined;}
        const podium=rows.filter(x=>Number(x.place)<=3), podiumOrder=[1,3,2].map(place=>podium.find(x=>Number(x.place)===place)).filter(Boolean), rest=rows.filter(x=>Number(x.place)>3);
        const avatar=x=>x.avatar?`<img class="race-avatar" src="${escapeHtml(x.avatar)}" referrerpolicy="no-referrer" onerror="this.style.display='none'">`:`<span class="race-avatar race-avatar-fallback">${escapeHtml((x.name||'И').charAt(0).toUpperCase())}</span>`;
        const podiumHtml=podiumOrder.length?`<div class="race-podium">${podiumOrder.map(x=>`<div class="race-podium-card place-${x.place}"><div class="race-ribbon">${x.place} МЕСТО</div><div class="podium-medal">${x.place===1?'👑':x.place===2?'🥈':'🥉'}</div>${avatar(x)}<b>${escapeHtml(x.name)}</b><strong>${Number(x.referrals||0).toLocaleString('ru-RU')} приглаш.</strong><small>${Number(x.points||0).toLocaleString('ru-RU')} очков</small><em>${x.prize_type==='skin'?'🎁 '+escapeHtml(x.skin_name||'Скин'):'🌑 '+money(x.prize_cents||0)}</em></div>`).join('')}</div>`:'';
        const listHtml=rest.map(x=>`<div class="race-row"><span class="race-number">${x.place}</span>${avatar(x)}<b>${escapeHtml(x.name)}</b><small>${Number(x.referrals||0).toLocaleString('ru-RU')} приглаш. · ${Number(x.points||0).toLocaleString('ru-RU')} очков</small><strong>${x.prize_type==='skin'?'🎁 '+escapeHtml(x.skin_name||'Скин'):'🌑 '+money(x.prize_cents||0)}</strong></div>`).join('');
        el.innerHTML=`<div class="panel race-board"><div class="live-head"><b>🏆 ${raceMode==='weekly'?'ТОП НЕДЕЛИ':'ТОП ЗА ВСЁ ВРЕМЯ'}</b><span class="muted">ПО ОЧКАМ</span></div>${podiumHtml}${listHtml||(!podium.length?'<div class="empty">Пока нет участников. Нажми «Участвовать в гонке» и приглашай друзей!</div>':'')}</div>`;
        renderRacePrizeInputs(d.prizes||[]);
        renderHomeRacePreview(d.leaderboard||[]);
    } catch(e){el.innerHTML=`<div class="empty">${escapeHtml(e.message)}</div>`;}
}
function renderHomeRacePreview(rows){
  const el=document.getElementById('homeRacePreview');if(!el)return;
  const top=(rows||[]).slice(0,5);
  if(!top.length){el.innerHTML='<div class="empty">Пока нет участников — присоединяйся первым!</div>';return;}
  el.innerHTML=top.map(x=>`<div class="home-race-row"><span class="home-race-place">${x.place}</span>${x.avatar?`<img src="${escapeHtml(x.avatar)}" referrerpolicy="no-referrer" onerror="this.style.display='none'">`:`<span class="home-race-avatar">${escapeHtml((x.name||'И').charAt(0).toUpperCase())}</span>`}<b>${escapeHtml(x.name)}</b><strong>+${Number(x.referrals||0)} 👥</strong></div>`).join('');
}
async function joinReferralRace(){
  const b=document.getElementById('raceJoinButton');if(b)b.disabled=true;
  try{const r=await api('/api/race/join','POST',{});notify(r.message||'Ты участвуешь в гонке!');await loadRace();}
  catch(e){notify(e.message);if(b)b.disabled=false;}
}
async function adminSavePrizes() {
    try {
        const prizes=Array.from({length:10},(_,i)=>({place:i+1,prize_type:document.getElementById('racePrizeType'+(i+1))?.value||'coins',reward_cents:Math.round(Number(document.getElementById('racePrize'+(i+1))?.value||0)*100),skin_name:document.getElementById('raceSkin'+(i+1))?.value||''}));
        await api('/api/admin/race-prizes','PUT',{prizes}); notify('Призы топ-10 сохранены'); await loadRace();
    }catch(e){notify(e.message);}
}
function shareInvite(){const link=profile?.referral_link;if(!link)return notify('Ссылка пока недоступна');if(tg?.openTelegramLink){tg.openTelegramLink('https://t.me/share/url?url='+encodeURIComponent(link)+'&text='+encodeURIComponent('Залетай в JAKONI UP!'));}else copyRef();}

/* =====================================================
   REFERRALS
===================================================== */

async function copyRef() {

    const link = profile?.referral_link;

    if (!link) {
        notify('Ссылка пока недоступна');
        return;
    }

    try {

        await navigator.clipboard.writeText(link);

        notify('Ссылка скопирована!');

    } catch(e) {

        const input = document.createElement('textarea');

        input.value = link;

        document.body.appendChild(input);

        input.select();

        document.execCommand('copy');

        input.remove();

        notify('Ссылка скопирована!');
    }
}


/* =====================================================
   INITIALIZATION
===================================================== */

async function init() {

    await loadMe();

    await loadBattlePass();

    await loadRace();

    await loadCases();

    await loadFeed();

    await presence();

    setInterval(loadFeed, 10000);

    setInterval(presence, 30000);

    setInterval(loadMe, 30000);
}


init();

</script>

</body>
</html>
