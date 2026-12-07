"""مولّد تلقائياً — مكتبة beeflow_ai_toolkit لـ APL.

مكتبة beeflow_ai للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية beeflow_ai، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BEEFLOW_AI_TOOLKIT_FUNCS = {
    "بيفلو_ي_برومبت_بويلدير_بوكير_فيدباك_برومبت_بويلدير_بوكير_إحصاءات": "beeflow_ai.prompt_builder.poker_feedback_prompt_builder.PokerStats",
    "بيفلو_ي_برومبت_بويلدير_بوكير_فيدباك_برومبت_بويلدير_بوكير_فيدباك_برومبت_بويلدير": "beeflow_ai.prompt_builder.poker_feedback_prompt_builder.PokerFeedbackPromptBuilder",
    "بيفلو_ي_برومبت_بويلدير_بوكير_فيدباك_برومبت_بويلدير_بوكير_فيدباك_برومبت_بويلدير_بويلد": "beeflow_ai.prompt_builder.poker_feedback_prompt_builder.PokerFeedbackPromptBuilder.build",
    "بيفلو_ي_جسون_ستشيما_فاليداتور_جسون_ستشيما_فاليداتور": "beeflow_ai.json_schema_validator.JsonSchemaValidator",
    "بيفلو_ي_جسون_ستشيما_فاليداتور_جسون_ستشيما_فاليداتور_فاليدات": "beeflow_ai.json_schema_validator.JsonSchemaValidator.validate",
    "بيفلو_ي_جسون_ستشيما_فاليداتور_ستشيما_فاليداتور_لودير": "beeflow_ai.json_schema_validator.SchemaValidatorLoader",
    "بيفلو_ي_جينيراتور_بوكير_فيدباك_جينيراتور_بوكير_فيدباك_جينيراتور": "beeflow_ai.generator.poker_feedback_generator.PokerFeedbackGenerator",
    "بيفلو_ي_جينيراتور_بوكير_فيدباك_جينيراتور_بوكير_فيدباك_جينيراتور_جينيرات": "beeflow_ai.generator.poker_feedback_generator.PokerFeedbackGenerator.generate",
    "بيفلو_ي_لودير_حمّل_ستشيما": "beeflow_ai.loader.load_schema",
    "بيفلو_ي_وبيني_تشات_كومبليتيتيون_كلينت_أساس_كونتينت_جينيراتور": "beeflow_ai.openai_chat_completition_client.BaseContentGenerator",
    "بيفلو_ي_وبيني_تشات_كومبليتيتيون_كلينت_أساس_كونتينت_جينيراتور_جينيرات": "beeflow_ai.openai_chat_completition_client.BaseContentGenerator.generate",
    "بيفلو_ي_وبيني_تشات_كومبليتيتيون_كلينت_افتح_AI_تشات_كومبليتيون_كلينت": "beeflow_ai.openai_chat_completition_client.OpenAIChatCompletionClient",
    "بيفلو_ي_وبيني_تشات_كومبليتيتيون_كلينت_افتح_AI_تشات_كومبليتيون_كلينت_إنشاء": "beeflow_ai.openai_chat_completition_client.OpenAIChatCompletionClient.create",
    "بيفلو_ي_وبيني_تشات_كومبليتيتيون_كلينت_برومبت_بويلدير": "beeflow_ai.openai_chat_completition_client.PromptBuilder",
    "بيفلو_ي_وبيني_تشات_كومبليتيتيون_كلينت_برومبت_بويلدير_بويلد": "beeflow_ai.openai_chat_completition_client.PromptBuilder.build",
    "بيفلو_ي_وبيني_تشات_كومبليتيتيون_كلينت_تشات_كومبليتيون_كلينت": "beeflow_ai.openai_chat_completition_client.ChatCompletionClient",
    "بيفلو_ي_وبيني_تشات_كومبليتيتيون_كلينت_تشات_كومبليتيون_كلينت_إنشاء": "beeflow_ai.openai_chat_completition_client.ChatCompletionClient.create",
    "بيفلو_ي_وبيني_تشات_كومبليتيتيون_كلينت_تشات_كومبليتيونس_إنشاء": "beeflow_ai.openai_chat_completition_client.ChatCompletionsCreate",
    "بيفلو_ي_وبيني_تشات_كومبليتيتيون_كلينت_ريجيستير_كونتينت_جينيراتور": "beeflow_ai.openai_chat_completition_client.register_content_generator",
    "بيفلو_ي_وبيني_تشات_كومبليتيتيون_كلينت_كونتينت_جينيراتور_ريجيستري": "beeflow_ai.openai_chat_completition_client.ContentGeneratorRegistry",
    "بيفلو_ي_وبيني_تشات_كومبليتيتيون_كلينت_كونتينت_جينيراتور_ريجيستري_افيلابل_موديلس": "beeflow_ai.openai_chat_completition_client.ContentGeneratorRegistry.available_models",
    "بيفلو_ي_وبيني_تشات_كومبليتيتيون_كلينت_كونتينت_جينيراتور_ريجيستري_امسح": "beeflow_ai.openai_chat_completition_client.ContentGeneratorRegistry.clear",
    "بيفلو_ي_وبيني_تشات_كومبليتيتيون_كلينت_كونتينت_جينيراتور_ريجيستري_جلب": "beeflow_ai.openai_chat_completition_client.ContentGeneratorRegistry.get",
    "بيفلو_ي_وبيني_تشات_كومبليتيتيون_كلينت_كونتينت_جينيراتور_ريجيستري_ريجيستير": "beeflow_ai.openai_chat_completition_client.ContentGeneratorRegistry.register",
}

BEEFLOW_AI_TOOLKIT_CONSTS = {
}

IMPORT_MODULES = ['beeflow_ai', 'beeflow_ai.generator.poker_feedback_generator', 'beeflow_ai.json_schema_validator', 'beeflow_ai.loader', 'beeflow_ai.openai_chat_completition_client', 'beeflow_ai.prompt_builder.poker_feedback_prompt_builder']
IMPORT_CHECK = r"(?<![\w.])(?:beeflow_ai)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BEEFLOW_AI_TOOLKIT_HELP = [
    "# beeflow_ai_toolkit - مكتبة beeflow_ai للغة APL",
]

_BEEFLOW_AI_TOOLKIT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _beeflow_ai_toolkit_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BEEFLOW_AI_TOOLKIT_CONSTS:
        return BEEFLOW_AI_TOOLKIT_CONSTS[word]
    if word in BEEFLOW_AI_TOOLKIT_FUNCS:
        return BEEFLOW_AI_TOOLKIT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BEEFLOW_AI_TOOLKIT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BEEFLOW_AI_TOOLKIT_TOKEN.sub(_beeflow_ai_toolkit_replace, text)
