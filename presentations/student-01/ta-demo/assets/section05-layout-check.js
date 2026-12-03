/* Run in the console of a rendered audience or presenter page.
 * This checks geometry; authors must still read every frame and inspect plots.
 */
window.section05LayoutCheck = async function ({ download = false, minimumScale = 0.85 } = {}) {
  const frames = [...document.querySelectorAll(".slide")];
  if (!frames.length || typeof window.goTo !== "function") {
    throw new Error("Open a rendered htmpres audience or presenter page first.");
  }
  const initial = Math.max(0, frames.findIndex(frame => frame.classList.contains("active")));
  const freeze = document.createElement("style");
  freeze.textContent = "*, *::before, *::after { transition: none !important; animation: none !important; }";
  document.head.append(freeze);
  const settle = () => new Promise(resolve => requestAnimationFrame(() => requestAnimationFrame(resolve)));
  const pause = milliseconds => new Promise(resolve => setTimeout(resolve, milliseconds));
  const visibleImage = (image, frame) => {
    if (!image.getClientRects().length) return false;
    for (let node = image; node && frame.contains(node); node = node.parentElement) {
      const style = getComputedStyle(node);
      if (style.display === "none" || style.visibility === "hidden" || Number(style.opacity) === 0) return false;
    }
    return true;
  };
  const waitForImage = async (image, timeout = 6000) => {
    const started = performance.now();
    let source = "", failedSince = 0, decoding = null, decoded = false, decodeError = null;
    while (performance.now() - started < timeout) {
      // A lazy image may acquire currentSrc only after its frame becomes active.
      const currentSource = image.currentSrc || "";
      if (currentSource !== source) {
        source = currentSource;
        failedSince = 0;
        decoding = null;
        decoded = false;
        decodeError = null;
      }
      if (source && image.complete && image.naturalWidth === 0) {
        failedSince ||= performance.now();
        if (performance.now() - failedSince >= 150) {
          return { src: source, error: "image did not load" };
        }
      } else {
        failedSince = 0;
      }
      if (source && image.complete && image.naturalWidth > 0) {
        if (!decoding) {
          const attemptedSource = source;
          decoding = image.decode().then(() => {
            if (image.currentSrc === attemptedSource) decoded = true;
          }, error => {
            if (image.currentSrc === attemptedSource) decodeError = String(error);
          });
        }
        if (decoded && image.currentSrc === source) return null;
        if (decodeError && image.currentSrc === source) return { src: source, error: `image decode failed: ${decodeError}` };
      }
      await pause(50);
    }
    return { src: image.currentSrc || image.src || image.getAttribute("src"),
      error: `image did not load and decode within ${timeout} ms` };
  };
  const settleFrame = async frame => {
    await settle();
    const imageErrors = (await Promise.all([...frame.querySelectorAll("img")]
      .filter(image => visibleImage(image, frame)).map(image => waitForImage(image))))
      .filter(Boolean);
    // Intrinsic image sizes can arrive after the runtime's first text-fit pass.
    window.fitSlideText?.(frame);
    let previous = null, stable = 0;
    for (let attempt = 0; attempt < 20; attempt += 1) {
      await settle();
      const rect = frame.getBoundingClientRect();
      const geometry = [rect.left, rect.top, rect.width, rect.height,
        frame.scrollWidth, frame.scrollHeight, Number(frame.dataset.textFitScale || 1)];
      if (previous && geometry.every((value, i) => Math.abs(value - previous[i]) < 0.25)) stable += 1;
      else stable = 0;
      if (stable >= 2) return { imageErrors, layoutSettled: true };
      previous = geometry;
      await pause(50);
    }
    return { imageErrors, layoutSettled: false };
  };
  const hash = async response => [...new Uint8Array(await crypto.subtle.digest("SHA-256", await response.arrayBuffer()))]
    .map(value => value.toString(16).padStart(2, "0")).join("");
  const report = {
    status: "PASS", view: document.body.classList.contains("presenter-mode") ? "presenter" : "audience",
    viewport: { width: innerWidth, height: innerHeight, pixelRatio: devicePixelRatio },
    mobileFlow: matchMedia("(max-width: 980px)").matches,
    minimumScale, manualVisualReviewRequired: true, frames: [],
  };
  try {
    await document.fonts.ready;
    try {
      const response = await fetch("provenance.json", { cache: "no-store" });
      if (!response.ok) throw new Error(`Provenance HTTP ${response.status}`);
      const bytes = await response.clone().arrayBuffer();
      report.provenanceSha256 = await hash(new Response(bytes));
      const provenance = await response.json();
      report.release = provenance.release;
      report.deck = provenance.id;
      const filename = location.pathname.split("/").pop() || "index.html";
      report.htmlSha256 = await hash(await fetch(location.href.split("#")[0], { cache: "no-store" }));
      if (report.htmlSha256 !== provenance.files[filename]) throw new Error("HTML hash differs from presentation provenance.");
    } catch (error) {
      report.status = "INCOMPLETE";
      report.provenanceError = String(error);
    }
    for (const [number, frame] of frames.entries()) {
      window.goTo(number, { history: "none" });
      let step = 0;
      while (true) {
        const readiness = await settleFrame(frame);
        const rect = frame.getBoundingClientRect();
        const controls = document.querySelector(".footer-controls").getBoundingClientRect();
        const scale = Number(frame.dataset.textFitScale || 1);
        const issues = [];
        if (!readiness.layoutSettled) issues.push("text fit or reflow did not settle");
        if (frame.scrollWidth > frame.clientWidth + 2) issues.push("horizontal content overflow");
        if (!report.mobileFlow && frame.scrollHeight > frame.clientHeight + 2) issues.push("frame needs vertical scrolling");
        if (!report.mobileFlow && (rect.top < -2 || rect.bottom > controls.top - 2)) issues.push("whole frame crosses viewport or controls");
        if (rect.left < -2 || rect.right > innerWidth + 2) issues.push("frame exceeds viewport width");
        if (scale < minimumScale) issues.push("text fit is below the selected scale threshold");
        if (frame.querySelector(".katex-error")) issues.push("math rendering error");
        if (readiness.imageErrors.length) issues.push("image did not load or decode");
        report.frames.push({
          number: number + 1, id: frame.id, step,
          title: frame.dataset.title || frame.querySelector("h2")?.textContent,
          width: rect.width, height: rect.height, controlsGutter: controls.top - rect.bottom,
          textFitScale: scale, imageErrors: readiness.imageErrors,
          layoutSettled: readiness.layoutSettled, issues,
        });
        if (issues.length) report.status = report.status === "INCOMPLETE" ? "INCOMPLETE" : "FAIL";
        if (typeof window.changeSlideStep !== "function" || !window.changeSlideStep(1)) break;
        step += 1;
        if (step > 200) throw new Error("More than 200 states on one slide; audit is incomplete.");
      }
    }
  } finally {
    window.goTo(initial, { history: "none" });
    window.resetSlideSteps?.(frames[initial]);
    freeze.remove();
  }
  console.table(report.frames.map(({ number, id, step, textFitScale, controlsGutter, issues }) =>
    ({ number, id, step, textFitScale, controlsGutter, issues: issues.join("; ") })));
  if (download) {
    const link = document.createElement("a");
    link.href = URL.createObjectURL(new Blob([JSON.stringify(report, null, 2)], { type: "application/json" }));
    link.download = `${report.release || "section05"}-${report.deck || "deck"}-${report.view}-layout.json`;
    link.click();
    setTimeout(() => URL.revokeObjectURL(link.href), 1000);
  }
  return report;
};
