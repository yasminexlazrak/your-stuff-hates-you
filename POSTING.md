# Posting without anyone touching a file
Used by every channel. It runs in the Claude desktop app's built-in browser (tool names end in Claude_Browser__browser_repl), so the owner's Mac must be on with the Claude app open. Tested on 2026-12-26: a public post and a scheduled post both worked. Zapier is not used any more.

1. Run `bash host.sh <channel>-media path/to/video.mp4 ...` from the repository root and use the links it prints (or push the mp4 to main: https://raw.githubusercontent.com/yasminexlazrak/your-stuff-hates-you/<commit>/<path>). Keep files under 95 MB.
2. Open Studio in a new tab: https://studio.youtube.com/channel/<CHANNEL_ID>/videos/short. "You don't have permission" means another of the owner's Google accounts is active: go to https://accounts.google.com/AccountChooser?service=youtube&continue=https%3A%2F%2Fwww.youtube.com%2Faccount , click yasminelazrak2@gmail.com, then open Studio again. If a password, code or CAPTCHA is asked, stop and report it. Never sign out. If the chooser doesn't help (2026-12-30): open https://www.youtube.com/channel_switcher?authuser=0&next=%2Faccount&feature=settings , wait up to 25 seconds for `ytd-account-item-renderer`, click "Your Stuff Hates You" (or "Read at 3:07"), then open Studio again.
3. Before uploading, read the Videos and Shorts lists (published, scheduled and drafts). Skip any title that is already there.
4. Paste this once, then call it for each video. Give each call its own script, since one script may run 45 seconds.

```js
var T = await browser.tabs.create("https://studio.youtube.com/channel/<CHANNEL_ID>/videos/short");
await T.page.setViewportSize({ width: 1280, height: 850 });
var p = async n => { for (let i = 0; i < n; i++) await T.page.waitForTimeout(1000); };
var U = T.page.locator("ytcp-uploads-dialog"), R = U.locator("tp-yt-paper-radio-button");
var upload = async (url, name) => {
  await T.page.getByRole("button", { name: "Create" }).filter({ visible: true }).first().click(); await p(1);
  await T.page.locator("tp-yt-paper-item, [role=menuitem]").filter({ hasText: "Upload videos", visible: true }).first().click();
  await U.getByRole("button", { name: "Select files" }).waitFor({ timeout: 8000 });
  const r = await T.page.evaluate(async ([u, n]) => { const i = document.querySelector("ytcp-uploads-dialog input[type=file]"); const r = await fetch(u); if (!r.ok) return "http " + r.status; const b = await r.blob(); const d = new DataTransfer(); d.items.add(new File([b], n, { type: "video/mp4" })); i.files = d.files; i.dispatchEvent(new Event("change", { bubbles: true })); return "ok " + b.size; }, [url, name]);
  await U.getByRole("textbox", { name: /title/i }).first().waitFor({ timeout: 20000 }); console.log(r);
};
var details = async (title, desc, ai) => { // never press Escape: it closes the window
  await U.getByRole("textbox", { name: /title/i }).first().fill(title);
  await U.getByRole("textbox", { name: /tell viewers|description/i }).first().fill(desc);
  await U.getByText("Thumbnail", { exact: true }).first().click().catch(() => {});
  await R.filter({ hasText: "not made for kids" }).first().click();
  await U.locator("#toggle-button").first().click(); await p(1);
  await R.filter({ hasText: "doesn’t include paid promotion" }).first().click();
  await R.filter({ hasText: ai ? /^\s*Yes\s*$/ : /^\s*No\s*$/ }).first().click(); await p(1);
  for (let i = 0; i < 3; i++) { await U.getByRole("button", { name: "Next" }).click(); await p(1); }
};
var when = async (date, time) => { // "Dec 28, 2026", "5:00 PM", in the Mac's time zone
  await U.getByText("Schedule", { exact: true }).first().click(); await p(1);
  await U.locator("#datepicker-trigger").first().click(); await p(1);
  const d = T.page.locator("ytcp-date-picker input").filter({ visible: true }).first(); await d.fill(date); await d.press("Enter"); await p(1);
  const t = U.locator("#time-of-day-container input, ytcp-datetime-picker input").filter({ visible: true }).last(); await t.click(); await t.fill(time); await t.press("Enter"); await p(1);
};
```
5. Order: `upload`, `details`, `when`, then wait until the window says "Checks complete. No issues found.", take a screenshot, confirm title, date and time, and click the Schedule button at the bottom right: `await U.getByRole("button", { name: /^Schedule$/ }).last().click()`. If checks find an issue, leave that video private and report it.
6. Reload the list and confirm it shows as Scheduled. Only then write it in POSTED.md and delete the mp4 from the repository.

The time box holds a narrow no-break space ("3:00\u202fPM"), so replace [\s\u202f\u00a0]+ with a plain space before comparing it with text.

Daily slots (Mac's time zone): Shorts 5:00 PM, 8:00 PM, 11:00 PM. Long video 9:30 PM. Use the next free slots, at most 3 Shorts and 1 long per channel per calendar day. If the run starts late, use tomorrow's.
