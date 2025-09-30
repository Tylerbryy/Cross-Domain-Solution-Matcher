# Cross-Domain Solution Matcher - Architecture

## System Overview

The Cross-Domain Solution Matcher uses a multi-stage DSPy pipeline to find analogous solutions from completely different domains. It abstracts problems, maps them to diverse fields, extracts solutions, and synthesizes actionable recommendations.

## Architecture Diagram

```mermaid
flowchart TB
    Start([User Problem Input]) --> Analyzer

    subgraph Pipeline["CrossDomainSolutionMatcher Pipeline"]
        Analyzer[Problem Analyzer<br/>ChainOfThought]
        Mapper[Domain Mapper<br/>ChainOfThought]
        Extractor[Solution Extractor<br/>ChainOfThought]
        Synthesizer[Solution Synthesizer<br/>ChainOfThought]

        Analyzer -->|Core Challenge<br/>Characteristics<br/>Desired Outcome| Mapper
        Mapper -->|5-7 Analogous Domains| Loop{For Each Domain}
        Loop -->|Domain 1-N| Extractor
        Extractor -->|Domain Solution<br/>Mapping Strategy<br/>Implementation Ideas| Collect[Collect Solutions]
        Collect -->|All Domain Solutions| Synthesizer
    end

    Synthesizer -->|Common Patterns<br/>Unique Insights<br/>Recommendations| Output([Formatted Results])

    subgraph LLM["Language Model Layer"]
        Claude[Claude Sonnet 4.5<br/>45k max tokens]
    end

    Analyzer -.->|API Call| Claude
    Mapper -.->|API Call| Claude
    Extractor -.->|API Call| Claude
    Synthesizer -.->|API Call| Claude

    style Start fill:#e1f5e1
    style Output fill:#e1f5e1
    style Claude fill:#f0e6ff
    style Pipeline fill:#f5f5f5
```

## Component Architecture

```mermaid
graph TB
    subgraph Input["Input Layer"]
        User[User Problem Description]
    end

    subgraph DSPyModules["DSPy Modules"]
        PA[ProblemAnalyzer Module]
        DM[DomainMapper Module]
        SE[SolutionExtractor Module]
        SS[SolutionSynthesizer Module]
    end

    subgraph Signatures["DSPy Signatures"]
        AP[AnalyzeProblem<br/>problem_description → core_challenge,<br/>key_characteristics, desired_outcome]
        ID[IdentifyDomains<br/>core_challenge, key_characteristics →<br/>analogous_domains, reasoning]
        ES[ExtractSolution<br/>original_problem, core_challenge,<br/>target_domain → domain_solution,<br/>mapping_strategy, implementation_ideas]
        SYN[SynthesizeSolutions<br/>original_problem, domain_solutions →<br/>common_patterns, unique_insights,<br/>prioritized_recommendations]
    end

    subgraph Output["Output Layer"]
        Pred[DSPy Prediction Object]
        Format[Formatted String Output]
    end

    User --> PA
    PA -->|uses| AP
    PA --> DM
    DM -->|uses| ID
    DM --> SE
    SE -->|uses| ES
    SE --> SS
    SS -->|uses| SYN
    SS --> Pred
    Pred --> Format

    style User fill:#e1f5e1
    style Format fill:#e1f5e1
    style DSPyModules fill:#e3f2fd
    style Signatures fill:#fff3e0
```

## Data Flow

```mermaid
sequenceDiagram
    participant U as User
    participant M as CrossDomainSolutionMatcher
    participant PA as ProblemAnalyzer
    participant DM as DomainMapper
    participant SE as SolutionExtractor
    participant SS as SolutionSynthesizer
    participant LLM as Claude Sonnet 4.5

    U->>M: problem_description

    rect rgb(240, 248, 255)
        Note over M,LLM: Stage 1: Problem Analysis
        M->>PA: analyze(problem_description)
        PA->>LLM: ChainOfThought(AnalyzeProblem)
        LLM-->>PA: core_challenge, key_characteristics, desired_outcome
        PA-->>M: analysis
    end

    rect rgb(255, 248, 240)
        Note over M,LLM: Stage 2: Domain Mapping
        M->>DM: identify(core_challenge, key_characteristics)
        DM->>LLM: ChainOfThought(IdentifyDomains)
        LLM-->>DM: analogous_domains[5-7], reasoning
        DM-->>M: domain_mapping
    end

    rect rgb(240, 255, 240)
        Note over M,LLM: Stage 3: Solution Extraction (Loop)
        loop For each domain
            M->>SE: extract(original_problem, core_challenge, domain)
            SE->>LLM: ChainOfThought(ExtractSolution)
            LLM-->>SE: domain_solution, mapping_strategy, implementation_ideas
            SE-->>M: solution (append to list)
        end
    end

    rect rgb(255, 240, 245)
        Note over M,LLM: Stage 4: Solution Synthesis
        M->>SS: synthesize(original_problem, domain_solutions)
        SS->>LLM: ChainOfThought(SynthesizeSolutions)
        LLM-->>SS: common_patterns, unique_insights, recommendations
        SS-->>M: synthesis
    end

    M-->>U: Prediction(all results)
```

## Module Breakdown

```mermaid
classDiagram
    class CrossDomainSolutionMatcher {
        +int max_domains
        +ProblemAnalyzer problem_analyzer
        +DomainMapper domain_mapper
        +SolutionExtractor solution_extractor
        +SolutionSynthesizer solution_synthesizer
        +forward(problem_description) Prediction
    }

    class ProblemAnalyzer {
        +ChainOfThought~AnalyzeProblem~ analyze
        +forward(problem_description) Prediction
    }

    class DomainMapper {
        +ChainOfThought~IdentifyDomains~ identify
        +forward(core_challenge, key_characteristics) Prediction
    }

    class SolutionExtractor {
        +ChainOfThought~ExtractSolution~ extract
        +forward(original_problem, core_challenge, target_domain) Prediction
    }

    class SolutionSynthesizer {
        +ChainOfThought~SynthesizeSolutions~ synthesize
        +forward(original_problem, domain_solutions) Prediction
    }

    class AnalyzeProblem {
        <<Signature>>
        +str problem_description [Input]
        +str core_challenge [Output]
        +list~str~ key_characteristics [Output]
        +str desired_outcome [Output]
    }

    class IdentifyDomains {
        <<Signature>>
        +str core_challenge [Input]
        +list~str~ key_characteristics [Input]
        +list~str~ analogous_domains [Output]
        +str reasoning [Output]
    }

    class ExtractSolution {
        <<Signature>>
        +str original_problem [Input]
        +str core_challenge [Input]
        +str target_domain [Input]
        +str domain_solution [Output]
        +str mapping_strategy [Output]
        +list~str~ implementation_ideas [Output]
    }

    class SynthesizeSolutions {
        <<Signature>>
        +str original_problem [Input]
        +list~str~ domain_solutions [Input]
        +list~str~ common_patterns [Output]
        +list~str~ unique_insights [Output]
        +list~str~ prioritized_recommendations [Output]
    }

    CrossDomainSolutionMatcher *-- ProblemAnalyzer
    CrossDomainSolutionMatcher *-- DomainMapper
    CrossDomainSolutionMatcher *-- SolutionExtractor
    CrossDomainSolutionMatcher *-- SolutionSynthesizer

    ProblemAnalyzer ..> AnalyzeProblem : uses
    DomainMapper ..> IdentifyDomains : uses
    SolutionExtractor ..> ExtractSolution : uses
    SolutionSynthesizer ..> SynthesizeSolutions : uses
```

## Example Flow

```mermaid
graph LR
    subgraph Input
        P["Problem:<br/>How do I reduce<br/>customer churn?"]
    end

    subgraph Stage1["Stage 1: Analysis"]
        A["Core Challenge:<br/>Maintaining sustained<br/>engagement"]
        C["Characteristics:<br/>• Voluntary participation<br/>• Early-stage vulnerability<br/>• Competing alternatives"]
    end

    subgraph Stage2["Stage 2: Domain Mapping"]
        D1[Biological<br/>Immune Systems]
        D2[Ecosystem<br/>Resilience]
        D3[Social Network<br/>Dynamics]
        D4[Addiction<br/>Psychology]
        D5[Jazz<br/>Improvisation]
    end

    subgraph Stage3["Stage 3: Solution Extraction"]
        S1["Early Warning Systems<br/>Immune Memory<br/>Rapid Response"]
        S2["Diversity Buffers<br/>Redundancy<br/>Adaptation"]
        S3["Strong Weak Ties<br/>Network Effects<br/>Community Building"]
        S4["Dopamine Loops<br/>Variable Rewards<br/>Habit Formation"]
        S5["Improvisation<br/>Listening<br/>Co-creation"]
    end

    subgraph Stage4["Stage 4: Synthesis"]
        CP["Common Patterns:<br/>• Proactive monitoring<br/>• Relationship building<br/>• Adaptive responses"]
        UI["Unique Insights:<br/>• Jazz metaphor for UX<br/>• Immune memory for predictions"]
        R["Top Recommendations:<br/>1. Build early warning system<br/>2. Create engagement loops<br/>3. Foster community"]
    end

    P --> A
    A --> C
    C --> D1 & D2 & D3 & D4 & D5
    D1 --> S1
    D2 --> S2
    D3 --> S3
    D4 --> S4
    D5 --> S5
    S1 & S2 & S3 & S4 & S5 --> CP
    CP --> UI
    UI --> R

    style P fill:#e1f5e1
    style R fill:#ffe1e1
    style Stage1 fill:#e3f2fd
    style Stage2 fill:#fff3e0
    style Stage3 fill:#f1f8e9
    style Stage4 fill:#fce4ec
```

## Technology Stack

```mermaid
graph TB
    subgraph Application["Application Layer"]
        Main[example_usage.py<br/>Interactive Menu]
        Core[cross_domain_matcher.py<br/>Core Pipeline]
    end

    subgraph Framework["DSPy Framework"]
        Mod[Modules<br/>ChainOfThought, Predict]
        Sig[Signatures<br/>Input/Output Definitions]
        Adapter[Adapters<br/>JSON, Chat]
    end

    subgraph API["API Layer"]
        LiteLLM[LiteLLM<br/>Universal API Interface]
    end

    subgraph LLM["LLM Provider"]
        Claude[Anthropic Claude<br/>Sonnet 4.5]
    end

    subgraph Utils["Utilities"]
        Dotenv[python-dotenv<br/>Environment Variables]
        Pydantic[Pydantic<br/>Data Validation]
    end

    Main --> Core
    Core --> Mod
    Mod --> Sig
    Sig --> Adapter
    Adapter --> LiteLLM
    LiteLLM --> Claude

    Core --> Pydantic
    Main --> Dotenv
    Core --> Dotenv

    style Application fill:#e3f2fd
    style Framework fill:#fff3e0
    style API fill:#f1f8e9
    style LLM fill:#f0e6ff
    style Utils fill:#fce4ec
```

## Key Design Decisions

### 1. **Chain-of-Thought for All Modules**
- Every module uses `dspy.ChainOfThought` instead of basic `dspy.Predict`
- Enables step-by-step reasoning for better quality
- Critical for analogical thinking and creative domain mapping

### 2. **Multi-Stage Pipeline**
- Separation of concerns: analyze → map → extract → synthesize
- Each stage builds on previous results
- Allows for targeted optimization of each component

### 3. **Iterative Solution Extraction**
- Loops through each identified domain sequentially
- Maintains context of original problem throughout
- Collects comprehensive cross-domain insights

### 4. **Structured Output**
- Uses Pydantic models for type safety (though not enforced at runtime)
- Clear input/output contracts via DSPy signatures
- Makes results easily parsable and actionable

### 5. **High Token Limit (45k)**
- Accommodates detailed reasoning at each stage
- Allows for comprehensive domain solutions
- Supports rich, nuanced synthesis

## File Structure

```
cdsm/
├── cross_domain_matcher.py      # Core pipeline implementation
│   ├── Signatures (4)            # Define I/O contracts
│   ├── Modules (5)               # Encapsulate logic
│   └── Helper Functions          # Format output
│
├── example_usage.py              # Interactive examples
│   ├── setup_language_model()    # Configure Claude
│   ├── example_*()               # Pre-built scenarios
│   └── main()                    # Menu interface
│
├── verify_api_key.py             # API key validation
├── requirements.txt              # Dependencies
├── .env                          # API keys (gitignored)
└── README.md                     # Documentation
```

## Performance Characteristics

- **Latency**: ~30-90 seconds per problem (depends on domains and model speed)
- **API Calls**: 4 base calls + N domain calls (where N = max_domains, default 5)
- **Token Usage**: ~15k-40k tokens per problem (varies by complexity)
- **Cost**: ~$0.30-$1.20 per problem analysis (Claude Sonnet 4.5 pricing)

## Extensibility Points

1. **Add Custom Signatures**: Define new reasoning patterns
2. **Modify Module Logic**: Change how modules process data
3. **Implement Optimizers**: Use DSPy's optimization features (BootstrapFewShot, MIPRO)
4. **Add Retrieval**: Integrate retrieval-augmented generation for domain knowledge
5. **Parallel Processing**: Extract solutions from multiple domains concurrently
6. **Caching**: Cache common problem analyses and domain mappings