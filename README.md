# Local AI Restaurant Review Assistant

一個使用本地LLM和向量資料庫的餐廳評論智能問答系統。該項目將餐廳評論轉換為向量表示，並使用LLM根據相關評論回答用戶問題。

## 功能特性

- 🤖 **本地LLM集成**: 使用Ollama和Llama3.1模型，無需雲服務
- 🔍 **向量檢索**: 通過Chroma向量資料庫實現語義搜尋
- 📊 **餐廳評論分析**: 從CSV資料集加載並處理餐廳評論
- 💬 **互動式問答**: 提供命令行介面與AI進行對話

## 項目結構

```
local_AI_agnet/
├── main.py                           # 主程式入口
├── vector.py                         # 向量資料庫初始化
├── requirements.txt                  # 項目依賴
├── realistic_restaurant_reviews.csv  # 餐廳評論資料集
└── chroma_langchain_db/             # 向量資料庫儲存目錄
```

## 技術堆棧

- **LLM框架**: LangChain
- **本地模型**: Ollama + Llama3.1
- **向量資料庫**: Chroma
- **Embedding模型**: mxbai-embed-large
- **資料處理**: Pandas

## 環境要求

- Python 3.8+
- Ollama（需單獨安裝）

### Ollama 安裝

1. 訪問 [Ollama官網](https://ollama.ai) 下載並安裝
2. 拉取所需模型:
   ```bash
   ollama pull llama3.1
   ollama pull mxbai-embed-large
   ```

## 快速開始

### 1. 複製或下載項目
```bash
cd local_AI_agnet
```

### 2. 安裝依賴
```bash
pip install -r requirements.txt
```

### 3. 初始化向量資料庫
首次運行時，執行以下命令初始化向量資料庫（自動處理）：
```bash
python vector.py
```

### 4. 啟動問答系統
```bash
python main.py
```

### 5. 與AI互動
```
----------------------------------------------------

Enter your question:(or 'exit' to quit): 這家餐廳的服務品質如何？
Response: [AI根據餐廳評論生成的回答]

Enter your question:(or 'exit' to quit): exit
```
![alt text](demo_screenshot-1.png)

## 使用說明

- 輸入關於餐廳的任何問題
- 系統會從評論資料庫中檢索5條最相關的評論
- LLM基於這些評論生成綜合答案
- 輸入 `exit` 退出程式

## 資料集

項目使用 `realistic_restaurant_reviews.csv` 資料集，包含以下欄位：
- **Title**: 評論標題
- **Review**: 評論內容
- **Rating**: 餐廳評分
- **Date**: 評論日期

## 工作流程

1. **初始化** (`vector.py`):
   - 讀取CSV檔案中的餐廳評論
   - 使用mxbai-embed-large模型將文本轉換為向量
   - 儲存到Chroma向量資料庫

2. **查詢** (`main.py`):
   - 用戶輸入問題
   - 檢索器找到5條最相關的評論
   - LLM基於這些評論生成答案

## 配置項

可在程式碼中調整以下參數：

- **模型溫度** (`main.py`): `temperature=0.7` - 控制回答的創意度（0-1）
- **檢索數量** (`vector.py`): `k=5` - 返回最相似的文件數
- **Embedding模型** (`vector.py`): `"mxbai-embed-large"` - 向量化模型
- **LLM模型** (`main.py`): `"llama3.1"` - 使用的語言模型

## 故障排除

### Ollama連線錯誤
確保Ollama服務正在執行：
```bash
# 在新終端啟動Ollama（某些系統需要）
ollama serve
```

### 模型載入錯誤
檢查是否已下載所需模型：
```bash
ollama list
```

### 資料庫錯誤
刪除 `chroma_langchain_db` 資料夾重新初始化：
```bash
rm -r chroma_langchain_db  # Linux/Mac
rmdir /s chroma_langchain_db  # Windows
python vector.py  # 重新初始化
```

## 許可證

MIT

## 貢獻

歡迎提交Issue和Pull Request！
