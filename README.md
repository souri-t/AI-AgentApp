# AIチャットボット

StreamlitとLangGraphを使用したシンプルなAIチャットボットアプリケーションです。

## 機能

- StreamlitによるWebUI
- LangGraphによるチャットフロー管理
- OpenRouterを通じたLLM連携

## セットアップ

1. 環境変数を設定:
```bash
cp .env.example .env
# .envファイルにOpenRouter APIキーを設定
```

2. Docker Composeで起動:
```bash
docker-compose up --build
```

3. ブラウザで http://localhost:8501 にアクセス

## 必要な環境

- Docker
- Docker Compose
- OpenRouter APIキー

## 使用技術

- Python 3.13
- Streamlit
- LangGraph
- LangChain
- OpenRouter API