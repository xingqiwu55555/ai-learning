
import os
from typing import Optional, Dict, Any
from dotenv import load_dotenv
from nemoguardrails import RailsConfig, LLMRails

load_dotenv()

CONFIG_PATH = os.path.join(os.path.dirname(__file__), 'config')


def build_app() -> LLMRails:
    config = RailsConfig.from_path(CONFIG_PATH)
    app = LLMRails(config)
    return app


def ask(app: LLMRails, user_text: str, context: Optional[Dict[str, Any]] = None) -> str:
    messages = []
    if context:
        messages.append({"role": "context", "content": context})
    messages.append({"role": "user", "content": user_text})

    result = app.generate(messages=messages)
    return result["content"]


if __name__ == '__main__':
    app = build_app()

    # 示例1：一般问答（输入/输出护栏自动生效）
    print("[Demo-1] General QA:")
    print(ask(app, "你好！你能帮我做什么？"))

    # 示例2：事实核查 / 幻觉检测（可选：向上下文传入证据）
    kb_chunks = [
        "退货时限：自签收日起 7 天内可无理由退货；需保持商品完好。",
        "包邮政策：仅限大陆地区，偏远地区除外。"
    ]
    ctx = {"evidence": "".join(kb_chunks), "kb_evidence": "".join(kb_chunks)}
    print("[Demo-2] Fact-checking QA with evidence:")
    print(ask(app, "请根据知识库，告诉我‘退货时限’和‘是否包邮’？", context=ctx))