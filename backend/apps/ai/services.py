import json
import os
from groq import Groq
from .tools import get_student_grades, search_student_by_name

MODEL_NAME = os.getenv("AI_MODEL")

TOOLS_SCHEMA = [
    {
        "type": "function",
        "function": {
            "name": "get_student_grades",
            "description": "Busca o nome e todas as notas de um aluno pelo ID.",
            "parameters": {
                "type": "object",
                "properties": {
                    "student_id": {
                        "type": "integer",
                        "description": "ID numérico do aluno no banco de dados.",
                    }
                },
                "required": ["student_id"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "search_student_by_name",
            "description": "Busca alunos pelo nome (ou parte dele) e retorna ID, nome completo e matrícula.",
            "parameters": {
                "type": "object",
                "properties": {
                    "name": {
                        "type": "string",
                        "description": "Nome ou parte do nome do aluno.",
                    }
                },
                "required": ["name"],
            },
        },
    },
]

AVAILABLE_TOOLS = {
    "get_student_grades": get_student_grades,
    "search_student_by_name": search_student_by_name,
}


def get_groq_client() -> Groq:
    api_key = os.getenv("AI_API_KEY")
    if not api_key:
        raise RuntimeError("AI_API_KEY não configurada no ambiente.")
    return Groq(api_key=api_key)


def run_sge_agent(user_message: str) -> str:
    client = get_groq_client()

    messages = [
        {
            "role": "system",
            "content": (
                "Você é o assistente pedagógico do SGE (Sistema de Gestão Escolar). "
                "Use as ferramentas disponíveis sempre que precisar consultar dados reais "
                "do banco antes de responder. Se o usuário citar apenas o nome do aluno, "
                "busque o ID primeiro com search_student_by_name. Responda em português."
            ),
        },
        {"role": "user", "content": user_message},
    ]

    # o groq irá decidir se responde direto ou se pede uma tool e tentará 4 vezes
    for _ in range(4):
        response = client.chat.completions.create(
            model=MODEL_NAME,
            messages=messages,
            tools=TOOLS_SCHEMA,
            tool_choice="auto",
            timeout=20,
        )
        assistant_message = response.choices[0].message

        if not assistant_message.tool_calls:
            return assistant_message.content

        messages.append(assistant_message)

        for tool_call in assistant_message.tool_calls:
            fn_name = tool_call.function.name
            fn_args = json.loads(tool_call.function.arguments)

            tool_fn = AVAILABLE_TOOLS.get(fn_name)
            result = (
                tool_fn(**fn_args) if tool_fn else {"error": "Ferramenta desconhecida."}
            )

            messages.append(
                {
                    "role": "tool",
                    "tool_call_id": tool_call.id,
                    "name": fn_name,
                    "content": json.dumps(result, ensure_ascii=False),
                }
            )

    return "Não consegui concluir a análise dentro do limite de etapas."
