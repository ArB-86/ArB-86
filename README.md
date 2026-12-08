<div align="center">
  <img src="assets/profile-banner.svg" alt="Arya Bhawsar — AI, document intelligence and software engineering" width="100%" />
  <br />

  <p>
    <strong>B.Tech Computer Science & Engineering · JIIT, Noida</strong>
    <br />
    I work at the intersection of <strong>AI/ML, document intelligence, and software engineering</strong>.
  </p>

  <p>
    <a href="#selected-public-projects">Projects</a> ·
    <a href="#experience">Experience</a> ·
    <a href="#toolkit">Toolkit</a> ·
    <a href="#education--credentials">Credentials</a> ·
    <a href="#interests">Interests</a> ·
    <a href="#current-focus">Current focus</a> ·
    <a href="https://www.linkedin.com/in/arya-b-5459b63b5/">LinkedIn</a>
  </p>
</div>

---

## Profile at a glance

<table>
  <tr>
    <td align="center" width="33%">
      <strong><span>158</span></strong><br />
      <sub>PDFs processed</sub>
    </td>
    <td align="center" width="34%">
      <strong>2,948</strong><br />
      <sub>Question records extracted</sub>
    </td>
    <td align="center" width="33%">
      <strong>HPC · JIIT</strong><br />
      <sub>Internship · Jun–Jul 2026</sub>
    </td>
  </tr>
</table>

## About

I'm a Computer Science undergraduate at **Jaypee Institute of Information Technology (JIIT), Noida**. I enjoy working across the engineering pipeline: preparing data, integrating models, building retrieval workflows, and turning unstructured inputs into structured, verifiable outputs.

My approach is practical: make systems testable, measure how they perform, and improve them based on evidence.

## Experience

### High Performance Computing (HPC) Intern · JIIT, Noida
<sub>June–July 2026</sub>

Worked on a document-AI pipeline that converts educational mathematics PDFs into structured question datasets.

- Processed **158 PDFs** and extracted **2,948 question records**.
- Worked across PDF rendering, layout detection, cropped-region OCR, reading-order reconstruction, validation, and JSON/JSONL export.
- Used **PyMuPDF, DocLayout-YOLO, RapidOCR, Qwen3-32B, vLLM, and CUDA**.

## Toolkit

**Languages**

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![C](https://img.shields.io/badge/C-A8B9CC?style=flat-square&logo=c&logoColor=black)
![C++](https://img.shields.io/badge/C%2B%2B-00599C?style=flat-square&logo=cplusplus&logoColor=white)
![SQL](https://img.shields.io/badge/SQL-4479A1?style=flat-square&logo=mysql&logoColor=white)
![HTML5](https://img.shields.io/badge/HTML5-E34F26?style=flat-square&logo=html5&logoColor=white)
![CSS3](https://img.shields.io/badge/CSS3-1572B6?style=flat-square&logo=css3&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript_basic-F7DF1E?style=flat-square&logo=javascript&logoColor=black)

**AI / ML and retrieval**

<code>Machine Learning</code> <code>NLP</code> <code>Generative AI</code> <code>RAG</code> <code>OCR</code> <code>Document AI</code> <code>Federated Learning</code>

**Libraries and infrastructure**

<code>PyMuPDF</code> <code>DocLayout-YOLO</code> <code>RapidOCR</code> <code>vLLM</code> <code>CUDA</code> <code>Flower</code> <code>scikit-learn</code> <code>FAISS</code>

**Software development**

![Next.js](https://img.shields.io/badge/Next.js-000000?style=flat-square&logo=nextdotjs&logoColor=white)
![TypeScript](https://img.shields.io/badge/TypeScript-3178C6?style=flat-square&logo=typescript&logoColor=white)
![React](https://img.shields.io/badge/React-20232A?style=flat-square&logo=react&logoColor=61DAFB)
![Flask](https://img.shields.io/badge/Flask-000000?style=flat-square&logo=flask&logoColor=white)
![Tailwind CSS](https://img.shields.io/badge/Tailwind_CSS-06B6D4?style=flat-square&logo=tailwindcss&logoColor=white)
![Git](https://img.shields.io/badge/Git-F05032?style=flat-square&logo=git&logoColor=white)

## Selected public projects

| Project | What it does |
| --- | --- |
| [CyberSentinel](https://github.com/ArB-86/CyberSentinel-ML-Research) | ML-based intrusion detection, attack graphs and AI-assisted investigation. Three-seed pilot: RBF One-Class SVM achieved 0.767 mean average precision and 0.742 F1; further validation is needed. |
| [Nexa](https://github.com/ArB-86/nexaengine) | AI research and answer engine with web citations, document uploads and multiple model providers. |
| [Intelligent PDF Assistant](https://github.com/ArB-86/pdf-assistant) | Retrieval-augmented PDF question answering with source-file and page references. |
| [Book Catalogue Scraper](https://github.com/ArB-86/python-book-catalogue-scraper) | Python and BeautifulSoup scraper with pagination, CSV/JSON export and offline parser tests. |

## Research spotlight — CyberSentinel

```mermaid
flowchart LR
  A[Network flows] --> B[Preprocessing]
  B --> C[Anomaly detection]
  C --> D[Event correlation]
  D --> E[Incident graph]
  E --> F[Risk scoring]
  F --> G[AI investigation]
```

Three-seed pilot on CICIDS2017 (mean ± sample standard deviation):

| Model | Average precision | F1 | ROC-AUC |
|---|---:|---:|---:|
| Isolation Forest | 0.6794 ± 0.0112 | 0.6743 ± 0.0348 | 0.8900 ± 0.0010 |
| LOF | 0.5647 ± 0.0118 | 0.5315 ± 0.0709 | **0.8984 ± 0.0028** |
| RBF One-Class SVM | **0.7670 ± 0.0108** | **0.7424 ± 0.0038** | 0.8389 ± 0.0096 |

Isolation Forest remains the current application detector. These are bounded pilot results, not a production-performance guarantee. See the [full experimental results](https://github.com/ArB-86/CyberSentinel-ML-Research/blob/main/research/EXPERIMENT_RESULTS.md).

## Internship engineering workflow

```mermaid
flowchart LR
  A[PDF rendering] --> B[Layout detection]
  B --> C[Region OCR]
  C --> D[Reading order and parsing]
  D --> E[Source-grounded repair]
  E --> F[Validation and JSON export]
```

**158 PDFs · 2,948 extracted records · 2,945 unique records · 2,936 entered AI repair.** These are processing counts, not accuracy or repair-success rates.

[View HPC internship certificate](https://drive.google.com/file/d/159v4W5vnnqhRXRUnvDj0aJUevXtyOmET/view?usp=drive_link)

## Education & credentials

**B.Tech Computer Science & Engineering**, Jaypee Institute of Information Technology, Noida (2023–2027) · CGPA 7.49/10.

| NPTEL course (2026) | Score |
|---|---:|
| Generative AI for Computer Vision | 93/100 |
| HR Analytics | 85/100 |
| Fundamentals of Generative AI and Large Language Models: Theory and Practice | 82/100 |
| Deep Learning for Natural Language Processing | 72/100 |

All four courses: PASS, as reported in the resume.

**Certificate library:** [Document 1](https://drive.google.com/file/d/1z6ecwh4AdH7_gg7IEHz9EaOS4mPbr9dA/view?usp=drive_link) · [Document 2](https://drive.google.com/file/d/1hTo1lneUBALXxRf3HZCyABZIDVSNyCfX/view?usp=drive_link) · [Document 3](https://drive.google.com/file/d/1LfnTNgtXn5GahiR8RNYcTGMnwCgjigv3/view?usp=drive_link) · [Document 4](https://drive.google.com/file/d/144ugJnZ9UjVSFbBQefl8ud7dSOtckEl3/view?usp=drive_link). Individual course-to-file mapping is not confirmed.

100+ programming problems solved across DSA, OOP and Python tracks on GeeksforGeeks.

## Connect

[LinkedIn](https://www.linkedin.com/in/arya-b-5459b63b5/) · [Public GitHub repositories](https://github.com/ArB-86?tab=repositories)

## Interests

<table>
  <tr>
    <td width="33%" valign="top">
      <strong>Document intelligence</strong><br /><br />
      Extracting, understanding, validating, and structuring information from complex documents.
    </td>
    <td width="33%" valign="top">
      <strong>Privacy-preserving ML</strong><br /><br />
      Federated training, distributed clients, and model aggregation without sharing raw data.
    </td>
    <td width="34%" valign="top">
      <strong>Applied AI engineering</strong><br /><br />
      Retrieval-backed applications, language models, and dependable data pipelines.
    </td>
  </tr>
</table>

## Current focus

Strengthening my software engineering and machine learning foundations while building practical applications in **document processing, semantic retrieval, and Generative AI**.

---

<div align="center">
  <sub>Learning by building, experimenting, measuring, and improving.</sub>
  <br />
  <sub><a href="https://github.com/ArB-86">github.com/ArB-86</a></sub>
</div>
