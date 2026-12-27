# Prompt Engineering

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![GitHub stars](https://img.shields.io/github/stars/AdilShamim8/Prompt-Engineering?style=social)](https://github.com/AdilShamim8/Prompt-Engineering/stargazers)
[![GitHub forks](https://img.shields.io/github/forks/AdilShamim8/Prompt-Engineering?style=social)](https://github.com/AdilShamim8/Prompt-Engineering/network/members)
[![Last Updated](https://img.shields.io/badge/Last%20Updated-December%202026-brightgreen)](https://github.com/AdilShamim8/Prompt-Engineering/commits/main)

A comprehensive repository dedicated to mastering prompt engineering with curated guides, examples, and best practices for optimizing AI interactions across different domains.

## Overview

Prompt engineering is the art and science of crafting precise inputs to get the best possible outputs from AI models like ChatGPT, Claude, Gemini, and others. This repository serves as a central hub for techniques, strategies, and ready-to-use prompts that help you harness the full potential of generative AI.

Whether you're a beginner, researcher, student, teacher, business professional, data scientist, ML engineer, or work in marketing and communications, effective prompt engineering can dramatically improve your AI interactions and outcomes.

## Learning Path

The full curriculum — with prerequisites, module sequences, and mastery criteria — is defined in [CURRICULUM.md](./CURRICULUM.md). The short version:

| Stage | What you learn | Where |
|---|---|---|
| 1–2 | Foundations: prompt anatomy, core techniques, responsible use | [Beginners guide](./AI%20Prompt%20for%20Beginners/) |
| 3 | Production techniques: structured outputs, chaining, RAG, tools, evaluation, security | [Advanced Techniques](./Advanced%20Prompt%20Engineering%20Techniques/) |
| 4 | Domain application: your professional context | [Audience collections](#repository-structure) |
| 5 | Guided practice with measurable artifacts | [Labs](./labs/) |
| 6 | Interview readiness — as candidate or interviewer | [Interview Prep](./interview-prep/) |

### Three pathways through the same material

Different readers need different routes. Pick yours:

**PATH 1 — Beginner** (new to prompting)

```text
LLM fundamentals (Beginners §2)
  → Prompt anatomy (Beginners §2.2, §4)
  → Core patterns (Beginners §3; Reasoning Patterns guide)
  → Basic practice (Lab 1 → Lab 2 → one domain collection)
```
Start at [Stage 1](./AI%20Prompt%20for%20Beginners/). Do the §9 exercises as you go; finish with [Lab 1](./labs/lab-01-prompt-anatomy-and-baselines.md) to make the fundamentals measurable. Eight to fifteen hours, end to end.

**PATH 2 — AI Engineer** (building AI features)

```text
Advanced patterns (Structured Outputs → Chaining → Reasoning Patterns)
  → Evaluation (Evaluation guide + Lab 3 + Lab 10)
  → Optimization (Automatic Prompt Optimization guide + Lab 9)
  → Security (Injection Defense + Lab 4 + the security regression exercise)
  → Production workflows (Versioning guide + Labs 7, 8, 11, 12; capstone C3)
```
Work the tiers in [CURRICULUM §3](./CURRICULUM.md) order; the measurement spine (evaluate before optimize, optimize before ship) is what makes this path an engineering discipline rather than prompt tinkering. Twenty-five to forty hours with the labs.

**PATH 3 — Interview preparation** (interview in 1–4 weeks)

```text
Foundations review (Quick Revision Cheatsheet + Definitions QA)
  → Technical questions (the QA banks: fundamentals, patterns, evaluation, optimization, trade-offs)
  → Debugging scenarios (Scenario Debugging + Security Scenarios)
  → Mock interviews (Mock Interview Scripts, timed)
  → Cumulative Mastery Assessment (scored /100)
```
Enter through the [interview-prep README](./interview-prep/); the [study plan](./interview-prep/study-plan.md) compresses it to your timeline. The banks cite the lesson each answer comes from — follow the links for anything you cannot answer cold.

### Curated books

Four professional books anchor the advanced material — what to read, why it matters, and where each chapter is practiced here: [the book library and reading guides](./references/books.md). The repository is a companion to the books, never a substitute for them.

## Repository Structure

This repository is organized into the following main sections to serve different user needs. A natural learning path runs through them: start with the [Beginners guide](./AI%20Prompt%20for%20Beginners/) for the foundations, apply them in the audience collection that matches your work, and extend into the [Advanced Techniques](./Advanced%20Prompt%20Engineering%20Techniques/) when you need production-grade patterns. Each directory contains a README index of its files.

Supporting material sits alongside the content sections: [CURRICULUM.md](./CURRICULUM.md) (the learning map), [ROADMAP.md](./ROADMAP.md) (status and plans), [CONTRIBUTING.md](./CONTRIBUTING.md) (how to contribute), [templates/](./templates/) (reusable prompt skeletons), [labs/](./labs/) (guided practice), [glossary/](./glossary/glossary.md) (terminology), [references/](./references/references.md) (curated, dated sources), and [scripts/validate.py](./scripts/validate.py) (automated consistency checks).

### For developers: the SDK and the Studio

The repository also ships a **dependency-free Python SDK** that makes the discipline executable — prompt templates with validation, an immutable version registry with diff and rollback, a deterministic provider for offline evaluation, benchmark datasets, bounded optimizers, and security screening:

```bash
PYTHONPATH=src python3 -m prompt_engineering.cli list   # or: validate / render / diff / lineage / estimate
PYTHONPATH=src python3 -m prompt_engineering.benchmark  # controlled comparisons, deterministic
```

Start with the [ten-step quickstart](./docs/quickstart.md) (15 minutes, offline, no API keys), then [Lab 13](./labs/lab-13-sdk-prompt-lifecycle.md). Engineering detail lives in the [SDK CHANGELOG](./CHANGELOG.md) and the [gap register](./docs/audit/2026-12-27-research-studio-audit.md).

The **[Prompt Engineering Studio](./website/index.html)** is the browser version of the same discipline: a static, no-build site (builder, anatomy visualizer, token/cost estimator, evaluation playground, optimization explorer, security playground, library explorer) — open `website/index.html` locally or [browse it on GitHub](https://github.com/AdilShamim8/Prompt-Engineering/tree/main/website).

### [AI Prompt for Beginners](./AI%20Prompt%20for%20Beginners)
- Fundamental concepts and terminology
- Step-by-step guides for getting started
- Simple and practical prompt examples
- Common mistakes and how to avoid them
- Exercises and templates for hands-on learning

### [AI Prompt for Business](./AI%20Prompt%20for%20Business)
- Strategic planning and decision-making prompts
- Business analysis and competitive intelligence
- Operational efficiency and process optimization
- Customer insights and market research approaches
- Financial forecasting and scenario planning
- Leadership development and management coaching

### [AI Prompt for Data Scientists & ML Engineers](./AI%20Prompt%20for%20Data%20Scientists%20%26%20ML%20Engineers)
- Specialized prompts for data analysis and visualization
- Model evaluation and interpretation techniques
- Techniques for dataset exploration and cleaning
- Prompts for feature engineering and selection
- ML workflow optimization and troubleshooting
- AI-assisted code generation and optimization

### [AI Prompts For Researchers](./AI%20Prompts%20For%20Researchers)
- Advanced prompting techniques for academic research
- Specialized prompts for literature review and synthesis
- Data analysis and methodology design assistance
- Research paper drafting and critique prompts
- Scientific discovery and hypothesis generation

### [AI Prompts For Students](./AI%20Prompts%20For%20Students)
- Study aid prompts for different subjects
- Assignment assistance and concept exploration
- Exam preparation strategies
- Learning enhancement techniques
- Project development and problem-solving prompts

### [AI Prompts For Teachers](./AI%20Prompts%20For%20Teachers)
- Lesson planning and curriculum development
- Educational content creation templates
- Assessment design and grading assistance
- Differentiated instruction prompts
- Student engagement and interactive learning activities

### [AI Prompts for Human Resources (HR)](./AI%20Prompts%20for%20Human%20Resources%20%28HR%29)
- Compliance-first job description and recruitment prompts
- Bias detection and inclusive language review frameworks
- Structured interview and candidate evaluation templates
- HR policy development and communication assistance
- Privacy-aware people analytics and reporting

### [AI Prompts For Marketing & Communications](./AI%20Prompts%20for%20Marketing%20%26%20Communications)
- Content creation and copywriting templates
- Social media campaign development and optimization
- Brand voice consistency guidelines
- Customer persona development and targeting
- Marketing analytics interpretation and strategic planning
- PR crisis management and response frameworks
- Claims verification and responsible marketing practices

### [Advanced Prompt Engineering Techniques](./Advanced%20Prompt%20Engineering%20Techniques)
- Structured outputs and schema-constrained responses
- Prompt chaining and multi-stage workflows
- Few-shot mastery, meta-prompting, and automatic prompt optimization (DSPy)
- Reasoning patterns with verification: step-back, self-consistency, program-assisted
- Multimodal, long-context, and RAG prompting
- Tool use, function calling, and agent-oriented patterns
- Prompt evaluation, testing, and versioning discipline — including the intervention decision guide
- Prompt injection defense and hallucination reduction

### [Interview Prep](./interview-prep)
- Question banks with model answers: definitions, fundamentals, patterns, security, evaluation
- Scenario and debugging drills for behavioral rounds
- System design cases with follow-ups and grading rubrics
- Mock interview scripts (junior, mid, senior) and an interviewer's kit
- The day-before cheatsheet and portfolio/take-home guidance

## Why Prompt Engineering Matters

Effective prompt engineering is essential to:

- **Enhance Quality**: Get more accurate, relevant, and useful responses from AI
- **Save Time**: Reduce iterations and get to valuable outputs faster
- **Unlock Capabilities**: Access advanced AI features through strategic prompting
- **Maintain Control**: Guide the AI toward your specific needs and objectives
- **Reduce Hallucinations**: Minimize incorrect information through careful constraints

## Quick Start Guide

### Basic Prompt Structure

```
[ROLE]: Specify who you want the AI to act as
[CONTEXT]: Provide necessary background information
[TASK]: Clearly state what you want the AI to do
[FORMAT]: Specify how you want the response structured
[CONSTRAINTS]: Set boundaries or requirements
```

### Example Prompt (Beginner)

```
ROLE: Act as a helpful AI assistant for beginners.

CONTEXT: I am new to prompt engineering and want to understand how to write effective prompts for ChatGPT.

TASK: Explain what prompt engineering is, why it matters, and provide three simple prompt examples for everyday use.

FORMAT: Use clear sections for each part and keep explanations concise.

CONSTRAINTS: Avoid technical jargon and use accessible language.
```

### Example Prompt (Business)

```
ROLE: Act as a strategic business consultant with expertise in digital transformation.

CONTEXT: I'm a mid-size retail company (200 employees, $15M annual revenue) looking to modernize our operations and customer experience. We currently have minimal digital presence beyond a basic website and are losing market share to more tech-savvy competitors.

TASK: Develop a phased digital transformation roadmap that prioritizes initiatives based on potential business impact and implementation difficulty. Include recommendations for technology infrastructure, organizational changes, and key performance indicators.

FORMAT: Structure your response with an executive summary, followed by prioritized recommendations in three phases (immediate, mid-term, long-term). For each initiative, include estimated resource requirements, expected benefits, and potential risks.

CONSTRAINTS: Focus on practical solutions that can be implemented with limited IT expertise and modest budget. Prioritize customer-facing improvements that will drive revenue growth.
```

### Example Prompt (Data Science)

```
ROLE: Act as a senior data scientist with expertise in exploratory data analysis and feature engineering.

CONTEXT: I'm working with a time-series dataset of customer transactions for an e-commerce platform. The dataset contains purchase history, browsing behavior, and demographic information across 2 years of operations.

TASK: Help me develop a systematic approach to identify key features for a churn prediction model. Include techniques for handling temporal patterns, creating aggregate metrics, and addressing class imbalance.

FORMAT: Structure your response with distinct sections for data exploration, feature creation, feature selection, and evaluation metrics. Provide code snippets in Python using pandas and scikit-learn where relevant.

CONSTRAINTS: Focus on interpretable features that business stakeholders can understand. Prioritize techniques that work well with gradient boosting models, as that's our deployment target.
```

### Example Prompt (Marketing)

```
ROLE: Act as a senior copywriter with expertise in direct response marketing and conversion optimization.

CONTEXT: We're launching a new eco-friendly home cleaning subscription service targeting environmentally conscious millennials and Gen Z consumers. Our unique selling points are plastic-free packaging, carbon-neutral delivery, and plant-based formulations.

TASK: Create a multi-channel marketing campaign including email sequences, social media posts, and landing page copy that emphasizes our sustainability credentials while driving conversions.

FORMAT: Organize your response into three sections (email, social, landing page), with 3 examples for each channel. Include subject lines for emails, hashtag suggestions for social posts, and headline variations for the landing page.

CONSTRAINTS: Keep the tone authentic and avoid greenwashing. Focus on benefits rather than features. Each copy element should be concise enough for mobile viewing.
```

## Best Practices

1. **Be Specific**: The more specific your prompt, the better the response
2. **Provide Context**: Include relevant background information
3. **Define Format**: Specify how you want information structured
4. **Set Constraints**: Establish boundaries for the response
5. **Iterate**: Refine prompts based on initial responses
6. **Use Examples**: Demonstrate the type of response you want
7. **Chain Prompts**: Break complex tasks into sequential prompts
8. **Test Variations**: Try different approaches for best results

## How to Contribute

Contributions are welcome and greatly appreciated! The full guide — quality bar, module template, conventions, and checks — is in [CONTRIBUTING.md](./CONTRIBUTING.md). The short version:

1. **Fork the Repository**: Create your own copy of the project
2. **Create a Feature Branch**: `git checkout -b feature/amazing-prompts`
3. **Add Your Contributions**: Follow the module template in [CONTRIBUTING.md](./CONTRIBUTING.md) and test your prompts with a real model first
4. **Run the Checks**: `python scripts/validate.py` must pass
5. **Commit and Push**: One coherent change per commit
6. **Open a Pull Request**: Describe what it teaches or fixes and how you verified it

## Additional Resources

Curated and dated sources — provider documentation, foundational research papers, and security references — are collected in [references/references.md](./references/references.md). Key starting points:

- [OpenAI's Prompt Engineering Guide](https://platform.openai.com/docs/guides/prompt-engineering)
- [Anthropic's Prompt Engineering Documentation](https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/overview)
- [Prompt Engineering Patterns](https://www.promptingguide.ai/)
- [Google's Gemini Prompt Design Strategies](https://ai.google.dev/gemini-api/docs/prompting-strategies)
- [Awesome Prompt Engineering](https://github.com/promptslab/Awesome-Prompt-Engineering)

Terminology used across the repository is defined in the [glossary](./glossary/glossary.md).

## Getting Started

```bash
# Clone the Repository
git clone https://github.com/AdilShamim8/Prompt-Engineering.git
cd Prompt-Engineering

# Explore the Content
# Navigate to the section that matches your needs
```

## License

This project is licensed under the [MIT License](LICENSE) - see the LICENSE file for details.


<div align="center">

### ✦ Connect With Me

<p>
  <a href="https://www.adilshamim.me">
    <img src="https://img.shields.io/badge/Portfolio-111111?style=for-the-badge&logo=About.me&logoColor=white" />
  </a>
  <a href="https://linkedin.com/in/adilshamim8">
    <img src="https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" />
  </a>
  <a href="https://adilshamim8.medium.com">
    <img src="https://img.shields.io/badge/Medium-000000?style=for-the-badge&logo=medium&logoColor=white" />
  </a>
  <a href="https://adilshamim.substack.com">
    <img src="https://img.shields.io/badge/Substack-FF6719?style=for-the-badge&logo=substack&logoColor=white" />
  </a>
</p>

<p>
  <a href="https://github.com/AdilShamim8">
    <img src="https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white" />
  </a>
  <a href="https://www.kaggle.com/adilshamim8">
    <img src="https://img.shields.io/badge/Kaggle-20BEFF?style=for-the-badge&logo=kaggle&logoColor=white" />
  </a>
  <a href="https://leetcode.com/u/AdilShamim8">
    <img src="https://img.shields.io/badge/LeetCode-FFA116?style=for-the-badge&logo=leetcode&logoColor=111111" />
  </a>
  <a href="https://twitter.com/adil_shamim8">
    <img src="https://img.shields.io/badge/X-111111?style=for-the-badge&logo=x&logoColor=white" />
  </a>
</p>

<sub>Building • Learning • Researching • Sharing</sub>

<br/>
⭐ <strong>If this repository helped you, consider giving it a star!</strong> ⭐
</div>
