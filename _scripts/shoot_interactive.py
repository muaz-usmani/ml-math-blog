"""Screenshot an interactive (OJS) figure at several slider settings.

One-shot headless screenshots of Quarto pages come out blank, so this drives
headless Chrome over the DevTools protocol instead: it loads the page, waits
for the figure, sets the first slider to each value, and saves a PNG of the
slider + figure + the text below it.

Usage (with the site served locally, e.g. `python -m http.server 8765` in _site/):

    python _scripts/shoot_interactive.py <url> <figure-id> <out-dir> [--radio=<choice>] <value> [<value> ...]
    python _scripts/shoot_interactive.py http://127.0.0.1:8765/posts/time-series-trend-seasonality/ fig-window C:/tmp/shots 5 7

--radio=<choice> first picks the radio button with that label (e.g. --radio="raw sales").

Needs Chrome and the `websocket-client` package (already in the .venv via jupyter).
"""

import base64
import json
import subprocess
import sys
import tempfile
import time
import urllib.request
from pathlib import Path

import websocket

CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
PORT = 9333


def main(url: str, figure_id: str, out_dir: str, values: list[int], radio: str | None = None) -> None:
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    profile = tempfile.mkdtemp(prefix="chrome-profile-")
    chrome = subprocess.Popen(
        [CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--no-first-run",
         f"--remote-debugging-port={PORT}", f"--user-data-dir={profile}",
         "--window-size=1000,1000", "about:blank"],
        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
        tabs = None
        for _ in range(50):
            try:
                tabs = json.load(urllib.request.urlopen(f"http://127.0.0.1:{PORT}/json"))
                break
            except OSError:
                time.sleep(0.2)
        ws = websocket.create_connection(
            next(t["webSocketDebuggerUrl"] for t in tabs if t["type"] == "page"), timeout=60)
        counter = iter(range(1, 10**6))

        def call(method, **params):
            msg_id = next(counter)
            ws.send(json.dumps({"id": msg_id, "method": method, "params": params}))
            while True:
                msg = json.loads(ws.recv())
                if msg.get("id") == msg_id:
                    return msg.get("result", msg)

        def js(expr):
            result = call("Runtime.evaluate", expression=expr, returnByValue=True, awaitPromise=True)
            return result.get("result", {}).get("value")

        fig = f"document.querySelector('[id^={figure_id}]')"
        call("Page.enable")
        call("Page.navigate", url=url)
        for _ in range(60):
            time.sleep(0.5)
            if js(f"!!({fig} && {fig}.querySelector('svg'))"):
                break
        time.sleep(1.5)

        if radio is not None:
            found = js(f"""(() => {{ const r = [...document.querySelectorAll('input[type=radio]')]
                    .find(x => x.value === {json.dumps(radio)} || x.parentElement.textContent.trim() === {json.dumps(radio)});
                    if (!r) return false; r.checked = true;
                    r.dispatchEvent(new Event('input', {{bubbles: true}})); return true; }})()""")
            print(f"radio '{radio}':", "set" if found else "NOT FOUND")
            time.sleep(1.0)

        for value in values:
            js(f"""(() => {{ const r = document.querySelector('input[type=range]');
                    r.value = {value}; r.dispatchEvent(new Event('input', {{bubbles: true}})); }})()""")
            time.sleep(1.0)
            box = js(f"""(() => {{
                const slider = document.querySelector('input[type=range]');
                const top = (slider.closest('.cell') || slider).getBoundingClientRect();
                const f = {fig}.getBoundingClientRect();
                let next = {fig}.closest('.cell') || {fig};
                next = next.nextElementSibling || next;
                const n = next.getBoundingClientRect();
                const left = Math.min(top.left, f.left) - 10;
                return {{x: left, y: top.top + window.scrollY - 10,
                         w: Math.max(top.right, f.right, n.right) - left + 10,
                         h: Math.max(f.bottom, n.bottom) - top.top + 20}}; }})()""")
            shot = call("Page.captureScreenshot", format="png", captureBeyondViewport=True,
                        clip={"x": box["x"], "y": box["y"], "width": box["w"], "height": box["h"], "scale": 1})
            tag = f"-{radio.replace(' ', '_')}" if radio else ""
            path = out / f"{figure_id}{tag}-{value}.png"
            path.write_bytes(base64.b64decode(shot["data"]))
            print("saved", path)

        errors = js("[...document.querySelectorAll('.ojs-error, .observablehq--error')]"
                    ".map(e => e.textContent).join(' | ')")
        print("OJS errors:", errors or "none")
    finally:
        chrome.kill()


if __name__ == "__main__":
    args = sys.argv[1:]
    radio = next((a.split("=", 1)[1] for a in args if a.startswith("--radio=")), None)
    args = [a for a in args if not a.startswith("--radio=")]
    if len(args) < 4:
        sys.exit(__doc__)
    main(args[0], args[1], args[2], [int(v) for v in args[3:]], radio)
