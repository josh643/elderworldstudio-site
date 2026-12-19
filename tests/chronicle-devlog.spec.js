const { test, expect } = require("@playwright/test");
const { blockAds, layoutAudit } = require("./helpers");
const fs = require("node:fs");
const path = require("node:path");

const MEDIA = [
  "explore-local-map.png",
  "region-map.png",
  "ventures.png",
  "pack-gear.png",
  "npcs.png",
  "story-drawer.png",
  "master-icons-preview.png",
];

const FORBIDDEN = /proxmox|josh643|anna\/devlogs|origin\/main|commit hash|task id|linear\.app|github\.com\/josh643|elderworldstudio-site|jw027722|joshua\b|residential/i;

test.describe("Chronicle VR Devlog", () => {
  test("media files exist", () => {
    const dir = path.join("site", "devlogs", "chronicle", "media");
    for (const name of MEDIA) {
      expect(fs.existsSync(path.join(dir, name)), name).toBeTruthy();
    }
  });

  test("public copy stays player-facing", () => {
    const html = fs.readFileSync("site/devlogs/chronicle/index.html", "utf8");
    expect(html).not.toMatch(FORBIDDEN);
    expect(html).toContain("Alpha v0.2.7");
    expect(html.toLowerCase()).toContain("in-progress art-pipeline preview");
    expect(html).toContain("Master Item Icon Library");
    expect(html).toContain("800 N King Street, Suite 304-3191, Wilmington, DE 19801");
  });

  test("/devlogs/chronicle/ renders, images resolve, lightbox opens", async ({ page }) => {
    await blockAds(page);
    const errors = [];
    page.on("pageerror", (err) => errors.push(String(err)));
    page.on("console", (msg) => {
      if (msg.type() !== "error") return;
      const text = msg.text();
      if (/googlesyndication|pagead|adsbygoogle|doubleclick|ERR_FAILED|net::ERR_/i.test(text)) return;
      errors.push(text);
    });
    const resp = await page.goto("/devlogs/chronicle/", { waitUntil: "domcontentloaded" });
    expect(resp && resp.status()).toBe(200);
    await expect(page).toHaveTitle(/Chronicle VR Devlog/);
    await expect(page.locator('link[rel="canonical"]')).toHaveAttribute(
      "href",
      "https://elderworldstudio.com/devlogs/chronicle/",
    );

    const imgs = page.locator("main img[src]");
    const count = await imgs.count();
    expect(count).toBeGreaterThanOrEqual(7);
    for (let i = 0; i < count; i++) {
      const img = imgs.nth(i);
      await img.scrollIntoViewIfNeeded();
      await expect.poll(async () => img.evaluate((el) => el.naturalWidth)).toBeGreaterThan(0);
    }

    await page.locator('#gallery [data-lightbox]').first().click();
    const dialog = page.locator("#shot-lightbox");
    await expect(dialog).toBeVisible();
    await expect(dialog.locator("[data-lb-img]")).toHaveAttribute("src", /explore-local-map/);
    await dialog.locator("[data-lb-close]").click();
    await expect(dialog).toBeHidden();
    expect(errors, errors.join("\n")).toEqual([]);
  });

  test("hub and games link to the Chronicle VR Devlog", async ({ page }) => {
    await blockAds(page);
    await page.goto("/devlogs/", { waitUntil: "domcontentloaded" });
    const hub = page.locator('a[href*="chronicle"]', { hasText: /Chronicle VR/ });
    await expect(hub.first()).toBeVisible();
    await hub.first().click();
    await expect(page).toHaveURL(/\/devlogs\/chronicle\/?/);

    await page.goto("/games/", { waitUntil: "domcontentloaded" });
    await expect(page.locator("h3", { hasText: "Chronicle VR" })).toBeVisible();
    await expect(page.locator(".tag", { hasText: /Alpha v0\.2\.7/ })).toBeVisible();
    await page.locator('a[href$="devlogs/chronicle/index.html"]').first().click();
    await expect(page).toHaveURL(/\/devlogs\/chronicle\/?/);
  });

  test("sitemap lists chronicle and robots allow indexing", async ({ request }) => {
    const sm = await (await request.get("/sitemap.xml")).text();
    expect(sm).toContain("https://elderworldstudio.com/devlogs/");
    expect(sm).toContain("https://elderworldstudio.com/devlogs/chronicle/");
    const robots = await (await request.get("/robots.txt")).text();
    expect(robots).toMatch(/Allow:\s*\//);
    expect(robots).toContain("Sitemap: https://elderworldstudio.com/sitemap.xml");
  });

  for (const vp of [
    { name: "phone", width: 390, height: 844 },
    { name: "desktop", width: 1366, height: 900 },
  ]) {
    test(`${vp.name} layout has no overflow on chronicle, hub, or games`, async ({ page }) => {
      await blockAds(page);
      await page.setViewportSize({ width: vp.width, height: vp.height });
      for (const pathName of ["/devlogs/", "/devlogs/chronicle/", "/games/"]) {
        await page.goto(pathName, { waitUntil: "domcontentloaded" });
        const audit = await layoutAudit(page);
        expect(audit.docW, `${pathName} ${vp.name}`).toBeLessThanOrEqual(audit.vw + 1);
        expect(audit.overflowing, `${pathName} ${vp.name}: ${JSON.stringify(audit.overflowing)}`).toEqual([]);
      }
    });
  }
});
