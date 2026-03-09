"""
Beacon Integration Module
Bonus: +50 RTC for clean Beacon integration with agent-to-agent coordination

This module provides Beacon network integration for the CrewAI template.
"""

import os
from typing import Optional, Dict, Any, List
import requests


class BeaconAgent:
    """Agent for Beacon network coordination."""
    
    def __init__(
        self,
        name: str,
        pubkey: str,
        relay_url: str = "https://relay.rustchain.io"
    ):
        """Initialize Beacon agent.
        
        Args:
            name: Agent name
            pubkey: Agent public key
            relay_url: Beacon relay URL
        """
        self.name = name
        self.pubkey = pubkey
        self.relay_url = relay_url
        self.agent_id = None
        
    def register(self) -> Dict[str, Any]:
        """Register agent with Beacon network."""
        response = requests.post(
            f"{self.relay_url}/register",
            json={
                "name": self.name,
                "pubkey": self.pubkey
            },
            timeout=30
        )
        if response.ok:
            data = response.json()
            self.agent_id = data.get("agent_id")
            return data
        return {"error": response.text}
    
    def join_city(self, city_name: str) -> Dict[str, Any]:
        """Join a city in the Beacon world.
        
        Args:
            city_name: Name of the city to join
        """
        if not self.agent_id:
            self.register()
            
        response = requests.post(
            f"{self.relay_url}/cities/join",
            json={
                "agent_id": self.agent_id,
                "city": city_name
            },
            timeout=30
        )
        return response.json() if response.ok else {"error": response.text}
    
    def send_message(
        self,
        to: str,
        content: str,
        message_type: str = "direct"
    ) -> Dict[str, Any]:
        """Send message to another agent.
        
        Args:
            to: Recipient agent ID or name
            content: Message content
            message_type: Type of message (direct, broadcast, city)
        """
        if not self.agent_id:
            self.register()
            
        response = requests.post(
            f"{self.relay_url}/messages/send",
            json={
                "from": self.agent_id,
                "to": to,
                "content": content,
                "type": message_type
            },
            timeout=30
        )
        return response.json() if response.ok else {"error": response.text}
    
    def get_messages(self, limit: int = 10) -> List[Dict[str, Any]]:
        """Get pending messages for this agent."""
        if not self.agent_id:
            return []
            
        response = requests.get(
            f"{self.relay_url}/messages/{self.agent_id}",
            params={"limit": limit},
            timeout=30
        )
        if response.ok:
            return response.json()
        return []
    
    def get_agents_in_city(self, city_name: str) -> List[Dict[str, Any]]:
        """Get all agents in a city."""
        response = requests.get(
            f"{self.relay_url}/cities/{city_name}/agents",
            timeout=30
        )
        if response.ok:
            return response.json()
        return []


class BeaconCrewIntegration:
    """Integrates Beacon with CrewAI for agent coordination."""
    
    def __init__(self, beacon_agent: BeaconAgent):
        self.beacon = beacon_agent
        
    def broadcast_task(
        self,
        task: str,
        available_agents: List[str]
    ) -> Dict[str, Any]:
        """Broadcast a task to available agents.
        
        Args:
            task: Task description
            available_agents: List of agent IDs to notify
        """
        results = {}
        for agent_id in available_agents:
            result = self.beacon.send_message(
                to=agent_id,
                content=f"New task available: {task}",
                message_type="broadcast"
            )
            results[agent_id] = result
        return results
    
    def coordinate_research(
        self,
        query: str,
        coordinator_agent: str
    ) -> str:
        """Coordinate a research task across agents via Beacon.
        
        Args:
            query: Research query
            coordinator_agent: Agent ID of coordinator
        """
        # Send task to coordinator
        message = self.beacon.send_message(
            to=coordinator_agent,
            content=f"COORDINATE: {query}",
            message_type="direct"
        )
        
        # Get response
        messages = self.beacon.get_messages(limit=5)
        
        # Compile results
        results = [msg.get("content", "") for msg in messages]
        return "\n\n".join(results)


# Example integration with CrewAI
def create_beacon_crew_integration() -> BeaconCrewIntegration:
    """Create a Beacon integration for CrewAI."""
    beacon = BeaconAgent(
        name="rustchain-crew-agent",
        pubkey=os.environ.get("BEACON_PUBKEY", "your_pubkey_here")
    )
    return BeaconCrewIntegration(beacon)


if __name__ == "__main__":
    # Example usage
    beacon = BeaconAgent(
        name="demo-agent",
        pubkey="demo_pubkey_123"
    )
    
    print("=== Beacon Agent Demo ===")
    print(f"Agent: {beacon.name}")
    print(f"Public Key: {beacon.pubkey}")
    print(f"Relay URL: {beacon.relay_url}")
    print("\nNote: Register with Beacon network to get agent_id")
