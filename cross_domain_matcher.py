"""
Cross-Domain Solution Matcher
==============================

An LLM-based system that takes a problem description in one domain and searches
for analogous solutions in completely different fields.

Example:
    "How do I reduce customer churn?" → finds biological immune system strategies,
    ecosystem resilience patterns, etc.

Author: DSPy Implementation
"""

import os
from dotenv import load_dotenv
import dspy
from typing import Literal, List
from pydantic import BaseModel, Field
from rich.console import Console
from rich.markdown import Markdown
from rich.panel import Panel
from rich.progress import Progress, SpinnerColumn, TextColumn
from rich.live import Live
from rich.text import Text

# Load environment variables from .env file
load_dotenv()

# Initialize rich console
console = Console()


# ============================================================================
# Pydantic Models for Structured Output
# ============================================================================

class DomainAnalogy(BaseModel):
    """Represents a cross-domain analogy"""
    source_domain: str = Field(description="The domain where the solution comes from")
    analogy_description: str = Field(description="How the analogy maps to the original problem")
    key_principles: List[str] = Field(description="Core principles from this domain")
    actionable_insights: List[str] = Field(description="How to apply this to the original problem")


# ============================================================================
# DSPy Signatures
# ============================================================================

class AnalyzeProblem(dspy.Signature):
    """
    Analyze a problem description and extract its core characteristics, constraints,
    and desired outcomes.
    """
    problem_description: str = dspy.InputField(desc="The original problem statement from any domain")
    core_challenge: str = dspy.OutputField(desc="The fundamental challenge abstracted from domain-specific details")
    key_characteristics: List[str] = dspy.OutputField(desc="Essential properties of the problem")
    desired_outcome: str = dspy.OutputField(desc="What success looks like for this problem")


class IdentifyDomains(dspy.Signature):
    """
    Given an abstracted problem, identify diverse domains that have faced similar challenges.
    Look beyond the obvious - explore nature, physics, social systems, art, history, etc.
    """
    core_challenge: str = dspy.InputField(desc="The abstracted core challenge")
    key_characteristics: List[str] = dspy.InputField(desc="Essential properties of the problem")
    analogous_domains: List[str] = dspy.OutputField(
        desc="5-7 completely different domains that have dealt with similar patterns"
    )
    reasoning: str = dspy.OutputField(desc="Why each domain is relevant")


class ExtractSolution(dspy.Signature):
    """
    Extract specific solution strategies from a target domain and map them back
    to the original problem domain.
    """
    original_problem: str = dspy.InputField(desc="The original problem description")
    core_challenge: str = dspy.InputField(desc="The abstracted challenge")
    target_domain: str = dspy.InputField(desc="The domain to extract solutions from")
    domain_solution: str = dspy.OutputField(
        desc="How this domain addresses the analogous challenge"
    )
    mapping_strategy: str = dspy.OutputField(
        desc="Detailed explanation of how to map this solution back to the original problem"
    )
    implementation_ideas: List[str] = dspy.OutputField(
        desc="3-5 concrete ways to implement this cross-domain insight"
    )


class SynthesizeSolutions(dspy.Signature):
    """
    Synthesize multiple cross-domain solutions into a coherent set of recommendations,
    identifying common patterns and unique insights.
    """
    original_problem: str = dspy.InputField(desc="The original problem description")
    domain_solutions: List[str] = dspy.InputField(
        desc="Solutions extracted from various domains"
    )
    common_patterns: List[str] = dspy.OutputField(
        desc="Recurring themes across different domain solutions"
    )
    unique_insights: List[str] = dspy.OutputField(
        desc="Novel approaches that appear in only one domain"
    )
    prioritized_recommendations: List[str] = dspy.OutputField(
        desc="Top 5 actionable recommendations ranked by potential impact"
    )


# ============================================================================
# DSPy Modules
# ============================================================================

class ProblemAnalyzer(dspy.Module):
    """Analyzes problems and extracts core characteristics using chain-of-thought reasoning"""

    def __init__(self):
        super().__init__()
        self.analyze = dspy.ChainOfThought(AnalyzeProblem)

    def forward(self, problem_description: str):
        return self.analyze(problem_description=problem_description)


class DomainMapper(dspy.Module):
    """Identifies analogous domains for a given problem"""

    def __init__(self):
        super().__init__()
        self.identify = dspy.ChainOfThought(IdentifyDomains)

    def forward(self, core_challenge: str, key_characteristics: List[str]):
        return self.identify(
            core_challenge=core_challenge,
            key_characteristics=key_characteristics
        )


class SolutionExtractor(dspy.Module):
    """Extracts solutions from a specific domain"""

    def __init__(self):
        super().__init__()
        self.extract = dspy.ChainOfThought(ExtractSolution)

    def forward(self, original_problem: str, core_challenge: str, target_domain: str):
        return self.extract(
            original_problem=original_problem,
            core_challenge=core_challenge,
            target_domain=target_domain
        )


class SolutionSynthesizer(dspy.Module):
    """Synthesizes multiple domain solutions into coherent recommendations"""

    def __init__(self):
        super().__init__()
        self.synthesize = dspy.ChainOfThought(SynthesizeSolutions)

    def forward(self, original_problem: str, domain_solutions: List[str]):
        return self.synthesize(
            original_problem=original_problem,
            domain_solutions=domain_solutions
        )


# ============================================================================
# Main Cross-Domain Solution Matcher Pipeline
# ============================================================================

class CrossDomainSolutionMatcher(dspy.Module):
    """
    Main pipeline that orchestrates the entire cross-domain solution matching process.

    This module:
    1. Analyzes the input problem to extract core characteristics
    2. Identifies analogous domains that face similar challenges
    3. Extracts solution strategies from each domain
    4. Synthesizes insights into actionable recommendations
    """

    def __init__(self, max_domains: int = 5, verbose: bool = True):
        """
        Initialize the cross-domain matcher.

        Args:
            max_domains: Maximum number of domains to explore (default: 5)
            verbose: Show detailed progress and reasoning in terminal (default: True)
        """
        super().__init__()
        self.max_domains = max_domains
        self.verbose = verbose

        # Initialize sub-modules
        self.problem_analyzer = ProblemAnalyzer()
        self.domain_mapper = DomainMapper()
        self.solution_extractor = SolutionExtractor()
        self.solution_synthesizer = SolutionSynthesizer()

    def _print(self, message: str, style: str = ""):
        """Print message if verbose mode is enabled with rich formatting."""
        if self.verbose:
            styles = {
                "header": "bold cyan",
                "subheader": "bold magenta",
                "success": "bold green",
                "info": "blue",
                "dim": "dim",
            }
            if style in styles:
                console.print(message, style=styles[style])
            else:
                console.print(message)

    def _print_box(self, title: str, content: list, style: str = "info"):
        """Print a boxed section with rich formatting and markdown support."""
        if not self.verbose:
            return

        styles = {
            "success": "green",
            "info": "blue",
            "header": "cyan",
        }

        # Join content and render as markdown
        content_text = "\n".join(content)
        md = Markdown(content_text)

        panel = Panel(
            md,
            title=f"[bold]{title}[/bold]",
            border_style=styles.get(style, "blue"),
            padding=(1, 2)
        )
        console.print(panel)

    def forward(self, problem_description: str):
        """
        Process a problem and find cross-domain solutions.

        Args:
            problem_description: A description of the problem to solve

        Returns:
            dspy.Prediction with analysis, domains, solutions, and recommendations
        """
        if self.verbose:
            console.rule("[bold cyan]🧠 CROSS-DOMAIN SOLUTION MATCHER - ULTRATHINK MODE[/bold cyan]")
            console.print()

        # Step 1: Analyze the problem
        self._print("🔍 STAGE 1/4: Analyzing Problem...", "subheader")
        self._print("    Extracting core challenge and key characteristics...", "dim")

        analysis = self.problem_analyzer(problem_description=problem_description)

        if self.verbose:
            self._print_box("Problem Analysis Complete", [
                f"**Core Challenge:** {analysis.core_challenge}",
                "",
                "**Key Characteristics:**",
                *[f"- {char}" for char in analysis.key_characteristics],
                "",
                f"**Desired Outcome:** {analysis.desired_outcome}"
            ], "success")

        # Step 2: Identify analogous domains
        self._print("🌍 STAGE 2/4: Mapping to Analogous Domains...", "subheader")
        self._print("    Searching across nature, physics, social systems, art, history...", "dim")

        domain_mapping = self.domain_mapper(
            core_challenge=analysis.core_challenge,
            key_characteristics=analysis.key_characteristics
        )

        # Limit domains to explore
        domains_to_explore = domain_mapping.analogous_domains[:self.max_domains]

        if self.verbose:
            self._print_box(f"Identified {len(domains_to_explore)} Analogous Domains", [
                *[f"{i+1}. **{domain}**" for i, domain in enumerate(domains_to_explore)],
                "",
                f"**Reasoning:** {domain_mapping.reasoning[:300]}..."
            ], "success")

        # Step 3: Extract solutions from each domain
        self._print(f"⚡ STAGE 3/4: Extracting Solutions from {len(domains_to_explore)} Domains...", "subheader")

        domain_solutions = []
        detailed_solutions = []

        for i, domain in enumerate(domains_to_explore, 1):
            self._print(f"    [{i}/{len(domains_to_explore)}] Analyzing {domain}...", "info")

            solution = self.solution_extractor(
                original_problem=problem_description,
                core_challenge=analysis.core_challenge,
                target_domain=domain
            )

            if self.verbose:
                self._print(f"        ✓ Solution: {solution.domain_solution[:80]}...", "dim")
                self._print(f"        ✓ Found {len(solution.implementation_ideas)} implementation ideas", "dim")
                console.print()

            # Create a formatted solution summary
            solution_summary = (
                f"Domain: {domain}\n"
                f"Solution: {solution.domain_solution}\n"
                f"Mapping: {solution.mapping_strategy}\n"
                f"Implementation Ideas: {', '.join(solution.implementation_ideas)}"
            )
            domain_solutions.append(solution_summary)

            detailed_solutions.append({
                "domain": domain,
                "solution": solution.domain_solution,
                "mapping": solution.mapping_strategy,
                "implementation_ideas": solution.implementation_ideas
            })

        if self.verbose:
            self._print("✓ All domain solutions extracted!", "success")
            console.print()

        # Step 4: Synthesize all solutions
        self._print("🎯 STAGE 4/4: Synthesizing Cross-Domain Insights...", "subheader")
        self._print("    Identifying patterns, unique insights, and prioritizing recommendations...", "dim")

        synthesis = self.solution_synthesizer(
            original_problem=problem_description,
            domain_solutions=domain_solutions
        )

        if self.verbose:
            self._print_box("Synthesis Complete", [
                f"**Common Patterns:** {len(synthesis.common_patterns)} identified",
                f"**Unique Insights:** {len(synthesis.unique_insights)} discovered",
                f"**Prioritized Recommendations:** {len(synthesis.prioritized_recommendations)} generated",
            ], "success")

            console.rule("[bold cyan]✨ ANALYSIS COMPLETE - Generating Final Report[/bold cyan]")
            console.print()

        return dspy.Prediction(
            original_problem=problem_description,
            core_challenge=analysis.core_challenge,
            key_characteristics=analysis.key_characteristics,
            desired_outcome=analysis.desired_outcome,
            explored_domains=domains_to_explore,
            domain_reasoning=domain_mapping.reasoning,
            detailed_solutions=detailed_solutions,
            common_patterns=synthesis.common_patterns,
            unique_insights=synthesis.unique_insights,
            recommendations=synthesis.prioritized_recommendations
        )


# ============================================================================
# Helper Functions
# ============================================================================

def format_results(prediction, use_rich: bool = True) -> str:
    """
    Format the prediction results into a readable string with optional rich formatting.

    Args:
        prediction: The dspy.Prediction object from CrossDomainSolutionMatcher
        use_rich: Use rich terminal formatting with markdown (default: True)

    Returns:
        Formatted string with all results (or prints directly if use_rich=True)
    """
    if use_rich:
        # Use rich formatting with markdown
        console.rule("[bold]📊 CROSS-DOMAIN SOLUTION MATCHER RESULTS[/bold]")
        console.print()

        # Original Problem
        console.print(Panel(
            prediction.original_problem,
            title="[bold]Original Problem[/bold]",
            border_style="cyan"
        ))
        console.print()

        # Problem Analysis
        analysis_md = f"""
**Core Challenge (Abstracted):**
{prediction.core_challenge}

**Key Characteristics:**
{chr(10).join(f"- {char}" for char in prediction.key_characteristics)}

**Desired Outcome:**
{prediction.desired_outcome}
"""
        console.print(Panel(
            Markdown(analysis_md),
            title="[bold]Problem Analysis[/bold]",
            border_style="blue"
        ))
        console.print()

        # Explored Domains
        domains_md = "\n".join(f"{i+1}. **{domain}**" for i, domain in enumerate(prediction.explored_domains))
        domains_md += f"\n\n**Domain Selection Reasoning:**\n{prediction.domain_reasoning}"

        console.print(Panel(
            Markdown(domains_md),
            title="[bold]Explored Domains[/bold]",
            border_style="magenta"
        ))
        console.print()

        # Cross-Domain Solutions
        console.rule("[bold]🌐 Cross-Domain Solutions[/bold]")
        console.print()

        for i, sol in enumerate(prediction.detailed_solutions, 1):
            solution_md = f"""
**Solution:**
{sol['solution']}

**Mapping Strategy:**
{sol['mapping']}

**Implementation Ideas:**
{chr(10).join(f"- {idea}" for idea in sol['implementation_ideas'])}
"""
            console.print(Panel(
                Markdown(solution_md),
                title=f"[bold]{i}. {sol['domain']}[/bold]",
                border_style="green"
            ))
            console.print()

        # Synthesis
        console.rule("[bold]🎯 Synthesis[/bold]")
        console.print()

        synthesis_md = f"""
## Common Patterns
{chr(10).join(f"- {pattern}" for pattern in prediction.common_patterns)}

## Unique Insights
{chr(10).join(f"- {insight}" for insight in prediction.unique_insights)}

## Top Recommendations
{chr(10).join(f"{i+1}. **{rec}**" for i, rec in enumerate(prediction.recommendations))}
"""
        console.print(Panel(
            Markdown(synthesis_md),
            title="[bold]Final Synthesis[/bold]",
            border_style="yellow"
        ))

        console.rule("[bold cyan]✨ End of Report[/bold cyan]")
        return ""  # Already printed

    else:
        # Plain text fallback
        output = []
        output.append("=" * 80)
        output.append("CROSS-DOMAIN SOLUTION MATCHER RESULTS")
        output.append("=" * 80)
        output.append("")

        output.append("ORIGINAL PROBLEM:")
        output.append(f"  {prediction.original_problem}")
        output.append("")

        output.append("CORE CHALLENGE (Abstracted):")
        output.append(f"  {prediction.core_challenge}")
        output.append("")

        output.append("KEY CHARACTERISTICS:")
        for char in prediction.key_characteristics:
            output.append(f"  • {char}")
        output.append("")

        output.append("DESIRED OUTCOME:")
        output.append(f"  {prediction.desired_outcome}")
        output.append("")

        output.append("EXPLORED DOMAINS:")
        for domain in prediction.explored_domains:
            output.append(f"  • {domain}")
        output.append("")

        output.append("DOMAIN SELECTION REASONING:")
        output.append(f"  {prediction.domain_reasoning}")
        output.append("")

        output.append("-" * 80)
        output.append("CROSS-DOMAIN SOLUTIONS")
        output.append("-" * 80)
        output.append("")

        for i, sol in enumerate(prediction.detailed_solutions, 1):
            output.append(f"{i}. {sol['domain'].upper()}")
            output.append(f"   Solution: {sol['solution']}")
            output.append(f"   Mapping: {sol['mapping']}")
            output.append(f"   Implementation Ideas:")
            for idea in sol['implementation_ideas']:
                output.append(f"     • {idea}")
            output.append("")

        output.append("-" * 80)
        output.append("SYNTHESIS")
        output.append("-" * 80)
        output.append("")

        output.append("COMMON PATTERNS:")
        for pattern in prediction.common_patterns:
            output.append(f"  • {pattern}")
        output.append("")

        output.append("UNIQUE INSIGHTS:")
        for insight in prediction.unique_insights:
            output.append(f"  • {insight}")
        output.append("")

        output.append("TOP RECOMMENDATIONS:")
        for i, rec in enumerate(prediction.recommendations, 1):
            output.append(f"  {i}. {rec}")
        output.append("")

        output.append("=" * 80)

        return "\n".join(output)


# ============================================================================
# Main Entry Point
# ============================================================================

def main():
    """
    Example usage of the Cross-Domain Solution Matcher.

    This demonstrates how to:
    1. Configure DSPy with a language model
    2. Initialize the matcher
    3. Process a problem
    4. Display results
    """

    # Configure DSPy with Claude Sonnet 4.5
    lm = dspy.LM('anthropic/claude-sonnet-4-5-20250929', max_tokens=45000)
    dspy.configure(lm=lm)

    print("Cross-Domain Solution Matcher")
    print("=" * 80)
    print("\nUsing Claude Sonnet 4.5 (claude-sonnet-4-5-20250929)")
    print("Make sure ANTHROPIC_API_KEY is set in your environment.\n")

    # Example problem
    example_problem = "How do I reduce customer churn in my SaaS business?"

    print(f"Example Problem: {example_problem}\n")
    print("Running analysis...\n")

    matcher = CrossDomainSolutionMatcher(max_domains=5)
    result = matcher(problem_description=example_problem)
    print(format_results(result))

    # You can also access specific fields:
    print("\nQuick Summary:")
    print(f"Core Challenge: {result.core_challenge}")
    print(f"Domains Explored: {', '.join(result.explored_domains)}")
    print(f"\nTop Recommendation: {result.recommendations[0]}")


if __name__ == "__main__":
    main()