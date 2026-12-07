"""مولّد تلقائياً — مكتبة sqlalchemy_ibmi لـ APL.

مكتبة sqlalchemy_ibmi للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية sqlalchemy_ibmi، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SQLALCHEMY_IBMI_FUNCS = {
    "سقلالتشيمي_يبمي_أساس_DB_2_DDL_كومبيلير": "sqlalchemy_ibmi.base.DB2DDLCompiler",
    "سقلالتشيمي_يبمي_أساس_DB_2_DDL_كومبيلير_جلب_كولومن_سبيسيفيكاتيون": "sqlalchemy_ibmi.base.DB2DDLCompiler.get_column_specification",
    "سقلالتشيمي_يبمي_أساس_DB_2_DDL_كومبيلير_ديفين_كونسترينت_كاسكاديس": "sqlalchemy_ibmi.base.DB2DDLCompiler.define_constraint_cascades",
    "سقلالتشيمي_يبمي_أساس_DB_2_DDL_كومبيلير_فيسيت_أسقط_كونسترينت": "sqlalchemy_ibmi.base.DB2DDLCompiler.visit_drop_constraint",
    "سقلالتشيمي_يبمي_أساس_DB_2_DDL_كومبيلير_فيسيت_إنشاء_فهرس": "sqlalchemy_ibmi.base.DB2DDLCompiler.visit_create_index",
    "سقلالتشيمي_يبمي_أساس_DB_2_كومبيلير": "sqlalchemy_ibmi.base.DB2Compiler",
    "سقلالتشيمي_يبمي_أساس_DB_2_كومبيلير_افتراضي_فروم": "sqlalchemy_ibmi.base.DB2Compiler.default_from",
    "سقلالتشيمي_يبمي_أساس_DB_2_كومبيلير_جلب_كت_بريمبل": "sqlalchemy_ibmi.base.DB2Compiler.get_cte_preamble",
    "سقلالتشيمي_يبمي_أساس_DB_2_كومبيلير_حد_كلاوس": "sqlalchemy_ibmi.base.DB2Compiler.limit_clause",
    "سقلالتشيمي_يبمي_أساس_DB_2_كومبيلير_فور_حدّث_كلاوس": "sqlalchemy_ibmi.base.DB2Compiler.for_update_clause",
    "سقلالتشيمي_يبمي_أساس_DB_2_كومبيلير_فيسيت_بيندبارام": "sqlalchemy_ibmi.base.DB2Compiler.visit_bindparam",
    "سقلالتشيمي_يبمي_أساس_DB_2_كومبيلير_فيسيت_تسلسل": "sqlalchemy_ibmi.base.DB2Compiler.visit_sequence",
    "سقلالتشيمي_يبمي_أساس_DB_2_كومبيلير_فيسيت_رولباك_إلى_سافيبوينت": "sqlalchemy_ibmi.base.DB2Compiler.visit_rollback_to_savepoint",
    "سقلالتشيمي_يبمي_أساس_DB_2_كومبيلير_فيسيت_ريليس_سافيبوينت": "sqlalchemy_ibmi.base.DB2Compiler.visit_release_savepoint",
    "سقلالتشيمي_يبمي_أساس_DB_2_كومبيلير_فيسيت_سافيبوينت": "sqlalchemy_ibmi.base.DB2Compiler.visit_savepoint",
    "سقلالتشيمي_يبمي_أساس_DB_2_كومبيلير_فيسيت_طابق_وب_بيناري": "sqlalchemy_ibmi.base.DB2Compiler.visit_match_op_binary",
    "سقلالتشيمي_يبمي_أساس_DB_2_كومبيلير_فيسيت_فونكتيون": "sqlalchemy_ibmi.base.DB2Compiler.visit_function",
    "سقلالتشيمي_يبمي_أساس_DB_2_كومبيلير_فيسيت_كاست": "sqlalchemy_ibmi.base.DB2Compiler.visit_cast",
    "سقلالتشيمي_يبمي_أساس_DB_2_كومبيلير_فيسيت_مود_بيناري": "sqlalchemy_ibmi.base.DB2Compiler.visit_mod_binary",
    "سقلالتشيمي_يبمي_أساس_DB_2_كومبيلير_فيسيت_نو_فونك": "sqlalchemy_ibmi.base.DB2Compiler.visit_now_func",
    "سقلالتشيمي_يبمي_أساس_DB_2_كومبيلير_فيسيت_نول": "sqlalchemy_ibmi.base.DB2Compiler.visit_null",
    "سقلالتشيمي_يبمي_أساس_DB_2_كومبيلير_فيسيت_وفير": "sqlalchemy_ibmi.base.DB2Compiler.visit_over",
    "سقلالتشيمي_يبمي_أساس_DB_2_كومبيلير_فيسيت_وناري": "sqlalchemy_ibmi.base.DB2Compiler.visit_unary",
    "سقلالتشيمي_يبمي_أساس_DB_2_كومبيلير_فيسيت_يمبتي_ضبط_وب_يكسبر": "sqlalchemy_ibmi.base.DB2Compiler.visit_empty_set_op_expr",
    "سقلالتشيمي_يبمي_أساس_DB_2_كومبيلير_فيسيت_يمبتي_ضبط_يكسبر": "sqlalchemy_ibmi.base.DB2Compiler.visit_empty_set_expr",
    "سقلالتشيمي_يبمي_أساس_DB_2_نوع_كومبيلير": "sqlalchemy_ibmi.base.DB2TypeCompiler",
    "سقلالتشيمي_يبمي_أساس_DB_2_نوع_كومبيلير_فيسيت_BLOB": "sqlalchemy_ibmi.base.DB2TypeCompiler.visit_BLOB",
    "سقلالتشيمي_يبمي_أساس_DB_2_نوع_كومبيلير_فيسيت_CHAR": "sqlalchemy_ibmi.base.DB2TypeCompiler.visit_CHAR",
    "سقلالتشيمي_يبمي_أساس_DB_2_نوع_كومبيلير_فيسيت_CLOB": "sqlalchemy_ibmi.base.DB2TypeCompiler.visit_CLOB",
    "سقلالتشيمي_يبمي_أساس_DB_2_نوع_كومبيلير_فيسيت_FLOAT": "sqlalchemy_ibmi.base.DB2TypeCompiler.visit_FLOAT",
    "سقلالتشيمي_يبمي_أساس_DB_2_نوع_كومبيلير_فيسيت_NCHAR": "sqlalchemy_ibmi.base.DB2TypeCompiler.visit_NCHAR",
    "سقلالتشيمي_يبمي_أساس_DB_2_نوع_كومبيلير_فيسيت_NCLOB": "sqlalchemy_ibmi.base.DB2TypeCompiler.visit_NCLOB",
    "سقلالتشيمي_يبمي_أساس_DB_2_نوع_كومبيلير_فيسيت_TEXT": "sqlalchemy_ibmi.base.DB2TypeCompiler.visit_TEXT",
    "سقلالتشيمي_يبمي_أساس_DB_2_نوع_كومبيلير_فيسيت_XML": "sqlalchemy_ibmi.base.DB2TypeCompiler.visit_XML",
    "سقلالتشيمي_يبمي_أساس_DB_2_نوع_كومبيلير_فيسيت_بولين": "sqlalchemy_ibmi.base.DB2TypeCompiler.visit_BOOLEAN",
    "سقلالتشيمي_يبمي_أساس_DB_2_نوع_كومبيلير_فيسيت_تاريخ_ووقت": "sqlalchemy_ibmi.base.DB2TypeCompiler.visit_DATETIME",
    "سقلالتشيمي_يبمي_أساس_DB_2_نوع_كومبيلير_فيسيت_تيميستامب": "sqlalchemy_ibmi.base.DB2TypeCompiler.visit_TIMESTAMP",
    "سقلالتشيمي_يبمي_أساس_DB_2_نوع_كومبيلير_فيسيت_جرافيك": "sqlalchemy_ibmi.base.DB2TypeCompiler.visit_GRAPHIC",
    "سقلالتشيمي_يبمي_أساس_DB_2_نوع_كومبيلير_فيسيت_داوبل": "sqlalchemy_ibmi.base.DB2TypeCompiler.visit_DOUBLE",
    "سقلالتشيمي_يبمي_أساس_DB_2_نوع_كومبيلير_فيسيت_دبكلوب": "sqlalchemy_ibmi.base.DB2TypeCompiler.visit_DBCLOB",
    "سقلالتشيمي_يبمي_أساس_DB_2_نوع_كومبيلير_فيسيت_فارتشار": "sqlalchemy_ibmi.base.DB2TypeCompiler.visit_VARCHAR",
    "سقلالتشيمي_يبمي_أساس_DB_2_نوع_كومبيلير_فيسيت_فارجرافيك": "sqlalchemy_ibmi.base.DB2TypeCompiler.visit_VARGRAPHIC",
    "سقلالتشيمي_يبمي_أساس_DB_2_نوع_كومبيلير_فيسيت_نفارتشار": "sqlalchemy_ibmi.base.DB2TypeCompiler.visit_NVARCHAR",
    "سقلالتشيمي_يبمي_أساس_DB_2_نوع_كومبيلير_فيسيت_نوميريك": "sqlalchemy_ibmi.base.DB2TypeCompiler.visit_numeric",
    "سقلالتشيمي_يبمي_أساس_DB_2_يدينتيفير_بريبارير": "sqlalchemy_ibmi.base.DB2IdentifierPreparer",
    "سقلالتشيمي_يبمي_أساس_DB_2_يكسيكوتيون_كونتيكست": "sqlalchemy_ibmi.base.DB2ExecutionContext",
    "سقلالتشيمي_يبمي_أساس_DB_2_يكسيكوتيون_كونتيكست_بر_يكسيك": "sqlalchemy_ibmi.base.DB2ExecutionContext.pre_exec",
    "سقلالتشيمي_يبمي_أساس_DB_2_يكسيكوتيون_كونتيكست_بوست_يكسيك": "sqlalchemy_ibmi.base.DB2ExecutionContext.post_exec",
    "سقلالتشيمي_يبمي_أساس_DB_2_يكسيكوتيون_كونتيكست_جلب_لاسترويد": "sqlalchemy_ibmi.base.DB2ExecutionContext.get_lastrowid",
    "سقلالتشيمي_يبمي_أساس_DB_2_يكسيكوتيون_كونتيكست_فير_تسلسل": "sqlalchemy_ibmi.base.DB2ExecutionContext.fire_sequence",
    "سقلالتشيمي_يبمي_أساس_IBM_بولين": "sqlalchemy_ibmi.base.IBMBoolean",
    "سقلالتشيمي_يبمي_أساس_IBM_بولين_بيند_بروسيسور": "sqlalchemy_ibmi.base.IBMBoolean.bind_processor",
    "سقلالتشيمي_يبمي_أساس_IBM_بولين_نتيجة_بروسيسور": "sqlalchemy_ibmi.base.IBMBoolean.result_processor",
    "سقلالتشيمي_يبمي_أساس_IBM_تاريخ": "sqlalchemy_ibmi.base.IBMDate",
    "سقلالتشيمي_يبمي_أساس_IBM_تاريخ_بيند_بروسيسور": "sqlalchemy_ibmi.base.IBMDate.bind_processor",
    "سقلالتشيمي_يبمي_أساس_IBM_تاريخ_نتيجة_بروسيسور": "sqlalchemy_ibmi.base.IBMDate.result_processor",
    "سقلالتشيمي_يبمي_أساس_IB_مي_دب_2_دياليكت": "sqlalchemy_ibmi.base.IBMiDb2Dialect",
    "سقلالتشيمي_يبمي_أساس_IB_مي_دب_2_دياليكت_إنشاء_كونيكت_ارجس": "sqlalchemy_ibmi.base.IBMiDb2Dialect.create_connect_args",
    "سقلالتشيمي_يبمي_أساس_IB_مي_دب_2_دياليكت_جلب_بريماري_مفاتيح": "sqlalchemy_ibmi.base.IBMiDb2Dialect.get_primary_keys",
    "سقلالتشيمي_يبمي_أساس_IB_مي_دب_2_دياليكت_جلب_بك_كونسترينت": "sqlalchemy_ibmi.base.IBMiDb2Dialect.get_pk_constraint",
    "سقلالتشيمي_يبمي_أساس_IB_مي_دب_2_دياليكت_جلب_تابل_كومينت": "sqlalchemy_ibmi.base.IBMiDb2Dialect.get_table_comment",
    "سقلالتشيمي_يبمي_أساس_IB_مي_دب_2_دياليكت_جلب_تابل_ناميس": "sqlalchemy_ibmi.base.IBMiDb2Dialect.get_table_names",
    "سقلالتشيمي_يبمي_أساس_IB_مي_دب_2_دياليكت_جلب_تسلسل_ناميس": "sqlalchemy_ibmi.base.IBMiDb2Dialect.get_sequence_names",
    "سقلالتشيمي_يبمي_أساس_IB_مي_دب_2_دياليكت_جلب_تشيك_كونسترينتس": "sqlalchemy_ibmi.base.IBMiDb2Dialect.get_check_constraints",
    "سقلالتشيمي_يبمي_أساس_IB_مي_دب_2_دياليكت_جلب_ستشيما_ناميس": "sqlalchemy_ibmi.base.IBMiDb2Dialect.get_schema_names",
    "سقلالتشيمي_يبمي_أساس_IB_مي_دب_2_دياليكت_جلب_عرض_ديفينيتيون": "sqlalchemy_ibmi.base.IBMiDb2Dialect.get_view_definition",
    "سقلالتشيمي_يبمي_أساس_IB_مي_دب_2_دياليكت_جلب_عرض_ناميس": "sqlalchemy_ibmi.base.IBMiDb2Dialect.get_view_names",
    "سقلالتشيمي_يبمي_أساس_IB_مي_دب_2_دياليكت_جلب_فريد_كونسترينتس": "sqlalchemy_ibmi.base.IBMiDb2Dialect.get_unique_constraints",
    "سقلالتشيمي_يبمي_أساس_IB_مي_دب_2_دياليكت_جلب_فوريجن_مفاتيح": "sqlalchemy_ibmi.base.IBMiDb2Dialect.get_foreign_keys",
    "سقلالتشيمي_يبمي_أساس_IB_مي_دب_2_دياليكت_جلب_كولومنس": "sqlalchemy_ibmi.base.IBMiDb2Dialect.get_columns",
    "سقلالتشيمي_يبمي_أساس_IB_مي_دب_2_دياليكت_جلب_يسولاتيون_ليفيل": "sqlalchemy_ibmi.base.IBMiDb2Dialect.get_isolation_level",
    "سقلالتشيمي_يبمي_أساس_IB_مي_دب_2_دياليكت_جلب_يسولاتيون_ليفيل_قيم": "sqlalchemy_ibmi.base.IBMiDb2Dialect.get_isolation_level_values",
    "سقلالتشيمي_يبمي_أساس_IB_مي_دب_2_دياليكت_جلب_ينديكسيس": "sqlalchemy_ibmi.base.IBMiDb2Dialect.get_indexes",
    "سقلالتشيمي_يبمي_أساس_IB_مي_دب_2_دياليكت_دبابي": "sqlalchemy_ibmi.base.IBMiDb2Dialect.dbapi",
    "سقلالتشيمي_يبمي_أساس_IB_مي_دب_2_دياليكت_دو_يكسيكوتيماني": "sqlalchemy_ibmi.base.IBMiDb2Dialect.do_executemany",
    "سقلالتشيمي_يبمي_أساس_IB_مي_دب_2_دياليكت_ريسيت_يسولاتيون_ليفيل": "sqlalchemy_ibmi.base.IBMiDb2Dialect.reset_isolation_level",
    "سقلالتشيمي_يبمي_أساس_IB_مي_دب_2_دياليكت_ضبط_يسولاتيون_ليفيل": "sqlalchemy_ibmi.base.IBMiDb2Dialect.set_isolation_level",
    "سقلالتشيمي_يبمي_أساس_IB_مي_دب_2_دياليكت_طبّق_كونيكت_وبتس": "sqlalchemy_ibmi.base.IBMiDb2Dialect.map_connect_opts",
    "سقلالتشيمي_يبمي_أساس_IB_مي_دب_2_دياليكت_عند_كونيكت": "sqlalchemy_ibmi.base.IBMiDb2Dialect.on_connect",
    "سقلالتشيمي_يبمي_أساس_IB_مي_دب_2_دياليكت_هل_ديسكونيكت": "sqlalchemy_ibmi.base.IBMiDb2Dialect.is_disconnect",
    "سقلالتشيمي_يبمي_أساس_IB_مي_دب_2_دياليكت_يمبورت_دبابي": "sqlalchemy_ibmi.base.IBMiDb2Dialect.import_dbapi",
    "سقلالتشيمي_يبمي_أساس_IB_مي_دب_2_دياليكت_يملك_تابل": "sqlalchemy_ibmi.base.IBMiDb2Dialect.has_table",
    "سقلالتشيمي_يبمي_أساس_IB_مي_دب_2_دياليكت_يملك_تسلسل": "sqlalchemy_ibmi.base.IBMiDb2Dialect.has_sequence",
    "سقلالتشيمي_يبمي_أساس_IB_مي_دب_2_دياليكت_ينيتياليز": "sqlalchemy_ibmi.base.IBMiDb2Dialect.initialize",
    "سقلالتشيمي_يبمي_أساس_XML": "sqlalchemy_ibmi.base.XML",
    "سقلالتشيمي_يبمي_أساس_إلى_منطقي": "sqlalchemy_ibmi.base.to_bool",
    "سقلالتشيمي_يبمي_أساس_جرافيك": "sqlalchemy_ibmi.base.GRAPHIC",
    "سقلالتشيمي_يبمي_أساس_جلب_سا_فيرسيون": "sqlalchemy_ibmi.base.get_sa_version",
    "سقلالتشيمي_يبمي_أساس_داوبل": "sqlalchemy_ibmi.base.DOUBLE",
    "سقلالتشيمي_يبمي_أساس_دبكلوب": "sqlalchemy_ibmi.base.DBCLOB",
    "سقلالتشيمي_يبمي_أساس_فارجرافيك": "sqlalchemy_ibmi.base.VARGRAPHIC",
    "سقلالتشيمي_يبمي_ريكويريمينتس_ريكويريمينتس": "sqlalchemy_ibmi.requirements.Requirements",
}

SQLALCHEMY_IBMI_CONSTS = {
}

IMPORT_MODULES = ['sqlalchemy_ibmi', 'sqlalchemy_ibmi.base', 'sqlalchemy_ibmi.requirements']
IMPORT_CHECK = r"(?<![\w.])(?:sqlalchemy_ibmi)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SQLALCHEMY_IBMI_HELP = [
    "# sqlalchemy_ibmi - مكتبة sqlalchemy_ibmi للغة APL",
]

_SQLALCHEMY_IBMI_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _sqlalchemy_ibmi_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SQLALCHEMY_IBMI_CONSTS:
        return SQLALCHEMY_IBMI_CONSTS[word]
    if word in SQLALCHEMY_IBMI_FUNCS:
        return SQLALCHEMY_IBMI_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SQLALCHEMY_IBMI_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SQLALCHEMY_IBMI_TOKEN.sub(_sqlalchemy_ibmi_replace, text)
