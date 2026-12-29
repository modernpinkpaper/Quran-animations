// Info cards and phone screens for "Let a small hurt go" (type 2: kind correction; audience: general). The Arabic is copied BY CODE from the Uthmani Quran text (verse_24_22_uthmani.txt, words 17 to 25) and checked with tools/arabic_source_check.py. The meanings in simple English are ours.
export const CARDS = {
  copy: `<div class="num">THE LET-GO STEP (SMALL HURTS)</div><div class="head" style="font-size:30px;line-height:1.25;margin:6px 0;text-align:left"><div>1. Pick ONE small hurt</div><div>2. Send ONE kind message</div><div>3. Don't wait for a sorry</div></div>`,
  recap: `<div class="num">ONE SMALL HURT, ONE KIND MESSAGE</div><div class="head" style="margin:4px 0 8px;font-size:32px">Pardon and overlook.</div><div class="ar small" style="font-size:36px">وَلْيَعْفُوا۟ وَلْيَصْفَحُوٓا۟</div><div class="tip">An-Nur 24:22 (part of the verse)</div>`,
};
const qwords = (txt, a, b) => txt.split(' ').map((w, i, arr) => `<i data-f="${(a + (b - a) * i / arr.length).toFixed(3)}">${w}</i>`).join(' ');
export const PHONES = {
  chat: `<div class="apphd"><b>Lina \u{1F49C}</b><small>muted \u{1F515}</small></div><div class="msgs">
    <div class="bub in" data-f="0.08">Dinner Friday?</div>
    <div class="notif" data-f="0.4" style="background:#fff"><i>\u{1F515}</i><div><b>MUTED</b><span>seen, but no reply</span></div></div></div>`,
  bday: `<div class="apphd"><b>Yesterday</b><small>Calendar</small></div><div class="msgs">
    <div class="day" data-f="0.06"><b>ALL DAY</b><span>My birthday \u{1F382}</span></div>
    <div class="notif" data-f="0.35" style="background:#fff"><i>\u{1F48C}</i><div><b>12 messages</b><span>from friends and family</span></div></div>
    <div class="notif" data-f="0.65" style="background:#ffe1e1;border:3px solid #ff6f6f"><i>\u{1F614}</i><div><b>0 from Lina</b><span>not even one</span></div></div></div>`,
  quran: `<div class="qpage"><div class="qhd"><span>\u2039</span><b>An-Nur \u00B7 24:22</b><span>\u22EF</span></div>
    <div class="qar" data-f="0.0" style="font-size:33px"><mark><b class="key" data-f="0.5">وَلْيَعْفُوا۟ وَلْيَصْفَحُوٓا۟</b> ۗ أَلَا تُحِبُّونَ أَن يَغْفِرَ ٱللَّهُ لَكُمْ</mark></div>
    <div class="qlab" data-f="0.05">SIMPLE MEANING (PART OF THE VERSE)</div><div class="qen">${qwords("Let them pardon and overlook. Would you not like that Allah should forgive you?", 0.1, 0.92)}</div></div>`,
  send: `<div class="apphd"><b>Lina \u{1F49C}</b><small>typing...</small></div><div class="msgs">
    <div class="bub out" data-f="0.1">I missed you \u{1F49C} Dinner Friday?</div>
    <div class="notif" data-f="0.45" style="background:#fff"><i>\u2705</i><div><b>SENT</b><span>one small, kind message</span></div></div>
    <div class="bigstep" data-f="0.8">\u{1F494} ONE SMALL HURT \u2192 \u{1F4AC} ONE KIND MESSAGE</div></div>`,
};
