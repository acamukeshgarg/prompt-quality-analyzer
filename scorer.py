def score_prompt(prompt):

    scores = {
        "clarity": 0,
        "context": 0,
        "specificity": 0,
        "structure": 0,
        "constraints": 0,
        "goal_alignment": 0
    }

    p = prompt.lower()

    # Clarity
    word_count = len(prompt.split())

    if word_count > 10:
        scores["clarity"] = 15

    if word_count > 30:
        scores["clarity"] = 20

    # Context
    context_words = [
        "i am",
        "my role",
        "background",
        "working as",
        "context"
    ]

    if any(word in p for word in context_words):
        scores["context"] = 20

    # Specificity
    task_words = [
        "explain",
        "analyze",
        "create",
        "generate",
        "compare",
        "summarize"
    ]

    if any(word in p for word in task_words):
        scores["specificity"] = 20

    # Structure
    if "act as" in p:
        scores["structure"] = 15

    # Constraints
    constraint_words = [
        "table",
        "json",
        "bullet",
        "under",
        "maximum",
        "limit"
    ]

    if any(word in p for word in constraint_words):
        scores["constraints"] = 15

    # Goal Alignment
    goal_words = [
        "goal",
        "objective",
        "prepare",
        "interview",
        "learn"
    ]

    if any(word in p for word in goal_words):
        scores["goal_alignment"] = 10

    total = sum(scores.values())

    return {
        "breakdown": scores,
        "total": total
    }


def get_grade(score):

    if score >= 90:
        return "A+"
    elif score >= 80:
        return "A"
    elif score >= 70:
        return "B"
    elif score >= 60:
        return "C"
    else:
        return "D"