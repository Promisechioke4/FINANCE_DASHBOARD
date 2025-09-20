import reflex as rx
import requests

API_BASE = "http://127.0.0.1:8000/api"  # change if backend is deployed


class FinanceState(rx.State):
    goals: list[dict] = []
    transactions: list[dict] = []

    async def fetch_goals(self):
        try:
            resp = requests.get(f"{API_BASE}/goals/")
            if resp.status_code == 200:
                self.goals = resp.json()
        except Exception as e:
            print("Error fetching goals:", e)

    async def fetch_transactions(self):
        try:
            resp = requests.get(f"{API_BASE}/transactions/")
            if resp.status_code == 200:
                self.transactions = resp.json()
        except Exception as e:
            print("Error fetching transactions:", e)
