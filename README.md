<h1><img src="assets/portfolio/minimal/name-serif.svg" width="494" alt="Shanmugapriyan S" /></h1>

Computer science undergraduate, class of 2028. I work on offline document tools, multimodal search, and model evaluation.

[Experience](#experience) · [Projects](#projects) · [Open source](#open-source) · [Research](#research) · [Résumé](RESUME.md) · [Email](mailto:shanthemach@gmail.com)

> “I don’t want to go on a boring adventure like that!”  
> Monkey D. Luffy · One Piece, episode 400

## Experience

**[ISRO · SDSC SHAR](https://www.isro.gov.in/ISRO_EN/SDSC.html)** · Engineering intern, Sep–Oct 2026  
Co-built a Python pipeline for post-flight telemetry, supported performance analysis, and wrote the internship report.

**Space resource:** [NASA International Space Apps Challenge](https://www.spaceappschallenge.org/) · Open-data hackathon.

## Projects

- **[PDF Probe](https://github.com/geek007git/PDF-Probe)** · Offline PDF and Word toolkit: 28 preview operations, OCR in 10 languages. [Releases](https://github.com/geek007git/PDF-Probe/releases)
- **[Hogyoku](https://github.com/geek007git/Hogyoku-OSS)** · Self-hosted search for PDFs, scans, and images, with citations, abstention, and an offline preset.
- **[NINA](https://github.com/geek007git/NINA)** · Real-time voice assistant with local Windows actions.
- **[Energy Demand Forecasting](https://github.com/geek007git/srm-ml)** · Next-hour electricity forecasting. Tested on later data against two baselines.
- **JanSetu** · Team prototype that turns Hindi and English Telegram voice notes into form entries.

**Contribute:** [PDF Probe](https://github.com/geek007git/PDF-Probe/blob/main/CONTRIBUTING.md) · [Hogyoku](https://github.com/geek007git/Hogyoku-OSS/blob/main/CONTRIBUTING.md) · [NINA](https://github.com/geek007git/NINA/blob/main/CONTRIBUTING.md)

<details>
<summary>PDF Probe screenshots and tests</summary>

<img src="https://raw.githubusercontent.com/geek007git/PDF-Probe/v0.2.0-rc.5/docs/images/mobile-home.png" width="158" alt="PDF Probe mobile home with file picker and tool catalogue" />
<img src="https://raw.githubusercontent.com/geek007git/PDF-Probe/v0.2.0-rc.5/docs/images/mobile-ocr-dark.png" width="158" alt="PDF Probe OCR workspace in dark mode" />

[Mobile preview and test notes](https://github.com/geek007git/PDF-Probe/blob/v0.2.0-rc.5/docs/MOBILE-UI.md). Dec 7: 34 unit checks and 25 Chrome checks. No physical-device tests.

</details>

> “And the only way to do great work is to love what you do.”  
> Steve Jobs · Stanford commencement, 2005

## Open Source

<p>
  <a href="https://github.com/NVIDIA/Megatron-LM/pull/9939"><img src="assets/portfolio/minimal/nvidia.svg" width="150" alt="NVIDIA" /></a>
  <a href="https://github.com/kubernetes/kubernetes/pull/144583"><img src="assets/portfolio/minimal/kubernetes.svg" width="150" alt="Kubernetes" /></a>
  <a href="https://github.com/cheaper-inference/OmniRoute/pulls?q=is%3Apr+is%3Amerged+author%3Ageek007git"><img src="assets/portfolio/minimal/omniroute.svg" width="150" alt="OmniRoute" /></a>
  <a href="https://lists.openwall.net/linux-kernel/2026/11/07/445"><img src="assets/portfolio/minimal/linux.svg" width="150" alt="Linux" /></a>
</p>

- **OmniRoute:** Merged fixes for [provider state on bulk import](https://github.com/cheaper-inference/OmniRoute/pull/12122) and [guardrail logging](https://github.com/cheaper-inference/OmniRoute/pull/12117).
- **Islet:** Merged fixes for [fuzzy search ranking](https://github.com/goprocker/Islet/pull/415) and [desktop bugs](https://github.com/goprocker/Islet/pull/423), shipped in [v2.6.16](https://github.com/goprocker/Islet/releases/tag/v2.6.16). Earlier work added [Codex approvals](https://github.com/goprocker/Islet/pull/154).
- **NVIDIA Megatron-LM:** Draft PRs [#9937](https://github.com/NVIDIA/Megatron-LM/pull/9937), [#9938](https://github.com/NVIDIA/Megatron-LM/pull/9938), and [#9939](https://github.com/NVIDIA/Megatron-LM/pull/9939).
- **Kubernetes:** [#144583](https://github.com/kubernetes/kubernetes/pull/144583), closed without merge.
- **Linux kernel:** Submitted a [GNU Make jobserver patch](https://lists.openwall.net/linux-kernel/2026/11/07/445); upstream acceptance not verified.

Project marks identify upstream projects. They don’t imply employment, affiliation, or endorsement.

> “If we were built like every other company, we would achieve the same thing as every other company.”  
> Jensen Huang · U.S. Senate Banking Committee hearing, December 2026

## Research

- **VisionRAG** · First-author manuscript on multimodal question answering for academic documents.
- **[StudentSafetyBench](https://github.com/geek007git/A-Lightweight-Safety-Layer-for-LLMs)** · 50 prompts for comparing LLM safety configurations. The [offline scorer](https://github.com/geek007git/A-Lightweight-Safety-Layer-for-LLMs/tree/research/offline-reproducibility) distinguishes unsafe compliance from unnecessary refusals.
- **Open-source labs:** [Agentic RAG Systems](https://github.com/geek007git/PROD-RAG-COURSE-by-shan) · [LLM Fine-Tuning & Evaluation](https://github.com/geek007git/fine-tuning-from-zero)

<details>
<summary>Evaluation numbers and scope</summary>

| Evidence | Measurement |
| :--- | :--- |
| [PDF Probe](https://github.com/geek007git/PDF-Probe#readme) | 28 preview operations; 10 offline OCR languages |
| [StudentSafetyBench](https://github.com/geek007git/A-Lightweight-Safety-Layer-for-LLMs) | 50 prompts, 10 categories, 4 configurations. Benchmark scope, not a safety result. |
| [Agentic RAG Systems Lab](https://github.com/geek007git/PROD-RAG-COURSE-by-shan) | 8 modules, from ingestion to answers with citations |
| [Electricity forecast](https://github.com/geek007git/srm-ml#machine-learning-model) | 6,384 eligible hours, 958 held out chronologically. Test R²: persistence 0.8882, Ridge 0.9264, Random Forest 0.9613. Forest RMSE: 5.02 kWh. This is one building and one period. |

</details>

> “The progressive development of man is vitally dependent on invention.”  
> Nikola Tesla · My Inventions, 1919

## Tools

**Software:** Python, TypeScript, Rust, Java, C, SQL · Docker, Kubernetes, AWS, Terraform, GitHub Actions  
**Data & research:** PyTorch, Transformers, OpenSearch, pgvector, NumPy, pandas, MATLAB, OpenVSP/VSPAERO, OpenFOAM

<details>
<summary>Coding assistants and research tools</summary>

**Coding:** [Codex](https://openai.com/codex/), [Claude Code](https://code.claude.com/docs/en/overview)  
**Model routing:** [OmniRoute](https://github.com/cheaper-inference/OmniRoute)

- **Other coding tools:** [GitHub Copilot](https://docs.github.com/en/copilot/how-tos/copilot-on-github/use-copilot-agents/overview) · [Cursor](https://cursor.com/product) · [OpenCode](https://opencode.ai/docs/providers/).
- **Research &amp; performance:** [OpenTelemetry](https://opentelemetry.io/docs/what-is-opentelemetry/) for request traces · [MLflow](https://mlflow.org/docs/latest/ml/tracking/) for experiment tracking.

</details>

## GitHub Activity

[Contribution calendar](https://github.com/geek007git#contributions) · [Daily data](assets/dashboard/activity.json) · [Method](docs/ACTIVITY-METHOD.md)

<details>
<summary>Contribution charts</summary>

<picture>
  <source media="(max-width: 600px)" srcset="assets/dashboard/summary-compact.svg" />
  <img src="assets/dashboard/summary.svg" width="880" alt="GitHub activity summary with 365-day totals and twelve 30-day contribution periods. Data and methods are linked below." />
</picture>

<img src="assets/dashboard/activity.svg" width="880" alt="GitHub activity dashboard: 365-day total and active days, 30-day activity bars, and a seven-day rolling average." />

</details>

## After Hours

> “It’s not who I am underneath… but what I do that defines me.”  
> Bruce Wayne / Batman · Batman Begins, 2005

> “He’s a silent guardian, a watchful protector… a dark knight.”  
> Jim Gordon · The Dark Knight, 2008

---

[Résumé](RESUME.md) · [Hugging Face](https://huggingface.co/Shanthemach) · [Email](mailto:shanthemach@gmail.com)

<img src="https://hits.sh/github.com/geek007git/geek007git.svg?label=PROFILE+VIEWS&amp;extraCount=1681&amp;color=525148&amp;style=flat-square" alt="Profile views counter" />
