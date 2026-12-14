/*
 * SWSH Christmas Reading Quest — 活動設定檔
 * 想換地點、密碼、題目或推薦書，只要改這個檔案即可。
 * index.html（學生遊戲）與 staff.html（工作人員後台）共用這份設定。
 */
window.QUEST_CONFIG = {
  eventName: "SWSH四維高中圖書館聖誕活動",
  questName: "叮叮噹！聖誕閱讀闖關：2026的最後任務",
  redeemPlace: "櫃台",
  englishName: "SWSH Christmas Reading Quest",
  slogan: "今年聖誕節，故事不會自己找到你，你必須親自把它找回來！",
  targetMinutes: 5,

  // 工作人員核銷用 PIN（請在活動前更改）
  staffPin: "1225",

  // Google 試算表紀錄：貼上 Apps Script「網頁應用程式」網址（https://script.google.com/macros/s/.../exec）。留空就不傳送。
  sheetUrl: "https://script.google.com/macros/s/AKfycbznB1yG8wRwrBhycCbSwixpEiXsCpG6Ihb_uUaIRBJ6-Xs_tQMuXp6KjKQYRF1fEoIt/exec",
  // 要和 Apps Script 裡的 TOKEN 相同
  sheetToken: "swsh-xmas-2026",

  // 全校點亮聖誕森林（tree.html / xmas3d.html）：每棵樹 treeLights 盞燈，一棵亮滿再換下一棵
  treeLights: 100,
  // 第一階段目標（300 = 點亮 3 棵樹，達成時雪橇登場）
  treeGoal: 300,
  // 加碼挑戰：最終目標（800 = 點亮全部 8 棵樹，全校約 800 位學生）
  treeBonusGoal: 800,
  gameUrl: "https://chi0305-gif.github.io/merrychristmas/",
  // 完賽驗證碼用的鹽值（請在活動前改成只有工作人員知道的字串）
  salt: "dede-xmas-2026",

  // 每一關的建議地點與通關字（關卡依序開放，不需要掃 QR Code）
  stages: [
    { id: 1, title: "聖誕老人的遺失信件", short: "聖誕信件", place: "圖書館入口", type: "閱讀理解", char: "暖" },
    { id: 2, title: "雪人的記憶拼圖",   short: "雪人拼圖", place: "校園穿堂／閱讀區", type: "文字重組", char: "愛" },
    { id: 3, title: "麋鹿的神祕書單",   short: "神祕書單", place: "圖書館書架區", type: "書籍偵探", char: "讀" },
    { id: 4, title: "聖誕密碼研究所",   short: "密碼研究所", place: "教學大樓公共空間", type: "邏輯推理", char: "閱" },
    { id: 5, title: "DeDe 的最後禮物",  short: "DeDe 終極任務", place: "圖書館聖誕樹旁", type: "終極任務", char: "心" }
  ]
};

/* 完賽驗證碼：學生端與工作人員端用同一個函式計算（FNV-1a 雜湊 → 5 碼） */
window.questCode = function (str) {
  var h = 0x811c9dc5;
  for (var i = 0; i < str.length; i++) { h ^= str.charCodeAt(i); h = Math.imul(h, 0x01000193) >>> 0; }
  var A = "ACDEFHJKLMNPRTUVWXY34679", out = "";
  for (var j = 0; j < 5; j++) { out += A[h % A.length]; h = Math.floor(h / A.length) + (j * 7919); }
  return out;
};
