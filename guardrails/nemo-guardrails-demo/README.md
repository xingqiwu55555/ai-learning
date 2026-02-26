
# NeMo Guardrails Starter (Python + NeMo SDK)

一个可直接运行的 NeMo Guardrails 最小示例工程，包含：
- `config.yml` / `prompts.yml` / `rails/*.co` 基本配置
- Python 入口 `app.py`（CLI 调用示例）
- `tests/` 中的基础用例（可选）
- `Makefile` 常用指令

> 关键接口：`RailsConfig.from_path(...)` 和 `LLMRails.generate(...)`（详情见官方文档）。

## 快速开始

```bash
python -m venv .venv && source .venv/bin/activate  # Windows 用 .venv\Scripts\activate
pip install -r requirements.txt

# 必要时配置 API Key（示例 OpenAI 兼容接口）
cp .env.example .env  # 编辑 .env 文件

# 运行示例
python app.py

# 运行测试（可选）
pytest -q
```

## 目录结构
```
./
├── app.py
├── config/
│   ├── config.yml
│   ├── prompts.yml
│   └── rails/
│       └── main.co
├── tests/
│   └── test_guardrails.py
├── requirements.txt
├── Makefile
└── .env.example
```

## 参考文档
- NeMo Guardrails Python API（`RailsConfig` / `LLMRails`）：docs.nvidia.com（官方）
- 配置指南与目录结构：docs.nvidia.com（官方）

