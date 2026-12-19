#!/usr/bin/env python3
"""Local GAOS setup, validation and project skill installation; no network calls."""
from __future__ import annotations
import argparse
import json
import math
from pathlib import Path
import re
import shutil
import sys

ROOT=Path(__file__).resolve().parent
CANONICAL=Path(".agents/skills")
TARGETS={"codex":CANONICAL,"gemini":CANONICAL,"claude-code":Path(".claude/skills"),"cursor":Path(".cursor/skills")}
EXPECTED=18
DAYS=["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"]

def read_json(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))

def save_json(path,data):
    path=Path(path); path.parent.mkdir(parents=True,exist_ok=True)
    # Exclusive create: no overwrite of a user's existing configuration.
    with path.open("x",encoding="utf-8") as handle:
        json.dump(data,handle,indent=2,ensure_ascii=False,allow_nan=False); handle.write("\n")

def profile_path(root=ROOT): return root/".gaos/profile.json"

def validate_profile(data):
    errors=[]
    if not isinstance(data,dict): return ["Profile must be a JSON object."]
    def obj(parent,key):
        x=parent.get(key)
        if not isinstance(x,dict): errors.append(f"{key} must be an object."); return {}
        return x
    def txt(parent,key,required=True):
        x=parent.get(key)
        if not isinstance(x,str) or (required and not x.strip()): errors.append(f"{key} must be text"+(" and nonblank." if required else "."))
    def strings(parent,key):
        x=parent.get(key)
        if not isinstance(x,list) or any(not isinstance(v,str) or not v.strip() for v in x): errors.append(f"{key} must be a list of nonblank text.")
    def number(parent,key,integer=False):
        x=parent.get(key)
        if key not in parent: errors.append(f"{key} is missing."); return
        if x is None:return
        if isinstance(x,bool) or not isinstance(x,(int,float)) or not math.isfinite(x) or x<0 or (integer and not isinstance(x,int)):
            errors.append(f"{key} must be a nonnegative "+("integer" if integer else "number")+" or null.")
    def range_order(parent,lower,upper):
        a,b=parent.get(lower),parent.get(upper)
        if type(a) in (int,float) and type(b) in (int,float) and a>b: errors.append(f"{lower} cannot exceed {upper}.")
    if data.get("schema_version")!=1 or type(data.get("schema_version")) is not int:errors.append("schema_version must be 1.")
    for k in ("business_name","business_type","timezone","currency"):txt(data,k)
    if not isinstance(data.get("currency"),str) or not re.fullmatch(r"[A-Z]{3}",data["currency"]):errors.append("currency must be a three-letter uppercase currency code.")
    for k in ("languages","services"):strings(data,k)
    markets=obj(data,"markets")
    for k in ("priority_geographies","priority_industries","excluded_industries","excluded_geographies","target_customer_types"):strings(markets,k)
    for priority,excluded in (("priority_geographies","excluded_geographies"),("priority_industries","excluded_industries")):
        a,b=markets.get(priority),markets.get(excluded)
        if isinstance(a,list) and isinstance(b,list):
            overlap={v.strip().casefold() for v in a if isinstance(v,str)} & {v.strip().casefold() for v in b if isinstance(v,str)}
            if overlap: errors.append(f"{priority} and {excluded} overlap: {', '.join(sorted(overlap))}.")
    targets=obj(data,"targets")
    for k in ("monthly_revenue","six_month_monthly_revenue","twelve_month_monthly_revenue"):number(targets,k)
    number(targets,"monthly_new_clients",True)
    commercial=obj(data,"commercial")
    for k in ("minimum_project_value","preferred_project_value_min","preferred_project_value_max","minimum_monthly_retainer","preferred_monthly_retainer_min","preferred_monthly_retainer_max"):number(commercial,k)
    range_order(commercial,"preferred_project_value_min","preferred_project_value_max")
    range_order(commercial,"preferred_monthly_retainer_min","preferred_monthly_retainer_max")
    ops=obj(data,"operations")
    for k in ("max_qualified_leads_per_run","max_outreach_drafts_per_run"):number(ops,k,True)
    strings(ops,"working_days")
    if isinstance(ops.get("working_days"),list) and any(d not in DAYS for d in ops["working_days"]):errors.append("working_days contains an unknown weekday.")
    follow=ops.get("follow_up_business_days")
    if not isinstance(follow,list) or any(type(v) is not int or v<1 for v in follow):errors.append("follow_up_business_days must contain positive integers.")
    txt(ops,"capacity_notes",False);txt(ops,"approval_owner_role")
    scoring=obj(data,"lead_scoring"); weights=obj(scoring,"weights")
    keys={"service_fit","current_trigger","commercial_fit","evidence_quality","professional_route"}
    if set(weights)!=keys or any(type(v) is not int or v<0 for v in weights.values()) or (all(type(v) is int for v in weights.values()) and sum(weights.values())!=100):
        errors.append("lead scoring must contain five nonnegative integer weights totaling 100.")
    number(scoring,"optional_threshold")
    threshold=scoring.get("optional_threshold")
    if type(threshold) in (int,float) and threshold>100:errors.append("optional_threshold cannot exceed 100.")
    tools=obj(data,"tools")
    for k in ("crm","email","file_storage","research","notes"):txt(tools,k,False)
    portfolio=obj(data,"portfolio")
    for k in ("approved_public_examples","strengths"):strings(portfolio,k)
    return errors

def inventory(root=ROOT):
    base=root/CANONICAL
    files=sorted(base.glob("gaos-*/SKILL.md"))
    if len(files)!=EXPECTED: raise ValueError(f"Expected {EXPECTED} skills; found {len(files)}.")
    for p in files:
        raw=p.read_text(encoding="utf-8")
        if not raw.startswith(f"---\nname: {p.parent.name}\n") or "\ndescription:" not in raw:
            raise ValueError(f"Invalid skill metadata: {p.parent.name}")
    return files

def install_agent(agent,root=ROOT):
    files=inventory(root)
    destinations=set(TARGETS.values()) if agent=="all" else {TARGETS[agent]}
    copied=0
    # Preflight every target first; never overwrite existing custom skill directories.
    for target in sorted(destinations):
        if target==CANONICAL:continue
        base=root/target
        for src in files:
            dst=base/src.parent.name
            if dst.exists() and (not dst.is_dir() or not (dst/"SKILL.md").is_file() or (dst/"SKILL.md").read_bytes()!=src.read_bytes() or list(dst.iterdir())!=[dst/"SKILL.md"]):
                raise FileExistsError(f"Different local skill already exists: {dst}. Back it up and resolve manually; no skills overwritten.")
    for target in sorted(destinations):
        if target==CANONICAL:continue
        base=root/target
        base.mkdir(parents=True,exist_ok=True)
        for src in files:
            dst=base/src.parent.name
            if not dst.exists():shutil.copytree(src.parent,dst); copied+=1
    return copied

def prompt_text(label,default=""):
    x=input(f"{label} [{default}]: ").strip();return x or default
def prompt_list(label,default):
    x=input(f"{label}, comma-separated (Enter keeps {', '.join(default) or 'empty'}): ").strip()
    return [v.strip() for v in x.split(",") if v.strip()] if x else default
def prompt_number(label,default,integer=False):
    while True:
        raw=input(f"{label} [{default if default is not None else 'unset'}]: ").strip()
        if not raw:return default
        if raw.casefold() in ("none","null","unset"):return None
        try:
            n=int(raw) if integer else float(raw)
            if n>=0 and math.isfinite(n):return n
        except ValueError:pass
        print("Enter a nonnegative number, or 'unset'.")

def setup(args,root=ROOT):
    path=profile_path(root)
    if path.exists():
        print(f"Existing profile retained: {path}. Edit it directly, then validate.")
        return 0
    p=read_json(Path(args.from_file) if args.from_file else root/"config/profile.example.json")
    if not args.non_interactive:
        print("GAOS setup — change any setting later in .gaos/profile.json. No integrations or accounts will be connected.")
        p["business_name"]=prompt_text("Business name",p["business_name"])
        p["business_type"]=prompt_text("Business type",p["business_type"])
        p["timezone"]=prompt_text("Time zone (e.g. Asia/Kolkata)",p["timezone"])
        p["currency"]=prompt_text("Currency (e.g. USD, INR, GBP)",p["currency"]).upper()
        p["languages"]=prompt_list("Languages",p["languages"])
        p["services"]=prompt_list("Services",p["services"])
        for k in p["markets"]:p["markets"][k]=prompt_list(k.replace("_"," ").capitalize(),p["markets"][k])
        for k,v in p["targets"].items():p["targets"][k]=prompt_number(k.replace("_"," ").capitalize(),v,k=="monthly_new_clients")
        for k,v in p["commercial"].items():p["commercial"][k]=prompt_number(k.replace("_"," ").capitalize(),v)
        for k in ("max_qualified_leads_per_run","max_outreach_drafts_per_run"):p["operations"][k]=prompt_number(k.replace("_"," ").capitalize(),p["operations"][k],True)
    errors=validate_profile(p)
    if errors:raise ValueError("\n".join(errors))
    save_json(path,p)
    print(f"Profile created: {path}. Edit any preference there. No external actions authorized.")
    if args.agent:print(f"Skills installed or already available for {args.agent}: {install_agent(args.agent,root)} new copies.")
    return 0

def main(argv=None):
    ap=argparse.ArgumentParser(description=__doc__)
    sub=ap.add_subparsers(dest="cmd",required=True)
    setup_parser=sub.add_parser("setup",help="Create editable local business profile")
    setup_parser.add_argument("--non-interactive",action="store_true")
    setup_parser.add_argument("--from-file")
    setup_parser.add_argument("--agent",choices=[*TARGETS,"all"])
    validate=sub.add_parser("validate",help="Validate configured profile")
    validate.add_argument("--profile")
    sub.add_parser("doctor",help="Check local skill inventory and optional profile")
    install=sub.add_parser("install",help="Install project skills for a supported assistant")
    install.add_argument("--agent",required=True,choices=[*TARGETS,"all"])
    args=ap.parse_args(argv)
    try:
        if args.cmd=="setup":return setup(args)
        if args.cmd=="install":
            print(f"Skills available for {args.agent}; {install_agent(args.agent)} new copies. Open a new assistant session in this folder.")
        elif args.cmd=="validate":
            p=Path(args.profile) if args.profile else profile_path()
            errors=validate_profile(read_json(p))
            if errors:raise ValueError("\n".join(errors))
            print("Profile valid. Preferences are editable; external actions still require explicit authorization.")
        elif args.cmd=="doctor":
            print(f"GAOS: {len(inventory())} canonical skill files found.")
            print("Profile: "+("valid" if not validate_profile(read_json(profile_path())) else "invalid") if profile_path().exists() else "Profile: not configured (run setup).")
            print("Codex and Gemini use .agents/skills. Claude Code and Cursor: run install --agent <name>.")
            print("No checks of live AI sessions, connected services, permissions or external tools were performed.")
        return 0
    except (OSError,ValueError,KeyError) as e:
        print(f"Error: {e}",file=sys.stderr);return 1
    except (KeyboardInterrupt,EOFError):
        print("\nSetup cancelled; no incomplete profile written.",file=sys.stderr);return 1

if __name__=="__main__":raise SystemExit(main())
