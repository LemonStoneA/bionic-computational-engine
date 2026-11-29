import argparse, json
from .router import calculate, list_calculators
def main():
    p=argparse.ArgumentParser(description="Bionic Computational Engine")
    sub=p.add_subparsers(dest="cmd",required=True)
    ls=sub.add_parser("list"); ls.add_argument("--category"); ls.add_argument("--tier")
    run=sub.add_parser("run"); run.add_argument("calculator"); run.add_argument("--inputs",required=True,help="JSON object")
    args=p.parse_args()
    if args.cmd=="list": print(json.dumps(list_calculators(args.category,args.tier),indent=2))
    else: print(json.dumps(calculate(args.calculator,**json.loads(args.inputs)),indent=2))
if __name__=="__main__": main()
