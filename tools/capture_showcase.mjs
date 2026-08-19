import fs from "node:fs/promises";
import path from "node:path";
import { pathToFileURL } from "node:url";
import { chromium } from "playwright";
const root=path.resolve(path.dirname(new URL(import.meta.url).pathname.replace(/^\/(.:)/,"$1")),"..");
const out=path.join(root,"assets","screenshots");await fs.mkdir(out,{recursive:true});
const browser=await chromium.launch({headless:true});const page=await browser.newPage({viewport:{width:1280,height:720},deviceScaleFactor:1});
const base=pathToFileURL(path.join(root,"assets","synthetic-ui.html")).href;
for(const [name,view] of [["01-login","login"],["02-chat","chat"],["03-knowledge","knowledge"],["04-queue","queue"],["05-security","security"]]){await page.goto(`${base}?view=${view}`);await page.screenshot({path:path.join(out,`${name}.png`),fullPage:false})}
await browser.close();console.log(out);
