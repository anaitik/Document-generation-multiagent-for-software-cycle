from abc import ABC, abstractmethod
from typing import Dict, Any
from utils.nova_client import NovaClient


class BaseAgent(ABC):
    def __init__(self, name: str, system_prompt: str):
        self.name = name
        self.system_prompt = system_prompt
        self.nova = NovaClient()

    def think_and_act(self, context: Dict[str, Any]) -> Dict[str, Any]:
        """
        Core Nova Act loop:
        1. Observe context
        2. Reason (LLM call)
        3. Act (Return structured data)
        """
        print(f"[{self.name}] Starting reasoning...")

        messages = self._prepare_messages(context)
        reasoning_output = self.nova.invoke_nova_lite(self.system_prompt, messages)

        return self._parse_output(reasoning_output, context)

    @abstractmethod
    def _prepare_messages(self, context: Dict[str, Any]) -> list:
        pass

    @abstractmethod
    def _parse_output(self, output: str, context: Dict[str, Any]) -> Dict[str, Any]:
        pass
