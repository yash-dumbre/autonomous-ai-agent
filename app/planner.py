from app.llm import llm
from app.prompts import PLANNER_PROMPT


class Planner:

    def create_plan(self, user_request: str):

        prompt = PLANNER_PROMPT.format(
            request=user_request
        )

        response = llm.invoke(prompt)

        tasks = []

        for line in response.split("\n"):

            line = line.strip()

            if not line:
                continue

            # Remove numbering like:
            # 1.
            # 2)
            # - Task

            line = line.lstrip("0123456789.-) ")

            if line:
                tasks.append(line)

        return tasks