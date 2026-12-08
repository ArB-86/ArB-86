<div align="center">
  <img src="assets/profile-banner.svg" alt="Arya Bhawsar — Applied AI, document intelligence and technical writing" width="100%" />

  **Computer Science undergraduate · Jaypee Institute of Information Technology, Noida**

  [**Engineering portfolio**](https://arb-86.github.io/ArB-86/) &nbsp; · &nbsp; [**Technical writing**](https://arb-86.github.io/ArB-86/writing/) &nbsp; · &nbsp; [**LinkedIn**](https://www.linkedin.com/in/arya-b-5459b63b5/)

  [Projects](#selected-work) · [Research](#research-spotlight) · [Experience](#experience) · [Toolkit](#technical-toolkit) · [Education](#education--credentials)
</div>

---

I work on AI systems that turn unstructured information into useful, verifiable outputs. My interests include document intelligence, machine learning evaluation, retrieval systems and software engineering. I like to understand how a system works, test where it fails and explain the reasoning behind it.

<table>
<tr>
<td align="center" width="33%"><h3>158</h3>PDFs processed<br/><sub>HPC internship</sub></td>
<td align="center" width="33%"><h3>2,948</h3>Question records extracted<br/><sub>Document AI pipeline</sub></td>
<td align="center" width="33%"><h3>3</h3>Unsupervised models compared<br/><sub>Three-seed research pilot</sub></td>
</tr>
</table>

## Selected work

| Project | Engineering focus |
| :--- | :--- |
| **[CyberSentinel](https://github.com/ArB-86/CyberSentinel-ML-Research)** | Network-flow anomaly detection, incident graphs, risk assessment and evidence-backed investigation. |
| **[Intelligent PDF Assistant](https://github.com/ArB-86/pdf-assistant)** | Retrieval-augmented question answering, semantic search and document/page references. |
| **[Nexa](https://github.com/ArB-86/nexaengine)** | AI research and answer engine with web citations, document uploads and multiple model providers. |
| **[Book Catalogue Scraper](https://github.com/ArB-86/python-book-catalogue-scraper)** | Python scraping, pagination, CSV/JSON export and offline parser tests. |

## Technical writing

Technical walkthroughs that connect implementation details, practical examples and engineering trade-offs. The writing portfolio includes code, diagrams and references to the underlying projects.

| Read | Topic |
| :--- | :--- |
| [Why a PDF assistant needs more than a good language model](https://arb-86.github.io/ArB-86/writing/#article-rag) | RAG and semantic retrieval |
| [Three anomaly detectors, three different answers](https://arb-86.github.io/ArB-86/writing/#article-anomaly) | ML evaluation |
| [Turning maths PDFs into question records](https://arb-86.github.io/ArB-86/writing/#article-pdf) | OCR and document intelligence |
| [When the same network flow appears in training and testing](https://arb-86.github.io/ArB-86/writing/#article-leakage) | Data leakage |
| [A web scraper should be testable without the web](https://arb-86.github.io/ArB-86/writing/#article-captions) | Python and testing |

[**Explore the writing portfolio →**](https://arb-86.github.io/ArB-86/writing/)

## Research spotlight

### CyberSentinel — Machine learning for intrusion detection

The system connects flow-level anomaly detection with incident correlation, graph construction, risk scoring and AI-assisted investigation.

```mermaid
flowchart LR
  A[Network flows] --> B[Preprocess]
  B --> C[Anomaly detection]
  C --> D[Event correlation]
  D --> E[Incident graph]
  E --> F[Risk assessment]
  F --> G[Investigation]
```

<img src="assets/research-comparison.svg" alt="Three-seed model comparison of average precision and attack F1, with standard deviation error bars" width="100%" />

**Reported pilot results on CICIDS2017** — mean ± sample standard deviation.

| Model | Average precision | Attack F1 | ROC-AUC |
| :--- | ---: | ---: | ---: |
| Isolation Forest | 0.6794 ± 0.0112 | 0.6743 ± 0.0348 | 0.8900 ± 0.0010 |
| Local Outlier Factor | 0.5647 ± 0.0118 | 0.5315 ± 0.0709 | **0.8984 ± 0.0028** |
| RBF One-Class SVM | **0.7670 ± 0.0108** | **0.7424 ± 0.0038** | 0.8389 ± 0.0096 |

One-Class SVM leads on average precision and F1 in this bounded pilot. Isolation Forest remains the application detector. Larger samples and temporal evaluation are needed before making a replacement decision. These results do not establish production performance.

[Experimental protocol](https://github.com/ArB-86/CyberSentinel-ML-Research/blob/main/research/EXPERIMENT_PROTOCOL.md) · [Full results and limitations](https://github.com/ArB-86/CyberSentinel-ML-Research/blob/main/research/EXPERIMENT_RESULTS.md)

## Experience

### High Performance Computing (HPC) Intern · JIIT, Noida

*June – July 2026*

Worked on a document intelligence pipeline that converts educational mathematics PDFs into structured question datasets.

```mermaid
flowchart LR
  A[Render PDFs] --> B[Detect layout]
  B --> C[Region OCR]
  C --> D[Reading order]
  D --> E[Source-grounded repair]
  E --> F[Validate and export]
```

**158 PDFs processed · 2,948 extracted records · 2,945 unique records · 2,936 entered AI repair.**

These are processing counts, not OCR accuracy or repair-success rates. The workflow uses PyMuPDF, DocLayout-YOLO, RapidOCR, Qwen3-32B, vLLM and CUDA, with JSON/JSONL export.

[View internship certificate ↗](https://drive.google.com/file/d/159v4W5vnnqhRXRUnvDj0aJUevXtyOmET/view?usp=drive_link)

## Technical toolkit

| Area | Tools and technologies |
| :--- | :--- |
| Languages | Python · C · C++ · SQL · HTML · CSS · basic JavaScript |
| AI and ML | scikit-learn · NLP · Generative AI · RAG · Federated Learning · Flower |
| Document AI | PyMuPDF · DocLayout-YOLO · RapidOCR · FAISS · vLLM · CUDA |
| Application development | React · Next.js · TypeScript · Flask · Tailwind CSS |
| Engineering | Git · testing · data preprocessing · experimental evaluation |

## Education & credentials

**B.Tech, Computer Science & Engineering**  
Jaypee Institute of Information Technology, Noida · 2023–2027 · CGPA 7.49/10

<details>
<summary><strong>NPTEL courses and certificate library</strong></summary>

| Course (2026) | Score |
| :--- | ---: |
| Generative AI for Computer Vision | 93/100 |
| HR Analytics | 85/100 |
| Fundamentals of Generative AI and Large Language Models: Theory and Practice | 82/100 |
| Deep Learning for Natural Language Processing | 72/100 |

All four courses passed, as reported in the resume.

[Certificate 1](https://drive.google.com/file/d/1z6ecwh4AdH7_gg7IEHz9EaOS4mPbr9dA/view?usp=drive_link) · [Certificate 2](https://drive.google.com/file/d/1hTo1lneUBALXxRf3HZCyABZIDVSNyCfX/view?usp=drive_link) · [Certificate 3](https://drive.google.com/file/d/1LfnTNgtXn5GahiR8RNYcTGMnwCgjiv3/view?usp=drive_link) · [Certificate 4](https://drive.google.com/file/d/144ugJnZ9UjVSFbBQefl8ud7dSOtckEl3/view?usp=drive_link)

Individual certificate-to-course mapping is not confirmed.

</details>

100+ programming problems solved across DSA, OOP and Python tracks on GeeksforGeeks.

## Current focus

Building practical retrieval systems, exploring privacy-preserving ML, and improving the reliability of document processing and machine learning evaluation.

---

<div align="center">

**Build carefully. Measure honestly. Explain clearly.**

[Portfolio](https://arb-86.github.io/ArB-86/) · [Writing](https://arb-86.github.io/ArB-86/writing/) · [GitHub repositories](https://github.com/ArB-86?tab=repositories) · [LinkedIn](https://www.linkedin.com/in/arya-b-5459b63b5/)

</div>
