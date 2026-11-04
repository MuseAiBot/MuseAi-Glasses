from dataclasses import dataclass

@dataclass
class VoiceJournalGate:
    enabled: bool = False
    tap_confirmed: bool = False

    def may_record(self) -> bool:
        return self.enabled and self.tap_confirmed
