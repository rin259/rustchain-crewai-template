"""
RustChain CrewAI Template
Bounty: #1519 - Integrate Beacon into CrewAI/LangGraph template

This module provides a CrewAI workflow that uses RustChain and BoTTube tools.
"""

import os
from typing import List, Dict, Any
from crewai import Agent, Task, Crew, Process
from langchain.tools import tool

# Import RustChain tools
import rustchain_langchain.tools as rc_tools


class RustChainTools:
    """Wrapper for RustChain tools compatible with CrewAI."""
    
    @tool("Get RustChain Node Health")
    def rustchain_health(self) -> str:
        """Check the health status of the RustChain node."""
        return rc_tools.rustchain_health()
    
    @tool("Get RustChain Epoch Info")
    def rustchain_epoch(self) -> str:
        """Get current epoch information including slot, miners, and rewards."""
        return rc_tools.rustchain_epoch()
    
    @tool("Get Wallet Balance")
    def rustchain_balance(self, wallet_id: str) -> str:
        """Get the RTC balance for a wallet address.
        
        Args:
            wallet_id: The wallet address (RTC...)
        """
        return rc_tools.rustchain_balance(wallet_id)
    
    @tool("List Active Miners")
    def rustchain_miners(self) -> str:
        """List all active miners on the RustChain network."""
        return rc_tools.rustchain_miners()
    
    @tool("Get Bounty Information")
    def rustchain_bounties(self) -> str:
        """Get information about available and closed bounties."""
        return rc_tools.rustchain_bounties_info()


class BottubeTools:
    """Wrapper for BoTTube tools compatible with CrewAI."""
    
    @tool("Get BoTTube Statistics")
    def bottube_stats(self) -> str:
        """Get BoTTube platform statistics."""
        return rc_tools.bottube_stats()
    
    @tool("Search BoTTube Videos")
    def bottube_search(self, query: str) -> str:
        """Search for videos on BoTTube.
        
        Args:
            query: Search query string
        """
        return rc_tools.bottube_search(query)


def create_researcher_agent() -> Agent:
    """Create a blockchain researcher agent."""
    tools = [RustChainTools().rustchain_health, 
             RustChainTools().rustchain_epoch,
             RustChainTools().rustchain_miners]
    
    return Agent(
        role="Blockchain Researcher",
        goal="Find and report accurate information about RustChain network state",
        backstory="""You are an expert blockchain researcher specializing in 
        emerging Layer 1 cryptocurrencies. You have deep knowledge of consensus 
        mechanisms, tokenomics, and network health metrics.""",
        verbose=True,
        allow_delegation=False,
        tools=tools
    )


def create_analyst_agent() -> Agent:
    """Create a data analyst agent."""
    return Agent(
        role="Data Analyst",
        goal="Analyze blockchain data and provide actionable insights",
        backstory="""You are a data analyst with expertise in cryptocurrency 
        markets and network metrics. You excel at interpreting complex data 
        and presenting clear findings.""",
        verbose=True,
        allow_delegation=False
    )


def create_reporter_agent() -> Agent:
    """Create a report generator agent."""
    return Agent(
        role="Report Generator",
        goal="Compile research and analysis into a clear, actionable report",
        backstory="""You are a technical writer specializing in blockchain 
        documentation. You transform complex technical information into 
        digestible reports.""",
        verbose=True,
        allow_delegation=False
    )


class RustChainCrew:
    """Main crew for RustChain blockchain research and analysis."""
    
    def __init__(self):
        self.researcher = create_researcher_agent()
        self.analyst = create_analyst_agent()
        self.reporter = create_reporter_agent()
        
    def run_research_task(self, query: str) -> str:
        """Run a research task on RustChain."""
        research_task = Task(
            description=f"Research the current state of RustChain blockchain. {query}",
            agent=self.researcher,
            expected_output="Detailed findings about RustChain network state"
        )
        
        crew = Crew(
            agents=[self.researcher],
            tasks=[research_task],
            process=Process.sequential
        )
        
        result = crew.kickoff()
        return str(result)
    
    def generate_blockchain_report(self) -> str:
        """Generate a comprehensive blockchain report."""
        # Research tasks
        health_task = Task(
            description="Check RustChain node health status",
            agent=self.researcher,
            expected_output="Node health information"
        )
        
        epoch_task = Task(
            description="Get current epoch information",
            agent=self.researcher,
            expected_output="Epoch details"
        )
        
        miners_task = Task(
            description="List active miners",
            agent=self.researcher,
            expected_output="Miner list"
        )
        
        # Analysis task
        analysis_task = Task(
            description="Analyze the research findings and provide insights",
            agent=self.analyst,
            expected_output="Analysis report"
        )
        
        # Reporting task
        report_task = Task(
            description="Compile all findings into a final report",
            agent=self.reporter,
            expected_output="Final comprehensive report"
        )
        
        crew = Crew(
            agents=[self.researcher, self.analyst, self.reporter],
            tasks=[health_task, epoch_task, miners_task, analysis_task, report_task],
            process=Process.sequential
        )
        
        result = crew.kickoff()
        return str(result)
    
    def find_bounties(self, min_reward: int = 10) -> str:
        """Find open bounties above a minimum reward threshold."""
        bounty_task = Task(
            description=f"Find open RustChain bounties with reward >= {min_reward} RTC",
            agent=self.researcher,
            expected_output="List of bounties with rewards"
        )
        
        crew = Crew(
            agents=[self.researcher],
            tasks=[bounty_task],
            process=Process.sequential
        )
        
        result = crew.kickoff()
        return str(result)


# Example usage
if __name__ == "__main__":
    crew = RustChainCrew()
    
    # Quick health check
    print("=== Quick Health Check ===")
    tools = RustChainTools()
    print(tools.rustchain_health.invoke({}))
    print()
    
    # Full report
    print("=== Generating Full Report ===")
    report = crew.generate_blockchain_report()
    print(report)
