from abc import ABC, abstractmethod


class Adapter(ABC):
    """Generic interface for AI engine adapters."""

    @abstractmethod
    def prepare(self):
        pass

    @abstractmethod
    def execute(self):
        pass

    @abstractmethod
    def status(self):
        pass

    @abstractmethod
    def cancel(self):
        pass

    @abstractmethod
    def collect_outputs(self):
        pass

    @abstractmethod
    def create_run_record(self):
        pass
