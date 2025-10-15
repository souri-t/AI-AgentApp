import os
from typing import Dict, Any, List
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain.schema import HumanMessage, AIMessage

class ChatBot:
    """LangGraphを使用したシンプルなチャットボット"""
    
    def __init__(self, api_key: str, model_name: str = None, base_url: str = None):
        """
        チャットボットを初期化
        Args:
            api_key: OpenRouter APIキー
            model_name: 使用するモデル名
            base_url: APIエンドポイント
        """
        model_name = model_name or os.getenv("OPENROUTER_MODEL", "anthropic/claude-3-haiku")
        base_url = base_url or os.getenv("OPENROUTER_BASE_URL", "https://openrouter.ai/api/v1")
        
        # OpenRouterのLLMを設定
        self.llm = ChatOpenAI(
            openai_api_base=base_url,
            openai_api_key=api_key,
            model_name=model_name,
            temperature=0.7
        )
        
        # LangGraphのワークフローを構築
        self.workflow = self._build_workflow()
    
    def _build_workflow(self) -> StateGraph:
        """チャットワークフローを構築"""
        workflow = StateGraph(dict)
        
        # ノードを追加
        workflow.add_node("generate_response", self._generate_response)
        
        # エッジを設定
        workflow.set_entry_point("generate_response")
        workflow.add_edge("generate_response", END)
        
        return workflow.compile()
    
    def _generate_response(self, state: Dict[str, Any]) -> Dict[str, Any]:
        """AIレスポンスを生成"""
        messages = state.get("messages", [])
        
        # LLMでレスポンスを生成
        response = self.llm.invoke(messages)
        
        return {"response": response.content}
    
    def chat(self, user_input: str, messages: List[Dict] = None) -> tuple:
        """
        チャット処理を実行
        Args:
            user_input: ユーザーの入力
            messages: 既存のメッセージ履歴
        Returns:
            (レスポンス, 更新されたメッセージ履歴)
        """
        if messages is None:
            messages = []
        
        # メッセージをLangChain形式に変換
        langchain_messages = []
        for msg in messages:
            if msg["role"] == "user":
                langchain_messages.append(HumanMessage(content=msg["content"]))
            elif msg["role"] == "assistant":
                langchain_messages.append(AIMessage(content=msg["content"]))
        
        # 新しいユーザーメッセージを追加
        langchain_messages.append(HumanMessage(content=user_input))
        
        # ワークフローを実行
        result = self.workflow.invoke({"messages": langchain_messages})
        
        # メッセージ履歴を更新
        messages.append({"role": "user", "content": user_input})
        messages.append({"role": "assistant", "content": result["response"]})
        
        return result["response"], messages