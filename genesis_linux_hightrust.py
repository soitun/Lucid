import subprocess
import time
import os
import sys
from playwright.sync_api import sync_playwright

class HighTrustLinuxEngine:
    def __init__(self, profile_id, proxy_url):
        self.profile_id = profile_id
        self.proxy_url = proxy_url
        self.profile_path = f"profiles/{profile_id}"
        self.tpm_proc = None

    def _start_vtpm(self):
        """Initialize Software TPM for profile"""
        tpm_state = os.path.join(self.profile_path, "tpm_state")
        os.makedirs(tpm_state, exist_ok=True)
        
        sock_path = f"/tmp/lucid-tpm/{self.profile_id}.sock"
        os.makedirs(os.path.dirname(sock_path), exist_ok=True)
        
        cmd = [
            "swtpm", "socket",
            "--tpmstate", f"dir={tpm_state}",
            "--ctrl", f"type=unixio,path={sock_path}",
            "--tpm2",
            "--log", "level=0"
        ]
        
        self.tpm_proc = subprocess.Popen(cmd)
        time.sleep(2)
        return sock_path

    def run_warmup(self):
        tpm_sock = self._start_vtpm()
        
        with sync_playwright() as p:
            browser = p.firefox.launch_persistent_context(
                user_data_dir=self.profile_path,
                executable_path="./bin/firefox/firefox",
                headless=False,
                proxy={"server": self.proxy_url},
                args=[f"--tpm-socket={tpm_sock}"],
                viewport={"width": 1920, "height": 1080}
            )
            
            page = browser.pages[0]
            
            # Phase 1: RAM priming
            page.goto("https://www.wikipedia.org")
            page.mouse.wheel(0, 500)
            time.sleep(120)
            
            # Phase 2: Proxy validation
            page.goto("https://whoer.net")
            time.sleep(300)
            
            # Phase 3: Cart abandonment
            page.goto("https://www.apple.com/shop")
            page.click("text=iPhone")
            page.click("text=Add to Bag")
            time.sleep(60)
            
            print(">> OPERATOR CONTROL REQUESTED <<")
            input("Press Enter after manual checkout...")
            
            browser.close()
        
        if self.tpm_proc:
            self.tpm_proc.terminate()

if __name__ == "__main__":
    engine = HighTrustLinuxEngine("GHOST-01", "socks5://127.0.0.1:9050")
    engine.run_warmup()
