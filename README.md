# مكتبة console_agent للغة APL

مكتبة console_agent للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `console_agent`.

## التثبيت

```
عمار مكتبة تحميل console_agent
```

أو من داخل مشروعك:

```apl
استورد console_agent
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `console_agent`، فلازم تكون متسطبة:

```
pip install console-agent
```

## الكلمات اللي بتضيفها

**56 عنصراً عربياً** (الدوال: 46، الثوابت: 10).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كونسول_اجينت_أنواع_اجينت_إعداد` | `console_agent.types.AgentConfig` | دالة |
| `كونسول_اجينت_أنواع_اجينت_استدعاء_خيارات` | `console_agent.types.AgentCallOptions` | دالة |
| `كونسول_اجينت_أنواع_اجينت_اوتبوت_ستشيما` | `console_agent.types.AgentOutputSchema` | دالة |
| `كونسول_اجينت_أنواع_اجينت_ميتاداتا` | `console_agent.types.AgentMetadata` | دالة |
| `كونسول_اجينت_أنواع_اجينت_نتيجة` | `console_agent.types.AgentResult` | دالة |
| `كونسول_اجينت_أنواع_بودجيت_إعداد` | `console_agent.types.BudgetConfig` | دالة |
| `كونسول_اجينت_أنواع_بيرسونا_ديفينيتيون` | `console_agent.types.PersonaDefinition` | دالة |
| `كونسول_اجينت_أنواع_تول_إعداد` | `console_agent.types.ToolConfig` | دالة |
| `كونسول_اجينت_أنواع_تول_استدعاء` | `console_agent.types.ToolCall` | دالة |
| `كونسول_اجينت_أنواع_ثينكينج_إعداد` | `console_agent.types.ThinkingConfig` | دالة |
| `كونسول_اجينت_أنواع_جوجل_سيرتش_إعداد` | `console_agent.types.GoogleSearchConfig` | دالة |
| `كونسول_اجينت_أنواع_ريسبونس_فورمات` | `console_agent.types.ResponseFormat` | دالة |
| `كونسول_اجينت_أنواع_سافيتي_سيتينج` | `console_agent.types.SafetySetting` | دالة |
| `كونسول_اجينت_أنواع_هارم_بلوك_ثريشولد` | `console_agent.types.HarmBlockThreshold` | دالة |
| `كونسول_اجينت_أنواع_هارم_كاتيجوري` | `console_agent.types.HarmCategory` | دالة |
| `كونسول_اجينت_بروفيديرس_جوجل_استدعاء_جوجل` | `console_agent.providers.google.call_google` | دالة |
| `كونسول_اجينت_بيرسوناس_جلب_بيرسونا` | `console_agent.personas.get_persona` | دالة |
| `كونسول_اجينت_بيرسوناس_ديتيكت_بيرسونا` | `console_agent.personas.detect_persona` | دالة |
| `كونسول_اجينت_تولس_ملف_اناليسيس_بريبار_ملف_كونتينت` | `console_agent.tools.file_analysis.prepare_file_content` | دالة |
| `كونسول_اجينت_تولس_ملف_اناليسيس_ديتيكت_ميم_نوع` | `console_agent.tools.file_analysis.detect_mime_type` | دالة |
| `كونسول_اجينت_كور_جلب_إعداد` | `console_agent.core.get_config` | دالة |
| `كونسول_اجينت_كور_حدّث_إعداد` | `console_agent.core.update_config` | دالة |
| `كونسول_اجينت_كور_يكسيكوت_اجينت` | `console_agent.core.execute_agent` | دالة |
| `كونسول_اجينت_وتيلس_بودجيت_بودجيت_إحصاءات` | `console_agent.utils.budget.BudgetStats` | دالة |
| `كونسول_اجينت_وتيلس_بودجيت_بودجيت_تراكير` | `console_agent.utils.budget.BudgetTracker` | دالة |
| `كونسول_اجينت_وتيلس_بودجيت_بودجيت_تراكير_جلب_إحصاءات` | `console_agent.utils.budget.BudgetTracker.get_stats` | دالة |
| `كونسول_اجينت_وتيلس_بودجيت_بودجيت_تراكير_ريسيت` | `console_agent.utils.budget.BudgetTracker.reset` | دالة |
| `كونسول_اجينت_وتيلس_بودجيت_بودجيت_تراكير_ريكورد_وساج` | `console_agent.utils.budget.BudgetTracker.record_usage` | دالة |
| `كونسول_اجينت_وتيلس_بودجيت_بودجيت_تراكير_كان_ماك_استدعاء` | `console_agent.utils.budget.BudgetTracker.can_make_call` | دالة |
| `كونسول_اجينت_وتيلس_بودجيت_بودجيت_تشيك_نتيجة` | `console_agent.utils.budget.BudgetCheckResult` | دالة |
| `كونسول_اجينت_وتيلس_فورمات_إيقاف_سبينير` | `console_agent.utils.format.stop_spinner` | دالة |
| `كونسول_اجينت_وتيلس_فورمات_بدء_سبينير` | `console_agent.utils.format.start_spinner` | دالة |
| `كونسول_اجينت_وتيلس_فورمات_سبينير_هاندل` | `console_agent.utils.format.SpinnerHandle` | دالة |
| `كونسول_اجينت_وتيلس_فورمات_سبينير_هاندل_إيقاف` | `console_agent.utils.format.SpinnerHandle.stop` | دالة |
| `كونسول_اجينت_وتيلس_فورمات_سجل_ديبوج` | `console_agent.utils.format.log_debug` | دالة |
| `كونسول_اجينت_وتيلس_فورمات_ضبط_سجل_ليفيل` | `console_agent.utils.format.set_log_level` | دالة |
| `كونسول_اجينت_وتيلس_فورمات_فورمات_بودجيت_وارنينج` | `console_agent.utils.format.format_budget_warning` | دالة |
| `كونسول_اجينت_وتيلس_فورمات_فورمات_خطأ` | `console_agent.utils.format.format_error` | دالة |
| `كونسول_اجينت_وتيلس_فورمات_فورمات_دري_شغّل` | `console_agent.utils.format.format_dry_run` | دالة |
| `كونسول_اجينت_وتيلس_فورمات_فورمات_معدل_حد_وارنينج` | `console_agent.utils.format.format_rate_limit_warning` | دالة |
| `كونسول_اجينت_وتيلس_فورمات_فورمات_نتيجة` | `console_agent.utils.format.format_result` | دالة |
| `كونسول_اجينت_وتيلس_معدل_حد_معدل_ليميتير` | `console_agent.utils.rate_limit.RateLimiter` | دالة |
| `كونسول_اجينت_وتيلس_معدل_حد_معدل_ليميتير_تري_استهلك` | `console_agent.utils.rate_limit.RateLimiter.try_consume` | دالة |
| `كونسول_اجينت_وتيلس_معدل_حد_معدل_ليميتير_ريسيت` | `console_agent.utils.rate_limit.RateLimiter.reset` | دالة |
| `كونسول_اجينت_وتيلس_معدل_حد_معدل_ليميتير_ريمينينج` | `console_agent.utils.rate_limit.RateLimiter.remaining` | دالة |
| `كونسول_اجينت_ينيت` | `console_agent.init` | دالة |
| `كونسول_اجينت_أنواع_هارم_بلوك_ثريشولد_BLOCK_LOW_AND_ABOVE` | `console_agent.types.HarmBlockThreshold.BLOCK_LOW_AND_ABOVE` | ثابت |
| `كونسول_اجينت_أنواع_هارم_بلوك_ثريشولد_BLOCK_NONE` | `console_agent.types.HarmBlockThreshold.BLOCK_NONE` | ثابت |
| `كونسول_اجينت_أنواع_هارم_بلوك_ثريشولد_BLOCK_ONLY_HIGH` | `console_agent.types.HarmBlockThreshold.BLOCK_ONLY_HIGH` | ثابت |
| `كونسول_اجينت_أنواع_هارم_بلوك_ثريشولد_BLOCK_ميديوم_AND_ABOVE` | `console_agent.types.HarmBlockThreshold.BLOCK_MEDIUM_AND_ABOVE` | ثابت |
| `كونسول_اجينت_أنواع_هارم_كاتيجوري_HATE_سبيتش` | `console_agent.types.HarmCategory.HATE_SPEECH` | ثابت |
| `كونسول_اجينت_أنواع_هارم_كاتيجوري_دانجيراوس_كونتينت` | `console_agent.types.HarmCategory.DANGEROUS_CONTENT` | ثابت |
| `كونسول_اجينت_أنواع_هارم_كاتيجوري_سيكسوالي_يكسبليسيت` | `console_agent.types.HarmCategory.SEXUALLY_EXPLICIT` | ثابت |
| `كونسول_اجينت_أنواع_هارم_كاتيجوري_هاراسمينت` | `console_agent.types.HarmCategory.HARASSMENT` | ثابت |
| `كونسول_اجينت_تولس_سيرتش_جوجل_سيرتش_TOOL` | `console_agent.tools.search.GOOGLE_SEARCH_TOOL` | ثابت |
| `كونسول_اجينت_تولس_كود_يكسيكوتيون_CODE_يكسيكوتيون_TOOL` | `console_agent.tools.code_execution.CODE_EXECUTION_TOOL` | ثابت |
