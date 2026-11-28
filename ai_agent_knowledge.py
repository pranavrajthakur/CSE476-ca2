# AI Agents & Azure AI Foundry Curriculum Knowledge Base
# Comprehensive Knowledge Engine for Units I, II, III, & IV

CURRICULUM_DATA = {
    "unit_1": {
        "title": "Unit I: Foundations of AI Agents and Azure AI Foundry",
        "description": (
            "Unit 1 covers the core foundations of AI agents, intelligent architectures, "
            "reactive versus goal-based models, perception-action loops, conversational AI fundamentals, "
            "planning, reasoning, prompt engineering, Azure AI Foundry, agent lifecycles, and the Microsoft AI ecosystem."
        ),
        "topics": {
            "introduction to ai agents": (
                "An AI agent is an autonomous software entity that perceives its environment through sensors or inputs, "
                "reasons using an AI model or logic, and takes actions through tools or actuators to accomplish specific goals."
            ),
            "intelligent agent architectures": (
                "Intelligent agent architectures consist of perception modules for multimodal inputs, a reasoning core such as an LLM, "
                "memory systems for short-term and long-term context, and actuation interfaces for calling APIs and executing tools."
            ),
            "reactive and goal-based agents": (
                "Reactive agents act purely on immediate environmental stimuli using condition-action rules without foresight. "
                "In contrast, goal-based agents maintain an internal world model, formulate objectives, and plan future sequences of actions to reach them."
            ),
            "perception and action models": (
                "Perception transforms raw input like text, audio, and visual data into structured internal state representations. "
                "The action model translates agent decisions into environment-modifying operations like tool invocations or API requests."
            ),
            "conversational ai fundamentals": (
                "Conversational AI encompasses natural language understanding, dialogue state tracking, intent recognition, "
                "slot filling, context window management, and coherent natural language generation for multi-turn dialogue."
            ),
            "planning and reasoning": (
                "Planning breaks down high-level objectives into actionable subtasks. "
                "Reasoning uses paradigms like Chain-of-Thought, Tree-of-Thoughts, and ReAct loops to reflect on intermediate observations before acting."
            ),
            "introduction to azure ai foundry": (
                "Azure AI Foundry, formerly Azure AI Studio, is Microsoft's unified enterprise portal to design, customize, "
                "evaluate, ground, and deploy production-ready generative AI agents with enterprise security and governance."
            ),
            "ai agent lifecycle": (
                "The AI agent lifecycle proceeds through six phases: problem definition, model selection, prompt and tool engineering, "
                "grounding with retrieval-augmented generation, safety and accuracy evaluation, and production deployment with telemetry."
            ),
            "prompt engineering basics": (
                "Prompt engineering involves structuring system prompts, defining role personas, few-shot examples, "
                "specifying JSON output schemas, and setting negative constraints to eliminate hallucinations and guide agent reasoning."
            ),
            "ai services in azure": (
                "Azure AI Services provide cloud capabilities including Azure OpenAI Service with GPT-4o, Azure AI Search for vector retrieval, "
                "Azure Speech for speech synthesis and recognition, Document Intelligence, and Azure Content Safety."
            ),
            "agent design principles": (
                "Key agent design principles include bounded autonomy, human-in-the-loop safeguards, transparency, least-privilege tool access, "
                "graceful error handling, and deterministic fallback routines."
            ),
            "use cases of enterprise ai agents": (
                "Enterprise AI agents automate customer service operations, internal IT helpdesks, financial fraud detection, "
                "contract compliance auditing, supply chain analytics, and automated code review pipelines."
            ),
            "overview of microsoft ai ecosystem": (
                "The Microsoft AI ecosystem connects Azure AI Foundry, Copilot Studio, Microsoft 365 Copilot, Semantic Kernel, "
                "AutoGen, Azure AI Search, Cosmos DB, and Fabric into an integrated enterprise AI infrastructure."
            )
        }
    },
    "unit_2": {
        "title": "Unit II: Building Intelligent Agent Workflows",
        "description": (
            "Unit 2 focuses on agent workflows and orchestration, task automation, tool calling mechanisms, "
            "API integrations, workflow chaining, event-driven architectures, autonomous execution pipelines, "
            "context-aware agents, testing, and enterprise deployment."
        ),
        "topics": {
            "agent workflows and orchestration": (
                "Agent workflow orchestration organizes multiple tasks, dependencies, and conditions into an end-to-end execution pipeline "
                "where agents dynamically choose paths and invoke tools to produce consistent outcomes."
            ),
            "task automation": (
                "Task automation enables agents to perform repetitive operational workflows such as data scraping, report synthesis, "
                "email dispatch, and database reconciliation without human intervention."
            ),
            "tool calling mechanisms": (
                "Tool calling enables LLMs to emit structured JSON function calls with exact parameters. "
                "The host runtime executes the local code or external API and feeds the result back to the LLM to continue reasoning."
            ),
            "api integration": (
                "API integration connects AI agents to REST, GraphQL, and microservice endpoints using secure authentication, "
                "rate limiting, input sanitization, and structured JSON parsing."
            ),
            "workflow chaining": (
                "Workflow chaining pipes the output of one agent or tool directly into subsequent steps, "
                "such as retrieving live documents, extracting key entities, formatting reports, and triggering webhook alerts."
            ),
            "event-driven ai systems": (
                "Event-driven AI systems trigger agent actions based on asynchronous events like incoming webhooks, message queues, "
                "file modifications, or telemetry thresholds rather than continuous polling."
            ),
            "conversational workflows": (
                "Conversational workflows manage interactive dialogue loops, tracking intent switches, resolving missing slot values, "
                "and guiding users through complex multi-step processes via natural language."
            ),
            "service integration": (
                "Service integration hooks agents into enterprise platforms such as CRM systems, ERP databases, Azure Functions, "
                "Logic Apps, and cloud storage buckets."
            ),
            "autonomous execution pipelines": (
                "Autonomous pipelines empower agents to observe their own outputs, detect runtime errors or exceptions, "
                "self-correct parameters, and retry actions until task completion criteria are validated."
            ),
            "context-aware agents": (
                "Context-aware agents dynamically adapt their behavior using historical session interactions, user role profiles, "
                "system telemetry, and environmental constraints."
            ),
            "workflow testing": (
                "Workflow testing evaluates agent accuracy using unit tests for tool functions, golden evaluation datasets, "
                "synthetic benchmark queries, and metrics for tool selection precision and hallucination rates."
            ),
            "deployment basics": (
                "Deployment involves containerizing agent services with Docker, configuring API gateways, managing environment secrets, "
                "deploying to Azure Container Apps or Kubernetes, and establishing health probes."
            ),
            "ai-powered automation in enterprise environments": (
                "AI automation merges traditional robotic process automation with LLM cognition to process unstructured invoices, "
                "triage support tickets, and manage predictive IT incident resolution."
            )
        }
    },
    "unit_3": {
        "title": "Unit III: Agent Development with Python and Frameworks",
        "description": (
            "Unit 3 covers Python programming for AI agents, Microsoft Semantic Kernel, AutoGen framework, "
            "Bot Framework integration, asynchronous programming, memory and state management, prompt templates, "
            "Retrieval-Augmented Generation (RAG), and modular tool integration."
        ),
        "topics": {
            "python programming for ai agents": (
                "Python serves as the primary language for AI agents due to its async io concurrency, Pydantic type safety, "
                "rich AI libraries, and seamless HTTP and vector database client ecosystems."
            ),
            "semantic kernel fundamentals": (
                "Microsoft Semantic Kernel is an open-source SDK that integrates LLMs with conventional code. "
                "Its core components include the Kernel, Native Plugins, Semantic Functions, Memory connectors, and Planners."
            ),
            "autogen framework": (
                "AutoGen is Microsoft's multi-agent framework facilitating conversational collaboration between agents. "
                "It features ConversableAgent, AssistantAgent, UserProxyAgent, group chats, and automated local code execution."
            ),
            "bot framework integration": (
                "Microsoft Bot Framework allows developers to expose AI agents across enterprise channels like Microsoft Teams, "
                "Slack, WebChat, and SMS while maintaining stateful conversation turns."
            ),
            "asynchronous workflows": (
                "Asynchronous workflows leverage Python's async and await syntax and event loops to handle concurrent tool executions, "
                "non-blocking API calls, and streaming responses without thread bottlenecks."
            ),
            "memory management": (
                "Memory management handles short-term context buffers, sliding window token management, and long-term persistent storage "
                "in vector databases to preserve relevant conversational history."
            ),
            "state handling": (
                "State handling maintains execution graphs, intermediate variable values, and user session state across multi-turn interactions "
                "and distributed agent worker nodes."
            ),
            "prompt templates": (
                "Prompt templates use handlebars or Jinja-style parameter interpolation to dynamically inject variables, conversation history, "
                "and few-shot examples into structured system prompts."
            ),
            "retrieval-augmented generation": (
                "RAG retrieves domain knowledge by chunking text, generating embeddings, querying vector stores like Azure AI Search, "
                "and injecting the top matched passages into the prompt context to ground model answers."
            ),
            "rag": (
                "Retrieval-Augmented Generation, or RAG, grounds AI responses in real-time private documents by fetching vector search results "
                "and including them in the prompt, eliminating hallucinations."
            ),
            "integration of external tools": (
                "Integrating external tools involves wrapping Python functions, SQL queries, or web scrapers with clear type annotations "
                "and docstrings so the agent can autonomously discover and execute them."
            ),
            "building modular ai systems": (
                "Modular AI systems decouple perception, memory, reasoning, tool execution, and communication into clean, testable interfaces, "
                "ensuring maintainability and rapid scalability."
            ),
            "framework-based enterprise agent development": (
                "Enterprise framework development utilizes Semantic Kernel and AutoGen along with CI/CD, telemetry logging, role-based access, "
                "and evaluation suites to deploy scalable, compliant agent solutions."
            )
        }
    },
    "unit_4": {
        "title": "Unit IV: Multi-Agent Systems and Collaboration",
        "description": (
            "Unit 4 covers multi-agent systems (MAS), planner-executor architectures, collaborative agents, "
            "inter-agent communication, task delegation, distributed problem solving, orchestration patterns, "
            "coordination mechanisms, role-based agents, and scalability."
        ),
        "topics": {
            "introduction to multi-agent systems": (
                "A Multi-Agent System is an environment where multiple autonomous agents interact, communicate, "
                "and coordinate to solve complex problems that exceed the capabilities of any individual agent."
            ),
            "planner-executor architectures": (
                "In planner-executor architectures, a high-level Planner agent analyzes the objective and creates a step-by-step roadmap, "
                "while one or more Executor agents carry out specific subtasks and return the results for validation."
            ),
            "collaborative agents": (
                "Collaborative agents share intermediate knowledge, negotiate conflicting constraints, and pool their specialized skills "
                "to achieve a common organizational goal."
            ),
            "inter-agent communication": (
                "Inter-agent communication relies on standardized protocols and message schemas where agents exchange requests, "
                "clarifications, status telemetry, and tool outputs over structured dialogue threads or message buses."
            ),
            "task delegation": (
                "Task delegation enables a supervisor agent to dynamically evaluate subtask requirements and assign them to worker agents "
                "based on their specialized tools, system prompts, and current workload."
            ),
            "distributed problem solving": (
                "Distributed problem solving divides a massive problem across autonomous agent nodes running concurrently, "
                "synthesizing partial results into a cohesive final solution."
            ),
            "orchestration patterns": (
                "Key orchestration patterns include hierarchical supervisor-worker, sequential pipeline chains, "
                "round-robin group chat forums, and federated peer-to-peer collaboration."
            ),
            "agent coordination mechanisms": (
                "Coordination mechanisms prevent deadlocks and conflicts using contract-net bidding, voting algorithms, "
                "shared blackboard memory spaces, and consensus checks."
            ),
            "collaborative enterprise workflows": (
                "Enterprise collaborative workflows deploy teams of specialized agents—such as Researcher, Data Analyst, "
                "Writer, and Quality Auditor—collaborating to produce comprehensive business deliverables."
            ),
            "role-based agents": (
                "Role-based agents have specific persona prompts, restricted toolsets, and distinct responsibilities, "
                "such as an architect designing solutions while a code-reviewer enforces security standards."
            ),
            "scalable ai collaboration strategies": (
                "Scalable collaboration strategies optimize token consumption, limit circular conversational chatter, "
                "spawn sub-agents dynamically on demand, and enforce strict execution timeouts."
            ),
            "workflow optimization for multi-agent systems": (
                "Workflow optimization reduces agent latency and cost by caching frequent tool queries, "
                "parallelizing independent execution steps, and pruning redundant communication rounds."
            )
        }
    }
}

# Quick quiz questions for testing knowledge
QUIZ_BANK = [
    {
        "unit": 1,
        "question": "What is the primary difference between a reactive agent and a goal-based agent?",
        "answer": "Reactive agents act solely on immediate stimuli using if-then rules without foresight, while goal-based agents maintain an internal world model and plan sequences of actions toward future objectives."
    },
    {
        "unit": 1,
        "question": "What is Azure AI Foundry, and what is its role in the agent lifecycle?",
        "answer": "Azure AI Foundry is Microsoft's unified enterprise portal to design, customize, evaluate, ground with enterprise data, and deploy secure generative AI agents."
    },
    {
        "unit": 2,
        "question": "How does LLM tool calling work in an intelligent agent workflow?",
        "answer": "The LLM generates structured JSON parameters matching a tool schema; the runtime executes the code or API and returns the result to the LLM to complete its reasoning."
    },
    {
        "unit": 2,
        "question": "What is the benefit of an event-driven AI workflow over polling?",
        "answer": "Event-driven workflows react in real time to webhooks, message queues, or system signals, reducing resource waste and enabling immediate autonomous task execution."
    },
    {
        "unit": 3,
        "question": "What are the core components of Microsoft's Semantic Kernel?",
        "answer": "Semantic Kernel consists of the Kernel engine, Native Plugins, Semantic Functions (prompts), Memory connectors for vector databases, and Planners."
    },
    {
        "unit": 3,
        "question": "How does AutoGen enable multi-agent collaboration in Python?",
        "answer": "AutoGen uses ConversableAgent classes like AssistantAgent and UserProxyAgent that converse via automated message turns, support group chat management, and can execute code locally."
    },
    {
        "unit": 4,
        "question": "Explain the Planner-Executor architecture in multi-agent systems.",
        "answer": "A Planner agent creates a high-level step-by-step task strategy, while Executor agents run the individual subtasks, returning intermediate results back to the planner."
    },
    {
        "unit": 4,
        "question": "What are the common orchestration patterns for multi-agent systems?",
        "answer": "Common patterns are hierarchical supervisor-worker, sequential pipeline chains, round-robin group chat forums, and federated peer-to-peer networks."
    }
]

def get_unit_summary(unit_key: str) -> str:
    """Returns a spoken summary of a specific unit."""
    k = unit_key.lower().replace(" ", "_")
    if "1" in k or "i" == k or "one" in k:
        unit = CURRICULUM_DATA["unit_1"]
    elif "2" in k or "ii" == k or "two" in k:
        unit = CURRICULUM_DATA["unit_2"]
    elif "3" in k or "iii" == k or "three" in k:
        unit = CURRICULUM_DATA["unit_3"]
    elif "4" in k or "iv" == k or "four" in k:
        unit = CURRICULUM_DATA["unit_4"]
    else:
        return (
            "The curriculum has four units: Unit 1 on Foundations of AI Agents and Azure AI Foundry, "
            "Unit 2 on Intelligent Agent Workflows, Unit 3 on Python frameworks like Semantic Kernel and AutoGen, "
            "and Unit 4 on Multi-Agent Systems and Collaboration. Ask me to explain any unit in detail!"
        )

    topics_list = ", ".join(list(unit["topics"].keys())[:6])
    return f"{unit['title']}. {unit['description']} Key topics include: {topics_list}, and more."

def search_curriculum(query: str) -> str:
    """Searches the curriculum for matching concepts and returns a crisp, spoken explanation."""
    q = query.lower().strip()

    # 1. Check for quiz request first if quiz or test is mentioned
    if any(k in q for k in ["quiz", "test me", "flashcard", "ask me a question"]):
        import random
        target_unit = None
        for u_num in [1, 2, 3, 4]:
            roman = ["i", "ii", "iii", "iv"][u_num - 1]
            if f"unit {u_num}" in q or f"unit {roman}" in q:
                target_unit = u_num
                break
        unit_bank = [item for item in QUIZ_BANK if item["unit"] == target_unit] if target_unit else QUIZ_BANK
        if not unit_bank:
            unit_bank = QUIZ_BANK
        selected = random.choice(unit_bank)
        return f"Here is a quiz question from Unit {selected['unit']}: {selected['question']} (Answer: {selected['answer']})"

    # 2. Check for unit overviews
    if "unit 1" in q or "unit i" in q or "unit one" in q or "first unit" in q:
        return get_unit_summary("unit_1")
    if "unit 2" in q or "unit ii" in q or "unit two" in q or "second unit" in q:
        return get_unit_summary("unit_2")
    if "unit 3" in q or "unit iii" in q or "unit three" in q or "third unit" in q:
        return get_unit_summary("unit_3")
    if "unit 4" in q or "unit iv" in q or "unit four" in q or "fourth unit" in q:
        return get_unit_summary("unit_4")

    if "syllabus" in q or "curriculum" in q or "all units" in q or "units" in q:
        return get_unit_summary("all")

    # Match specific topics across all units with smart scoring
    best_match = None
    best_score = 0

    # Common short aliases for quick detection
    aliases = {
        "autogen": "autogen framework",
        "semantic kernel": "semantic kernel fundamentals",
        "azure foundry": "introduction to azure ai foundry",
        "ai foundry": "introduction to azure ai foundry",
        "rag": "retrieval-augmented generation",
        "reactive agent": "reactive and goal-based agents",
        "goal based": "reactive and goal-based agents",
        "perception": "perception and action models",
        "action model": "perception and action models",
        "tool call": "tool calling mechanisms",
        "function call": "tool calling mechanisms",
        "orchestration": "agent workflows and orchestration",
        "event driven": "event-driven ai systems",
        "bot framework": "bot framework integration",
        "multi agent": "introduction to multi-agent systems",
        "planner executor": "planner-executor architectures",
        "task delegation": "task delegation",
        "prompt engineering": "prompt engineering basics",
        "prompt template": "prompt templates",
        "lifecycle": "ai agent lifecycle",
        "microsoft ai": "overview of microsoft ai ecosystem"
    }

    # Check direct aliases first
    for alias_key, target_topic in aliases.items():
        if alias_key in q:
            for u_k, u in CURRICULUM_DATA.items():
                if target_topic in u["topics"]:
                    return f"From {u['title']}: {u['topics'][target_topic]}"

    for unit_key, unit in CURRICULUM_DATA.items():
        for topic, explanation in unit["topics"].items():
            clean_topic = topic.replace("-", " ")
            score = 0
            
            # Exact phrase check
            if topic in q or clean_topic in q:
                score = len(topic) * 4
            else:
                # Substring keywords check
                parts = [p for p in clean_topic.split() if len(p) > 2]
                matched_parts = [p for p in parts if p in q]
                if matched_parts:
                    score = sum(len(p) * 2 for p in matched_parts)
                    # Bonus if more than half of topic keywords matched
                    if len(matched_parts) >= len(parts) * 0.5:
                        score += 10

            if score > best_score:
                best_score = score
                best_match = (topic, explanation, unit["title"])

    if best_match and best_score >= 6:
        topic_name, explanation, unit_title = best_match
        return f"From {unit_title}: {explanation}"

    return None

def get_full_curriculum_prompt_context() -> str:
    """Returns a structured prompt string of all 4 units for LLM grounding."""
    lines = [
        "You are fully trained on the official 4-Unit AI Agents and Azure AI Foundry Curriculum:",
        ""
    ]
    for key, unit in CURRICULUM_DATA.items():
        lines.append(f"### {unit['title']}")
        lines.append(f"Overview: {unit['description']}")
        lines.append("Key Concepts:")
        for topic, exp in unit["topics"].items():
            lines.append(f"- {topic.title()}: {exp}")
        lines.append("")
    return "\n".join(lines)
