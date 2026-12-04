from deepeval.models import DeepEvalBaseLLM
from langchain_core.messages import HumanMessage, SystemMessage

from app.ai.llm import get_llm


class GroqEvaluationModel(DeepEvalBaseLLM):
    def __init__(self):
        self.model = get_llm()

    def load_model(self):
        return self.model

    def build_messages(self, prompt, schema):
        return [
            SystemMessage(
                content=(
                    "Return only a valid JSON object matching "
                    "the following JSON schema. Do not include "
                    "markdown or additional explanations.\n\n"
                    + str(schema.model_json_schema())
                )
            ),
            HumanMessage(content=prompt),
        ]

    def generate(self, prompt: str, schema=None):
        model = self.load_model()

        if schema is not None:
            json_model = model.bind(response_format={"type": "json_object"})

            response = json_model.invoke(self.build_messages(prompt, schema))

            return schema.model_validate_json(response.content)

        response = model.invoke(prompt)

        return str(response.content)

    async def a_generate(self, prompt: str, schema=None):
        model = self.load_model()

        if schema is not None:
            json_model = model.bind(response_format={"type": "json_object"})

            response = await json_model.ainvoke(self.build_messages(prompt, schema))

            return schema.model_validate_json(response.content)

        response = await model.ainvoke(prompt)

        return str(response.content)

    def get_model_name(self):
        return "Groq GPT-OSS Evaluation Model"
