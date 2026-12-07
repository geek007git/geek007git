# Shanmugapriyan S

Computer science undergraduate at Sathyabama Institute of Science and Technology, class of 2028. I build local-first software and AI systems that show their evidence. At ISRO SDSC SHAR, I worked on post-flight telemetry processing.

[Projects](#selected-projects) · [Research](#research--engineering) · [Metrics](#project--research-metrics) · [Open source](#open-source) · [Toolkit](#engineering-toolkit) · [Activity](#contribution-record) · [LinkedIn](https://linkedin.com/in/shanmugapriyan2007)

<picture>
  <source media="(max-width: 600px)" srcset="assets/dashboard/summary-compact.svg" />
  <img src="assets/dashboard/summary.svg" width="880" alt="GitHub activity summary with 365-day totals and twelve 30-day contribution periods. Open Contribution Record for data and methods." />
</picture>

## Selected Projects

<img src="assets/dashboard/project-matrix.svg" width="880" alt="Project matrix: PDF Probe ships offline document tools; Hogyoku builds cited answers from retrieved evidence; NINA turns live speech into local Windows actions." />

**[PDF Probe](https://github.com/geek007git/PDF-Probe)** · [Releases](https://github.com/geek007git/PDF-Probe/releases)  
An on-device PDF and Word toolkit. The preview includes offline OCR and a Word workspace. <sub>TypeScript · React · Electron · PDF.js</sub>

**[Hogyoku](https://github.com/geek007git/Hogyoku-OSS)**  
Self-hosted search across PDFs, scans, and images. Combines text and vector retrieval so answers can cite their source documents. <sub>Fastify · PostgreSQL/pgvector · Redis · BullMQ</sub>

**[NINA](https://github.com/geek007git/NINA)**  
A real-time voice assistant that can execute local Windows actions. <sub>Python · LiveKit Agents · Windows APIs</sub>

## Research & Engineering

- **[StudentSafetyBench](https://github.com/geek007git/A-Lightweight-Safety-Layer-for-LLMs):** LLM evaluation with an [offline scorer](https://github.com/geek007git/A-Lightweight-Safety-Layer-for-LLMs/tree/research/offline-reproducibility) that separates unsafe compliance, over-refusal, usefulness, and latency.
- **VisionRAG:** Multimodal retrieval and question answering over academic papers, with separate evaluation for visual questions.
- **[Energy Demand Forecasting](https://github.com/geek007git/srm-ml):** Compares models on building electricity data using chronological splits and simple baselines.
- **Aerospace:** Co-developed an ISRO SDSC SHAR post-flight telemetry pipeline in a two-person team and authored the internship report. I’m also learning to compare aircraft geometry against lift and drag estimates with [OpenVSP/VSPAERO](https://www.nasa.gov/reference/openvsp-vspaero-basics/) and [OpenFOAM](https://openfoam.org/).

<details>
<summary>Open engineering labs and other builds</summary>

- **[Agentic RAG Systems Lab](https://github.com/geek007git/PROD-RAG-COURSE-by-shan):** Eight modules, from paper ingestion to a research assistant with citations.
- **[LLM Fine-Tuning &amp; Evaluation Lab](https://github.com/geek007git/fine-tuning-from-zero):** Full fine-tuning, LoRA, and fixed-test-set comparisons with leakage checks.
- **[Anycoder](https://github.com/geek007git/anycoder):** Code generation and preview in Gradio.
- **[EcoEdge AI](https://github.com/geek007git/amd-eps-ml-engine):** Energy telemetry and anomaly detection for commercial facilities.

</details>

## Project & Research Metrics

<picture>
  <source media="(max-width: 600px)" srcset="assets/dashboard/project-evidence-compact.svg" />
  <img src="assets/dashboard/project-evidence.svg" width="880" alt="Project metrics and held-out electricity forecasting comparison. The same numbers and links are listed below." />
</picture>

| Evidence | What the number measures |
| :--- | :--- |
| [PDF Probe preview](https://github.com/geek007git/PDF-Probe#readme) | **28** document operations · **10** offline OCR languages |
| [StudentSafetyBench](https://github.com/geek007git/A-Lightweight-Safety-Layer-for-LLMs) | **50** prompts · **10** categories · **4** configurations. This describes the evaluation scope, not a safety improvement. |
| [Agentic RAG Systems Lab](https://github.com/geek007git/PROD-RAG-COURSE-by-shan) | **8** modules, from paper ingestion to cited answers |
| [OmniRoute](https://github.com/cheaper-inference/OmniRoute/pulls?q=is%3Apr+is%3Amerged+author%3Ageek007git) | **6** authored PRs merged as of December 7, 2026 |
| [Electricity forecast](https://github.com/geek007git/srm-ml#machine-learning-model) | **6,384** eligible hours, **958** held out chronologically. Test R²: persistence **0.8882**, Ridge **0.9264**, Random Forest **0.9613**. Forest RMSE: **5.02 kWh**. Results apply to one building and period. |

## Open Source

**Selected merges**  
- **OmniRoute:** [#12122](https://github.com/cheaper-inference/OmniRoute/pull/12122) preserves provider state during bulk imports; [#12117](https://github.com/cheaper-inference/OmniRoute/pull/12117) restores guardrail logging. [All merged PRs](https://github.com/cheaper-inference/OmniRoute/pulls?q=is%3Apr+is%3Amerged+author%3Ageek007git)
- **Islet:** [#415](https://github.com/goprocker/Islet/pull/415) improves fuzzy search ranking; [#154](https://github.com/goprocker/Islet/pull/154) adds Codex approvals. [All merged PRs](https://github.com/goprocker/Islet/pulls?q=is%3Apr+is%3Amerged+author%3Ageek007git)
- **Orion:** [#8](https://github.com/msclubsist/Orion-Hackathon/pull/8) fixes admin CSV export. [All merged PRs](https://github.com/msclubsist/Orion-Hackathon/pulls?q=is%3Apr+is%3Amerged+author%3Ageek007git)

**Upstream submissions**

<p>
  <a href="https://github.com/NVIDIA/Megatron-LM/pull/9939"><img src="assets/atlas/nvidia.svg" alt="NVIDIA Megatron-LM draft PR" /></a>
  <a href="https://github.com/kubernetes/kubernetes/pull/144583"><img src="assets/atlas/kubernetes.svg" alt="Kubernetes PR, closed without merge" /></a>
  <a href="https://lists.openwall.net/linux-kernel/2026/11/07/445"><img src="assets/atlas/linux.svg" alt="Submitted Linux kernel patch" /></a>
</p>

**NVIDIA Megatron-LM:** [#9937](https://github.com/NVIDIA/Megatron-LM/pull/9937), [#9938](https://github.com/NVIDIA/Megatron-LM/pull/9938), [#9939](https://github.com/NVIDIA/Megatron-LM/pull/9939) (drafts) · **Kubernetes:** [#144583](https://github.com/kubernetes/kubernetes/pull/144583) (closed, not merged) · **Linux kernel:** [GNU Make jobserver patch](https://lists.openwall.net/linux-kernel/2026/11/07/445) (submitted)

## Engineering Toolkit

<picture>
  <source media="(max-width: 600px)" srcset="assets/dashboard/toolkit-compact.svg" />
  <img src="assets/dashboard/toolkit.svg" width="880" alt="Toolkit: Claude Code and Codex for AI coding; OmniRoute for model routing; VS Code, Git, GitHub and Linux/WSL for development; pytest, Playwright and GitHub Actions for testing and CI; Docker, Kubernetes, Terraform and AWS for infrastructure; Hugging Face, Gemini, PyTorch and pgvector for model and data work." />
</picture>

**AI coding:** [Claude Code](https://code.claude.com/docs/en/overview) · [Codex](https://openai.com/codex/). **Model routing:** [OmniRoute](https://github.com/cheaper-inference/OmniRoute), where I’ve also contributed fixes.

**Exploring next**

- **Coding agents:** [GitHub Copilot](https://docs.github.com/en/copilot/how-tos/copilot-on-github/use-copilot-agents/overview) for issue-to-PR workflows · [Cursor](https://cursor.com/product) for agent-assisted editing · [OpenCode](https://opencode.ai/docs/providers/) for comparing model providers.
- **Research &amp; performance:** [OpenTelemetry](https://opentelemetry.io/docs/what-is-opentelemetry/) for request traces · [MLflow](https://mlflow.org/docs/latest/ml/tracking/) for experiment tracking.

<details>
<summary>Languages, frameworks, and scientific tools</summary>

| Area | Stack |
| :--- | :--- |
| Languages | <img src="assets/atlas/languages.svg" width="172" alt="Python, Java, TypeScript, Rust, C, and Bash" /> · SQL |
| Applied ML | PyTorch · TensorFlow · scikit-learn · Hugging Face · Gemini |
| Apps &amp; APIs | React · Vite · Electron · Fastify · LiveKit Agents |
| Data &amp; retrieval | PostgreSQL · pgvector · Redis · BullMQ · Supabase |
| Scientific computing | MATLAB · NumPy · pandas · Matplotlib · Plotly |
| Aerodynamics | OpenVSP/VSPAERO · OpenFOAM |

</details>

## Contribution Record

<img src="assets/dashboard/activity.svg" width="880" alt="GitHub activity dashboard: 365-day total and active days, 30-day activity bars, and a seven-day rolling average." />

[Live GitHub calendar](https://github.com/geek007git#contributions) · [Daily data](assets/dashboard/activity.json) · [Method and refresh](docs/ACTIVITY-METHOD.md)

<sub>Daily count c(t) is the number of contributions visible in GitHub’s public calendar. The rolling rate averages the last seven days; it is not a count of commits or a benchmark of engineering performance.</sub>

---

[Hugging Face](https://huggingface.co/Shanthemach) · [Email](mailto:shanthemach@gmail.com) · [Layout starter](docs/starter/)

<img src="https://hits.sh/github.com/geek007git/geek007git.svg?label=PROFILE+VIEWS&amp;extraCount=1681&amp;color=525148&amp;style=flat-square" alt="Profile views counter" />
