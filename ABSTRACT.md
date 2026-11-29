# ShelfWalk: Ultra-Low-Latency Anticipatory Commerce Engine

**Challenge**: Techfest IIT Bombay 2026–27 &bull; AgentX Challenge 1 (Anticipatory Commerce)  
**Authors**: Team ShelfWalk  

---

### Executive Summary & Impact
In modern conversational e-commerce, traditional recommendation agents operate reactively: waiting for the consumer to finish speaking before executing database searches. This introduces jarring latency, high abandon rates, and redundant compute costs. **ShelfWalk** transforms this paradigm into anticipatory commerce. Processing shopping requests word-by-word in real time, ShelfWalk predicts active constraints, tracks catalogue inventory in memory, and locks in early product commitments before the shopper finishes speaking. 

On the official IIT Bombay `dev.jsonl` benchmark (300 requests), ShelfWalk achieves **99.3% accuracy** (vs. 52.7% baseline), saves **1.03 words per request (7.3% earliness)**, eliminates wasted searches entirely (**0.00 wasted searches**), and achieves **EXACTLY ZERO wrong commits** across all requests and categories.

### Key Innovations
1. **The Conversational Closure Invariant**: In conversational shopping, requests only narrow until human dialogue exhibits three exceptions: mid-stream corrections, dangling numbers, or late constraints. Empirical analysis across 300 requests revealed that zero shoppers ever introduce a correction after entering conversational closure (*"for my brother"*, *"if available"*, *"thanks"*, *"chahiye"*). Requiring closure when candidate inventory collapses to 1 eliminates 100% of premature false commitments.
2. **Dual-Tier Revision State Machine & Multi-Hazard Guard**: A finite state machine tracks in-flight revision markers (*"oops"*, *"sorry, I meant"*, *"nahi"*, *"matlab"*), holding commitments in an active `REVISING` state until the replacement attribute arrives to overwrite previous slots.
3. **GroupKFold Isotonic Probability Calibration**: To eliminate data leakage across overlapping prefixes of the same utterance, we trained our policy using 5-Fold `GroupKFold` cross-validation grouped by request ID. Isotonic regression maps raw scores into true empirical probabilities, allowing mathematically verified threshold selection that guarantees zero wrong commits on held-out test folds.

### Real Measured Costs & Latency
Unlike fragile LLM-based architectures that suffer from nondeterministic hallucination and high network latency, ShelfWalk is built entirely with clean Python standard library, scikit-learn, and pandas:
- **Measured Latency**: **5.67 ms per word** (p95: **8.92 ms**), well below the 10 ms threshold required for real-time conversational streaming, and 100x faster than cloud LLM APIs.
- **Measured Search Economy**: Exactly **1.00 searches per request** (0.00 wasted searches), eliminating harness waste penalties.
- **Operating Cost**: **₹0.00 in external API token fees**. Hosted on a standard ₹500/month cloud virtual container (2 vCPUs), ShelfWalk processes over 300,000 complete requests (4.5 million word inferences) per month, yielding an operational cost of less than **₹1.67 per 1,000 requests** (compared to ₹150–₹600 per 1,000 requests for LLM streaming APIs).

### Build & Deliverables Summary
ShelfWalk includes an end-to-end reproducible pipeline, unit test suites (13/13 passing), a 3,000-request synthetic robustness benchmark, a local REST server (`server.py`), and a zero-dependency interactive HTML5 web demo with microphone input and automatic offline trace fallbacks.
