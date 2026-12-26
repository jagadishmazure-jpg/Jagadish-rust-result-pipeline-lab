
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from rust_result_pipeline.core import run_pipeline, run_pipeline_steps
def main():
    for raw in ["4", "99", "abc", "0"]:
        print(raw, "->", run_pipeline(raw))
    print("steps run on bad input:", run_pipeline_steps("abc")[1])
    print("DEMO PASS")
if __name__ == "__main__":
    main()
