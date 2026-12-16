"""Validate a Claude-authored suspense brief and compile it into production inputs."""
import argparse
import json
import re
import unicodedata
from difflib import SequenceMatcher
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parent
HOOK = "curiosity clarity surprise emotion visual familiarity freshness payoff immediacy retention".split()
TWIST = "surprise fairness consequence visual replay".split()
STAGES = "hook setup clue escalation choice reveal payoff".split()


def check(condition, message):
    if not condition:
        raise ValueError(message)


def norm(s):
    return " ".join("".join(c for c in unicodedata.normalize("NFKC", s).casefold()
                            if unicodedata.category(c)[0] in "LMN" or c.isspace()).split())


def similar(a, b):
    a, b = norm(a), norm(b)
    return max(SequenceMatcher(None, a, b, autojunk=False).ratio(),
               len(set(a.split()) & set(b.split())) / max(1, len(set(a.split()) | set(b.split()))))


def read(path):
    return json.loads(path.read_text(encoding="utf8"))


def fields(obj, names):
    for key in names.split():
        check(isinstance(obj.get(key), str) and norm(obj[key]), "Missing text for " + key)


def rank(items, axes, minimum, past=()):
    check(len(items) >= minimum, f"Need {minimum} different candidates")
    seen, ranked = [], []
    for i, item in enumerate(items, 1):
        fields(item, "line visual reason")
        line = item["line"]
        scores = item["scores"]
        check(len(scores) == len(axes) and all(type(x) is int and 1 <= x <= 5 for x in scores),
              f"Candidate {i} needs one 1–5 score per criterion")
        check(all(similar(line, s) < .81 for s in seen), f"Repeated candidate {i}")
        seen.append(line)
        closest = max((similar(line, s) for s in past), default=0)
        ranked.append(dict(item, id=i, total=sum(scores), similarity=round(closest, 3),
                           eligible=closest < .8))
    return sorted(ranked, key=lambda r: (r["eligible"], r["total"], -r["similarity"]), reverse=True)


def library(root, exclude):
    for f in sorted(root.glob("*/film/config.json")):
        if f.parent.parent.resolve() == exclude:
            continue
        beats = read(f)["beats"]
        yield beats[0][0], beats[-1][0]
    for f in sorted(root.glob("*/film/Story.json")):
        if f.parent.parent.resolve() != exclude:
            data = read(f)
            yield data["opening"], data["ending"]


def compile_plan(plan, previous=()):
    fields(plan, "topic module invented question false_belief prediction rewrite")
    check(re.fullmatch(r"[A-Za-z][A-Za-z0-9_-]*", plan["module"]), "Invalid scene module")
    sources = plan["sources"]
    check(len(sources) >= 2, "Need two sources for the researched version")
    hosts = set()
    for source in sources:
        fields(source, "url finding limitation")
        url = urlparse(source["url"])
        check(url.scheme == "https" and url.hostname, "Invalid source URL")
        hosts.add(url.hostname.removeprefix("www."))
    check(len(hosts) > 1, "Use different source domains")
    previous = list(previous)
    hooks = rank(plan["hooks"], HOOK, 10, [a for a,b in previous])
    twists = rank(plan["twists"], TWIST, 3, [b for a,b in previous])
    check(hooks[2]["eligible"], "Write three fresh finalists")
    winner, twist = hooks[0], twists[0]
    check(twist["eligible"] and twist["scores"][1] >= 4, "Rework the twist for freshness and fairness")
    beats = plan["beats"]
    ids = [b["id"] for b in beats]
    check(len(set(ids)) == len(ids), "Duplicate scene ID")
    phases = [b["stage"] for b in beats]
    check(list(dict.fromkeys(phases)) == STAGES and phases == sorted(phases, key=STAGES.index),
          "Expected ordered phases " + ", ".join(STAGES))
    check(beats[0]["line"] == winner["line"] and beats[0]["visual"] == winner["visual"],
          "Use the winning hook and opening image")
    check(beats[-1]["line"] == twist["line"] and beats[-1]["visual"] == twist["visual"],
          "Use the winning ending and closing image")
    used = set()
    cfg = dict(topic=plan["topic"], module=plan["module"], voice="M5", cast={}, beats=[])
    for b in beats:
        fields(b, "line id visual emotion fx voice")
        check(re.fullmatch("[MF][1-5]", b["voice"]), "Unknown voice")
        check(.7 <= b["speed"] <= 1.35 and 0 <= b["pause"] <= 2000, "Check timing")
        check(b["fx"] in "bell keys click hum beep metal wind tick breath pulse knock footstep sigh thud rise scrape silence".split(), "Unsupported sound cue")
        check(0 <= b.get("cue_fraction",.03) <= 1, "Cue outside line")
        if "pitch" in b:
            check(isinstance(b["pitch"],list) and len(b["pitch"])>=2 and all(isinstance(x,(int,float)) and -6<=x<=6 for x in b["pitch"]), "Check pitch points")
        if b.get("source") is not None:
            idx = b["source"]
            check(type(idx) is int and 1 <= idx <= len(sources), "Bad source reference")
            used.add(idx)
        cfg["cast"][b["id"]] = b["voice"]
        options={k:b[k] for k in ("pitch","gain_db","range_scale","pace","pause_scale","strength","emphasis","phone") if k in b}
        if options:
            from performance import direction
            direction(b["emotion"], b["line"],options)
            cfg.setdefault("delivery",{})[b["id"]]=options
        cfg["beats"].append([b["line"], b["emotion"], b["speed"], b["pause"], b["id"], b["fx"]])
    check(len(used) >= 2, "Link research to at least two beats")
    check(len({c["plant"] for c in plan["clues"]}) >= 2, "Plant two distinct clues")
    for c in plan["clues"]:
        fields(c, "first meaning")
        check(norm(c["first"]) != norm(c["meaning"]), "Clue needs a second meaning")
        check(phases[ids.index(c["plant"])] in ("hook","setup","clue","escalation")
              and phases[ids.index(c["resolve"])] in ("reveal","payoff"), "Clue is late or payoff is early")
    return cfg, dict(opening=winner["line"], ending=twist["line"], hooks=hooks, twists=twists,
                     shortlist=[h["id"] for h in hooks[:3]], brief=plan)


def report(result):
    p = result["brief"]
    lines = ["# " + p["topic"], "## Research"]
    for source in p["sources"]:
        lines.extend([source["url"], source["finding"], source["limitation"]])
    for key in ("invented","question","false_belief","prediction","rewrite"):
        lines.append("**" + key.replace("_"," ").title() + "**  " + p[key])
    for key, axes in [("hooks",HOOK),("twists",TWIST)]:
        lines.extend(["## Ranked " + key, "Editorial criteria in order — " + ", ".join(axes)])
        for entry in result[key]:
            tag = "eligible" if entry["eligible"] else "similar to archive"
            lines.append(f"#{entry['id']} • {entry['total']}/{len(axes)*5} • {tag} • {entry['scores']}  \n"
                         + entry["line"] + "  \n" + entry["visual"] + "  \n" + entry["reason"])
    lines += ["## Top three hooks", str(result["shortlist"]), "## Clues"]
    lines += [f"{c['plant']} → {c['resolve']}  {c['first']} → {c['meaning']}" for c in p["clues"]]
    lines += ["## Shooting script"]
    lines += [f"{i}. {b['stage']} / {b['id']} / {b['voice']} / {b['emotion']}  \n{b['line']}  \n{b['visual']}"
              for i,b in enumerate(p["beats"],1)]
    return "\n\n".join(lines) + "\n"


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("brief", type=Path)
    ap.add_argument("--project", type=Path, help="Existing new_story.py directory")
    ap.add_argument("--replace", action="store_true", help="Replace this project's generated plan")
    args = ap.parse_args()
    out = args.project.resolve() if args.project else None
    try:
        cfg, result = compile_plan(read(args.brief), library(ROOT,out))
        print("Top three",result["shortlist"],"Opening",result["opening"],"Ending",result["ending"])
        if out:
            target = out/"film"
            check(target.is_dir() and (out/"voice.py").is_file(), "Create an episode with new_story.py first")
            files = {"Story.json":json.dumps(result,ensure_ascii=False,indent=2),
                     "Direction.md":report(result),
                     "config.json":json.dumps(cfg,ensure_ascii=False,indent=2)}
            check(args.replace or not any((target/f).exists() for f in files), "Existing plan. Use --replace for your own revision")
            for name, data in files.items():
                (target/name).write_text(data,encoding="utf8")
            print("Wrote",target,"• build matching scene module and score, then run voice")
        else:
            print(report(result))
    except (KeyError, IndexError, ValueError, TypeError, OSError) as exc:
        ap.error(str(exc))


if __name__ == "__main__":
    main()
