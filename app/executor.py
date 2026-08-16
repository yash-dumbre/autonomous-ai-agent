from app.llm import llm


class Executor:

    def execute(self, user_request: str, plan: list[str]):

        execution_plan = "\n".join(
            [f"- {task}" for task in plan]
        )

        prompt = f"""
You are an autonomous AI Agent.

User Request:
{user_request}

Execution Plan:
{execution_plan}

Your task is to execute the entire plan and generate ONE professional business document.

Requirements:

Use the execution plan as guidance.

Include:

# Title

# Executive Summary

# Objectives

# Scope

# Key Features

# Implementation Plan

# Timeline

# Budget Estimate

# Risks

# Conclusion

Use realistic mock data where needed.

Write professionally.

Return ONLY the document.
"""

        document = llm.invoke(prompt)

        return document.strip()