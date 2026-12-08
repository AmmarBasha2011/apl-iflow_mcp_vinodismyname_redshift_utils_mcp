"""مولّد تلقائياً — مكتبة iflow_mcp_vinodismyname_redshift_utils_mcp لـ APL.

مكتبة redshift_utils_mcp للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية redshift_utils_mcp، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

IFLOW_MCP_VINODISMYNAME_REDSHIFT_UTILS_MCP_FUNCS = {
    "ريدشيفت_وتيلس_مكب_فورماتينج_وتيلس_فورمات_نتيجة": "redshift_utils_mcp.formatting_utils.format_result",
    "ريدشيفت_وتيلس_مكب_وتيلس_بيانات_ابي_بيانات_ابي_إعداد": "redshift_utils_mcp.utils.data_api.DataApiConfig",
    "ريدشيفت_وتيلس_مكب_وتيلس_بيانات_ابي_بيانات_ابي_إعداد_خطأ": "redshift_utils_mcp.utils.data_api.DataApiConfigError",
    "ريدشيفت_وتيلس_مكب_وتيلس_بيانات_ابي_بيانات_ابي_خطأ": "redshift_utils_mcp.utils.data_api.DataApiError",
    "ريدشيفت_وتيلس_مكب_وتيلس_بيانات_ابي_بيانات_ابي_مهلة_خطأ": "redshift_utils_mcp.utils.data_api.DataApiTimeoutError",
    "ريدشيفت_وتيلس_مكب_وتيلس_بيانات_ابي_جلب_بيانات_ابي_إعداد": "redshift_utils_mcp.utils.data_api.get_data_api_config",
    "ريدشيفت_وتيلس_مكب_وتيلس_بيانات_ابي_سقل_يكسيكوتيون_خطأ": "redshift_utils_mcp.utils.data_api.SqlExecutionError",
    "ريدشيفت_وتيلس_مكب_وتيلس_بيانات_ابي_يكسيكوت_سقل": "redshift_utils_mcp.utils.data_api.execute_sql",
    "ريدشيفت_وتيلس_مكب_وتيلس_سقل_لودير_حمّل_سقل": "redshift_utils_mcp.utils.sql_loader.load_sql",
    "ريدشيفت_وتيلس_مكب_وتيلس_سقل_لودير_سقل_سكريبت_نوت_فاوند_خطأ": "redshift_utils_mcp.utils.sql_loader.SqlScriptNotFoundError",
    "ريدشيفت_وتيلس_مكب_وتيلس_فورماتينج_بارس_مونيتور_وركلود_ريسولتس": "redshift_utils_mcp.utils.formatting.parse_monitor_workload_results",
    "ريدشيفت_وتيلس_مكب_وتيلس_فورماتينج_بارس_هيلث_تشيك_ريسولتس": "redshift_utils_mcp.utils.formatting.parse_health_check_results",
    "ريدشيفت_وتيلس_مكب_وتيلس_فورماتينج_بارسيد_كويري_بيرفورمانك_نتيجة": "redshift_utils_mcp.utils.formatting.ParsedQueryPerformanceResult",
    "ريدشيفت_وتيلس_مكب_وتيلس_فورماتينج_بارسيد_مونيتور_وركلود_نتيجة": "redshift_utils_mcp.utils.formatting.ParsedMonitorWorkloadResult",
    "ريدشيفت_وتيلس_مكب_وتيلس_فورماتينج_بارسيد_هيلث_تشيك_نتيجة": "redshift_utils_mcp.utils.formatting.ParsedHealthCheckResult",
    "ريدشيفت_وتيلس_مكب_وتيلس_فورماتينج_بارسيد_ينسبيكت_تابل_نتيجة": "redshift_utils_mcp.utils.formatting.ParsedInspectTableResult",
    "ريدشيفت_وتيلس_مكب_وتيلس_فورماتينج_تابل_باسيك_معلومات": "redshift_utils_mcp.utils.formatting.TableBasicInfo",
    "ريدشيفت_وتيلس_مكب_وتيلس_فورماتينج_تابل_بيرفورمانك_إحصاءات": "redshift_utils_mcp.utils.formatting.TablePerformanceStats",
    "ريدشيفت_وتيلس_مكب_وتيلس_فورماتينج_كويري_بيرفورمانك_ميتريكس": "redshift_utils_mcp.utils.formatting.QueryPerformanceMetrics",
    "ريدشيفت_وتيلس_مكب_وتيلس_فورماتينج_هيلث_تشيك_عنصر": "redshift_utils_mcp.utils.formatting.HealthCheckItem",
    "ريدشيفت_وتيلس_مكب_وتيلس_فورماتينج_وركلود_تريندس": "redshift_utils_mcp.utils.formatting.WorkloadTrends",
    "ريدشيفت_وتيلس_مكب_وتيلس_فورماتينج_وركلود_سوماري": "redshift_utils_mcp.utils.formatting.WorkloadSummary",
}

IFLOW_MCP_VINODISMYNAME_REDSHIFT_UTILS_MCP_CONSTS = {
    "ريدشيفت_وتيلس_مكب_وتيلس_بيانات_ابي_MAX_POLLS": "redshift_utils_mcp.utils.data_api.MAX_POLLS",
    "ريدشيفت_وتيلس_مكب_وتيلس_بيانات_ابي_POLL_ينتيرفال_S": "redshift_utils_mcp.utils.data_api.POLL_INTERVAL_S",
}

IMPORT_MODULES = ['redshift_utils_mcp', 'redshift_utils_mcp.formatting_utils', 'redshift_utils_mcp.utils.data_api', 'redshift_utils_mcp.utils.formatting', 'redshift_utils_mcp.utils.sql_loader']
IMPORT_CHECK = r"(?<![\w.])(?:redshift_utils_mcp)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

IFLOW_MCP_VINODISMYNAME_REDSHIFT_UTILS_MCP_HELP = [
    "# iflow_mcp_vinodismyname_redshift_utils_mcp - مكتبة redshift_utils_mcp للغة APL",
]

_IFLOW_MCP_VINODISMYNAME_REDSHIFT_UTILS_MCP_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _iflow_mcp_vinodismyname_redshift_utils_mcp_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in IFLOW_MCP_VINODISMYNAME_REDSHIFT_UTILS_MCP_CONSTS:
        return IFLOW_MCP_VINODISMYNAME_REDSHIFT_UTILS_MCP_CONSTS[word]
    if word in IFLOW_MCP_VINODISMYNAME_REDSHIFT_UTILS_MCP_FUNCS:
        return IFLOW_MCP_VINODISMYNAME_REDSHIFT_UTILS_MCP_FUNCS[word] + (open_paren or "")
    return match.group(0)


def IFLOW_MCP_VINODISMYNAME_REDSHIFT_UTILS_MCP_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _IFLOW_MCP_VINODISMYNAME_REDSHIFT_UTILS_MCP_TOKEN.sub(_iflow_mcp_vinodismyname_redshift_utils_mcp_replace, text)
