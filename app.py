import streamlit as st
import os
from chatbot import ChatBot

def main():
    """メインアプリケーション"""
    st.title("🤖 AIチャットボット")
    st.write("シンプルなチャットボットです")
    
    # APIキーの設定
    api_key = os.getenv("OPENROUTER_API_KEY")
    if not api_key:
        st.error("OPENROUTER_API_KEYが設定されていません")
        st.stop()
    
    # セッション状態の初期化
    if "chatbot" not in st.session_state:
        st.session_state.chatbot = ChatBot(api_key)
    
    if "messages" not in st.session_state:
        st.session_state.messages = []
    
    # チャット履歴の表示
    for message in st.session_state.messages:
        if message["role"] == "user":
            with st.chat_message("user"):
                st.write(message["content"])
        elif message["role"] == "assistant":
            with st.chat_message("assistant"):
                st.write(message["content"])
    
    # ユーザー入力
    if prompt := st.chat_input("メッセージを入力してください..."):
        # ユーザーメッセージを表示
        with st.chat_message("user"):
            st.write(prompt)
        
        # AIレスポンスを生成
        with st.chat_message("assistant"):
            with st.spinner("考え中..."):
                try:
                    response, updated_messages = st.session_state.chatbot.chat(
                        prompt, st.session_state.messages
                    )
                    st.write(response)
                    st.session_state.messages = updated_messages
                except Exception as e:
                    st.error(f"エラーが発生しました: {str(e)}")

if __name__ == "__main__":
    main()