/**
 * Like counter for "איש כברכתו" (איגרת ויחי).
 * A separate, small Apps Script project. It changes nothing in the existing script:
 * it only READS the "פעולות" tab, where every like is already written
 * ("לייק לברכה" / "ביטל לייק לברכה"), and returns how many readers like each blessing.
 *
 * Setup: script.google.com → New project → paste this whole file → Save →
 * Deploy → New deployment → Web app → Execute as: Me → Who has access: Anyone → Deploy.
 * Copy the web-app address (…/exec).
 */
var SHEET_ID = "1Azmftyf5sJ3phuhl210Nn0QM_KGY22sSS6itX_uDeNY";
var TAB = "פעולות";
var WEEK = "ויחי תשפ\"ז";
var EXCLUDE_DEVICES = ["w76lli", "azy9oc"];

function doGet(e) {
  var cache = CacheService.getScriptCache();
  var hit = cache.get("likes");
  if (hit) return out_(hit);
  var rows = SpreadsheetApp.openById(SHEET_ID).getSheetByName(TAB).getDataRange().getValues();
  // Columns: time, week, id, name, institution, action, details, device
  var last = {}; // "blessing|reader" -> liked (true/false), the latest action wins
  for (var r = 1; r < rows.length; r++) {
    var row = rows[r];
    if (String(row[1]) !== WEEK) continue;
    var action = String(row[5]);
    if (action !== "לייק לברכה" && action !== "ביטל לייק לברכה") continue;
    var device = String(row[7] || "");
    if (EXCLUDE_DEVICES.indexOf(device) >= 0) continue;
    var reader = device || String(row[2] || row[3] || r);
    last[String(row[6]) + "|" + reader] = (action === "לייק לברכה");
  }
  var counts = {};
  Object.keys(last).forEach(function (k) {
    if (!last[k]) return;
    var b = k.split("|")[0];
    counts[b] = (counts[b] || 0) + 1;
  });
  var json = JSON.stringify(counts);
  cache.put("likes", json, 60); // refresh at most once a minute
  return out_(json);
}

function out_(json) {
  return ContentService.createTextOutput(json).setMimeType(ContentService.MimeType.JSON);
}
