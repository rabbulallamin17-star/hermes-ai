class Agent:
    def __init__(self, name, role):
        self.name = name
        self.role = role
        self.status = "ready"

    def run(self, task):
        return {
            "agent": self.name,
            "task": task,
            "status": "completed"
        }


main_agent = Agent("Hermes Main Agent", "Manager")
research_agent = Agent("Research Agent", "Research")
worker_agent = Agent("Worker Agent", "Execution")

AGENTS = [
    main_agent,
    research_agent,
    worker_agent
]


def get_agents():
    return [
        {
            "name": agent.name,
            "role": agent.role,
            "status": agent.status
        }
        for agent in AGENTS
    ]
