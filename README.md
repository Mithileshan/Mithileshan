# Mithileshan Muralidharan

**Applied AI Engineer · AI × ML × Systems**

I build agentic workflows, retrieval-augmented applications, and machine learning services. I focus on how these systems behave in practice, from evidence and evaluation to APIs and deployment.

## About me

M.S. in Computer Science, Indiana University Bloomington. My engineering interests include tool-using agents, grounded document question answering, and the backend systems that make their behavior observable and testable.

## Featured projects

| Project | What it does | Stack |
| --- | --- | --- |
| [DocuMind](https://github.com/Mithileshan/DocuMind) | Answers questions with document citations, abstains when evidence is insufficient, and surfaces conflicting policies. | Python · FastAPI · Streamlit · ChromaDB · Gemini |
| [AgentFlow](https://github.com/Mithileshan/AgentFlow) | Plans and executes allowlisted tool workflows with typed inputs and step-by-step traces. | Python · FastAPI · Pydantic · Gemini |
| [TicketTriage](https://github.com/Mithileshan/TicketTriage) | Routes IT support tickets and compares a fine-tuned transformer with a lexical baseline. | Python · Transformers · scikit-learn · Flask |
| [AgentPulse](https://github.com/Mithileshan/AgentPulse) | Streams typed AG-UI events and lets users inspect tool results and state updates in a dashboard. | React · TypeScript · FastAPI · LangGraph · SSE |
| [Multi-Agent Planner](https://github.com/Mithileshan/multi-agent-planner) | Provides a planning interface with streaming run updates and a local model integration. The frontend production build and page were verified. | Next.js · TypeScript · FastAPI · PostgreSQL |
| [VeriDoc](https://github.com/Mithileshan/veridoc) | Implements a document-verification scoring function, capture SDK, and asynchronous pipeline. Six local scoring checks passed on synthetic inputs. | FastAPI · React · Celery · Redis · MongoDB |

## Engineering highlights

- **Grounded answers.** DocuMind's final quality regression recorded 27/28 correct answers, 27/28 correct citations, and 22/22 correct unsupported-question abstentions. [Release evaluation](https://github.com/Mithileshan/DocuMind/blob/main/docs/GEMINI_RELEASE.md)
- **Transformer evaluation.** TicketTriage's MiniLM model reached 70.62% accuracy and 0.5778 macro F1 on 657 held-out tickets. Its unweighted TF-IDF baseline reached 60.27% accuracy and 0.4189 macro F1. [Evaluation checkpoint](https://github.com/Mithileshan/TicketTriage#verified-classification-checkpoint)
- **Tool execution.** AgentFlow passed 11 offline regression tests and completed a five-step live smoke workflow across three tool types. [Verification](https://github.com/Mithileshan/AgentFlow)

## Technical skills

| Area | Tools |
| --- | --- |
| Programming languages | Python, TypeScript, JavaScript, SQL |
| AI and machine learning | scikit-learn, PyTorch, Hugging Face Transformers, model evaluation |
| Generative AI and agents | RAG, LangGraph, Gemini, AG-UI, structured tool calling |
| Backend engineering | FastAPI, Flask, Pydantic, REST, Server-Sent Events, Celery |
| Databases | PostgreSQL, MongoDB, Redis, ChromaDB |
| Cloud and DevOps | Docker, GitHub Actions, GitHub Pages |

## Recently shipped

- [DocuMind's policy ambiguity handling](https://github.com/Mithileshan/DocuMind/blob/main/docs/GEMINI_RELEASE.md) surfaces competing evidence when policy precedence is unclear.
- [AgentPulse's event inspector](https://github.com/Mithileshan/AgentPulse#run-locally) supports offline simulations, trace exports, and a tool-failure demo.

## GitHub activity

[Contribution history](https://github.com/Mithileshan#contribution-activity) · [Public repositories](https://github.com/Mithileshan?tab=repositories)

## Connect with me

[LinkedIn](https://www.linkedin.com/in/mithileshan-muralidharan/) · [Portfolio and contact](https://mithileshan.github.io/)
