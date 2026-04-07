import json
import random

class EmailTriageEnv:
    def __init__(self):
        with open("examples/sample_emails.json") as f:
            self.emails = json.load(f)
    
    def reset(self):
        email = random.choice(self.emails)
        return email["email"]
    
    def step(self, action):
        correct = self.emails[0]["label"]  # Simple version
        reward = 1.00 if action == correct else 0.00
        return reward