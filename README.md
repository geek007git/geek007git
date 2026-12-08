# Shanmugapriyan S

Computer science undergraduate (2028). I build offline document tools, search that cites its sources, and reproducible evaluations.

[Experience](#experience) · [Projects](#projects) · [Open source](#open-source) · [Research](#research) · [Résumé](RESUME.md) · [Email](mailto:shanthemach@gmail.com)

## Experience

**[ISRO · SDSC SHAR](https://www.isro.gov.in/ISRO_EN/SDSC.html)** · Engineering intern, Sep–Oct 2026  
Co-developed a Python pipeline to automate post-flight telemetry processing, supported performance analysis, and authored the internship report.

**Space resource:** [NASA International Space Apps Challenge](https://www.spaceappschallenge.org/), an open-data hackathon for Earth and space projects.

## Projects

- **[PDF Probe](https://github.com/geek007git/PDF-Probe)** · Offline PDF and Word toolkit. The preview includes 28 document operations and OCR in 10 languages. [Releases](https://github.com/geek007git/PDF-Probe/releases)
- **[Hogyoku](https://github.com/geek007git/Hogyoku-OSS)** · Self-hosted search for PDFs, scans, and images. It cites retrieved evidence and abstains when evidence is missing.
- **[NINA](https://github.com/geek007git/NINA)** · Real-time voice assistant with local Windows actions.
- **[Energy Demand Forecasting](https://github.com/geek007git/srm-ml)** · Next-hour electricity forecasting, evaluated on a chronological holdout against two baselines.
- **JanSetu** · Team prototype for turning Hindi and English Telegram voice notes into structured form entries.

<details>
<summary>PDF Probe screenshots and tests</summary>

<img src="https://raw.githubusercontent.com/geek007git/PDF-Probe/v0.2.0-rc.5/docs/images/mobile-home.png" width="158" alt="PDF Probe mobile home with file picker and tool catalogue" />
<img src="https://raw.githubusercontent.com/geek007git/PDF-Probe/v0.2.0-rc.5/docs/images/mobile-ocr-dark.png" width="158" alt="PDF Probe OCR workspace in dark mode" />

[Mobile preview and test notes](https://github.com/geek007git/PDF-Probe/blob/v0.2.0-rc.5/docs/MOBILE-UI.md). The project’s Dec 7 quality notes report 34 unit checks and 25 installed-Chrome browser checks. These aren’t physical-device tests.

</details>

## Open Source

<p>
  <a href="https://github.com/NVIDIA/Megatron-LM/pull/9939"><img src="assets/portfolio/minimal/nvidia.svg" width="150" alt="NVIDIA" /></a>
  <a href="https://github.com/kubernetes/kubernetes/pull/144583"><img src="assets/portfolio/minimal/kubernetes.svg" width="150" alt="Kubernetes" /></a>
  <a href="https://github.com/cheaper-inference/OmniRoute/pulls?q=is%3Apr+is%3Amerged+author%3Ageek007git"><img src="assets/portfolio/minimal/omniroute.svg" width="150" alt="OmniRoute" /></a>
  <a href="https://lists.openwall.net/linux-kernel/2026/11/07/445"><img src="assets/portfolio/minimal/linux.svg" width="150" alt="Linux" /></a>
</p>

- **OmniRoute:** Merged fixes for [provider state on bulk import](https://github.com/cheaper-inference/OmniRoute/pull/12122) and [guardrail logging](https://github.com/cheaper-inference/OmniRoute/pull/12117).
- **Islet:** Merged work on [fuzzy search ranking](https://github.com/goprocker/Islet/pull/415) and [Codex approvals](https://github.com/goprocker/Islet/pull/154).
- **NVIDIA Megatron-LM:** Draft PRs [#9937](https://github.com/NVIDIA/Megatron-LM/pull/9937), [#9938](https://github.com/NVIDIA/Megatron-LM/pull/9938), and [#9939](https://github.com/NVIDIA/Megatron-LM/pull/9939).
- **Kubernetes:** [#144583](https://github.com/kubernetes/kubernetes/pull/144583), closed without merge.
- **Linux kernel:** Submitted a [GNU Make jobserver patch](https://lists.openwall.net/linux-kernel/2026/11/07/445).

## Research

- **VisionRAG** · First-author manuscript on multimodal question answering for academic documents.
- **[StudentSafetyBench](https://github.com/geek007git/A-Lightweight-Safety-Layer-for-LLMs)** · A 50-prompt benchmark for comparing LLM safety configurations. The [offline scorer](https://github.com/geek007git/A-Lightweight-Safety-Layer-for-LLMs/tree/research/offline-reproducibility) distinguishes unsafe compliance from unnecessary refusals.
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

## Tools

**Software:** Python, TypeScript, Rust, Java, C, SQL · Docker, Kubernetes, AWS, Terraform, GitHub Actions  
**Data & research:** PyTorch, Transformers, OpenSearch, pgvector, NumPy, pandas, MATLAB, OpenVSP/VSPAERO, OpenFOAM

<details>
<summary>Coding assistants and research tools</summary>

I use [Codex](https://openai.com/codex/) and [Claude Code](https://code.claude.com/docs/en/overview) for coding assistance. [OmniRoute](https://github.com/cheaper-inference/OmniRoute) is for model routing, not code generation.

- **Coding agents:** [GitHub Copilot](https://docs.github.com/en/copilot/how-tos/copilot-on-github/use-copilot-agents/overview) for issue-to-PR workflows · [Cursor](https://cursor.com/product) for agent-assisted editing · [OpenCode](https://opencode.ai/docs/providers/) for comparing model providers.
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

<details>
<summary>Inspirations · Jensen, Jobs, Tesla, One Piece & Batman</summary>

> “If we were built like every other company, we would achieve the same thing as every other company.”  
> Jensen Huang · U.S. Senate Banking Committee hearing, December 2026

> “And the only way to do great work is to love what you do.”  
> Steve Jobs · Stanford commencement, 2005

> “The progressive development of man is vitally dependent on invention.”  
> Nikola Tesla · My Inventions, 1919

> “I don’t want to go on a boring adventure like that!”  
> Monkey D. Luffy · One Piece, episode 400

> “It’s not who I am underneath… but what I do that defines me.”  
> Bruce Wayne / Batman · Batman Begins, 2005

> “He’s a silent guardian, a watchful protector… a dark knight.”  
> Jim Gordon · The Dark Knight, 2008

</details>

---

[Résumé](RESUME.md) · [Hugging Face](https://huggingface.co/Shanthemach) · [Email](mailto:shanthemach@gmail.com)

<img src="https://hits.sh/github.com/geek007git/geek007git.svg?label=PROFILE+VIEWS&amp;extraCount=1681&amp;color=525148&amp;style=flat-square" alt="Profile views counter" />
