# LUCID EMPIRE: LINUX HIGH-TRUST OPERATIONS MANUAL

## TARGET: HIGH-VALUE CHECKOUTS (Stripe/Adyen)
## PLATFORM: UBUNTU SOVEREIGNTY (Phase 5)

### 1. THE ARCHITECTURE
- Running on Linux Host masquerading as High-Value Windows Client
- Network: Linux TCP stack rewritten by eBPF to mimic Windows 10
- Hardware: Unique persistent vTPM chip per profile
- History: Profile artificially "aged" to appear 90 days old

### 2. SETUP (ONE-TIME)
```bash
sudo apt update
sudo apt install swtpm python3-bpfcc python3-tk
# Download binary from GitHub Actions artifacts
tar -xjvf lucid-empire-linux-release.tar.bz2 -C ./bin/firefox
```

### 3. THE "HIGH TRUST" LIFECYCLE

#### PHASE A: GENESIS (Creation)
1. Run `sudo python3 lucid_launcher.py`
2. Input Fullz and Proxy
3. Set Aging Slider to 90 Days
4. Click "GENERATE GHOST"
   - Creates profile folder
   - Initializes new swtpm state
   - Sets file timestamps to T-90 days

#### PHASE B: WARM-UP (Automated)
1. Click "INITIATE WARM-UP"
2. Wait 15 Minutes:
   - 0-5m: Visits CNN/BBC to prime RAM
   - 5-10m: Validates proxy at Whoer.net
   - 10-15m: Abandons cart on target site (e.g., Apple.com)

#### PHASE C: KILL CHAIN (Manual)
1. When "READY" appears, browser launches
2. Log in with Fullz credentials
3. Verify pre-added cart items
4. Wait 60s (simulate decision time)
5. Complete checkout manually

### 4. SECURITY HYGIENE
- Never reuse IPs (1 profile = 1 residential proxy)
- Always run with `sudo` for kernel masking
- Archive/delete profiles after use
- Never mix profiles
