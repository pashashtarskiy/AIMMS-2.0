"""Offline AIMMS draft reader and disclosure projection. Python 3.10+."""
import argparse
import copy
import hashlib
import json
import re
from pathlib import Path
from xml.etree import ElementTree

SCHEMA = json.loads(Path(__file__).with_name("aimms.schema.json").read_text("utf-8"))
LIMIT = 2_000_000


def require(test):
    if not test:
        raise ValueError("invalid or unsupported record, link or disclosure")


def unique(pairs):
    require(len(pairs) == len(dict(pairs)))
    return dict(pairs)


def parse(raw):
    require(isinstance(raw, bytes) and 0 < len(raw) <= LIMIT)
    return json.loads(raw.decode("utf-8"), object_pairs_hook=unique,
                      parse_constant=lambda _: require(False))


def shape(x, rule):
    """Check only the vocabulary used by the bundled, trusted schema."""
    known = {"$schema", "$defs", "title", "$ref", "const", "enum", "type",
             "properties", "required", "additionalProperties", "items",
             "minItems", "maxItems", "minimum", "maximum", "maxLength",
             "pattern", "if", "then"}
    require(not (rule.keys() - known))
    if "$ref" in rule:
        require(rule["$ref"].startswith("#/$defs/"))
        shape(x, SCHEMA["$defs"][rule["$ref"].split("/")[-1]])
    if "const" in rule:
        require(x == rule["const"])
    if "enum" in rule:
        require(x in rule["enum"])
    kind = rule.get("type")
    if kind == "object":
        require(type(x) is dict and rule["additionalProperties"] is False)
        require(set(rule["required"]) <= x.keys() <= rule["properties"].keys())
        for name, value in x.items():
            shape(value, rule["properties"][name])
        if "if" in rule and set(rule["if"]["required"]) <= x.keys():
            for name, sub in rule["then"]["properties"].items():
                shape(x[name], sub)
    elif kind == "array":
        require(type(x) is list and rule["minItems"] <= len(x) <= rule["maxItems"])
        for value in x:
            shape(value, rule["items"])
    elif kind == "integer":
        require(type(x) is int and rule["minimum"] <= x <= rule["maximum"])
    elif kind == "string":
        require(type(x) is str and len(x) <= rule["maxLength"])
        require(re.fullmatch(rule["pattern"], x))
    else:
        require(kind is None)


def validate(doc):
    shape(doc, SCHEMA)
    works = {w["id"]: w for w in doc["works"]}
    recs = {r["id"]: r["works"] for r in doc.get("recordings", [])}
    parts = doc["contributions"]
    require(len(works) == len(doc["works"]))
    require(len(recs) == len(doc.get("recordings", [])))
    require(len({p["id"] for p in parts}) == len(parts))
    for ids in recs.values():
        require(len(set(ids)) == len(ids) and set(ids) <= works.keys())
    people = {w: set() for w in works}
    kinds = {}
    for p in parts:
        actor, target = p["participant"], p["target"]
        require(kinds.setdefault(actor, p["actor_kind"]) == p["actor_kind"])
        require(target in works or target in recs)
        if "neurointerface" in p:
            require(p["actor_kind"] == "person")
        for w in recs.get(target, [target]):
            if p["actor_kind"] == "person":
                people[w].add(actor)
            if p.get("neurointerface", {}).get("status") == "used":
                require(works[w].get("neurointerface", {}).get("status") != "not_used")
    for w, item in works.items():
        if "neurointerface" in item:
            require(item["neurointerface"]["declared_by"] in people[w])
    return doc


def loads(raw):
    return validate(parse(raw))


def dumps(doc):
    data = (json.dumps(validate(doc), indent=2, ensure_ascii=False) + "\n").encode()
    require(len(data) <= LIMIT)
    return data


def fingerprint(doc):
    canonical = json.dumps(validate(doc), sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(canonical.encode()).hexdigest()


def project(doc, approvals=()):
    """Caller checks authority. Selectors identify claims, never grant permission."""
    result = copy.deepcopy(validate(doc))
    allowed = set(approvals)
    prefix = fingerprint(doc) + ":"
    for row in result["works"] + result["contributions"]:
        claim = row.get("neurointerface")
        if claim is None:
            continue
        actor = row.get("participant") or claim["declared_by"]
        key = prefix + actor + ":" + row["id"]
        if key in allowed:
            allowed.remove(key)
        else:
            del row["neurointerface"]
    require(not allowed)
    result["view"] = "public"
    return validate(result)


def inspect_v1(raw):
    """Recognize example shapes for review. Keep original bytes outside the export."""
    require(isinstance(raw, bytes) and 0 < len(raw) <= LIMIT)
    if raw.lstrip().startswith(b"<"):
        text = raw.decode("utf-8")
        require("<!" not in text and "&" not in text and "\x00" not in text)
        node = ElementTree.fromstring(text)
        require(node.tag == "TrackMetadata" and node.find("AI_Music_Metadata") is not None)
        form = "technical-xml"
    else:
        obj = parse(raw)
        require(type(obj) is dict and "format" not in obj)
        labels = {"preview": {"track_title", "ai_contribution", "human_contribution"},
                  "brief": {"ai_involvement", "human_elements", "ai_elements"},
                  "technical-json": {"ai_music_metadata"}}
        found = [name for name, keys in labels.items() if keys.intersection(obj)]
        require(len(found) == 1)
        form = found[0]
    return {"form": form, "sha256": hashlib.sha256(raw).hexdigest(),
            "status": "review_required"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["check", "inspect-v1", "write", "export"])
    parser.add_argument("input", type=Path)
    parser.add_argument("output", nargs="?", type=Path)
    parser.add_argument("--include", action="append", default=[])
    args = parser.parse_args()
    require(args.input.is_file() and args.input.stat().st_size <= LIMIT)
    require(not args.include or args.action == "export")
    require(bool(args.output) == (args.action in ("write", "export")))
    raw = args.input.read_bytes()
    if args.action == "inspect-v1":
        print(json.dumps(inspect_v1(raw)))
        return
    doc = loads(raw)
    if args.action == "check":
        print(fingerprint(doc))
        return
    if args.action == "export":
        doc = project(doc, args.include)
    body = dumps(doc)
    with args.output.open("xb") as stream:
        stream.write(body)


if __name__ == "__main__":
    try:
        main()
    except (ValueError, KeyError, TypeError, RecursionError, OSError, ElementTree.ParseError):
        raise SystemExit("Stopped. Check format, scope, selectors and unused output path.")
