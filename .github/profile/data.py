"""Read only the five public projects and the public contribution calendar."""

import datetime as dt
import json
import re
import subprocess

PROJECTS = (
    "Daily-Question",
    "anchorback-motion",
    "dsh-visual-response",
    "slap-that-peach",
    "dsh-remember-sidebar-pins",
)
ZONE = dt.timezone(dt.timedelta(hours=8))
LEVELS = ("NONE", "FIRST_QUARTILE", "SECOND_QUARTILE", "THIRD_QUARTILE", "FOURTH_QUARTILE")


def get_profile(today):
    projects = "\n".join(
        f'r{i}: repository(name:"{name}") {{ ...Project }}'
        for i, name in enumerate(PROJECTS)
    )
    query = """
    fragment Project on Repository {
      name isPrivate
      latestRelease { tagName tagCommit { oid committedDate } }
      defaultBranchRef {
        target { ... on Commit { oid committedDate messageHeadline parents(first:1) { totalCount } } }
      }
    }
    query($start:DateTime!, $end:DateTime!) {
      user(login:"Scienmicroit") {
        contributionsCollection(from:$start, to:$end) {
          contributionCalendar {
            totalContributions
            weeks { contributionDays { date contributionCount contributionLevel } }
          }
        }
    """ + projects + "}}"
    start = today - dt.timedelta(days=364)
    raw = subprocess.check_output([
        "gh", "api", "graphql", "-f", "query=" + query,
        "-f", f"start={start}T00:00:00Z", "-f", f"end={today}T23:59:59Z",
    ], timeout=45)
    result = json.loads(raw)
    if result.get("errors"):
        raise RuntimeError("Incomplete GitHub response")
    return result["data"]["user"]


def project_row(repo, expected):
    if repo["name"] != expected or repo["isPrivate"] is not False:
        raise ValueError(f"Expected a public repository named {expected}")
    release = repo["latestRelease"]
    if release and release["tagCommit"]:
        commit = release["tagCommit"]
        label = release["tagName"]
    else:
        commit = repo["defaultBranchRef"]["target"]
        # Some projects announce versions in the commit title without a GitHub release.
        match = re.match(r"(?i)^release\b.*?\bv?(\d+\.\d+\.\d+)\b", commit["messageHeadline"])
        label = "v" + match[1] if match else ("main" if commit["parents"]["totalCount"] else "init")
    if not re.fullmatch(r"[0-9a-f]{40}", commit["oid"]):
        raise ValueError("Invalid commit ID")
    if not re.fullmatch(r"[A-Za-z0-9.+_-]{1,10}", label):
        label = "release"
    stamp = dt.datetime.fromisoformat(commit["committedDate"].replace("Z", "+00:00"))
    return expected, label, commit["oid"][:8], stamp.astimezone(ZONE)


def read_calendar(profile, today):
    calendar = profile["contributionsCollection"]["contributionCalendar"]
    days = [day for week in calendar["weeks"] for day in week["contributionDays"]]
    levels = {dt.date.fromisoformat(d["date"]): LEVELS.index(d["contributionLevel"]) for d in days}
    total = sum(day["contributionCount"] for day in days)
    dates = {today - dt.timedelta(days=i) for i in range(365)}
    if len(days) != 365 or levels.keys() != dates or total != calendar["totalContributions"]:
        raise ValueError("Incomplete contribution calendar")
    return levels, total


def year_progress(now):
    start = dt.datetime(now.year, 1, 1, tzinfo=ZONE)
    return (now - start) / (start.replace(year=now.year + 1) - start)


def coordinates(day, today):
    # Each column is a week starting on Sunday, with today in the last column.
    column = 52 - ((today-day).days + (day.weekday()+1) % 7) // 7
    return 44 + column * 16, 600 + (day.weekday()+1) % 7 * 14
