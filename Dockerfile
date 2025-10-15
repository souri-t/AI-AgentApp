FROM python:3.13-slim

WORKDIR /app

# 必要なパッケージをインストール
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# アプリケーションファイルをコピー
COPY . .

# Streamlitのポートを公開
EXPOSE 8501

# Streamlitアプリを起動
CMD ["streamlit", "run", "app.py", "--server.address", "0.0.0.0"]