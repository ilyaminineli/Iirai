import fs from "node:fs";
import path from "node:path";
import { chromium } from "playwright";
import AxeBuilder from "@axe-core/playwright";

const root = process.cwd();
const manifest = JSON.parse(
  fs.readFileSync(path.join(root, "metadata/public-pages.json"), "utf8"),
);
const base = (process.env.QA_BASE_URL || "http://127.0.0.1:4173").replace(
  /\/$/,
  "",
);
const paths = manifest.pages.flatMap((item) => [item.path, item.ja]);
const output = path.join(root, "test-results", "screenshots");
fs.mkdirSync(output, { recursive: true });
const browser = await chromium.launch({ headless: true });
const failures = [];
const warningOnly = new Set(["color-contrast", "landmark-one-main", "region"]);
const summary = [];

for (const [profile, viewport] of [
  ["desktop", { width: 1440, height: 960 }],
  ["mobile", { width: 390, height: 844 }],
]) {
  const context = await browser.newContext({
    viewport,
    deviceScaleFactor: profile === "mobile" ? 2 : 1,
  });
  const page = await context.newPage();
  for (const relative of paths) {
    const url =
      relative === "index.html"
        ? base + "/"
        : relative === "ja/"
          ? base + "/ja/"
          : base + "/" + relative;
    const response = await page
      .goto(url, { waitUntil: "networkidle", timeout: 45000 })
      .catch(async (error) => {
        failures.push(
          `${profile} ${relative}: navigation failed: ${error.message}`,
        );
        return null;
      });
    if (!response || !response.ok()) {
      if (response)
        failures.push(`${profile} ${relative}: HTTP ${response.status()}`);
      continue;
    }
    const result = await page.evaluate(() => {
      const main = document.querySelector("main");
      const h1 = document.querySelector("h1");
      const doc = document.documentElement;
      const body = document.body;
      const overflow =
        Math.max(doc.scrollWidth, body.scrollWidth) > window.innerWidth + 1;
      const missingAlt = [...document.images].filter(
        (image) => !image.hasAttribute("alt"),
      ).length;
      const untitledFrames = [...document.querySelectorAll("iframe")].filter(
        (frame) => !frame.title.trim(),
      ).length;
      const emptyLinks = [...document.querySelectorAll("a[href]")].filter(
        (link) => !link.textContent.trim() && !link.querySelector("img[alt]"),
      ).length;
      const visibleMain = !!main && !!main.getClientRects().length;
      const visibleHeading = !!h1 && !!h1.getClientRects().length;
      const focusableWithoutName = [
        ...document.querySelectorAll("button, input, select, textarea"),
      ].filter((el) => {
        if (el.disabled || el.type === "hidden") return false;
        return !(
          el.getAttribute("aria-label") ||
          el.labels?.length ||
          el.textContent.trim() ||
          el.getAttribute("title")
        );
      }).length;
      return {
        title: document.title,
        lang: doc.lang,
        main: visibleMain,
        h1: visibleHeading,
        overflow,
        missingAlt,
        untitledFrames,
        emptyLinks,
        focusableWithoutName,
        width: window.innerWidth,
        documentWidth: doc.scrollWidth,
      };
    });
    if (!result.title)
      failures.push(`${profile} ${relative}: missing document title`);
    if (!result.lang)
      failures.push(`${profile} ${relative}: missing document language`);
    if (!result.main)
      failures.push(`${profile} ${relative}: missing or hidden main landmark`);
    if (!result.h1)
      failures.push(`${profile} ${relative}: missing or hidden h1`);
    if (result.overflow)
      failures.push(
        `${profile} ${relative}: horizontal overflow (${result.documentWidth}px at ${result.width}px)`,
      );
    if (result.missingAlt)
      failures.push(
        `${profile} ${relative}: ${result.missingAlt} image(s) without alt attributes`,
      );
    if (result.untitledFrames)
      failures.push(
        `${profile} ${relative}: ${result.untitledFrames} iframe(s) without accessible title`,
      );
    if (result.emptyLinks)
      failures.push(
        `${profile} ${relative}: ${result.emptyLinks} link(s) without accessible text`,
      );
    if (result.focusableWithoutName)
      failures.push(
        `${profile} ${relative}: ${result.focusableWithoutName} form control(s) without accessible names`,
      );

    const axe = await new AxeBuilder({ page })
      .withTags(["wcag2a", "wcag2aa", "wcag21a", "wcag21aa", "best-practice"])
      .options({ iframes: false })
      .analyze();
    for (const violation of axe.violations) {
      if (warningOnly.has(violation.id)) {
        console.warn(
          `WARN: ${profile} ${relative}: axe ${violation.id} (${violation.impact}) - ${violation.help}; ${violation.nodes.map((node) => `${node.target.join(" ")} :: ${node.failureSummary || ""}`).join(" | ")}`,
        );
        continue;
      }
      failures.push(
        `${profile} ${relative}: axe ${violation.id} (${violation.impact}) - ${violation.help} [${violation.nodes.length} nodes]`,
      );
    }
    if (
      relative === "index.html" ||
      relative === "ja/" ||
      relative === "akane-iirai-akatsuki.html" ||
      relative === "ja/akane-iirai-akatsuki.html"
    ) {
      await page.screenshot({
        path: path.join(
          output,
          `${profile}-${relative.replaceAll("/", "-").replaceAll(".html", "") || "home"}.png`,
        ),
        fullPage: true,
      });
    }
    summary.push({
      profile,
      path: relative,
      title: result.title,
      horizontalOverflow: result.overflow,
      axeViolations: axe.violations.length,
    });
  }
  await context.close();
}
await browser.close();

fs.writeFileSync(
  path.join(root, "test-results", "browser-qa.json"),
  JSON.stringify({ pages: summary.length, failures, summary }, null, 2),
);
console.log(
  `Browser QA: ${summary.length} viewport/page checks, ${failures.length} failures`,
);
for (const failure of failures) console.error("FAIL:", failure);
if (failures.length) process.exit(1);
