"""Run the BDD scenarios and build a readable report for the Product Owner.

    python report.py           # run unit-level and GUI-level scenarios
    python report.py --open    # ...and open the HTML report in the browser

Writes the Cucumber JSON produced by pytest-bdd (reports/cucumber-<level>.json)
and a self-contained HTML page rendered from it (reports/bdd-report.html).
"""

import argparse
import html
import json
import subprocess
import sys
import webbrowser
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).parent
REPORTS = ROOT / "reports"
STEP_KEYWORDS = {"Given", "When", "Then", "And", "But"}
LEVELS = [
    ("unit", "Unit level", "Checked against the recording logic (RecordingManager) - fast, no window", "tests/bdd"),
    ("gui", "GUI level", "The same scenarios, driven through the real Start button", "tests/gui"),
]
ICONS = {"passed": "&#10004;", "failed": "&#10008;", "not run": "&#8211;"}


def run_level(key: str, test_path: str) -> tuple[Path, int]:
    json_path = REPORTS / f"cucumber-{key}.json"
    cmd = [sys.executable, "-m", "pytest", test_path, "-q", "-p", "no:cacheprovider", f"--cucumberjson={json_path}"]
    return json_path, subprocess.run(cmd, cwd=ROOT).returncode


def feature_steps(uri: str, scenario_line: int) -> list[tuple[str, str]]:
    """All steps of the scenario that starts at ``scenario_line``, read from the .feature file."""
    lines = (ROOT / uri).read_text(encoding="utf-8").splitlines()
    steps = []
    for text in (line.strip() for line in lines[scenario_line:]):
        if not text or text.startswith("#"):
            continue
        keyword, _, name = text.partition(" ")
        if keyword not in STEP_KEYWORDS:
            break
        steps.append((keyword, name))
    return steps


def short_error(message: str) -> str:
    assertion = [line[1:].strip() for line in message.splitlines() if line.startswith("E ")]
    return "\n".join(assertion[:3]) or "\n".join(message.strip().splitlines()[-3:])


def scenario_steps(uri: str, element: dict) -> list[dict]:
    """Merge executed steps with the feature file, so skipped steps show as 'not run'.

    pytest-bdd reports a skipped scenario as passed with only the steps that ran,
    and marks every step after the first failure as failed.
    """
    executed = element["steps"]
    expected = feature_steps(uri, element["line"])
    # A skipped scenario stops early without a failure; its last reported step is the one that skipped.
    ran = len(executed)
    if ran < len(expected) and all(step["result"]["status"] != "failed" for step in executed):
        ran -= 1
    steps, failure_seen = [], False
    for index, (keyword, name) in enumerate(expected):
        status, error = "not run", ""
        if index < ran and not failure_seen:
            result = executed[index]["result"]
            status = result["status"]
            if status == "failed":
                failure_seen = True
                error = short_error(result.get("error_message", ""))
        steps.append({"keyword": keyword, "name": name, "status": status, "error": error})
    return steps


def scenario_status(steps: list[dict]) -> str:
    statuses = {step["status"] for step in steps}
    return "failed" if "failed" in statuses else "not run" if "not run" in statuses else "passed"


def render_level(title: str, subtitle: str, features: list[dict]) -> tuple[str, dict]:
    counts = {"passed": 0, "failed": 0, "not run": 0}
    parts = []
    for feature in features:
        scenarios = []
        for element in feature["elements"]:
            steps = scenario_steps(feature["uri"], element)
            status = scenario_status(steps)
            counts[status] += 1
            rows = "".join(
                f'<li class="{s["status"].replace(" ", "-")}"><span class="icon">{ICONS[s["status"]]}</span>'
                f'<b>{s["keyword"]}</b> {html.escape(s["name"])}'
                + (f'<pre>{html.escape(s["error"])}</pre>' if s["error"] else "")
                + "</li>"
                for s in steps
            )
            scenarios.append(
                f'<section class="scenario {status.replace(" ", "-")}"><header>'
                f'<span class="badge">{status.upper()}</span><h3>Scenario: {html.escape(element["name"])}</h3>'
                f"</header><ul>{rows}</ul></section>"
            )
        description = html.escape(feature.get("description", "")).replace("\n", "<br>")
        parts.append(
            f'<div class="feature"><h2>Feature: {html.escape(feature["name"])}</h2>'
            f'<p class="desc">{description}</p>{"".join(scenarios)}</div>'
        )
    summary = " ".join(f'<span class="chip {k.replace(" ", "-")}">{v} {k}</span>' for k, v in counts.items() if v)
    if counts["not run"] and not counts["passed"] and not counts["failed"]:
        subtitle += " &middot; <b>not run here: this level needs Tkinter and a display</b>"
    block = (
        f'<div class="level"><div class="level-head"><div><h1>{title}</h1><p>{subtitle}</p></div>'
        f"<div>{summary}</div></div>{''.join(parts) or '<p>No scenarios found.</p>'}</div>"
    )
    return block, counts


STYLE = """
body { margin: 0; font-family: Arial, Helvetica, sans-serif; background: #f5f7fb; color: #1e293b; }
.top { background: #0b1f3a; color: #fff; padding: 22px 40px; }
.top h1 { margin: 0; font-size: 26px; } .top p { margin: 6px 0 0; color: #c9d6ea; }
main { max-width: 1000px; margin: 0 auto; padding: 24px 40px 40px; }
.level { margin-bottom: 32px; }
.level-head { display: flex; justify-content: space-between; align-items: center; gap: 16px;
  border-bottom: 2px solid #0b1f3a; padding-bottom: 8px; margin-bottom: 14px; }
.level-head h1 { margin: 0; font-size: 21px; color: #0b1f3a; } .level-head p { margin: 4px 0 0; color: #64748b; }
.chip { display: inline-block; padding: 4px 12px; border-radius: 999px; color: #fff; font-weight: 700; margin-left: 6px; }
.chip.passed, .passed .badge { background: #1fa463; } .chip.failed, .failed .badge { background: #e5484d; }
.chip.not-run, .not-run .badge { background: #94a3b8; }
.feature h2 { margin: 0 0 4px; font-size: 18px; } .desc { margin: 0 0 12px; color: #64748b; font-style: italic; }
.scenario { background: #fff; border-radius: 10px; border-left: 6px solid #94a3b8; padding: 12px 18px; margin-bottom: 12px;
  box-shadow: 0 1px 3px rgb(0 0 0 / 0.08); }
.scenario.passed { border-color: #1fa463; } .scenario.failed { border-color: #e5484d; }
.scenario header { display: flex; align-items: center; gap: 10px; }
.scenario h3 { margin: 0; font-size: 16px; }
.badge { color: #fff; font-size: 11px; font-weight: 700; padding: 3px 8px; border-radius: 6px; }
ul { list-style: none; margin: 10px 0 0; padding: 0; }
li { padding: 4px 0; font-size: 15px; } li b { color: #0b1f3a; }
.icon { display: inline-block; width: 22px; font-weight: 700; }
li.passed .icon { color: #1fa463; } li.failed .icon { color: #e5484d; } li.not-run { color: #94a3b8; }
pre { margin: 6px 0 4px 22px; padding: 8px 10px; background: #fdecec; color: #9b1c1f; border-radius: 6px;
  white-space: pre-wrap; font-size: 12px; }
"""


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--open", action="store_true", help="open the HTML report in the browser")
    args = parser.parse_args()

    REPORTS.mkdir(exist_ok=True)
    blocks, totals, worst_exit = [], {"passed": 0, "failed": 0, "not run": 0}, 0
    for key, title, subtitle, test_path in LEVELS:
        json_path, exit_code = run_level(key, test_path)
        worst_exit = max(worst_exit, 1 if exit_code == 1 else 0)
        features = json.loads(json_path.read_text(encoding="utf-8")) if json_path.exists() else []
        block, counts = render_level(title, subtitle, features)
        blocks.append(block)
        totals = {k: totals[k] + counts[k] for k in totals}

    generated = datetime.now().strftime("%Y-%m-%d %H:%M")
    summary = ", ".join(f"{v} {k}" for k, v in totals.items() if v)
    page = (
        f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>BDD report - Recording Management</title>'
        f'<style>{STYLE}</style></head><body><div class="top"><h1>BDD acceptance report</h1>'
        f"<p>Generated {generated} from the Cucumber JSON of pytest-bdd &middot; {summary} scenarios</p></div>"
        f"<main>{''.join(blocks)}</main></body></html>"
    )
    html_path = REPORTS / "bdd-report.html"
    html_path.write_text(page, encoding="utf-8")
    print(f"\nReport: {html_path}\nCucumber JSON: {', '.join(str(REPORTS / f'cucumber-{k}.json') for k, *_ in LEVELS)}")
    if args.open:
        webbrowser.open(html_path.resolve().as_uri())
    return worst_exit


if __name__ == "__main__":
    sys.exit(main())
