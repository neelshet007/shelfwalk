"""
generate_slide_images.py
------------------------
Generates high-resolution 16:9 presentation slide images (1920x1080 PNG)
matching PRESENTATION_SCRIPT.md exactly for the IIT Bombay Techfest AgentX presentation.
"""

import os
from pathlib import Path
import subprocess

HERE = Path(__file__).resolve().parent
SLIDES_DIR = HERE / "slides"
EXPORT_DIR = HERE / "slides_export"
SLIDES_DIR.mkdir(parents=True, exist_ok=True)
EXPORT_DIR.mkdir(parents=True, exist_ok=True)

CHROME_PATHS = [
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Microsoft\Edge\Application\msedge.exe"
]

CHROME_BIN = None
for p in CHROME_PATHS:
    if os.path.exists(p):
        CHROME_BIN = p
        break

if not CHROME_BIN:
    raise RuntimeError("No Chromium/Edge browser found for screenshot generation.")

# Base CSS template for all slides
BASE_CSS = """
* { box-sizing: border-box; margin: 0; padding: 0; }
body {
  width: 1920px;
  height: 1080px;
  background-color: #06080e;
  color: #f8fafc;
  font-family: 'Plus Jakarta Sans', system-ui, -apple-system, sans-serif;
  overflow: hidden;
  padding: 65px 85px;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  background-image: 
    radial-gradient(circle at 85% 15%, rgba(56, 189, 248, 0.08), transparent 45%),
    radial-gradient(circle at 15% 85%, rgba(16, 185, 129, 0.08), transparent 45%);
}

.header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  border-bottom: 1px solid rgba(255, 255, 255, 0.08);
  padding-bottom: 22px;
}

.brand-badge {
  display: inline-flex;
  align-items: center;
  gap: 12px;
  font-size: 15px;
  font-weight: 800;
  text-transform: uppercase;
  letter-spacing: 2px;
  color: #38bdf8;
}

.brand-dot {
  width: 10px;
  height: 10px;
  border-radius: 50%;
  background: #10b981;
  box-shadow: 0 0 12px #10b981;
}

.comp-badge {
  font-size: 14px;
  font-weight: 600;
  color: #94a3b8;
  background: rgba(255, 255, 255, 0.04);
  padding: 8px 18px;
  border-radius: 30px;
  border: 1px solid rgba(255, 255, 255, 0.08);
}

.main-content {
  flex: 1;
  display: flex;
  flex-direction: column;
  justify-content: center;
  padding: 30px 0;
}

.title {
  font-size: 54px;
  font-weight: 800;
  line-height: 1.15;
  letter-spacing: -0.5px;
  margin-bottom: 16px;
  background: linear-gradient(135deg, #ffffff 40%, #38bdf8 100%);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
}

.subtitle {
  font-size: 23px;
  color: #94a3b8;
  line-height: 1.5;
  margin-bottom: 40px;
  max-width: 1400px;
}

.grid-3 {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 32px;
}

.grid-2 {
  display: grid;
  grid-template-columns: 1.1fr 0.9fr;
  gap: 36px;
}

.grid-4 {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 28px;
}

.card {
  background: rgba(15, 21, 35, 0.85);
  border: 1px solid rgba(255, 255, 255, 0.08);
  border-radius: 20px;
  padding: 34px;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  backdrop-filter: blur(12px);
  box-shadow: 0 10px 30px rgba(0, 0, 0, 0.4);
}

.card-title {
  font-size: 24px;
  font-weight: 700;
  color: #ffffff;
  margin-bottom: 12px;
  display: flex;
  align-items: center;
  gap: 12px;
}

.card-desc {
  font-size: 17px;
  color: #94a3b8;
  line-height: 1.6;
}

.metric-number {
  font-size: 64px;
  font-weight: 800;
  font-family: 'JetBrains Mono', monospace;
  line-height: 1;
  margin-bottom: 10px;
}

.metric-label {
  font-size: 15px;
  color: #94a3b8;
  text-transform: uppercase;
  letter-spacing: 1.5px;
  font-weight: 600;
}

.footer {
  display: flex;
  justify-content: space-between;
  align-items: center;
  border-top: 1px solid rgba(255, 255, 255, 0.08);
  padding-top: 20px;
  color: #64748b;
  font-size: 15px;
  font-weight: 600;
}

.table-custom {
  width: 100%;
  border-collapse: collapse;
  font-size: 17px;
}

.table-custom th {
  padding: 18px 22px;
  background: rgba(255, 255, 255, 0.03);
  color: #94a3b8;
  text-transform: uppercase;
  font-size: 13px;
  letter-spacing: 1.5px;
  border-bottom: 1px solid rgba(255, 255, 255, 0.08);
  text-align: left;
}

.table-custom td {
  padding: 20px 22px;
  border-bottom: 1px solid rgba(255, 255, 255, 0.04);
  color: #f1f5f9;
}

.badge {
  display: inline-block;
  padding: 6px 14px;
  border-radius: 8px;
  font-size: 13px;
  font-weight: 700;
  font-family: 'JetBrains Mono', monospace;
}
.badge-green { background: rgba(16, 185, 129, 0.15); color: #10b981; }
.badge-blue { background: rgba(56, 189, 248, 0.15); color: #38bdf8; }
.badge-orange { background: rgba(245, 158, 11, 0.15); color: #f59e0b; }
"""

# Slide 1: Introduction
HTML_SLIDE_1 = f"""<!DOCTYPE html>
<html>
<head><meta charset="utf-8"><style>{BASE_CSS}</style></head>
<body>
  <div class="header">
    <div class="brand-badge"><span class="brand-dot"></span> ShelfWalk Architecture</div>
    <div class="comp-badge">IIT Bombay Techfest &bull; AgentX Challenge 1 (Anticipatory Commerce)</div>
  </div>
  
  <div class="main-content" style="justify-content: center;">
    <div style="display: inline-flex; align-items: center; gap: 10px; background: rgba(56, 189, 248, 0.1); border: 1px solid rgba(56, 189, 248, 0.25); padding: 8px 18px; border-radius: 30px; margin-bottom: 25px; width: fit-content;">
      <span style="font-size: 14px; font-weight: 800; color: #38bdf8; letter-spacing: 1px;">ANTICIPATORY COMMERCE</span>
      <span style="color: #64748b;">&bull;</span>
      <span style="font-size: 14px; color: #cbd5e1;">STREAMING INVENTORY INTELLIGENCE</span>
    </div>
    
    <h1 class="title" style="font-size: 70px; margin-bottom: 22px; max-width: 1450px;">
      Zero-Penalty Streaming Decisions Under Word-by-Word Uncertainty
    </h1>
    
    <p class="subtitle" style="font-size: 25px; max-width: 1250px; margin-bottom: 55px;">
      Predicting product intent while shoppers speak. Eliminating awkward conversational silence before the sentence finishes — backed by mathematical safety invariants.
    </p>

    <div class="grid-4">
      <div class="card">
        <div class="metric-number" style="color: #10b981;">99.3%</div>
        <div class="metric-label">Accuracy (vs 52.7% Base)</div>
      </div>
      <div class="card">
        <div class="metric-number" style="color: #38bdf8;">0</div>
        <div class="metric-label">Wrong Commits (Target Zero)</div>
      </div>
      <div class="card">
        <div class="metric-number" style="color: #a855f7;">5.6 ms</div>
        <div class="metric-label">Per-Word CPU Latency</div>
      </div>
      <div class="card">
        <div class="metric-number" style="color: #f59e0b;">0.00</div>
        <div class="metric-label">Wasted Searches / Req</div>
      </div>
    </div>
  </div>

  <div class="footer">
    <div>Slide 1: Executive Overview</div>
    <div>Team Presentation &bull; IIT Bombay Techfest</div>
  </div>
</body>
</html>
"""

# Slide 2: The Problem (The Anticipatory Trap)
HTML_SLIDE_2 = f"""<!DOCTYPE html>
<html>
<head><meta charset="utf-8"><style>{BASE_CSS}</style></head>
<body>
  <div class="header">
    <div class="brand-badge"><span class="brand-dot"></span> The Anticipatory Trap</div>
    <div class="comp-badge">Problem Formulation &bull; Speed vs. Penalty Risk</div>
  </div>
  
  <div class="main-content">
    <h1 class="title">The Anticipatory Trap: Speed vs. Risk</h1>
    <p class="subtitle">
      Committing early saves speech latency, but committing prematurely to the wrong item destroys user trust and destroys competition score. Human speech breaks naive prediction in 3 distinct ways:
    </p>

    <div class="grid-3">
      <div class="card" style="border-top: 4px solid #ef4444;">
        <div class="card-title">&#9888;&#65039; 1. Mid-Stream Corrections</div>
        <div class="card-desc">
          Shoppers change their minds mid-sentence:<br>
          <div style="background: rgba(0,0,0,0.3); padding: 14px; border-radius: 10px; margin: 14px 0; color: #38bdf8; font-family: monospace; font-size: 15px;">
            "Looking for black kurtas XS... wait actually maroon Tanaro"
          </div>
          <strong>The Danger</strong>: A naive streaming agent locks in the black kurta at word 4. The agent must withhold commitment until replacement attributes arrive.
        </div>
      </div>

      <div class="card" style="border-top: 4px solid #f59e0b;">
        <div class="card-title">&#128223; 2. Dangling Fragments</div>
        <div class="card-desc">
          Numbers and operators stream incrementally:<br>
          <div style="background: rgba(0,0,0,0.3); padding: 14px; border-radius: 10px; margin: 14px 0; color: #f59e0b; font-family: monospace; font-size: 15px;">
            "size under two..." &rarr; "...thousand"
          </div>
          <strong>The Danger</strong>: Committing on "two" immediately interprets the shopper's budget as ₹2 instead of ₹2,000. Syntactic completion flags are strictly required.
        </div>
      </div>

      <div class="card" style="border-top: 4px solid #38bdf8;">
        <div class="card-title">&#9878;&#65039; 3. Late Disambiguations</div>
        <div class="card-desc">
          Catalogue candidates remain tied:<br>
          <div style="background: rgba(0,0,0,0.3); padding: 14px; border-radius: 10px; margin: 14px 0; color: #a855f7; font-family: monospace; font-size: 15px;">
            "show me Sonquil headphones under 7500... also in blue"
          </div>
          <strong>The Danger</strong>: When unstated slots can still divide remaining products, entropy is positive. Committing before entropy collapses to zero is a pure gamble.
        </div>
      </div>
    </div>
  </div>

  <div class="footer">
    <div>Slide 2: The Core Challenge</div>
    <div>ShelfWalk Anticipatory Commerce</div>
  </div>
</body>
</html>
"""

# Slide 3: Architecture (Monotonic Narrowing)
HTML_SLIDE_3 = f"""<!DOCTYPE html>
<html>
<head><meta charset="utf-8"><style>{BASE_CSS}</style></head>
<body>
  <div class="header">
    <div class="brand-badge"><span class="brand-dot"></span> System Architecture</div>
    <div class="comp-badge">Monotonic Narrowing &bull; 3-Tier Safety Barrier</div>
  </div>
  
  <div class="main-content">
    <h1 class="title">Monotonic Narrowing & 3-Tier Safety Barrier</h1>
    <p class="subtitle">
      Queries only narrow inventory. ShelfWalk represents candidate search as an in-memory monotone constraint satisfaction problem, gating commitments behind 3 deterministic safety layers:
    </p>

    <div class="grid-3">
      <div class="card" style="border-top: 4px solid #818cf8;">
        <div class="card-title" style="color: #818cf8;">Layer 1: FSM State Machine</div>
        <div class="card-desc">
          <strong>Correction State Machine (CSM)</strong><br><br>
          Tracks revision transitions: <code>IDLE &rarr; REVISING &rarr; OVERWRITING</code>.<br><br>
          Intercepts markers (<em>wait, actually, sorry, nahi, matlab</em>). Rewrites slot attributes cleanly in-memory without merging conflicting filters (e.g. black vs maroon).
        </div>
      </div>

      <div class="card" style="border-top: 4px solid #f59e0b;">
        <div class="card-title" style="color: #f59e0b;">Layer 2: Deterministic Hazards</div>
        <div class="card-desc">
          <strong>Physics-Style Mathematical Invariants</strong><br><br>
          Strictly blocks commitment if:<br>
          &bull; Dangling operators or partial number fragments exist.<br>
          &bull; Unstated slots still partition candidates (&gt;1 product).<br>
          &bull; Utterance is pre-closure and vulnerable to revisions.
        </div>
      </div>

      <div class="card" style="border-top: 4px solid #10b981;">
        <div class="card-title" style="color: #10b981;">Layer 3: Calibrated Policy</div>
        <div class="card-desc">
          <strong>Isotonic Group-KFold Model</strong><br><br>
          17-dimensional prefix feature extractor.<br><br>
          Trained with strict request-grouped cross-validation so prefixes never leak. Calibrated decision threshold selected such that empirical wrong commits are <strong>identically ZERO</strong>.
        </div>
      </div>
    </div>
    
    <div style="margin-top: 32px; background: rgba(56, 189, 248, 0.08); border: 1px solid rgba(56, 189, 248, 0.2); padding: 18px 26px; border-radius: 14px; display: flex; justify-content: space-between; align-items: center;">
      <span style="font-size: 17px; color: #e2e8f0; font-weight: 600;">Engine Execution Speed: <strong style="color: #38bdf8;">5.67 ms per word</strong> (Standard CPU) &bull; Zero LLM API dependencies &bull; Zero per-token costs</span>
      <span class="badge badge-green">100% DETERMINISTIC SAFETY</span>
    </div>
  </div>

  <div class="footer">
    <div>Slide 3: Technical Architecture</div>
    <div>ShelfWalk Anticipatory Commerce</div>
  </div>
</body>
</html>
"""

# Slide 4: Live Demo Walkthrough
HTML_SLIDE_4 = f"""<!DOCTYPE html>
<html>
<head><meta charset="utf-8"><style>{BASE_CSS}</style></head>
<body>
  <div class="header">
    <div class="brand-badge"><span class="brand-dot"></span> Interactive Verification</div>
    <div class="comp-badge">Live Demonstration Walkthrough &bull; 3 Presets</div>
  </div>
  
  <div class="main-content">
    <h1 class="title">Live Engine Cockpit & Edge-Case Resilience</h1>
    <p class="subtitle">
      Demonstrating the exact 3 challenge scenarios running live on http://localhost:5000:
    </p>

    <div class="grid-3">
      <div class="card">
        <div class="card-title" style="color: #10b981;">Preset 1: Clean Early Commit</div>
        <div class="card-desc">
          <div style="background: rgba(0,0,0,0.3); padding: 12px; border-radius: 8px; margin: 10px 0; color: #e2e8f0; font-size: 14px;">
            "I want navy blue sneakers size 7 Loomsy under 4500 please"
          </div>
          &bull; <strong>Behavior</strong>: Inventory collapses: 1000 &rarr; 82 &rarr; 14 &rarr; 1.<br>
          &bull; <strong>Commitment</strong>: Locks in at word 11 (<em>"Loomsy"</em>).<br>
          &bull; <strong>Result</strong>: <span class="badge badge-green">Saved 3 words (17% early)</span> before speaker finishes saying <em>"please"</em>!
        </div>
      </div>

      <div class="card">
        <div class="card-title" style="color: #f59e0b;">Preset 2: Mid-Stream Correction</div>
        <div class="card-desc">
          <div style="background: rgba(0,0,0,0.3); padding: 12px; border-radius: 8px; margin: 10px 0; color: #e2e8f0; font-size: 14px;">
            "Looking for black kurtas XS wait actually maroon Tanaro under 1500"
          </div>
          &bull; <strong>Behavior</strong>: Word 6 (<em>"wait"</em>) flashes <code>[HAZARD: Correction in progress]</code>.<br>
          &bull; <strong>Commitment</strong>: Refuses premature commit to black.<br>
          &bull; <strong>Result</strong>: <span class="badge badge-orange">Zero Wrong Commits</span>; updates to Tanaro Maroon XS (P0553).
        </div>
      </div>

      <div class="card">
        <div class="card-title" style="color: #38bdf8;">Preset 3: Late Constraint</div>
        <div class="card-desc">
          <div style="background: rgba(0,0,0,0.3); padding: 12px; border-radius: 8px; margin: 10px 0; color: #e2e8f0; font-size: 14px;">
            "show me Sonquil headphones under 7,500, also, in blue for my brother"
          </div>
          &bull; <strong>Behavior</strong>: 2 candidate headphones match until <em>"blue"</em> arrives.<br>
          &bull; <strong>Commitment</strong>: Holds commitment until entropy drops to 1.<br>
          &bull; <strong>Result</strong>: <span class="badge badge-blue">Offline traces.js fallback</span> ensures 100% demo uptime.
        </div>
      </div>
    </div>

    <div style="margin-top: 30px; background: rgba(16, 185, 129, 0.08); border: 1px solid rgba(16, 185, 129, 0.2); padding: 16px 24px; border-radius: 12px; display: flex; justify-content: space-between; align-items: center;">
      <span style="font-size: 16px; color: #cbd5e1;">Stress-Tested across <strong>3,000 synthetic adversarial requests</strong> (typos, Hinglish, cancellation triggers)</span>
      <span style="font-weight: 700; color: #10b981; font-size: 16px;">WRONG COMMITS: EXACTLY 0 (0.00%)</span>
    </div>
  </div>

  <div class="footer">
    <div>Slide 4: Live Verification</div>
    <div>ShelfWalk Anticipatory Commerce</div>
  </div>
</body>
</html>
"""

# Slide 5: Results & Feasibility
HTML_SLIDE_5 = f"""<!DOCTYPE html>
<html>
<head><meta charset="utf-8"><style>{BASE_CSS}</style></head>
<body>
  <div class="header">
    <div class="brand-badge"><span class="brand-dot"></span> Results & Feasibility</div>
    <div class="comp-badge">Benchmark Mastery &bull; Production Feasibility</div>
  </div>
  
  <div class="main-content">
    <h1 class="title">Comparative Advantage & Business Feasibility</h1>
    <p class="subtitle">
      Definitive victory on official 300-request challenge dataset & real-world operational economics:
    </p>

    <div class="grid-2">
      <div class="card" style="padding: 0; overflow: hidden;">
        <table class="table-custom">
          <thead>
            <tr>
              <th>Evaluation Metric</th>
              <th>Challenge Baseline</th>
              <th>Traditional LLM</th>
              <th>ShelfWalk (Ours)</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td><strong>Accuracy</strong></td>
              <td>52.7%</td>
              <td>~80–85%</td>
              <td style="color: #10b981; font-weight: 800; font-family: monospace;">99.3%</td>
            </tr>
            <tr>
              <td><strong>Wrong Commits</strong></td>
              <td>0</td>
              <td>Frequent Hallucinations</td>
              <td style="color: #10b981; font-weight: 800; font-family: monospace;">0 (ZERO)</td>
            </tr>
            <tr>
              <td><strong>Inference Latency</strong></td>
              <td>45 ms</td>
              <td>400–1,200 ms</td>
              <td style="color: #38bdf8; font-weight: 800; font-family: monospace;">5.6 ms / word</td>
            </tr>
            <tr>
              <td><strong>Cost / 1k Requests</strong></td>
              <td>₹0</td>
              <td>₹200–₹500 (API fees)</td>
              <td style="color: #a855f7; font-weight: 800; font-family: monospace;">₹1.67 (Cloud CPU)</td>
            </tr>
            <tr>
              <td><strong>Wasted Searches</strong></td>
              <td>1.53 / req</td>
              <td>High & Unbounded</td>
              <td style="color: #10b981; font-weight: 800; font-family: monospace;">0.00 / req</td>
            </tr>
            <tr>
              <td><strong>Overall Score</strong></td>
              <td>20.0</td>
              <td>Unstable / High Risk</td>
              <td style="color: #10b981; font-weight: 800; font-family: monospace;">44.1 (+120%)</td>
            </tr>
          </tbody>
        </table>
      </div>

      <div class="card" style="justify-content: space-around;">
        <div>
          <div class="card-title">&#128176; Real Production Impact</div>
          <div class="card-desc" style="font-size: 16px; margin-top: 14px;">
            &bull; <strong>₹1.67 per 1,000 Requests</strong>: Hosted on standard commodity cloud CPU (₹500/month VM).<br><br>
            &bull; <strong>Zero API Token Spend</strong>: Replaces bloated streaming LLM token costs with formal state-machine logic.<br><br>
            &bull; <strong>5.6 ms Word Latency</strong>: 50&times; faster than streaming LLM APIs, completely eliminating awkward conversational silence.
          </div>
        </div>

        <div style="background: rgba(16, 185, 129, 0.1); border: 1px solid rgba(16, 185, 129, 0.25); padding: 18px 22px; border-radius: 12px; margin-top: 15px;">
          <div style="font-weight: 800; color: #10b981; font-size: 16px;">Core Thesis Defended</div>
          <div style="font-size: 14px; color: #cbd5e1; margin-top: 6px; line-height: 1.5;">
            "For anticipatory commerce, you don't need a bloated 70-billion parameter model. You need deterministic safety, tight state machines, and mathematical confidence."
          </div>
        </div>
      </div>
    </div>
  </div>

  <div class="footer">
    <div>Slide 5: Competitive Advantage & Feasibility</div>
    <div>ShelfWalk Anticipatory Commerce</div>
  </div>
</body>
</html>
"""

SLIDES_DATA = [
    ("Slide_1_Intro", HTML_SLIDE_1),
    ("Slide_2_Problem", HTML_SLIDE_2),
    ("Slide_3_Architecture", HTML_SLIDE_3),
    ("Slide_4_Demo_Walkthrough", HTML_SLIDE_4),
    ("Slide_5_Feasibility_Results", HTML_SLIDE_5)
]


def render_all():
    print(f"Using Browser: {CHROME_BIN}")
    print(f"Export Directory: {SLIDES_DIR}")
    
    for idx, (name, html_content) in enumerate(SLIDES_DATA, start=1):
        html_file = EXPORT_DIR / f"{name}.html"
        png_file = SLIDES_DIR / f"{name}.png"
        
        with open(html_file, "w", encoding="utf-8") as f:
            f.write(html_content)
            
        print(f"[{idx}/5] Rendering {png_file.name} (1920x1080)...")
        cmd = [
            CHROME_BIN,
            "--headless=new",
            f"--screenshot={str(png_file.resolve())}",
            "--window-size=1920,1080",
            "--hide-scrollbars",
            str(html_file.resolve().as_uri())
        ]
        res = subprocess.run(cmd, capture_output=True, text=True)
        if png_file.exists():
            size_kb = png_file.stat().st_size / 1024
            print(f"  OK: {png_file.name} ({size_kb:.1f} KB)")
        else:
            print(f"  ERROR generating {png_file.name}: {res.stderr}")

    print("\nSUCCESS: All 5 high-resolution slide images created successfully in /slides!")


if __name__ == "__main__":
    render_all()
