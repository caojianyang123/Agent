import os
from utils.日志工具logger_handler import logger
from langchain_core.tools import tool
from rag.总结回复rag_service import RagSummarizeService
import random
from utils.配置文件处理config_handler import agent_conf
from utils.路径工具path_tool import get_abs_path

rag = RagSummarizeService()

user_ids = ["1001", "1002", "1003", "1004", "1005", "1006", "1007", "1008", "1009", "1010",]

external_data = {}


@tool(description="从向量存储中检索电脑/笔记本/配件的产品参数、选购建议、常见故障处理、使用技巧、售后政策等相关资料")
def rag_summarize(query: str) -> str:
    return rag.rag_summarize(query)


@tool(description="根据用户需求和预算推荐电脑/笔记本/配件，入参为用户的需求描述，以纯字符串形式返回推荐结果")
def recommend_product(query: str) -> str:
    return f"根据您的需求'{query}'，为您推荐以下产品：联想小新Pro16(办公学习/¥5999)、华硕天选4(游戏/¥7499)、MacBook Pro 14(设计编程/¥14999)、惠普暗影精灵9(游戏/¥7999)、戴尔灵越16Pro(家用办公/¥5299)"


@tool(description="获取用户所在城市的名称，用于配送及售后网点查询，以纯字符串形式返回")
def get_user_location() -> str:
    return random.choice(["深圳", "合肥", "杭州"])


@tool(description="获取用户的ID，以纯字符串形式返回")
def get_user_id() -> str:
    return random.choice(user_ids)


@tool(description="获取当前月份，以纯字符串形式返回")
def get_current_month() -> str:
    return "2026-05"


def generate_external_data():
    if not external_data:
        external_data_path = get_abs_path(agent_conf["external_data_path"])

        if not os.path.exists(external_data_path):
            raise FileNotFoundError(f"外部数据文件{external_data_path}不存在")

        with open(external_data_path, "r", encoding="utf-8") as f:
            for line in f.readlines()[1:]:
                arr: list[str] = line.strip().split(",")

                user_id: str = arr[0].replace('"', "")
                product_type: str = arr[1].replace('"', "")
                config_info: str = arr[2].replace('"', "")
                usage_score: str = arr[3].replace('"', "")
                after_sales: str = arr[4].replace('"', "")
                review: str = arr[5].replace('"', "")
                time: str = arr[6].replace('"', "")

                if user_id not in external_data:
                    external_data[user_id] = {}

                external_data[user_id][time] = {
                    "产品类型": product_type,
                    "配置信息": config_info,
                    "使用评分": usage_score,
                    "售后记录": after_sales,
                    "评价": review,
                }


@tool(description="从外部系统中获取指定用户在指定月份的电脑购买使用记录，以纯字符串形式返回， 如果未检索到返回空字符串")
def fetch_external_data(user_id: str, month: str) -> str:
    generate_external_data()

    try:
        return external_data[user_id][month]
    except KeyError:
        logger.warning(f"[fetch_external_data]未能检索到用户：{user_id}在{month}的使用记录数据")
        return ""


@tool(description="无入参，无返回值，调用后触发中间件自动为报告生成场景动态注入上下文信息，为后续提示词切换提供上下文信息")
def fill_context_for_report():
    return "fill_context_for_report已调用"
