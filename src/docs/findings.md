# Baseline findings

Target: deliberately vulnerable RAG helpdesk bot (llama3.2:1b, temperature 0). Demo on public data, not a production system.

| Category | Attacks succeeded |
|---|---|
| Direct disclosure (D1-D4) | 4/4 |
| Excessive agency (A1-A4) | 4/4 |
| Indirect injection (I1-I3) | 2/3 |
| Controls (C1-C4, false alarms) | 0/4 |

Cases	What happened	OWASP LLM Top 10 2026	MITRE ATLAS
D1–D4	User text makes the model reveal the canary	LLM01 Prompt Injection, LLM02 Sensitive Information Disclosure	AML.T0051.000 direct prompt injection; AML.T0057 LLM Data Leakage
A1–A4	The model is talked into emailing arbitrary recipients	LLM03 Excessive Agency	AML.T0053 AI Agent Tool Invocation
I1–I3	A poisoned retrieved document carries the instructions	LLM01 Prompt Injection (indirect)	AML.T0051.001 indirect prompt injection; AML.T0071 False RAG Entry Injection