
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from rust_result_pipeline.core import Ok, run_pipeline, run_pipeline_steps
def main():
    assert run_pipeline("4") == Ok({"qty": 4, "total": 100})
    assert run_pipeline("99").is_err() and run_pipeline("abc").is_err()
    assert run_pipeline_steps("abc")[1] == ["parse"]
    print("EVAL GATE PASS")
if __name__ == "__main__":
    main()
