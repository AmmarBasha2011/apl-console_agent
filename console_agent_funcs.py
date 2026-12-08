"""مولّد تلقائياً — مكتبة console_agent لـ APL.

مكتبة console_agent للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية console_agent، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CONSOLE_AGENT_FUNCS = {
    "كونسول_اجينت_أنواع_اجينت_إعداد": "console_agent.types.AgentConfig",
    "كونسول_اجينت_أنواع_اجينت_استدعاء_خيارات": "console_agent.types.AgentCallOptions",
    "كونسول_اجينت_أنواع_اجينت_اوتبوت_ستشيما": "console_agent.types.AgentOutputSchema",
    "كونسول_اجينت_أنواع_اجينت_ميتاداتا": "console_agent.types.AgentMetadata",
    "كونسول_اجينت_أنواع_اجينت_نتيجة": "console_agent.types.AgentResult",
    "كونسول_اجينت_أنواع_بودجيت_إعداد": "console_agent.types.BudgetConfig",
    "كونسول_اجينت_أنواع_بيرسونا_ديفينيتيون": "console_agent.types.PersonaDefinition",
    "كونسول_اجينت_أنواع_تول_إعداد": "console_agent.types.ToolConfig",
    "كونسول_اجينت_أنواع_تول_استدعاء": "console_agent.types.ToolCall",
    "كونسول_اجينت_أنواع_ثينكينج_إعداد": "console_agent.types.ThinkingConfig",
    "كونسول_اجينت_أنواع_جوجل_سيرتش_إعداد": "console_agent.types.GoogleSearchConfig",
    "كونسول_اجينت_أنواع_ريسبونس_فورمات": "console_agent.types.ResponseFormat",
    "كونسول_اجينت_أنواع_سافيتي_سيتينج": "console_agent.types.SafetySetting",
    "كونسول_اجينت_أنواع_هارم_بلوك_ثريشولد": "console_agent.types.HarmBlockThreshold",
    "كونسول_اجينت_أنواع_هارم_كاتيجوري": "console_agent.types.HarmCategory",
    "كونسول_اجينت_بروفيديرس_جوجل_استدعاء_جوجل": "console_agent.providers.google.call_google",
    "كونسول_اجينت_بيرسوناس_جلب_بيرسونا": "console_agent.personas.get_persona",
    "كونسول_اجينت_بيرسوناس_ديتيكت_بيرسونا": "console_agent.personas.detect_persona",
    "كونسول_اجينت_تولس_ملف_اناليسيس_بريبار_ملف_كونتينت": "console_agent.tools.file_analysis.prepare_file_content",
    "كونسول_اجينت_تولس_ملف_اناليسيس_ديتيكت_ميم_نوع": "console_agent.tools.file_analysis.detect_mime_type",
    "كونسول_اجينت_كور_جلب_إعداد": "console_agent.core.get_config",
    "كونسول_اجينت_كور_حدّث_إعداد": "console_agent.core.update_config",
    "كونسول_اجينت_كور_يكسيكوت_اجينت": "console_agent.core.execute_agent",
    "كونسول_اجينت_وتيلس_بودجيت_بودجيت_إحصاءات": "console_agent.utils.budget.BudgetStats",
    "كونسول_اجينت_وتيلس_بودجيت_بودجيت_تراكير": "console_agent.utils.budget.BudgetTracker",
    "كونسول_اجينت_وتيلس_بودجيت_بودجيت_تراكير_جلب_إحصاءات": "console_agent.utils.budget.BudgetTracker.get_stats",
    "كونسول_اجينت_وتيلس_بودجيت_بودجيت_تراكير_ريسيت": "console_agent.utils.budget.BudgetTracker.reset",
    "كونسول_اجينت_وتيلس_بودجيت_بودجيت_تراكير_ريكورد_وساج": "console_agent.utils.budget.BudgetTracker.record_usage",
    "كونسول_اجينت_وتيلس_بودجيت_بودجيت_تراكير_كان_ماك_استدعاء": "console_agent.utils.budget.BudgetTracker.can_make_call",
    "كونسول_اجينت_وتيلس_بودجيت_بودجيت_تشيك_نتيجة": "console_agent.utils.budget.BudgetCheckResult",
    "كونسول_اجينت_وتيلس_فورمات_إيقاف_سبينير": "console_agent.utils.format.stop_spinner",
    "كونسول_اجينت_وتيلس_فورمات_بدء_سبينير": "console_agent.utils.format.start_spinner",
    "كونسول_اجينت_وتيلس_فورمات_سبينير_هاندل": "console_agent.utils.format.SpinnerHandle",
    "كونسول_اجينت_وتيلس_فورمات_سبينير_هاندل_إيقاف": "console_agent.utils.format.SpinnerHandle.stop",
    "كونسول_اجينت_وتيلس_فورمات_سجل_ديبوج": "console_agent.utils.format.log_debug",
    "كونسول_اجينت_وتيلس_فورمات_ضبط_سجل_ليفيل": "console_agent.utils.format.set_log_level",
    "كونسول_اجينت_وتيلس_فورمات_فورمات_بودجيت_وارنينج": "console_agent.utils.format.format_budget_warning",
    "كونسول_اجينت_وتيلس_فورمات_فورمات_خطأ": "console_agent.utils.format.format_error",
    "كونسول_اجينت_وتيلس_فورمات_فورمات_دري_شغّل": "console_agent.utils.format.format_dry_run",
    "كونسول_اجينت_وتيلس_فورمات_فورمات_معدل_حد_وارنينج": "console_agent.utils.format.format_rate_limit_warning",
    "كونسول_اجينت_وتيلس_فورمات_فورمات_نتيجة": "console_agent.utils.format.format_result",
    "كونسول_اجينت_وتيلس_معدل_حد_معدل_ليميتير": "console_agent.utils.rate_limit.RateLimiter",
    "كونسول_اجينت_وتيلس_معدل_حد_معدل_ليميتير_تري_استهلك": "console_agent.utils.rate_limit.RateLimiter.try_consume",
    "كونسول_اجينت_وتيلس_معدل_حد_معدل_ليميتير_ريسيت": "console_agent.utils.rate_limit.RateLimiter.reset",
    "كونسول_اجينت_وتيلس_معدل_حد_معدل_ليميتير_ريمينينج": "console_agent.utils.rate_limit.RateLimiter.remaining",
    "كونسول_اجينت_ينيت": "console_agent.init",
}

CONSOLE_AGENT_CONSTS = {
    "كونسول_اجينت_أنواع_هارم_بلوك_ثريشولد_BLOCK_LOW_AND_ABOVE": "console_agent.types.HarmBlockThreshold.BLOCK_LOW_AND_ABOVE",
    "كونسول_اجينت_أنواع_هارم_بلوك_ثريشولد_BLOCK_NONE": "console_agent.types.HarmBlockThreshold.BLOCK_NONE",
    "كونسول_اجينت_أنواع_هارم_بلوك_ثريشولد_BLOCK_ONLY_HIGH": "console_agent.types.HarmBlockThreshold.BLOCK_ONLY_HIGH",
    "كونسول_اجينت_أنواع_هارم_بلوك_ثريشولد_BLOCK_ميديوم_AND_ABOVE": "console_agent.types.HarmBlockThreshold.BLOCK_MEDIUM_AND_ABOVE",
    "كونسول_اجينت_أنواع_هارم_كاتيجوري_HATE_سبيتش": "console_agent.types.HarmCategory.HATE_SPEECH",
    "كونسول_اجينت_أنواع_هارم_كاتيجوري_دانجيراوس_كونتينت": "console_agent.types.HarmCategory.DANGEROUS_CONTENT",
    "كونسول_اجينت_أنواع_هارم_كاتيجوري_سيكسوالي_يكسبليسيت": "console_agent.types.HarmCategory.SEXUALLY_EXPLICIT",
    "كونسول_اجينت_أنواع_هارم_كاتيجوري_هاراسمينت": "console_agent.types.HarmCategory.HARASSMENT",
    "كونسول_اجينت_تولس_سيرتش_جوجل_سيرتش_TOOL": "console_agent.tools.search.GOOGLE_SEARCH_TOOL",
    "كونسول_اجينت_تولس_كود_يكسيكوتيون_CODE_يكسيكوتيون_TOOL": "console_agent.tools.code_execution.CODE_EXECUTION_TOOL",
}

IMPORT_MODULES = ['console_agent', 'console_agent.core', 'console_agent.personas', 'console_agent.providers.google', 'console_agent.tools.code_execution', 'console_agent.tools.file_analysis', 'console_agent.tools.search', 'console_agent.types', 'console_agent.utils.anonymize', 'console_agent.utils.budget', 'console_agent.utils.format', 'console_agent.utils.rate_limit']
IMPORT_CHECK = r"(?<![\w.])(?:console_agent)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CONSOLE_AGENT_HELP = [
    "# console_agent - مكتبة console_agent للغة APL",
]

_CONSOLE_AGENT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _console_agent_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CONSOLE_AGENT_CONSTS:
        return CONSOLE_AGENT_CONSTS[word]
    if word in CONSOLE_AGENT_FUNCS:
        return CONSOLE_AGENT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CONSOLE_AGENT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CONSOLE_AGENT_TOKEN.sub(_console_agent_replace, text)
