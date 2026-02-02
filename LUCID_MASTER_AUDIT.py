import os
import sys
import platform

def audit():
    print("==================================================")
    print(" LUCID EMPIRE v5.0 :: MASTER AUDIT PROTOCOL ")
    print("==================================================")
    
    # 1. CORE ARCHITECTURE
    required_files = [
        "core/genesis_engine.py",
        "lucid_launcher.py",
        "modules/commerce_injector.py",
        ".github/workflows/lucid-build.yml"
    ]
    print("\n[PHASE 4: CORE CHECK]")
    for f in required_files:
        if os.path.exists(f):
            print(f" [OK] {f}")
        else:
            print(f" [FAIL] MISSING: {f}")

    # 2. SOVEREIGN ARCHITECTURE
    print("\n[PHASE 5: SOVEREIGN CHECK]")
    sovereign_files = [
        "modules/humanization.py",
        "network/xdp_outbound.c",
        "genesis/docker-compose.yml"
    ]
    for f in sovereign_files:
        if os.path.exists(f):
            with open(f, 'r', errors='ignore') as file:
                content = file.read()
                if "GANMouse" in content or "xdp_outbound" in content or "swtpm" in content:
                    print(f" [OK] {f} (Verified Logic)")
                else:
                    print(f" [WARN] {f} exists but code signature missing.")
        else:
            if platform.system() == "Linux":
                print(f" [FAIL] MISSING: {f} (Critical for Ubuntu)")
            else:
                print(f" [INFO] Skipping {f} (Windows Mode)")
    
    print("\n--------------------------------------------------")
    print("STATUS: If all checks passed, SYSTEM IS READY.")

if __name__ == "__main__":
    audit()
