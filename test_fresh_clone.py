"""
test_fresh_clone.py: Verifies clean reproduction from a fresh git clone.
"""
import os
import shutil
import subprocess
import sys
import tempfile

def main():
    repo_root = os.path.dirname(os.path.abspath(__file__))
    temp_dir = tempfile.mkdtemp(prefix="shelfwalk_clone_")
    print(f"[1/4] Cloning repository into fresh directory: {temp_dir}")
    
    try:
        subprocess.check_call(["git", "clone", repo_root, temp_dir])
        
        print("\n[2/4] Running unit tests in fresh clone...")
        res_test = subprocess.run(
            [sys.executable, "-m", "unittest", "discover", "tests"],
            cwd=temp_dir,
            capture_output=True,
            text=True
        )
        print(res_test.stderr or res_test.stdout)
        if res_test.returncode != 0:
            print("ERROR: Unit tests failed in fresh clone!")
            sys.exit(1)
            
        print("[3/4] Running evaluate.py on dev.jsonl in fresh clone...")
        res_eval = subprocess.run(
            [sys.executable, "evaluate.py", "--agent", "agent.py"],
            cwd=temp_dir,
            capture_output=True,
            text=True
        )
        print(res_eval.stdout)
        if res_eval.returncode != 0:
            print("ERROR: evaluate.py failed in fresh clone!")
            sys.exit(1)
            
        print("[4/4] Verifying demo files and outputs exist...")
        required_files = [
            "demo/index.html",
            "demo/traces.json",
            "server.py",
            "synth.py",
            "ABSTRACT.md",
            "ARCHITECTURE.md",
            "outputs/dev_results.json",
            "outputs/pareto.png",
            "outputs/ablation.md",
            "outputs/robustness.csv"
        ]
        for f in required_files:
            p = os.path.join(temp_dir, f)
            if not os.path.exists(p):
                print(f"ERROR: Missing expected file in fresh clone: {f}")
                sys.exit(1)
            else:
                print(f"  OK: {f}")
                
        print("\nSUCCESS: All tests, evaluations, and files verified cleanly in fresh clone!")
    finally:
        print(f"\nCleaning up temporary clone directory {temp_dir}...")
        shutil.rmtree(temp_dir, ignore_errors=True)

if __name__ == "__main__":
    main()
