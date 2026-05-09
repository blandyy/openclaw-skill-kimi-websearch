#!/usr/bin/env python3
"""
KIMI 搜索工具
通过 KIMI 提供的 web search api 来进行联网搜索
"""
import json
import os
import warnings
from typing import Any, Dict

import click
from openai import OpenAI
from openai.types.chat.chat_completion import Choice

# 过滤 Pydantic 序列化警告
warnings.filterwarnings("ignore", category=UserWarning, module="pydantic")

client = OpenAI(
    base_url="https://api.moonshot.cn/v1",
    api_key=os.environ.get("MOONSHOT_API_KEY"),
)


def chat(messages) -> Choice:
    """询问 KIMI"""
    completion = client.chat.completions.create(
        model="kimi-k2.6",
        messages=messages,
        max_tokens=32768,
        extra_body={
            "thinking": {"type": "disabled"}
        },
        tools=[
            {
                "type": "builtin_function",
                "function": {
                    "name": "$web_search",
                },
            }
        ],
    )
    return completion.choices[0]


def search_impl(arguments: Dict[str, Any]) -> Any:
    """
    在使用 Moonshot AI 提供的 search 工具的场合，只需要原封不动返回 arguments 即可，
    不需要额外的处理逻辑。

    但如果你想使用其他模型，并保留联网搜索的功能，那你只需要修改这里的实现（例如调用搜索
    和获取网页内容等），函数签名不变，依然是 work 的。

    这最大程度保证了兼容性，允许你在不同的模型间切换，并且不需要对代码有破坏性的修改。
    """
    return arguments


@click.command()
@click.option("--text", required=True, help="要搜索的文本")
def search(text: str) -> None:
    """搜索命令行工具"""
    messages = [
        {
            "role": "system",
            "content": "你是 Kimi，一个人工智能助手，使用 web search 来搜索网络上的信息。",
        },
        {"role": "user", "content": text},
    ]
    finish_reason = None
    while finish_reason is None or finish_reason == "tool_calls":
        choice = chat(messages)
        finish_reason = choice.finish_reason
        if finish_reason == "tool_calls":
            messages.append(choice.message)  # 将搜索结果追加到上下文
            for tool_call in choice.message.tool_calls:
                tool_call_name = tool_call.function.name
                tool_call_arguments = json.loads(tool_call.function.arguments)
                if tool_call_name == "$web_search":
                    tool_result = search_impl(tool_call_arguments)
                else:
                    tool_result = (
                        f"Error: unable to find tool by name '{tool_call_name}'"
                    )
                # 使用函数执行结果构造一个 role=tool 的 message，以此来向模型展示工具调用的结果；
                # 注意，我们需要在 message 中提供 tool_call_id 和 name 字段，以便 Kimi 大模型
                # 能正确匹配到对应的 tool_call。
                messages.append(
                    {
                        "role": "tool",
                        "tool_call_id": tool_call.id,
                        "name": tool_call_name,
                        "content": json.dumps(tool_result),
                    }
                )

    click.echo(choice.message.content)


if __name__ == "__main__":
    search()  # pylint: disable=no-value-for-parameter
