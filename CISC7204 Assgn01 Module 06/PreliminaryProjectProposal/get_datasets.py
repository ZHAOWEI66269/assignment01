import pandas as pd
import requests
import os
import json

# ==========================================
# 1. 定義四個數據集的 API 地址與保存文件名
# ==========================================
datasets = [
    {
        "name": "入境旅客",
        "api_url": "https://dsec.apigateway.data.gov.mo/public/KeyIndicator/VisitorArrivals",
        "file": "01_Visitor Arrivals.csv"
    },
    {
        "name": "旅客人均消費",
        "api_url": "https://dsec.apigateway.data.gov.mo/public/KeyIndicator/PerCapitaSpendingOfVisitors",
        "file": "02_Per-capita Visitor Spending.csv"
    },
    {
        "name": "旅客總消費",
        "api_url": "https://dsec.apigateway.data.gov.mo/public/KeyIndicator/TotalSpendingOfVisitors",
        "file": "03_Total Visitor Spending.csv"
    },
    {
        "name": "酒店業場所入住率",
        "api_url": "https://dsec.apigateway.data.gov.mo/public/KeyIndicator/HotelEstablishmentOccupancyRate",
        "file": "04_Hotel Occupancy Rate.csv"
    }
]

# ==========================================
# 2. 你的 APPCODE
# ==========================================
APPCODE = os.environ["DSEC_APPCODE"]

# ==========================================
# 3. 保存路徑
# ==========================================
folder_path = "dsec-data"
if not os.path.exists(folder_path):
    os.makedirs(folder_path)

# ==========================================
# 4. 請求頭
# ==========================================
headers = {
    "Authorization": f"APPCODE {APPCODE}",
    "Content-Type": "application/json"
}

# ==========================================
# 5. 終極解析函數（處理 value 嵌套結構）
# ==========================================
def extract_dataframe(data):
    """遞迴解析 JSON，找到真正的數據列表"""
    # 情況 A：直接是列表
    if isinstance(data, list):
        return pd.DataFrame(data)
    
    # 情況 B：是字典
    if isinstance(data, dict):
        # 優先處理 'value' 字段（根據截圖，真正的數據藏在這裡）
        if 'value' in data:
            value = data['value']
            
            # value 是列表 -> 直接轉 DataFrame
            if isinstance(value, list):
                return pd.DataFrame(value)
            
            # value 是字典 -> 遞迴
            if isinstance(value, dict):
                return extract_dataframe(value)
            
            # value 是字符串 -> 嘗試解析成 JSON
            if isinstance(value, str):
                try:
                    parsed = json.loads(value)
                    return extract_dataframe(parsed)
                except:
                    print(f"  ⚠️ value 無法解析為 JSON，前 200 字符：{value[:200]}")
                    return pd.DataFrame([data])
        
        # 如果沒有 'value'，嘗試其他常見字段
        for key in ['values', 'data', 'records', 'result', 'results', 'items', 'rows']:
            if key in data:
                return extract_dataframe(data[key])
        
        print(f"  ⚠️ 未找到數據字段，鍵名：{list(data.keys())}")
        return pd.DataFrame([data])
    
    return None

# ==========================================
# 6. 循環下載、過濾、保存
# ==========================================
for ds in datasets:
    print(f"\n正在下載：{ds['name']} ...")
    try:
        # POST 請求
        response = requests.post(ds["api_url"], headers=headers, timeout=30)
        print(f"  HTTP 狀態碼: {response.status_code}")

        if response.status_code != 200:
            print(f"  ❌ 請求失敗：{response.text[:300]}")
            continue

        # 解析 JSON
        try:
            data = response.json()
        except Exception as e:
            print(f"  ❌ JSON 解析失敗：{response.text[:300]}")
            continue

        # 調用解析函數
        df = extract_dataframe(data)

        if df is None or df.empty:
            print(f"  ⚠️ 數據為空")
            continue

        # ========== 時間過濾（2019 - 2025） ==========
        if 'periodString' in df.columns:
            # 提取四位數年份（例如 '2019年1月' -> 2019）
            df['year'] = df['periodString'].str.extract(r'(\d{4})').astype(int)
            # 過濾 2019-2025
            df = df[(df['year'] >= 2019) & (df['year'] <= 2025)]
            # 刪除輔助列
            df = df.drop(columns=['year'])
            print(f"  📅 已過濾至 2019-2025，剩餘 {len(df)} 行")
        else:
            print(f"  ⚠️ 找不到 periodString 欄位，現有欄位：{list(df.columns)}")
        # ==========================================

        # 保存 CSV
        file_path = os.path.join(folder_path, ds["file"])
        df.to_csv(file_path, index=False, encoding="utf-8-sig")
        print(f"  ✅ 已保存：{file_path}（共 {len(df)} 行）")
        print(f"  預覽：\n{df.head(3).to_string()}")

    except Exception as e:
        print(f"  ❌ 下載失敗：{e}")

print("\n全部任務完成。")