# Agentic security testing frameworks

[Guide](../README.md) · [Framework catalog](../CATALOG.md#agentic-security-testing-frameworks) · [How agents and MCP fit together](knowledge.md#tools-and-agents)

A framework name can arrive in a case through a request header, a firewall alert, a software inventory or an incident report. Each answers a different question. An HTTP header tells you what the client called itself. A software inventory tells you what someone recorded on a machine. You still need local evidence to say who acted, whether they had permission and what changed.

## What the sources establish

| Evidence | Names covered here | What you can reasonably say |
| --- | --- | --- |
| [CISA advisory](https://content.govdelivery.com/accounts/USDHSCISA/bulletins/434989d) and [CERT-EU guidance](https://cert.europa.eu/blog/close-the-doors-before-the-break) | ARTEX, HexStrike AI, Cairn, PentAGI, CyberStrikeAI | Defenders have documented misuse of these frameworks. Their presence in a report leaves the identity of a particular operator open. |
| [Splunk detection and false positives](https://research.splunk.com/web/4557a3dc-8e46-4e58-995f-f3c8e85bc443/) | ARTEX, HexStrike AI, PentAGI, Strix | A matching client string is a lead. Approved assessments and unrelated software can produce matches. |
| [AWS WAF coverage](https://aws.amazon.com/about-aws/whats-new/2026/12/aws-waf-detects-agentic-frameworks/) and [Network Firewall coverage](https://aws.amazon.com/about-aws/whats-new/2026/12/aws-network-firewall-agentic-offensive-frameworks/) | CyberStrike, CyberStrike AI, RedAmon, RedCell, ScopeWeaver, Strix, Xalgorix, among others | The provider tracks infrastructure associated with those names. Record whether a request was allowed or blocked before describing impact. |
| [ExtraHop infrastructure study](https://www.extrahop.com/blog/new-frameworks-familiar-tools-examining-agentic-offensive-framework-infrastructure) | AutoHunter, RedAmon, Xalgorix and other frameworks | Researchers found related artifacts on servers. The presence of several names on one server leaves open whether anyone used them together. |
| [Summary of Unit 42 research](https://breach-signal.com/threat-actors/unit-42-agentic-offensive-frameworks-mitigations/) | Pojun | Researchers included this framework in a comparison of activity and prevalence. Those observations refer to the study period. |
| [Wavestone review](https://www.riskinsight-wavestone.com/en/2026/04/agentic-ai-for-offensive-security/), [USENIX Security](https://www.usenix.org/conference/usenixsecurity24/presentation/deng) and [PentestAgent paper](https://arxiv.org/abs/2411.05185) | Shannon, Strix, PentestGPT, PentestAgent | Wavestone discusses several projects and evaluates Strix. The two academic sources describe their own experiments. Results depend on the version and test conditions. |
| [Project metadata](#arikexploit-ai) | ArikExploit-AI | The publisher identifies the project and describes its intended purpose. |
| [OpenHack Trust Center](https://openhack.com/trust) | OpenHack v2 | The publisher describes its security practices, data handling and third-party services. Check the actual provider selected for the review. |

## Reading the evidence

### ARTEX

ARTEX is a framework for coordinating multiple AI agents during a security assessment. [Microsoft’s incident research](https://www.microsoft.com/en-us/security/blog/2026/11/25/what-defenders-need-to-know-artex-agentic-ai-framework-threat-actors-abuse/) describes its misuse. [Wiz](https://www.wiz.io/blog/agentic-attacks-artex-offensive-ai-frameworks) also documents unrelated operators using the same framework. When two incidents mention ARTEX, keep the cases separate until evidence connects them. The framework name alone is too weak a basis for attributing both to the same group.

### HexStrike AI

HexStrike AI connects an AI client to security tools through the Model Context Protocol (MCP). A request attributed to a client and a tool invocation are separate events. In an approved environment, compare the authenticated identity, timestamp and request ID in the gateway log with the receiving service’s record. If the gateway has no matching event, record the gap. [Splunk’s detection notes](https://research.splunk.com/web/4557a3dc-8e46-4e58-995f-f3c8e85bc443/) explain why a matching HTTP user agent warrants a review of the surrounding requests.

### ArikExploit-AI

The public GitHub project record lists `arikexploit-ai` as a self-hosted AI security testing platform. The project identity was checked on 26 December 2026 against GitHub repository ID `1469801165`. This entry reflects the publisher’s description. The advisories cited above do not establish misuse of ArikExploit-AI. If it appears in an inventory, ask the owner to confirm the installed revision, approved purpose and data handling policy.

### OpenHack v2 and Shannon

For **OpenHack v2**, review the two places where data can be handled. The dashboard can keep findings locally while the selected model provider processes excerpts of source code. Verify the destination against the approved data policy and review the [publisher’s data handling disclosures](https://openhack.com/trust). A local dashboard alone cannot establish that the full workflow stays on the machine.

For **Shannon**, check what an evaluation actually measured. [Wavestone’s overview](https://www.riskinsight-wavestone.com/en/2026/04/agentic-ai-for-offensive-security/) names Shannon among several projects. Its reported experiment evaluated Strix. Applying that result to Shannon would misstate the evidence.

## A naming trap

[AWS lists CyberStrike and CyberStrike AI separately](https://aws.amazon.com/about-aws/whats-new/2026/12/aws-waf-detects-agentic-frameworks/). Microsoft uses the spelling [CyberStrikeAI](https://www.microsoft.com/en-us/security/blog/2026/12/21/beyond-artex-what-cyberstrikeai-teaches-defenders-about-agentic-offensive-frameworks/). Keep the original label alongside a normalized display name. Removing spaces may be useful for matching. Dropping the final “AI” would merge two distinct entries. Retain the source and date so a reviewer can check the mapping later.

## A handover that keeps the evidence straight

Consider a fictional assessment of a staging portal. The ticket permits work from 09:00 to 10:00 UTC. At 09:21, a request identifying itself as HexStrike AI reaches the **production** portal. The edge service records a block. The test owner has yet to confirm the request.

> At 09:21 UTC the edge service blocked a request to the production portal [WEB-32]. The client identified itself as HexStrike AI. The approved exercise covers staging during this window [TEST-04]. We have no confirmation of the sender or of execution on the production application. Ask the test owner to reconcile the request ID and check the application logs before closing the case.

The time matches the approved exercise. The destination falls outside its scope. A reviewer can act on that discrepancy without guessing which framework ran or whether the service was compromised.

## How to use this section

The [catalog](../CATALOG.md#agentic-security-testing-frameworks) gives each name a source and an analyst check. The **Reference** filter in the [offline explorer](../README.md#offline-explorer) groups them together. These entries document names that can turn up during a review. Hosting requirements and compatibility with specific local models have not been tested for these projects.
