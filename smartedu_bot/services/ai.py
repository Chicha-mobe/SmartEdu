from openai import OpenAI

client = OpenAI(api_key="PASTE_OPENAI_API_KEY")

def solve_task(text: str, task_number: str) -> str:
    prompt = f"""
Ты школьный учебный помощник.
Дай КРАТКОЕ решение задания {task_number}.
Стиль строго школьный, без воды.
Если есть шаги — перечисли их.

Текст учебника:
{text}
"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.3
    )

    return response.choices[0].message.content.strip()

def make_conspect(text: str, topic: str) -> str:
    prompt = f"""
Ты школьный учебный помощник.
Составь СРЕДНИЙ по объёму конспект по теме: {topic}.
Стиль строго школьный.
Структура:
- краткое вступление
- основные понятия
- ключевые факты
Без воды.

Текст учебника:
{text}
"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.3
    )

    return response.choices[0].message.content.strip()
